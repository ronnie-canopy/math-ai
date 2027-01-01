"""Exact short-support trial, moment rank, and independent jet integration.

The physical second derivative jumps at a step in q. Propagate the modified
jet. A piecewise constant constrained minimization checks the asymptotic
value but cannot certify global optimality. For the next coefficient the
six-cell approximation must use cell averages before squaring.
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.optimize import minimize


def exact():
    t, b, length, a = sp.symbols("t b L a", real=True)
    r = a*(1-2*t)
    q = 4*a+length*(a**2-r**2)
    p = 2*a*b+2*length*b*(a**2-r**2)
    z = r+sp.I*b
    w = (r**2+b**2)/2+2*sp.I*r*b
    residuals = (z.diff(t)-length*(w-z**2)+q/2,
                 w.diff(t)+sp.I*(p-8*length*b**3)+q*z/2+length*z*w)
    for residual in residuals:
        assert sp.expand(residual).subs(a**2, 3*b**2).expand().subs(a**3, 3*a*b**2) == 0
    cost = sp.integrate(q**2+p**2, (t, 0, 1))
    assert sp.expand(cost.coeff(length, 1)-16*a**3*(1+b**2)/3) == 0
    assert cost.subs(length, 0) == 16*a**2+4*a**2*b**2
    gram = sp.Matrix([[1, 0, b/2], [0, 1, -1], [b/2, -1, (b**2+4)/3]])
    assert gram.det().expand() == (b**2+4)/12


def curvature():
    """Extract the second-order endpoint means from the original r,s,h ODE."""
    t, a, b = sp.symbols("t a b", real=True)
    r = a*(1-2*t)
    T = t*(1-t)

    def mean(f):
        return sp.integrate(f.expand(), (t, 0, 1))

    def primitive(f):
        return sp.integrate(f.expand(), (t, 0, t))

    # Test the kernel identity on all zero-mean polynomial pairs through
    # degree five, correcting the remaining linear moment with a linear term.
    for j in range(1, 6):
        for u, v in [(t**j-sp.Rational(1, j+1), sp.S.Zero),
                    (sp.S.Zero, t**j-sp.Rational(1, j+1))]:
            v += 6*mean((1-t)*(b*u-2*v))*(sp.Rational(1, 2)-t)
            R = -primitive(u)/2
            H = b*R-primitive(v)
            S = primitive(H-2*b*R)
            assert S.subs(t, 1).expand() == 0
            q2 = -2*mean(r*R)
            p2 = -b*q2/2-mean(2*a*S+3*b*r*R+r*H)
            assert (q2+a*mean(T*u)).expand() == 0
            assert (p2+a*mean(T*(b*u+2*v))).expand() == 0
    assert mean((T-sp.Rational(1, 6))**2) == sp.Rational(1, 180)
    X = a*a*(T-sp.Rational(1, 6))
    profile = primitive(primitive(b*(2*b*b*X)/2+4*b*X))
    assert (profile+a*a*b*(b*b+4)*T**2/12).expand() == 0
    for end in (0, 1):
        assert profile.subs(t, end) == profile.diff(t).subs(t, end) == 0


def phase_variation():
    """Derive both Euler equations from the cost in log-derivative variables."""
    r, v, s, w, z, L, b, c, C = sp.symbols("r v s w z L b c C")
    A = 3*b*b
    Q = -2*v+L*(3*s*s-r*r)
    P = s*Q/2-z/L-3*r*w-L*(-8*b**3+3*s*r*r/2+7*s**3/2)
    J = (Q**2+P**2)/2

    def freeze(f):
        return f.subs({s: b, w: 0, z: 0}).expand()

    def dt(f):
        return v*f.diff(r)-2*c*L**2*r*(A-r*r)*f.diff(v)

    radial = freeze(J.diff(r))-dt(freeze(J.diff(v)))
    assert radial.subs(c, (1+4*b*b)/(4+b*b)).cancel() == 0
    phase = freeze(J.diff(s))-dt(freeze(J.diff(w)))+dt(dt(freeze(J.diff(z))))
    reduced = (phase/b).expand().subs(v**2, C+c*L**2*(A-r*r)**2).expand()
    assert sp.degree(reduced, v) == 1
    assert (reduced.coeff(r, 4)-4*(c+1)*L**2).expand() == 0


def experiment(b):
    a = np.sqrt(3)*abs(b)
    z = a+1j*b
    initial = np.array([1, z, z*z])
    n = 6

    def residual(v):
        u = v[1]/v[0]
        return np.array([u.real+a, (v[2]/v[0]).imag+2*a*b, (u.imag-b)/length])

    for length in (0.08, 0.02, 0.005):
        def generator(q, p, length=length):
            return np.array([[0, length, 0], [-q/2, 0, length],
                             [-1j*(p-8*b**3*length), -q/2, 0]])

        def ode(t, v, length=length):
            gap = 4*length*a*a*t*(1-t)
            return generator(4*a+gap, 2*a*b+2*b*gap)@v

        end = solve_ivp(ode, (0, 1), initial, method="DOP853",
                        atol=1e-13, rtol=1e-13).y[:, -1]
        assert np.linalg.norm(residual(end)) < 2e-10

        def constraints(ctrl):
            v = initial
            for q, p in ctrl.reshape(n, 2):
                v = expm(generator(q, p)/n)@v
            return residual(v)

        c0, c1 = 16*a*a+4*a*a*b*b, 16*a**3*(1+b*b)/3
        opt = minimize(lambda x: x@x/n, np.tile([4*a, 2*a*b], n),
                       method="SLSQP", constraints={"type": "eq", "fun": constraints},
                       options={"ftol": 1e-11, "maxiter": 150})
        assert opt.success and np.linalg.norm(constraints(opt.x)) < 1e-8
        error = (opt.fun-c0)/length-c1
        print("b, width, slope error", b, length, error)
        assert abs(error) < 10*length
        if length == 0.005:
            # Optimal derivative in the step subspace is the projection
            # of the continuum derivative, as constants are feasible.
            grid = np.arange(n+1)/n
            T = n*np.diff(grid**2/2-grid**3/3)
            slope = a*a*np.array([4+2*b*b, 4*b])
            mean = a*a*np.array([4, 8*b])/6
            predicted = mean + np.outer(T-1/6, slope)
            measured = (opt.x.reshape(n, 2)-[4*a, 2*a*b])/length
            assert np.max(abs(measured-predicted)) < 0.012
            mid = initial
            for q, p in opt.x.reshape(n, 2)[:n//2]:
                mid = expm(generator(q, p)/n)@mid
            deviation = ((mid[1]/mid[0]).imag-b)/length**2
            weights = (0.5-(grid[:n//2]+0.5/n))/n
            # Project only the optimal controls. The smooth trial remains
            # unprojected in the inhomogeneous term of the phase equation.
            target = a*a*b*((b*b-2)*(weights@(T[:n//2]-1/6))-6/192)
            print("midpoint phase correction", deviation, target)
            assert deviation*b < 0 and abs(deviation-target) < 0.0005
            trial = 8*a**4*(1+4*b*b)/15
            gain = a**4*b*b*(b*b+4)/45
            loss = np.dot(slope, slope)*(1/180-np.var(T))
            print("quadratic coefficient", error/length, trial-gain+loss)
            assert abs(error/length-(trial-gain+loss)) < 0.01


def main():
    exact()
    curvature()
    phase_variation()
    for b in (-0.5, 0.5):
        experiment(b)
    print("ALL PASS")


if __name__ == "__main__":
    main()

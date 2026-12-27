"""Part IV. Test the square-root criterion. Finite computations only."""

from itertools import pairwise

import numpy as np
import sympy as sp
from check_eigen_gluing import transfer
from check_embedded import step
from scipy.integrate import quad, solve_ivp


def exact():
    x = sp.symbols("x", positive=True)
    s, t = [sp.Function(name, real=True)(x) for name in ("s", "t")]
    lam = sp.Symbol("lam", real=True)
    q = 3*t**2-s**2-2*s.diff(x)
    p = -lam-2*s**2*t-2*t**3-3*s*t.diff(x)-s.diff(x)*t-t.diff(x, 2)
    r = s+sp.I*t
    assert sp.expand(sp.I*(r.diff(x, 2)+3*r*r.diff(x)+r**3+q*r+q.diff(x)/2)-p-lam) == 0
    b = sp.Symbol("b", real=True)
    assert sp.expand(q.xreplace({t: b*s/sp.sqrt(3), s.diff(x): -(1-b**2)*s**2/2})) == 0
    for exponent in (-2, 1, 4):
        f = x**exponent
        assert sp.simplify(f.diff(x, 3)-8*f.diff(x)/x**2+8*f/x**3) == 0
    powers = (-2, 1, 4)
    mat = sp.Matrix([[1]*3, list(powers), [j*(j-1) for j in powers]])
    assert mat.inv()[0, 2] == sp.Rational(1, 18)


def constants():
    # Variance via the pair integral, then weighted kinetic and mass.
    f = sp.Rational
    assert (3*f(15, 2)-f(81, 8))**2 > f(17, 4)**2*f(15, 2)
    assert 8*f(81, 7)/(1-f(15, 588)) < 96
    assert 96*(45+f(40, 7)*f(15, 2)) < 8500
    # Test sin^2 with h ||u'|| <= ||u||/2, h>=4, pi<22/7.
    pi = f(22, 7)
    assert pi**2/4+f(3, 32)*(22+pi/4)+f(3, 16) < 5 < f(25, 4)


def cut(t):
    s, d, dd = step(2*t-1)
    return (1-s)/2, -d, -2*dd


def block(k):
    lam, kap, r = k**3, np.sqrt(3)*abs(k)/2, abs(k)**1.5
    assert r <= kap
    primitive = solve_ivp(lambda y, z: [(1-cut(y)[0]**2)/2], (0, 1), [0.],
                          dense_output=True, method="DOP853", rtol=1e-12, atol=1e-14)

    def pair(x):
        y = kap*x
        b, db, ddb = cut(y)
        F = primitive.sol(min(y, 1))[0]+max(y-1, 0)/2
        a = kap/(1+F)
        da = -(1-b*b)*a*a/2
        dda = b*db*kap*a*a-(1-b*b)*a*da
        chi, dc, _ = cut(r*x-1)
        s, ds = chi*a, chi*da+r*dc*a
        sign = -np.sign(k)/np.sqrt(3)
        t = sign*b*a
        dt = sign*(kap*db*a+b*da)
        ddt = sign*(kap**2*ddb*a+2*kap*db*da+b*dda)
        return 3*t*t-s*s-2*ds, -lam-2*s*s*t-2*t**3-3*s*dt-ds*t-ddt

    # Before the cutoff changes, q vanishes. On the long middle part p=-lambda.
    assert max(abs(z) for z in pair(0)) < 1e-13
    assert abs(pair(1.5/kap)[1]+lam) < 1e-12
    q_int = 2*quad(lambda y: abs(pair(y/r)[0])/r**2, 1, 2, epsabs=1e-10)[0]
    p_int = 2*(quad(lambda y: abs(pair(y/kap)[1])/(kap*r), 0, 1, epsabs=1e-10)[0]
               + (3-r/kap))
    assert 0 < q_int < 12 and 3 < p_int < 100
    if abs(k) >= 1/16:
        # Shoot the scaled modified jet through both halves, independently
        # of the formula for the wave. The independent variable is |k| x.
        scale = abs(k)
        end = 6*scale/r

        def rhs(y, v):
            q, p = pair(max(0., min(y, end-y))/scale)
            g = q/(2*scale**2)
            return [v[1], v[2]-g*v[0], -1j*(lam+p)/scale**3*v[0]-g*v[1]]

        z = (kap-0.5j*k)/scale
        sol = solve_ivp(rhs, (0., end), [1., z, z*z], method="DOP853",
                        rtol=1e-11, atol=1e-13, max_step=0.1)
        assert sol.success
        v = sol.y[:, -1]
        err = np.linalg.norm(v/v[0]-[1., -z.conjugate(), z.conjugate()**2])
        print("k", k, "outgoing line error", err)
        assert err < 1e-7
    return q_int, p_int


def threshold():
    # Propagate a zero-energy null line through a fixed nonresonant block,
    # then backwards on the inverse-square tail. Columns use ordinary jets.
    A = transfer(0., np.array([0., 0.1, 0.]))
    assert abs(A[2, 0]) > 0.01
    V = np.array([[1., 1., 1.], [-2., 1., 4.], [6., 0., 12.]])
    errors = []
    for R in (100., 1000., 10000.):
        # The test uses a fixed modified-jet transfer across the inserted block.
        end = R+3
        w = np.linalg.solve(A, [1., -2/end, 2/end**2])
        a = np.linalg.solve(V, [w[0], R*w[1], R**2*w[2]+4*w[0]])
        coeff = a*R**np.array([2., -1., -4.])
        assert abs(coeff[0]) > 0.001*R**4
        errors.append(max(abs(coeff[1:]/coeff[0])))
    assert all(y < x/500 for x, y in pairwise(errors))
    print("zero-line errors", errors)


def main():
    exact()
    constants()
    for j in (2, 4, 8, 16, 32):
        cost = block(2.**(-j))
        assert np.allclose(cost, block(-2.**(-j)), atol=1e-10)
        print(j, "L1 costs divided by sqrt(abs(E))", cost)
    threshold()
    print("ALL PASS")


if __name__ == "__main__":
    main()

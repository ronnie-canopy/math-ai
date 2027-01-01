"""Stress tests for Theorem VII.5.3.

Check the positive exponential weights used to recover a single time, and
compare them with a narrowing spike. Propagate broad wave packets
in a cubic example with a known zero-energy solution, using a skew finite
difference matrix and the implicit midpoint rule. Compare with a constant
coefficient control and refine space, time and box separately. Varying the
width varies the initial state. This tests the sign and normalization near
one energy, not the theorem for a fixed state at infinite time.
"""

from math import comb, log

import numpy as np
import sympy as sp
from lax3 import lagrange_form
from scipy.integrate import quad
from scipy.sparse import diags, eye
from scipy.sparse.linalg import splu


def weights():
    errors = []
    for m in [2, 8, 32, 128]:
        # u=2^(-s). Integrate u^(m-1)(1-u)^m by expansion, exactly.
        mass = sum((-1)**j*comb(m, j)*sp.Rational(1, m+j) for j in range(m+1))
        assert mass == sp.Rational(1, m*comb(2*m, m))

        def weight(s, m=m, mass=mass):
            u = 2.0**(-s)
            return (u*(1-u))**m*log(2)/float(mass)

        assert abs(quad(weight, 0, 64, points=[1])[0]-1) < 1e-10
        errors.append(quad(lambda s, w=weight: abs(s-1)*w(s), 0, 64, points=[1])[0])
    print("Mean distance from time one:", errors)
    assert errors[-1] < 0.08 and errors[-1] < 0.15*errors[0]
    # A triangular spike of height one and half-width 1/N at time 1.
    # Each Laplace average tends to zero, but the value at time 1 stays one.
    for N in [10, 100, 1000]:
        for rate in [1, 2, 10]:
            value = quad(lambda r, n=N, a=rate: (1-abs(r))*np.exp(-a*(1+r/n))/n,
                         -1, 1, points=[0])[0]
            assert 0 < value <= 1/N


def medium(x, a, b):
    angles = [x+0.3, np.sqrt(2)*x-0.6]
    u = 1+a*np.cos(angles[0])+b*np.cos(angles[1])
    du = -a*np.sin(angles[0])-np.sqrt(2)*b*np.sin(angles[1])
    ddu = -a*np.cos(angles[0])-2*b*np.cos(angles[1])
    q = (-4+du**2-2*u*ddu)/u**2
    return u, du, ddu, q


def exact():
    x = sp.Symbol('x')
    u = sp.Function('u')(x)
    q = (-4+u.diff(x)**2-2*u*u.diff(x, 2))/u**2
    for c in [-2, 0, 2]:
        # Factor exp(c * integral 1/u) out of each derivative.
        d1 = u.diff(x)+c
        d2 = d1.diff(x)+c*d1/u
        d3 = d2.diff(x)+c*d2/u
        assert sp.simplify(d3+q*d1+q.diff(x)*u/2) == 0
    # Verify the coordinate identity for an arbitrary F, including the leading term.
    f = sp.Function("F")
    r = sp.Function("r")(x)
    expr = (u*f(r)).diff(x, 3)+q*(u*f(r)).diff(x)+q.diff(x)*u*f(r)/2
    expr = expr.subs({r.diff(x, j): (1/u).diff(x, j-1) for j in [3, 2, 1]})
    target = (f(r).diff(r, 3)-4*f(r).diff(r))/u**2
    assert sp.simplify(expr-target) == 0
    assert sp.simplify(q*u**2+2*u*u.diff(x, 2)-u.diff(x)**2) == -4

    # The kernel K = exp(-2|r|)/4 has unit derivative jump for 4 - d².
    kernel = sp.exp(-2*x)/4
    assert sp.simplify(4*kernel-kernel.diff(x, 2)) == 0
    assert -2*kernel.diff(x).subs(x, 0) == 1
    assert 2*sp.integrate(kernel, (x, 0, sp.oo)) == sp.Rational(1, 4)
    # In the s variable, confirm the cancellation and both remaining terms.
    s, t, v, scale, amplitude = sp.symbols('s t v W U', positive=True)
    y = sp.Function('Y')(s)
    z = (y-v*t)/scale
    packet_value = f(z)
    residual = amplitude**3*packet_value.diff(t)-packet_value.diff(s, 3)+4*packet_value.diff(s)
    residual = residual.subs(y.diff(s, 3), 4*y.diff(s)-v*amplitude**3)
    predicted = -3*y.diff(s)*y.diff(s, 2)*f(x).diff(x, 2).subs(x, z)/scale**2
    predicted -= y.diff(s)**3*f(x).diff(x, 3).subs(x, z)/scale**3
    assert sp.simplify(residual-predicted) == 0


def packet(width, a, b, sign, dx=0.125, dt=0.125, radius=32):
    half = round(radius*width/dx)
    x = dx*np.arange(-half, half+1)
    u, du, ddu, q = medium(x, a, b)
    jet = np.array([u[half], du[half], ddu[half]])
    flux = lagrange_form(jet, jet, q[half]).real
    assert abs(flux+4) < 1e-12
    speed = -flux/(1+(a*a+b*b)/2)
    assert abs(width-round(width/dt)*dt) < 1e-14
    # Reuse a band factorization. The stencil is skew even at the endpoints.
    offsets = np.arange(-6, 7)

    def derivative(order):
        row = sp.finite_diff_weights(order, list(range(-6, 7)), 0)[order][-1]
        return diags(np.array(row, dtype=float)/dx**order, offsets,
                     shape=(len(x), len(x)), format="csc")

    D = derivative(1)
    Q = diags(q)
    generator = derivative(3) + (Q@D+D@Q)*0.5
    assert (generator+generator.T).nnz == 0
    step = splu(eye(len(x), format="csc")-sign*dt/2*generator, permc_spec="NATURAL")
    initial = u*np.exp(-0.5*(x/width)**2)
    initial /= np.linalg.norm(initial)
    final = initial.copy()
    for _ in range(round(width/dt)):
        final = 2*step.solve(final)-final
    assert abs(np.sum(final**2)-1) < 1e-8
    assert np.sum(final[abs(x) > 0.9*radius*width]**2) < 1e-7
    velocity = np.sum(x*(final**2-initial**2))/(sign*width)
    model = u*np.exp(-0.5*(x/width-sign*speed)**2)
    model /= np.linalg.norm(model)
    error = np.linalg.norm(final-model)
    return float(velocity), float(speed), float(error)


def main():
    weights()
    exact()
    for sign in [1, -1]:
        velocities, errors = [], []
        for width in [8, 16, 32, 64]:
            v, speed, error = packet(width, 0.28, 0.23, sign)
            velocities.append(v)
            errors.append(error)
        print("sign", sign, "predicted", speed, "observed", velocities, "L2 errors", errors)
        assert abs(v-speed) < 0.0007
        assert errors[-1] < 0.005 and max(np.array(errors)*[8, 16, 32, 64]) < 0.4
        assert np.all(np.diff(errors) < 0)
        assert abs(v-speed) < 0.03*abs(velocities[0]-speed)
        if sign == 1:
            base = v
    for opts in [{"dx": 0.0625}, {"dt": 0.0625}, {"radius": 40}]:
        v, speed, error = packet(64, 0.28, 0.23, 1, **opts)
        print(opts, "velocity change", v-base, "L2 error", error)
        assert abs(v-base) < 0.00003 and error < 0.005
    v, speed, error = packet(64, 0, 0, 1)
    print("constant", v, speed, error)
    assert speed == 4 and abs(v-speed) < 0.0004 and error < 0.0004
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""I.6.6. Test the infinitesimal second flow and recovery of the missing Weyl ratio.

Symbolic jet compatibility and endpoint expansion, then fourth-order finite
differences of the growing Floquet line on a nonconstant periodic background.
The latter uses the straight coefficient perturbation, not a time integrator.
"""
import numpy as np
import sympy as sp
from lax3 import floquet, zeta_plus


def exact():
    x, z, r = sp.symbols('x z r')
    q, p = (sp.Function(a)(x) for a in ('q', 'p'))
    dq, dp = -2*p.diff(x), -q.diff(x, 3)/6-2*q*q.diff(x)/3
    u = sp.Matrix([[0, 1, 0], [0, 0, 1], [z-q.diff(x)/2-sp.I*p, -q, 0]])
    du = sp.zeros(3)
    du[2, 0], du[2, 1] = -dq.diff(x)/2-sp.I*dp, -dq
    row = sp.I*sp.Matrix([[2*q/3, 0, 1]])
    rows = [row]
    for _ in range(2):
        rows.append(rows[-1].diff(x)+rows[-1]*u)
    a = sp.Matrix.vstack(*rows)
    assert (du-a.diff(x)+u*a-a*u).applyfunc(sp.expand) == sp.zeros(3)
    m, n = sp.symbols('m n')
    jet = a*sp.Matrix([1, m, n])
    dm = sp.expand(jet[1]-m*jet[0])
    assert sp.expand(dm-sp.I*(z-q*m+q.diff(x)/6-sp.I*p-m*n)) == 0
    # The constant-coefficient growing exponential has n=m^2, z=m^3+qm+ip.
    assert sp.expand(dm.subs({n: m**2, z: m**3+q*m+sp.I*p, q.diff(x): 0})) == 0
    # The pole insertion of I.6.5(i) changes n only, with the same endpoint data.
    alpha, t, lam = sp.symbols('alpha t lam')
    diff = dm.subs(n, n+sp.I/(t*(lam-alpha)))-dm
    assert sp.simplify(diff-m/(t*(lam-alpha))) == 0
    sigma = r-q/(3*r)+(q.diff(x)/6-sp.I*p/3)/r**2
    res = sigma.diff(x, 2)+3*sigma*sigma.diff(x)+sigma**3+q*sigma+q.diff(x)/2+sp.I*p-r**3
    assert sp.degree(sp.expand(res*r**6), r) == 5


def background():
    x = sp.Symbol('x')
    q = sp.cos(x)/3+sp.sin(2*x)/5
    p = sp.sin(x)/4+sp.cos(2*x)/7
    dq, dp = -2*p.diff(x), -q.diff(x, 3)/6-2*q*q.diff(x)/3
    base = [sp.lambdify(x, s, 'numpy') for s in (q, q.diff(x), p, p.diff(x))]
    direction = [sp.lambdify(x, s, 'numpy') for s in (dq, dq.diff(x), dp, dp.diff(x))]

    def ratios(lam, eps):
        pot = tuple(lambda y, f=f, g=g: f(y)+eps*g(y) for f, g in zip(base, direction))
        _, lines = floquet(lam, 0., pot, period=2*np.pi)
        return lines[1:, 0]/lines[0, 0]

    q0, qx, p0, _ = (f(0.) for f in base)
    errors, scaled = [], []
    for lam in (1j, 2+1.5j, -3+2j):
        h = 0.001
        m, n = ratios(lam, 0.)
        dm = sum(w*ratios(lam, k*h)[0] for k, w in ((-2, 1), (-1, -8), (1, 8), (2, -1)))/(12*h)
        recovered = (-1j*lam-q0*m+qx/6-1j*p0+1j*dm)/m
        errors.append(abs(recovered-n))
        print('lambda', lam, 'recovery error', abs(recovered-n))
        assert abs(recovered-n) < 1e-8
    for r in (5, 10, 20):
        lam = 1j*r**3
        m = ratios(lam, 0.)[0]
        a = zeta_plus(lam)
        err = abs(m-a+q0/(3*a)-(qx/6-1j*p0/3)/a**2)
        print('root', r, 'scaled expansion error', r**3*err)
        scaled.append(r**3*err)
        assert r**3*err < 1
    print(f'ALL PASS, max recovery {max(errors):.3g}, max scaled residual {max(scaled):.3g}')


if __name__ == '__main__':
    exact()
    background()

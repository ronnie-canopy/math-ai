"""An exact order-five example for #259, with direct Floquet integration.

Check formal composition modulo the stationary equation, exact real root
counts and a numerical period map at regular energies. The eliminated
polynomial has an extra discriminant zero at 6, not a spectral endpoint.
"""
from itertools import pairwise
from math import comb

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.special import ellipj, ellipk

V, W = sp.symbols("V W")
GRID = [-2, 0, sp.Rational(4, 25), sp.Rational(1, 5), 1, sp.Rational(11, 2), 7, 15]
COUNTS = [1, 3, 5, 3, 1, 3, 3, 1]


def reduce_poly(f):
    return sp.rem(sp.expand(f), W**2-2*V**3+8*V, W)


def compose(left, right):
    out = [0]*(len(left)+len(right)-1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            for k in range(i+1):
                out[i+j-k] += a*comb(i, k)*b
                b = W*sp.diff(b, V)+(3*V**2-4)*sp.diff(b, W)
    return list(map(reduce_poly, out))


def operator():
    L = [V, 0, -1]
    A = [-3*sp.I*W/4, -3*sp.I*V/2, 0, sp.I]
    assert compose(A, L) == compose(L, A)
    square = compose(L, L)
    cube = compose(square, L)
    assert compose(A, A) == [z-y for z, y in zip(cube, L+[0]*4, strict=True)]
    op = compose(A, [V+2, 0, -1])
    for j in range(5):
        op[j] += 3*(square[j]+(L+[0, 0])[j])
    assert op[-1] == -sp.I
    return sp.lambdify((V, W), op, 'numpy')


def roots():
    e, t = sp.symbols('e t')
    f = (e+2)**2*(e**3-e)-(t-3*e**2-3*e)**2
    h = sp.Poly(sp.cancel(sp.discriminant(f, e)/(t-6)**2), t)
    assert h.degree() == 6 and h.is_sqf and h.eval(6) != 0
    assert [h.count_roots(a, b) for a, b in pairwise(GRID)] == [1, 1, 1, 1, 1, 0, 1]
    for t0, n in zip(GRID, COUNTS, strict=True):
        assert h.eval(t0) != 0
        assert sp.Poly(f.subs(t, t0), e).count_roots(-sp.oo, sp.oo) == n
    assert sum(abs(a-b) for a, b in pairwise(COUNTS)) == 12


def main():
    roots()
    coeff = operator()
    period = np.sqrt(2)*ellipk(0.5)
    energies = np.asarray(GRID, float)

    def rhs(x, flat):
        sn, cn, dn, _ = ellipj(np.sqrt(2)*x, 0.5)
        co = coeff(-2*cn**2, 4*np.sqrt(2)*sn*cn*dn)
        jet = flat.reshape(-1, 5, 5)
        out = np.empty_like(jet)
        out[:, :-1] = jet[:, 1:]
        out[:, -1] = (energies[:, None]*jet[:, 0]-np.array(co[:-1]) @ jet)/co[-1]
        return out.ravel()

    start = np.tile(np.eye(5, dtype=complex), (len(GRID), 1, 1))
    sol = solve_ivp(rhs, (0, period), start.ravel(), method='DOP853', atol=1e-14, rtol=2e-13)
    assert sol.success
    logs = np.sort(abs(np.log(abs(np.linalg.eigvals(sol.y[:, -1].reshape(start.shape))))), axis=1)
    for row, n in zip(logs, COUNTS, strict=True):
        assert row[n-1] < 1e-7 and (n == 5 or row[n] > 1e-3), row
    print('ALL PASS formal operator, six simple ends, variation 12 and unit multiplier counts', COUNTS)


if __name__ == '__main__':
    main()

"""#377. Opening individual real crossings after taking an odd period multiple.

Test the free locations, coupling and two local discriminants algebraically.
For period 6 pi solve four two-mode reductions with prescribed off-diagonals
and tune contact simultaneously in a finite matrix. This test omits the high
complex closures. Sorted eigenvalue labels can switch away from the patch.
"""
from fractions import Fraction

import numpy as np
import sympy as sp
from scipy.optimize import root


def exact():
    y, z, v, w, d, r = sp.symbols('y z v w d r')
    f = (z-v*y)*(z-w*y)-1
    assert sp.expand(sp.discriminant(f, y)-((v-w)**2*z**2+4*v*w)) == 0
    assert sp.expand(sp.discriminant(f, z)-((v-w)**2*y**2+4)) == 0
    h = sp.sqrt(y**2+d**2)
    assert sp.simplify(h.diff(y, 2)-d**2/h**3) == 0
    assert sp.simplify(h.diff(y, 3)+3*y*d**2/h**5) == 0
    p = r-d/2
    poly = (p+d)**3-(p+d)/4-p**3+p/4
    assert sp.factor(poly-d*(3*r**2+(d**2-1)/4)) == 0
    assert sp.Matrix([[-r, -1], [r, -1]]).det() == 2*r
    for period in range(3, 52, 2):
        values = set()
        for m in range(1, period):
            a = Fraction(m, period)**2
            assert 4*a != 3 and 4*a != 1
            energy2 = (1-a)*(4*a-1)**2/432
            assert energy2 > 0 and energy2 not in values
            values.add(energy2)
    print('Exact discriminants, coupling and curvature, distinct free energies through L=51')


def matrix(k, q, p, n):
    x = k+np.arange(-n, n+1)/3
    h = np.diag(x**3-q[0]*x)
    hp = np.diag(3*x**2-q[0])
    for m in range(1, 4):
        i = np.arange(len(x)-m)
        h[i, i+m] = h[i+m, i] = -q[m]*(x[i]+m/6)-p[m]
        hp[i, i+m] = hp[i+m, i] = -q[m]
    return h, hp, x


def simulate(count):
    n, eps, delta = 12, .018, .0001
    points = [(m, -m/6+sign*np.sqrt((1-(m/3)**2)/12)) for m in (1, 2) for sign in (1, -1)]
    init = np.zeros(14)
    init[4:6] = [-1/9, 5/18]
    for i, (_, k) in enumerate(points):
        init[6+2*i:8+2*i] = k, k**3-k/4

    def equations(a, check=False):
        q = [.25-eps**2*a[5], a[0], a[1], 0.]
        p = [0., a[2], a[3], eps/2]
        err = []
        scores = []
        for i, (m, _) in enumerate(points):
            k, en = a[6+2*i:8+2*i]
            h = matrix(k, q, p, n)[0]
            g = h-en*np.eye(h.shape[0])
            idx = [n, n+m]
            keep = np.ones(len(h), dtype=bool)
            keep[idx] = False
            b = g[idx][:, keep]
            red = g[idx][:, idx]-b@np.linalg.solve(g[keep][:, keep], b.T)
            err.extend([red[0, 0], red[1, 1], red[0, 1]-(delta if i < count else 0.)])
            scores.append(max(sorted(abs(np.linalg.eigvalsh(h)-en))[:2]))
        k = .5+eps*a[4]
        h, hp, x = matrix(k, q, p, n)
        w, v = np.linalg.eigh(h)
        j = np.argmin(abs(w-eps*(a[4]+1)/2))
        inv = w[j]-w
        inv[j] = np.inf
        vec = v[:, j]
        dv = v@((v.T@hp@vec)/inv)
        second = 6*(vec*x)@vec+2*dv@hp@vec
        third = 6+6*(dv@(6*x*vec)+dv@hp@dv-(vec@hp@vec)*(dv@dv))
        err.extend([second/eps, third])
        if check:
            return np.array(scores)
        return np.array(err)

    sol = root(equations, init, tol=1e-10)
    err = np.max(abs(equations(sol.x)))
    scores = equations(sol.x, True)
    assert err < 1e-6
    assert np.all(scores[:count] > delta/2) and np.all(scores[count:] < 1e-9)
    print('opened', count, 'residual', f'{err:.2g}', 'two eigenvalues within', scores)


def main():
    exact()
    for count in range(5):
        simulate(count)
    print('ALL PASS')


if __name__ == '__main__':
    main()

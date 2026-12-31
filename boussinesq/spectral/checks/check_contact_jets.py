"""IV, exact contact in #369. Test the averaged model for m=3,...,10.

Find a simplex using floating arithmetic, then certify strict positivity,
rank and both nonzero targets with rational arithmetic. Use rational
momenta r, hence G(r+r^3)=r. No periodic approximation or decay estimate
is certified by this test.
"""
import numpy as np
import sympy as sp
from scipy.optimize import linprog


def main():
    r = sp.Symbol('r')
    d = r
    derivs = []
    for j in range(1, 11):
        d = sp.cancel(sp.diff(d, r)/(1+3*r**2))
        if j > 1:
            derivs.append(d)
    grid = [sp.Rational(i, 24) for i in range(-60, 61)]
    full = np.array([sp.lambdify(r, f, 'numpy')(np.array(grid, dtype=float)) for f in derivs])
    rng = np.random.default_rng(368)
    for m in range(3, 11):
        a = full[:m-1]
        a = np.vstack([np.ones(len(grid)), a/np.max(abs(a), axis=1)[:, None]])
        for _ in range(50):
            sol = linprog(rng.normal(size=len(grid)), A_eq=a, b_eq=np.eye(m)[0], method='highs')
            assert sol.success
            pts = [grid[i] for i in np.flatnonzero(sol.x > 1e-7)]
            if len(pts) == m:
                break
        assert len(pts) == m
        mat = sp.Matrix([[1]*m]+[[d.subs(r, x) for x in pts] for d in derivs[:m-1]])
        inv = mat.inv()
        base, step = inv[:, 0], inv[:, -1]
        assert min(base) > 0
        delta = min(b/abs(h) for b, h in zip(base, step, strict=True) if h)/2
        for sign in (-1, 1):
            weights = base+sign*delta*step
            assert min(weights) > 0
            assert mat@weights == sp.Matrix([1]+[0]*(m-2)+[sign*delta])
            slope = sum(w/(1+3*x*x) for x, w in zip(pts, weights, strict=True))
            assert slope > 0
        print(f'm={m} simplex verified, signed derivative magnitude {float(delta):.5g}')
    print('ALL PASS')


if __name__ == '__main__':
    main()

"""Numerical check of #261 on Claude's genus-two example.

Translations leave periods unchanged and dilations have exponent 1/3.
Solve the two period equations with every choice of four fixed endpoints.
The exact minor check is separate. No long-time monodromy is integrated.
"""
from itertools import combinations, product
from math import gcd

import numpy as np
from check_glued_operator import Curve
from check_interval_curves import START


def main():
    base = Curve((-6, -2, -1, 1.2, 2, 5), next(v for v in START if abs(v[7]+0.0096404) < 1e-5))
    h = 1e-4
    jac = np.column_stack([(Curve(base.ends+d, base.v).per-Curve(base.ends-d, base.v).per)/(2*h)
                           for d in h*np.eye(6)])
    assert max(abs(jac.sum(axis=1))) < 1e-6
    assert max(abs(jac @ base.ends-base.per/3)) < 1e-6
    T = 100003
    turns = T*base.per/(2*np.pi)
    candidates = [np.rint(turns).astype(int)+u for u in product(range(-3, 4), repeat=2)]
    w = min((z for z in candidates if gcd(*z) == 1), key=lambda z: max(abs(z-turns)))
    target = w*(2*np.pi/T)
    results = []
    for i, j in combinations(range(6), 2):
        sel = [i, j]
        cur = base
        for _ in range(12):
            ends = cur.ends.copy()
            ends[sel] += np.linalg.solve(jac[:, sel], target-cur.per)
            cur = Curve(ends, cur.v)
            if max(abs(target-cur.per)) < 1e-12:
                break
        assert np.all(np.diff(cur.ends) > 0) and np.count_nonzero(cur.ends-base.ends) == 2
        results.append((max(abs(cur.ends-base.ends)), max(abs(cur.per*T/(2*np.pi)-w))))
    move, err = np.max(results, axis=0)
    print('T', T, 'windings', w, 'max displacement', move, 'max turn error', err)
    assert move < 0.02 and err < 1e-6
    print('ALL PASS all 15 endpoint pairs and the two scaling identities')


if __name__ == '__main__':
    main()

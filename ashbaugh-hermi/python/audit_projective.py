"""Codex. Exact dual certificates for binary projective hyperplanes."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from search_cut_orbits import linear


def certificate(m):
    n, key = linear(m)
    full = (1<<n)-1
    reps = {key(0): 0}
    layer = [0]
    rows = set()
    for k in range(n):
        new = {}
        for S in layer:
            for i in range(n):
                if not S>>i&1:
                    U = S | (1<<i)
                    new.setdefault(key(U), U)
        reps.update(new)
        layer = list(new.values())
    K = len(reps)
    assert K == {2: 4, 3: 10, 4: 46, 5: 1372}[m]
    print('m', m, 'classes', K, flush=True)
    idx = {k: i for i, k in enumerate(reps)}
    # Constraints tight for the sum of line parities require i+j outside S.
    for a, S in enumerate(reps.values()):
        one = {i: idx[key(S | (1<<i))] for i in range(n) if not S>>i&1}
        for i, j in combinations(one, 2):
            if S >> (((i+1)^(j+1))-1) & 1:
                continue
            b, c = sorted((one[i], one[j]))
            rows.add((a, b, c, idx[key(S|(1<<i)|(1<<j))]))
    equations = [((b, c), (a, d), 0) for a, b, c, d in sorted(rows)]
    for i, S in enumerate(reps.values()):
        j = idx[key(full^S)]
        if 0 < i <= j:
            k = bin(S).count('1')
            equations.append(((i, j), (), k*(n-k)))
    entries = []
    for row, (plus, minus, rhs) in enumerate(equations):
        for group, sign in ((plus, 1), (minus, -1)):
            entries.extend((v-1, row, sign) for v in group if 0 < v < K-1)
    i, j, v = zip(*entries)
    mat = coo_matrix((v, (i, j)), shape=(K-2, len(equations))).tocsr()
    k = n//2
    target = idx[key((1<<k)-1)]
    b = np.zeros(K-2)
    b[target-1] = 3
    # Any feasible combination gives the desired RHS, by tightness.
    fit = linprog(np.ones(len(equations)), A_eq=mat, b_eq=b, method='highs-ipm')
    assert fit.success
    support = np.where(fit.x > 1e-10)[0]
    print('constraints', len(equations), 'support', len(support), flush=True)
    active = mat[:, support].tocsc()
    pivots = {}
    # Sparse exact column elimination. Retain a triangular representation
    # of each pivot in terms of original columns and earlier pivots.
    for j in range(len(support)):
        col = {int(i): Q(int(x)) for i, x in zip(active[:, j].indices, active[:, j].data) if x}
        history = []
        while col:
            i = min(col)
            a = col[i]
            if i not in pivots:
                pivots[i] = (j, a, {t: x/a for t, x in col.items()}, history)
                break
            history.append((i, a))
            for t, x in pivots[i][2].items():
                col[t] = col.get(t, 0)-a*x
                if not col[t]:
                    del col[t]
        assert col
    rem = defaultdict(Q, {target-1: Q(3)})
    coeff = defaultdict(Q)
    for i in sorted(pivots):
        a = rem[i]
        coeff[i] = a
        if a:
            for t, x in pivots[i][2].items():
                rem[t] -= a*x
    assert not any(rem.values())
    result = defaultdict(Q)
    rhs = Q(0)
    for i, (j, a, _, history) in reversed(list(pivots.items())):
        weight = coeff[i]/a
        assert weight >= 0
        for t, x in history:
            coeff[t] -= weight*x
        plus, minus, value = equations[support[j]]
        rhs += weight*value
        for t in plus:
            result[t] += weight
        for t in minus:
            result[t] -= weight
    assert all(result[t] == 3*(t == target) for t in range(1, K-1))
    assert rhs == k*(n-k)
    print('verified 3g(H) >=', rhs, flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    for m in range(2, 6):
        certificate(m)

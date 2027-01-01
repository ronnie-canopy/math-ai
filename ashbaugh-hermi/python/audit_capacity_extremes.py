"""Codex. Exact double description of small balanced separating covers."""
from collections import Counter
from fractions import Fraction as Q
from functools import reduce
from itertools import combinations, permutations
from math import gcd


def primitive(x):
    g = reduce(gcd, x)
    return tuple(a//g for a in x)


def intersect(rays, row, equality):
    # Old coordinates include slacks. All old inequalities are nonnegativity.
    groups = {1: [], 0: [], -1: []}
    supports = {}
    for x in rays:
        v = sum(x[i]*s for i, s in row)
        mask = sum(1<<i for i, b in enumerate(x) if b)
        assert mask not in supports
        supports[mask] = x
        groups[(v > 0)-(v < 0)].append((x, v, mask))
    out = {x if equality else x+(0,) for x, _, _ in groups[0]}
    if not equality:
        out.update(x+(v,) for x, v, _ in groups[1])
    for x, u, a in groups[1]:
        for y, v, b in groups[-1]:
            union = a|b
            if any(m != a and m != b and m&union == m for m in supports):
                continue
            z = primitive(tuple(u*j-v*i for i, j in zip(x, y)))
            out.add(z if equality else z+(0,))
    return out


def enumerate_covers(n):
    size = 2**n-1  # coordinate 0 stores the lower separation, no full edge
    rays = {tuple(int(i == j) for i in range(size)) for j in range(size)}
    for i in range(1, n):
        row = [(e, ((e>>i)&1)-(e&1)) for e in range(1, size)]
        rays = intersect(rays, row, True)
    for i, j in combinations(range(n), 2):
        row = [(0, -1)]+[(e, 1) for e in range(1, size) if (e>>i)&1 and not (e>>j)&1]
        rays = intersect(rays, row, False)
    return sorted(x[:size] for x in rays if x[0])


def color_sum(x, i, j):
    # Twice E|load(i)-load(j)|, evaluated by signed-sum convolution.
    law = Counter({0: 1})
    for e, c in enumerate(x):
        if c and ((e>>i)^(e>>j))&1:
            nxt = Counter()
            for s, t in law.items():
                nxt[s+c] += t
                nxt[s-c] += t
            law = nxt
    return Q(sum(abs(s)*t for s, t in law.items()), sum(law.values()))


def classes(rays, n):
    perms = [[sum(1<<p[i] for i in range(n) if e>>i&1) for e in range(2**n-1)]
           for p in permutations(range(n))]
    return Counter(min(tuple(x[e] for e in perm) for perm in perms) for x in rays)


def exact_certificate(n, x):
    # Find a nonnegative combination of -M rows and coordinate unit
    # vectors by floating LP. Only exact equality over Q is accepted.
    import numpy as np
    from audit_cut_capacity import matrices
    from scipy.optimize import linprog
    M, _, _, _, pairs = matrices(n)
    v = (1<<n)-1
    idx = [s for s in range(v+1) if bin(s).count('1') >= 2]+list(range(v+1, M.shape[1]))
    rows = -M.toarray().astype(int)[:, idx]
    degree = sum(x[1::2])
    assert all(sum(x[e] for e in range(1, v) if (e>>i)&1) == degree for i in range(n))
    assert min(sum(x[e] for e in range(1, v) if e&i and not e&j) for i, j in pairs) == x[0]
    sharp = Q((n*n)//4, n*(n-1)//2)
    target = [Q(-x[s]) if s < v else Q(degree) if s == v else -sharp*x[0] for s in idx]
    lp = linprog(np.ones(len(rows)), A_ub=rows.T, b_ub=np.array(target, dtype=float))
    assert lp.success
    weights = [Q(float(w)).limit_denominator(100000) for w in lp.x]
    assert all(w >= 0 for w in weights)
    for column, limit in zip(rows.T, target):
        assert sum(int(a)*w for a, w in zip(column, weights)) <= limit
    return sharp


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    for n, nr, nc in [(2, 1, 1), (3, 5, 3), (4, 190, 26)]:
        rays = enumerate_covers(n)
        reps = classes(rays, n)
        assert len(rays) == nr and len(reps) == nc
        for x in reps:
            sharp = exact_certificate(n, x)
            for i, j in combinations(range(n), 2):
                assert color_sum(x, i, j) > 0
        print(n, "sites:", nr, "positive-separation rays,", nc, "classes; exact factor", sharp)

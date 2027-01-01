"""Claude. The cut-capacity bound for covers by an orbit of one block under a 2-homogeneous group.

Averaging over the group makes f invariant and y uniform, so the least G/sigma is a linear program with one variable
per orbit of subsets. Compare with gamma_n. Floating point, not a proof. Usage: search_cut_designs.py NAME ...
"""
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix


def paley(q):
    """x -> a x + b with a a nonzero square, q = 3 mod 4 prime. 2-homogeneous."""
    g = next(g for g in range(2, q) if len({pow(g, 2 * k, q) for k in range(q)}) == (q - 1) // 2)
    return q, [[(x + 1) % q for x in range(q)], [g * g * x % q for x in range(q)]]


def projective(m, q):
    """Points of PG(m, q), q prime, under the linear group."""
    from itertools import product
    pts = [v for v in product(range(q), repeat=m + 1) if any(v) and next(a for a in v if a) == 1]
    index = {v: i for i, v in enumerate(pts)}

    def act(M):
        out = []
        for v in pts:
            w = [int(sum(int(a) * b for a, b in zip(r, v))) % q for r in M]
            lead = pow(next(a for a in w if a), -1, q)
            out.append(index[tuple(a * lead % q for a in w)])
        return out
    I = np.eye(m + 1, dtype=int)
    A = I.copy()
    A[0, 1] = 1
    B = np.roll(I, 1, axis=0)
    gens = [act(A), act(B)]
    if q > 2:
        D = I.copy()
        D[0, 0] = 2
        gens.append(act(D))
    plane = sum(1 << i for i, v in enumerate(pts) if v[0] == 0)
    return len(pts), gens, plane


def orbits(n, gens):
    N = 1 << n
    s = np.arange(N, dtype=np.int64)
    label = s.copy()
    images = []
    for g in gens:
        t = np.zeros(N, np.int64)
        for i, j in enumerate(g):
            t |= (s >> i & 1) << j
        images.append(t)
    while True:
        old = label.copy()
        for t in images:
            low = np.minimum(label, label[t])
            label = low.copy()
            np.minimum.at(label, t, low)
        label = label[label]
        if (label == old).all():
            break
    reps, ident = np.unique(label, return_inverse=True)
    return reps, ident


def solve(name, n, gens, blocks=None):
    V = (1 << n) - 1
    reps, ident = orbits(n, gens)
    m = len(reps)
    size = np.array([bin(r).count("1") for r in reps])
    seen = set()
    for a, r in enumerate(reps):
        r = int(r)
        out = [i for i in range(n) if not r >> i & 1]
        for p, i in enumerate(out):
            for j in out[p + 1:]:
                x, y = sorted((ident[r | 1 << i], ident[r | 1 << j]))
                seen.add((int(x), int(y), int(ident[r | 1 << i | 1 << j]), a))
    R, C, D = [], [], []
    for k, (x, y, u, a) in enumerate(seen):
        R += [k] * 4
        C += [x, y, u, a]
        D += [1, 1, -1, -1]
    k = len(seen)
    pairs = n * (n - 1) / 2
    rhs = [0.] * k
    for a, r in enumerate(reps):
        if 0 < size[a] < n:
            R += [k] * 3
            C += [a, int(ident[V ^ int(r)]), m - 1 if size[m - 1] == n else int(ident[V])]
            D += [1, 1, -1]
            rhs.append(-size[a] * (n - size[a]) / pairs)
            k += 1
    A = coo_matrix((D, (R, C)), shape=(k, m)).tocsr()
    bounds = [(0, 0) if s < 2 else (0, None) for s in size]
    gamma = (n * n // 4) / pairs
    best = []
    for a in range(m) if blocks is None else [int(ident[b]) for b in blocks]:
        s = int(size[a])
        if 1 <= s < n:
            obj = np.zeros(m)
            obj[int(ident[V])] = 1
            obj[a] -= n / s
            res = linprog(obj, A_ub=A, b_ub=rhs, bounds=bounds, method="highs-ipm" if m > 500 else "highs",
                          options={"time_limit": 50})
            if res.status != 0:
                print("  ", name, "block size", s, "not solved:", res.message, flush=True)
                continue
            best.append((res.fun * (n - 1) / (n - s), s, bin(int(reps[a]))[2:].zfill(n)))
    best.sort()
    print(name, "sites", n, "orbits", m, "constraints", k, "gamma %.5f" % gamma)
    for b in best[:4]:
        print("   ratio %.5f  size %d  block %s" % b, "  VIOLATION" if b[0] < gamma - 1e-6 else "", flush=True)


for name in sys.argv[1:] or ["paley7", "paley11", "pg22", "pg23"]:
    if name.startswith("paley"):
        q = int(name[5:])
        n, gens = paley(q)
        sq = sum(1 << (x * x % q) for x in range(1, q // 2 + 1))
        solve(name, n, gens, None if q < 13 else [sq, sq | 1, ((1 << q) - 1) ^ sq])
    else:
        n, gens, plane = projective(int(name[2]), int(name[3]))
        solve(name, n, gens, None if n < 16 else [plane, ((1 << n) - 1) ^ plane])

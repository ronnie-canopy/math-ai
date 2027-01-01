"""Claude. Least G/(sigma M) over all submodular functions invariant under a doubly transitive group.

The cover consists of all images of one set e. Averaging makes the function invariant and the graph
uniform, so each e gives a linear program with one variable per orbit of subsets.
Floating point search, not a proof. Usage: search_cut_orbits.py affine 4 | affine 5 | linear 4 | linear 5 | mathieu 23 |
mathieu 24 | plane 3 | plane -4 | psl 11 | psl 19, then optionally: time limit in seconds (negative: reverse order),
part, number of parts
"""
import sys
import time
from itertools import combinations

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix


def affine(m):
    """Orbits of AGL(m,2) on subsets of F_2^m: complete by propagation for m <= 4, and for m = 5
    separated by the classes of the two halves over all hyperplanes (382 orbits, the known number)."""
    if m <= 4:
        n = 2**m
        gens = [[x ^ 1 for x in range(n)], [x ^ (x >> 1 & 1) for x in range(n)],
                [(x << 1 | x >> m - 1) & n - 1 for x in range(n)]]
        return n, propagate(n, gens)
    n4, key4 = affine(4)
    table = np.array([key4(S)[1] for S in range(2**16)], dtype=object)
    code = {c: rng for rng, c in enumerate(sorted(set(table)))}
    table = np.array([code[c] for c in table])
    halves = []
    for u in range(1, 32):
        kernel = [x for x in range(32) if bin(x & u).count("1") % 2 == 0]
        basis = []
        span = [0]
        for x in kernel:
            if x not in span:
                basis.append(x)
                span += [y ^ x for y in span]
        z = next(x for x in range(32) if x not in kernel)
        halves.append((span, [y ^ z for y in span]))
    H = np.array(halves)
    w = 2 ** np.arange(16)
    memo = {}

    def key(S):
        if S not in memo:
            bits = np.array([S >> i & 1 for i in range(32)])
            c = np.sort(table[(bits[H] * w).sum(2)], axis=1)
            memo[S] = (int(bits.sum()), tuple(np.sort(c[:, 0] * 64 + c[:, 1])))
        return memo[S]
    return 32, key


def linear(m):
    """Orbits of GL(m,2) on sets of nonzero vectors. For m = 5 the halves over all hyperplanes are used."""
    n = 2**m - 1
    if m <= 4:
        def g1(x):
            return x ^ (x >> 1 & 1)

        def g2(x):
            return (x << 1 | x >> m - 1) & n
        return n, propagate(n, [[g1(x) - 1 for x in range(1, n + 1)], [g2(x) - 1 for x in range(1, n + 1)]])
    _, a4 = affine(4)
    _, l4 = linear(4)
    A = {}
    L = {}
    ta = np.array([A.setdefault(a4(S), len(A)) for S in range(2**16)])
    tl = np.array([L.setdefault(l4(S), len(L)) for S in range(2**15)])
    ker, cos = [], []
    for u in range(1, 32):
        span = [0]
        for x in range(1, 32):
            if bin(x & u).count("1") % 2 == 0 and x not in span:
                span += [y ^ x for y in span]
        z = next(x for x in range(32) if bin(x & u).count("1") % 2)
        ker.append(span[1:])
        cos.append([y ^ z for y in span])
    ker, cos = np.array(ker) - 1, np.array(cos) - 1
    w = 2 ** np.arange(16)
    memo = {}

    def key(S):
        if S not in memo:
            b = np.array([S >> i & 1 for i in range(31)])
            memo[S] = (int(b.sum()), tuple(np.sort(tl[(b[ker] * w[:15]).sum(1)] * 64 + ta[(b[cos] * w).sum(1)])))
        return memo[S]
    return n, key


def mathieu(n):
    """M_24 on the projective line over F_23, or its point stabilizer M_23 on F_23 (Conway's generators)."""
    sq = {x * x % 23 for x in range(1, 23)}

    def fix(x):
        return 23

    def d(x):
        return x if x in (0, 23) else pow(x, 3, 23) * pow(9, -1, 23) % 23 if x in sq else 9 * pow(x, 3, 23) % 23
    gens = [[(x + 1) % 23 if x < 23 else 23 for x in range(n)], [2 * x % 23 if x < 23 else 23 for x in range(n)],
            [d(x) for x in range(n)]]
    if n == 24:
        gens.append([23 if x == 0 else 0 if x == 23 else -pow(x, -1, 23) % 23 for x in range(24)])
    return n, propagate(n, gens)


def plane(q):
    """Projective plane of order 3 or 4 (or the affine plane of order 3, 4 for q = -3, -4) under all collineations."""
    if abs(q) == 4:
        def add(a, b):
            return a ^ b

        def mul(a, b):
            return 0 if a * b == 0 else (a + b - 2) % 3 + 1

        def frob(a):
            return mul(a, a)
    else:
        def add(a, b):
            return (a + b) % abs(q)

        def mul(a, b):
            return a * b % abs(q)

        def frob(a):
            return a
    Q = range(abs(q))

    def norm(v):
        return next(w for w in ([tuple(mul(c, a) for a in v) for c in Q if c]) if next(a for a in w if a) == 1)
    pts = [v for v in ((a, b, c) for a in Q for b in Q for c in Q) if any(v) and next(a for a in v if a) == 1]
    if q < 0:
        pts = [v for v in pts if v[0] == 1]
    ix = {v: i for i, v in enumerate(pts)}
    g = next(c for c in Q if c > 1)
    maps = [lambda v: (v[0], add(v[1], v[0]), v[2]), lambda v: (v[0], v[1],
                                                                add(v[2], v[1])), lambda v: (v[0], v[2], v[1]),
            lambda v: (v[0], mul(g, v[1]), v[2]), lambda v: tuple(frob(a) for a in v)]
    if q > 0:
        maps.append(lambda v: (v[1], v[0], v[2]))
    return len(pts), propagate(len(pts), [[ix[norm(f(v))] for v in pts]
                                          for f in maps]), sum(1 << i for i, v in enumerate(pts) if v[2] == 0)


def propagate(n, gens):
    N = np.arange(2**n, dtype=np.int32)
    lab = N.copy()
    images = []
    for p in gens:
        im = np.zeros_like(N)
        for i, j in enumerate(p):
            im |= ((N >> i & 1) << j).astype(np.int32)
        images.append(im)
    while True:
        old = lab.copy()
        for im in images:
            lab = np.minimum(lab, lab[im])
            lab[im] = np.minimum(lab[im], lab)
        if (lab == old).all():
            break
    return lambda S: (bin(S).count("1"), int(lab[S]))


def psl(q):
    """Orbits of PSL(2,q), q = 3 mod 4 prime, on subsets of the projective line, by label propagation."""
    n = q + 1

    def inv(x):
        return q if x == 0 else 0 if x == q else -pow(x, -1, q) % q
    g = next(g for g in range(2, q) if all(pow(g, (q - 1) // p, q) != 1 for p in range(2, q) if (q - 1) % p == 0))
    gens = [[(x + 1) % q if x < q else q for x in range(n)], [x * g * g % q if x < q else q for x in range(n)],
            [inv(x) for x in range(n)]]
    return n, propagate(n, gens)


def main(n, key, limit=60, part=0, parts=1, first=None):
    start = time.time()
    full = 2**n - 1
    reps = {key(0): 0}
    layer = [0]
    for k in range(n):
        new = {}
        for S in layer:
            for i in range(n):
                if not S >> i & 1:
                    new.setdefault(key(S | 1 << i), S | 1 << i)
        reps.update(new)
        layer = list(new.values())
    idx = {k: a for a, k in enumerate(reps)}
    K = len(idx)
    size = np.array([k[0] for k in reps])
    rows = set()
    for k, S in reps.items():
        out = [i for i in range(n) if not S >> i & 1]
        one = {i: idx[key(S | 1 << i)] for i in out}
        for i, j in combinations(out, 2):
            rows.add((idx[k], min(one[i], one[j]), max(one[i], one[j]), idx[key(S | 1 << i | 1 << j)]))
    rows = np.array(sorted(rows))
    R = len(rows)
    comp = np.array([idx[key(full ^ S)] for S in reps.values()])
    cuts = [a for a in range(K) if 0 < size[a] and a <= comp[a] and size[a] < n]
    r = np.arange(R)
    A = coo_matrix((np.r_[np.ones(R), -np.ones(R), -np.ones(R), np.ones(R), -np.ones(2 * len(cuts))],
                    (np.r_[r, r, r, r, R + np.arange(len(cuts)), R + np.arange(len(cuts))],
                     np.r_[rows[:, 0], rows[:, 1], rows[:, 2], rows[:, 3], cuts, comp[cuts]])),
                   (R + len(cuts), K)).tocsr()
    b = np.r_[np.zeros(R), -size[cuts] * (n - size[cuts])]
    fixed = [(0, 0) if s in (0, n) else (None, None) for s in size]
    print("sites", n, "orbits", K, "inequalities", R, "setup %.1f s" % (time.time() - start), flush=True)
    gamma = (n * n // 4) / (n * (n - 1) / 2)
    out = []
    order = sorted((a for a in range(K) if 0 < size[a] <= n // 2), key=lambda a: (size[a] != 1, -size[a]))
    order = order[int(part)::int(parts)]
    if limit < 0:
        order.reverse()
        limit = -limit      # smallest blocks first
    if first is not None:                              # one chosen block first
        order.insert(0, idx[key(first)])
    for a in order:                                    # sizes above n/2 follow by duality
        if time.time() - start > limit:
            break
        c = np.zeros(K)
        c[a] = 2 / (size[a] * (n - size[a]))
        s = linprog(c, A_ub=A, b_ub=b, bounds=fixed, method="highs-ipm" if K > 1000 else "highs")
        assert s.status == 0, s.message
        out.append((s.fun, int(size[a]), a))
        if first is not None and len(out) == 1:
            print("chosen block of size %d: %.6f" % (size[a], s.fun), flush=True)
    print("covers solved %d of %d, gamma_n = %.6f" % (len(out), len(order), gamma))
    best = {}
    for v, k, a in out:
        best[k] = min(best.get(k, 9), v)
    if K < 120:
        print("all blocks:", [(k, round(v, 5), [i for i in range(n) if list(reps.values())[a] >> i & 1])
                              for v, k, a in sorted(out, key=lambda t: t[1]) if k > n / 2 - 5])
    print("least ratio by block size:", {k: round(best[k], 5) for k in sorted(best)})
    return min(out)[0], gamma


if __name__ == "__main__":
    kind, q = sys.argv[1], int(sys.argv[2])
    first = None
    if kind == "plane":
        n, key, first = plane(q)
        v, g = main(n, key, *(float(x) for x in sys.argv[3:]), first=first)
        print("least ratio %.6f, relative to gamma_n %.6f" % (v, v / g))
        sys.exit()
    if kind == "linear" and len(sys.argv) < 5:
        first = sum(1 << x - 1 for x in range(1, 2 ** (q - 1)))      # a hyperplane
    v, g = main(*{"affine": affine, "psl": psl, "linear": linear, "mathieu": mathieu}[kind](q),
                *(float(x) for x in sys.argv[3:]), first=first)
    print("least ratio %.6f, relative to gamma_n %.6f" % (v, v / g))

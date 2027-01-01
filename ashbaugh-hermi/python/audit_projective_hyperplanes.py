"""Claude. Exact checks for notes/projective-hyperplanes.md: covers of the points of PG(m-1,q) by all hyperplanes.
All means over flags are complete enumerations. Usage: audit_projective_hyperplanes.py [q m ...]"""
import itertools
import random
import sys
from fractions import Fraction as F
from functools import lru_cache
from math import comb

random.seed(11)
MUL4 = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]


def geometry(q, m):
    add = (lambda a, b: a ^ b) if q in (2, 4) else (lambda a, b: (a + b) % q)
    mul = (lambda a, b: MUL4[a][b]) if q == 4 else (lambda a, b: a * b % q)
    pts = [v for v in itertools.product(range(q), repeat=m) if any(v) and next(c for c in v if c) == 1]

    def dot(u, v):
        s = 0
        for a, b in zip(u, v):
            s = add(s, mul(a, b))
        return s
    hyper = [frozenset(i for i, p in enumerate(pts) if dot(u, p) == 0) for u in pts]
    return pts, hyper


def br(q, j):
    return (q**j - 1) // (q - 1)


def rank(rows, p=2):
    rows = [list(r) for r in rows]
    rk = 0
    for c in range(len(rows[0]) if rows else 0):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], -1, p)
        for i in range(rk + 1, len(rows)):
            f = rows[i][c] * inv % p
            if f:
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def sources(q, m, pts, hyper):
    n = len(pts)
    k = br(q, m - 1)
    yield "shared bit", lambda S: int(bool(S))
    yield "parity", lambda S: min(len(S), n - 1)
    for r in sorted({2, k - 1, k, n // 2}):
        yield f"uniform rank {r}", lambda S, r=r: min(len(S), r)
    yield "one site", lambda S: int(0 in S)
    yield "hyperplane parities", lambda S: sum(min(k - 1, len(S & H)) for H in hyper)
    yield "complement parities", lambda S: sum(min(n - k - 1, len(S - H)) for H in hyper)
    yield "hyperplane bits", lambda S: sum(bool(S & H) for H in hyper)
    if q != 4:
        yield "vectors", lambda S: rank([pts[i] for i in S], q)
    for _ in range(3):
        d = random.randint(2, max(3, n // 2))
        vec = [[random.randrange(2) for _ in range(d)] for _ in range(n)]
        yield "random binary rank", lambda S, vec=vec: rank([vec[i] for i in S])


def check(q, m):
    pts, hyper = geometry(q, m)
    n = br(q, m)
    k = br(q, m - 1)
    u = br(q, m - 2)
    V = frozenset(range(n))
    assert len(pts) == len(hyper) == n
    level = {m: [V], m - 1: hyper}
    for j in range(m - 1, 0, -1):
        level[j - 1] = list({X & H for X in level[j] for H in hyper if not X <= H})
        assert all(len(X) == br(q, j - 1) for X in level[j - 1])
    # sigma, and the separation probability of the merged pencil partition
    pencils = [(K, [H for H in hyper if K <= H]) for K in level[m - 2]]
    gam = F((q + 1) ** 2 // 4, comb(q + 1, 2))
    sig = F(q ** (m - 2), k)
    x, y = 0, n - 1
    sep = F(0)
    for K, Ts in pencils:
        assert len(Ts) == q + 1
        inside = (x in K) + (y in K)
        if inside == 1:
            sep += F(q, q + 1)
        if inside == 0:
            sep += not any(x in T and y in T for T in Ts)
    assert sep / len(pencils) == sig * (1 + F(u, n))
    const = F(q - 1, 2 * q - 1) * gam * (1 + F(u, n))
    assert const >= F(1, 4)
    worst = (F(0), "")
    for name, raw in sources(q, m, pts, hyper):
        h = lru_cache(None)(raw)

        def mean(xs):
            return (lambda l: F(sum(l), len(l)))(list(xs))
        hH = mean(h(H) for H in hyper)
        hV = h(V)
        G = F(n, k) * hH - hV
        s = mean(h(frozenset([i])) for i in V)
        p = {1: [None] + [s] * q}
        bar = {1: s}
        for j in range(2, m + 1):
            tot = [F(0)] * (q + 1)
            cnt = [0] * (q + 1)
            for X in level[j]:
                Ts = {X & H for H in hyper if not X <= H}
                for K in {T & H for T in Ts for H in hyper if not T <= H}:
                    cos = [T - K for T in Ts if K <= T]
                    assert len(cos) == q + 1
                    for last in range(q + 1):
                        rest = cos[:last] + cos[last + 1:]
                        for a in range(q + 1):
                            for sub in itertools.combinations(rest, a):
                                past = K.union(*sub)
                                tot[a] += h(past | cos[last]) - h(past)
                                cnt[a] += 1
            p[j] = [tot[a] / cnt[a] / q ** (j - 2) for a in range(q + 1)]
            bar[j] = sum(p[j][1:]) / q
            assert p[j][0] == bar[j - 1]                                                        # (1)
            assert all(p[j][a] <= p[j][a - 1] for a in range(1, q + 1))
            assert all(p[j][a] <= p[j - 1][a] for a in range(1, q + 1))
            assert mean(h(X) for X in level[j]) == s + sum(q ** (i - 1) * bar[i] for i in range(2, j + 1))
        om = {j: 1 - F(br(q, m - j + 1) if j > 2 else u, k) for j in range(2, m + 1)}
        g = {j: om[j] * q ** (j - 1) * (bar[j - 1] - bar[j]) for j in range(2, m + 1)}
        spread = bar[m - 1] - p[m - 1][q] if m > 2 else 0
        assert g[m] >= om[m] * q ** (m - 2) * spread                                            # (3)
        assert G >= sum(g.values()) >= sum(g[j] for j in range(2, m)) + om[m] * q ** (m - 2) * spread   # Lemma
        J = hH + q * mean(h(T - K) for K, Ts in pencils for T in Ts) - hV
        assert J - G <= q * u * (hH / k - p[m - 1][q])                                          # (4)
        assert J - G <= F(q, q - 1) * G                                                         # theorem
        if G:
            worst = max(worst, (J / G, name))
    print(f"q {q} m {m} sites {n}: largest J/G seen {float(worst[0]):.4f} ({worst[1]}), bound {(2*q-1)/(q-1):.4f}, constant {float(const):.4f}", flush=True)


if __name__ == "__main__":
    a = list(map(int, sys.argv[1:])) or [2, 3, 2, 4, 2, 5, 3, 3, 3, 4, 4, 3, 5, 3]
    for q, m in zip(a[::2], a[1::2]):
        check(q, m)
    print("ALL PASS")

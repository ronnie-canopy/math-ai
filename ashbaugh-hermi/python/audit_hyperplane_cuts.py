"""Claude. Exact checks for notes/hyperplane-cuts.md: covers of F_2^m minus zero by all hyperplanes, m = 2 to 5.
Averages over all flags of subspaces are computed by enumeration. Usage: audit_hyperplane_cuts.py [m ...]"""
import random
import sys
from fractions import Fraction as F
from functools import lru_cache

random.seed(5)


def subspaces(space):
    """hyperplanes of a subspace, each a frozenset including zero"""
    basis = []
    span = {0}
    for x in sorted(space):
        if x not in span:
            basis.append(x)
            span |= {y ^ x for y in span}
    out = []
    for u in range(1, 2 ** len(basis)):
        keep = {0}
        for i, b in enumerate(basis):
            keep |= {y ^ b ^ (1 << 20 if u >> i & 1 else 0) for y in keep}
        out.append(frozenset(x for x in keep if not x >> 20))
    return out


def rank(vs):
    B = []
    for v in vs:
        for u in B:
            v = min(v, v ^ u)
        if v:
            B.append(v)
    return len(B)


def sources(m):
    n = 2**m - 1
    V = range(1, n + 1)
    lines = [frozenset((x, y, x ^ y)) for x in V for y in V if x < y < x ^ y]
    yield "shared bit", lambda S: int(bool(S))
    yield "parity", lambda S: min(len(S), n - 1)
    yield "line parities", lambda S: sum(min(2, len(S & L)) for L in lines)
    yield "uniform rank", lambda S: min(len(S), n // 3)
    one = random.randint(1, n)
    yield "bit and one site", lambda S: int(bool(S) and one not in S)
    if m > 2:
        yield "quadratic forms", lambda S: rank([sum(1 << (i * m + j) for i in range(m) for j in range(i, m)
                                                     if x >> i & x >> j & 1) for x in S])
    for _ in range(4 if m < 5 else 2):
        b = random.randint(2, n)
        col = {x: [random.randrange(2**b) for _ in range(random.randint(1, 2))] for x in V}
        yield "random rank", lambda S, col=col: rank([v for x in S for v in col[x]])


def main(m):
    n = 2**m - 1
    V = frozenset(range(2**m))
    k = 2 ** (m - 1) - 1
    hyper = lru_cache(None)(subspaces)
    level = {m: [V]}
    for j in range(m, 1, -1):
        level[j - 1] = list({Y for X in level[j] for Y in hyper(X)})
    worst = (F(0), "")
    for name, raw in sources(m):
        h = lru_cache(None)(lambda S: raw(S - {0}))
        Hs = level[m - 1]
        assert len(Hs) == n
        hV = h(V)
        G = F(sum(map(h, Hs)), k) - hV
        q = {1: F(sum(h(frozenset([x])) for x in range(1, n + 1)), n)}
        for j in range(2, m + 1):
            tot = cnt = 0
            for X in level[j]:
                hs = h(X)
                T_ = hyper(X)
                for T in T_:
                    for K in (hyper(T) if j > 2 else [frozenset([0])]):
                        tot += hs - h(X - (T - K))
                        cnt += 1
            q[j] = F(tot, cnt * 2 ** (j - 2))
        assert all(q[j] <= q[j - 1] for j in range(2, m + 1))
        gain = sum((1 - F(2 ** (m - max(j - 1, 2)) - 1, k)) * 2 ** (j - 2) * (q[j - 1] - q[j]) for j in range(2, m + 1))
        assert G >= gain >= sum(2 ** (j - 2) * (q[j - 1] - q[j]) for j in range(2, m + 1)) / 2      # (2)
        out = F(sum(hV - h(H) for H in Hs), n)
        assert out <= q[1] + sum(2 ** (j - 2) * q[j] for j in range(2, m + 1)) <= 2 ** (m - 1) * q[m] + 2 * G     # (3)
        inside = F(sum(hV - h(V - H) for H in Hs), n)
        assert inside >= k * q[m]                       # (4)
        I = F(sum(h(H) + h(V - H) - hV for H in Hs), n)
        assert I <= 3 * G                             # (5)
        if G:
            worst = max(worst, (I / G, name))
    print("m", m, "sites", n, "largest mean I(H)/G seen %.4f (%s)" % worst, flush=True)


if __name__ == "__main__":
    for m in map(int, sys.argv[1:] or (2, 3, 4, 5)):
        main(m)
    print("ALL PASS")

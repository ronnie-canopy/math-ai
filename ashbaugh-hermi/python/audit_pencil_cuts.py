"""Claude. Checks for notes/pencil-cuts.md: every step of the pencil bound, in exact arithmetic,
for covers by all blocks of designs with each pair in one block. Ranks of random binary matrices, sums of them,
and special examples."""
import random
from fractions import Fraction as F
from itertools import combinations

random.seed(11)


def field_plane(q):
    pts = [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, a) for a in range(q)] + [(0, 0, 1)]
    return len(pts), [frozenset(i for i, x in enumerate(pts) if sum(a * b for a, b in zip(x, u)) % q == 0) for u in pts]


def affine(q):
    def ix(a, b):
        return a * q + b
    return q * q, [frozenset(ix(a, (s * a + c) % q) for a in range(q)) for s in range(q)
                   for c in range(q)] + [frozenset(ix(a, b) for b in range(q)) for a in range(q)]


triples13 = [frozenset((a + t) % 13 for a in B) for B in ((0, 1, 4), (0, 2, 7)) for t in range(13)]
designs = {"Fano": field_plane(2), "PG(2,3)": field_plane(3), "AG(2,3)": affine(3), "AG(2,5)": affine(5),
           "PG(2,5)": field_plane(5),
           "STS(13)": (13, triples13), "pairs of 6": (6, [frozenset(e) for e in combinations(range(6), 2)])}


def rank(vs):
    B = []
    for v in vs:
        for u in B:
            v = min(v, v ^ u)
        if v:
            B.append(v)
    return len(B)


def sources(n, lines):
    yield "shared bit", lambda S: int(bool(S))
    yield "global parity", lambda S: min(len(S), n - 1)
    yield "line parities", lambda S: sum(min(len(S & L), len(L) - 1) for L in lines)
    yield "shared on lines", lambda S: sum(bool(S & L) for L in lines)
    yield "uniform rank", lambda S: min(len(S), n // 2)
    for _ in range(6):
        m = random.randint(2, n)
        w = random.randint(1, 2)
        col = [[random.randrange(2**m) for _ in range(w)] for _ in range(n)]
        yield "random rank", lambda S, col=col: rank([v for i in S for v in col[i]])


worst = {}
for name, (n, lines) in designs.items():
    V = frozenset(range(n))
    r = len(lines[0])
    rho = F(n - 1, r - 1)
    c = (rho - 1) / r
    assert all(sum({i, j} <= L for L in lines) == 1
               for i, j in combinations(range(n), 2)) and all(len(L) == r for L in lines)
    for kind, h0 in sources(n, lines):
        memo = {}

        def h(S):
            if S not in memo:
                memo[S] = h0(S)
            return memo[S]
        G = sum(map(h, lines)) / rho - h(V)
        # psi(k): mean entropy of i given k random other points of a line through i
        layer = [F(sum(h(frozenset(s)) for L in lines for s in combinations(L, k)),
                   len(lines) * len(list(combinations(range(r), k)))) for k in range(r + 1)]
        psi = [layer[k + 1] - layer[k] for k in range(r)]
        a, d, s = layer[r], psi[r - 1], psi[0]
        D = a - r * d
        J = F(sum(sum(h(L - {p}) for L in lines if p in L) + h(frozenset([p])) - h(V) for p in V), n)
        assert J - G == s - d + c * D
        double = sum(psi[k] - psi[t] for t in range(r) for k in range(t))
        assert G >= c * double and double >= D
        bound = 2 + 1 / (c * (r - 1))
        assert J <= bound * G
        if G:
            worst[name] = max(worst.get(name, (0,)), (J / G, bound, kind))
        # the ordering inequality itself for one random point and order
        for _ in range(3):
            p = random.randrange(n)
            pen = [L for L in lines if p in L]
            random.shuffle(pen)
            order = [p]
            for L in pen:
                x = sorted(L - {p})
                random.shuffle(x)
                order += x
            past = frozenset()
            total = 0
            for i in order:
                total += sum(h((past & L) | {i}) - h(past & L) for L in lines
                             if i in L) / rho - (h(past | {i}) - h(past))
                past |= {i}
            assert total == G
for k, v in worst.items():
    print("%-11s largest J/G seen %.4f, bound %.4f (%s)" % (k, v[0], v[1], v[2]))
print("ALL PASS")

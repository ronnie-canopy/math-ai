"""Claude. Proposition 1 of notes/partition-covers.md on a cyclic Steiner triple system with 13 sites.
Exact rational arithmetic for random binary matroid ranks."""
import random
from fractions import Fraction as F
from itertools import combinations

random.seed(4)
n = 13
V = frozenset(range(n))
blocks = [frozenset((a + t) % n for a in B) for B in ((0, 1, 4), (0, 2, 7)) for t in range(n)]
assert all(sum({i, j} <= b for b in blocks) == 1 for i, j in combinations(range(n), 2))
c = F(1, 6)
sigma = F(5, 6)


def coloring():
    best = None
    for _ in range(300):
        classes = []
        for b in random.sample(blocks, len(blocks)):
            for K in classes:
                if all(not b & x for x in K):
                    K.append(b)
                    break
            else:
                classes.append([b])
        if best is None or len(classes) < len(best):
            best = classes
    return best


for trial in range(40):
    classes = coloring()
    eps = 1 - F(6, len(classes))
    m = random.randint(2, 11)
    col = [random.randrange(1, 2**m) for _ in range(n)]

    def h(S):
        B = []
        for i in S:
            v = col[i]
            for u in B:
                v = min(v, v ^ u)
            if v:
                B.append(v)
        return len(B)
    T = n - h(V)
    G = c * sum(map(h, blocks)) - h(V)
    assert T >= 0
    parts = [K + [frozenset([i]) for i in V.difference(*K)] for K in classes]
    J = F(sum(sum(map(h, P)) - h(V) for P in parts), len(parts))
    assert J <= (1 - eps) * G + eps * T
    where = [{i: a for a, B in enumerate(P) for i in B} for P in parts]
    assert min(F(sum(w[i] != w[j] for w in where), len(parts))
               for i, j in combinations(range(n), 2)) >= (1 - eps) * sigma
    P = random.choice(parts)
    A = frozenset().union(*[B for B in P if random.random() < .5])
    assert h(A) + h(V - A) <= sum(map(h, P))
print("colors", len(classes), "ALL PASS")

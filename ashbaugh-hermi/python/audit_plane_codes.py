"""Codex. Exact cycle-code obstruction in PG(2,4)."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product

from audit_design_uniform import mask, pop


def mul(a, b):
    return 0 if not a*b else (a+b-2) % 3+1


pts = [v for v in product(range(4), repeat=3) if any(v) and next(x for x in v if x) == 1]
blocks = [mask(i for i, (x, y, z) in enumerate(pts)
               if (mul(x, a) ^ mul(y, b) ^ mul(z, c)) == 0) for a, b, c in pts]
assert len(set(blocks)) == 21 and all(pop(L) == 5 for L in blocks)
assert all(pop(B & C) == 1 for B, C in combinations(blocks, 2))
full = (1 << 21)-1
hyp = [mask(I) for I in combinations(range(21), 6) if all(pop(L & mask(I)) <= 2 for L in blocks)]
H = hyp[0]
L = [B for B in blocks if not B&H]
E = [(i, j, L[i]&L[j]) for i, j in combinations(range(6), 2)]


def components(S):
    groups = []
    for i, j, b in E:
        if b&S:
            C = {i, j}
            other = []
            for G in groups:
                if C&G:
                    C.update(G)
                else:
                    other.append(G)
            groups = other+[C]
    return len(groups)


tri = [full^(A|B|C) for A, B, C in combinations(blocks, 3) if not A&B&C]


def info(S):
    active = sum(0 < (B & S) < B for B in L)
    return active+1-components(S)-components(full ^ S)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    assert len(L) == 6 and len(set(b for _, _, b in E)) == 15
    means = []
    for family in (hyp, tri):
        print(len(family), Counter((components(S), components(full ^ S)) for S in family))
        means.append(Q(sum(map(info, family)), len(family)))
    slack = 19-2*means[0]-3*means[1]
    print(means, 'slack', slack)
    assert slack == Q(9, 56)

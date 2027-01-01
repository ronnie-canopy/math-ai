"""Codex. Exact checks for direct cuts through a point or a subspace."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb

from audit_projective_hyperplanes import br, geometry, sources


def check(n, blocks, cores, sigma, charge, tests, steiner=False):
    V = frozenset(range(n))
    degree = sum(0 in B for B in blocks)
    pencils = [(U, [B-U for B in blocks if U <= B]) for U in cores]
    size = len(pencils[0][1])
    flags = [P for U, parts in pencils for P in parts]
    assert all(len(parts) == size and sum(map(len, parts))+len(U) == n
               for U, parts in pencils)
    cuts = {}
    for t in range(1, size):
        family = [frozenset().union(*sub) for _, parts in pencils
                  for sub in combinations(parts, t)]
        s = len(family[0])
        assert all(len(A) == s for A in family)
        prob = F(2*s*(n-s), n*(n-1))
        assert prob == sigma*F(2*t, size-1)*(1-F(s, n))
        for i, j in combinations(V, 2):
            assert sum((i in A) != (j in A) for A in family) == prob*len(family)
        cuts[t] = family
    count = 0
    for name, f in tests:
        h = lru_cache(None)(f)
        slope = F(sum(map(h, blocks)), n*degree)
        gap = n*slope-h(V)

        def centered(A):
            return h(A)-len(A)*slope
        if steiner:
            last = F(sum(h(B)-h(B-{p}) for B in blocks for p in B),
                     len(blocks)*len(blocks[0]))-slope
            v = len(flags[0])
            z = sum(centered(frozenset(D)) for D in combinations(V, len(cores[0])-1))
            z /= comb(n, len(cores[0])-1)
            assert z >= 0 and last >= -gap/(size-1)+F(v-1, v+1)*z
        assert sum(map(centered, flags)) <= len(flags)*charge*gap
        for t, family in cuts.items():
            left = sum(map(centered, family))
            right = sum(centered(V-A) for A in family)
            assert left <= len(family)*t*charge*gap and right <= 0, name
        count += 1
    print(n, 'points,', len(cores), 'cores,', count, 'sources PASS')


def constants():
    for q in range(2, 201):
        best = F(0)
        for t in range(1, q+1):
            L = F(2*t, q)*(1-F(t*(q-1), q*q))/(1+F(t, q-1))
            best = max(best, L)
            for m in (3, 4, 10):
                v = q**(m-2)
                C = F(2*t, q)*(1-F(t*v, br(q, m)))/(1+F(t*br(q, m-2), v))
                assert C >= L
        assert (6-best)**2 < 32
    print('Constant checks PASS')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    constants()
    for q, m in [(2, 3), (2, 4), (2, 5), (3, 3), (3, 4), (4, 3), (5, 3)]:
        pts, blocks = geometry(q, m)
        cores = {a & b for a, b in combinations(blocks, 2)}
        check(len(pts), blocks, cores, F(q**(m-2), br(q, m-1)),
              F(br(q, m-2), q**(m-2)), sources(q, m, pts, blocks))
    # Pair designs and higher-strength links. All four-point affine
    # planes in a binary affine space form a Steiner quadruple system.
    for n, s, blocks in [
        (13, 2, [frozenset((x+t) % 13 for x in B)
               for B in [(0, 1, 4), (0, 2, 7)] for t in range(13)]),
        (6, 2, [frozenset(P) for P in combinations(range(6), 2)]),
        (8, 3, [frozenset(P) for P in combinations(range(8), 4)
              if P[0]^P[1]^P[2]^P[3] == 0]),
        (16, 3, [frozenset(P) for P in combinations(range(16), 4)
               if P[0]^P[1]^P[2]^P[3] == 0]),
        (7, 4, [frozenset(P) for P in combinations(range(7), 4)])]:
        r = len(blocks[0])
        assert all(sum(set(A) <= B for B in blocks) == 1
                   for A in combinations(range(n), s))
        rho = (n-s+1)//(r-s+1)
        tests = ((label, f) for label, f in sources(2, 3, list(range(n)), blocks)
                 if label != 'vectors')
        check(n, blocks, [frozenset(U) for U in combinations(range(n), s-1)],
              F(n-r, n-1), F(s-1, rho-1), tests, True)

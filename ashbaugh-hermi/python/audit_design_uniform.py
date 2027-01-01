"""Codex. Integer checks of the common cut bounds on linear hypergraphs."""
from itertools import combinations
from math import comb


def pop(S):
    return bin(S).count("1")


def mask(items):
    return sum(1 << i for i in items)


def check(n, blocks, d):
    full = (1 << n)-1
    assert all(sum(B >> i & 1 for B in blocks) == d for i in range(n))
    assert all(pop(B & C) <= 1 for B, C in combinations(blocks, 2))
    seen = set()
    for T in range(1, full+1):
        t = pop(T)
        for r in range(1, t):
            gap = sum(min(r, pop(T & B)) for B in blocks)-d*r
            heavy = [B for B in blocks if pop(T & B) > r]
            if len(heavy) == 1:
                B = heavy[0]
                bound = (d-1)*(t-r)+t-pop(T & B)
                seen.add('one')
            elif d == 2 and t == 3 and r == 1 and len(heavy) == 3:
                assert gap == 1
                seen.add('triangle')
                continue
            else:
                bound = d*min(r, t-r)
                seen.add('many' if heavy else 'none')
            assert gap >= bound, (T, r, gap, bound)
    print(n, 'points, degree', d, sorted(seen))


def planes():
    from audit_projective_parity import lines
    check(13, lines, 4)
    # Projective plane of order four, polynomial basis with x^2=x+1.
    from itertools import product

    def mul(a, b):
        return 0 if not a*b else (a+b-2) % 3+1
    pts = [v for v in product(range(4), repeat=3) if any(v) and next(x for x in v if x) == 1]
    blocks = [mask(i for i, (x, y, z) in enumerate(pts)
                   if (mul(x, a) ^ mul(y, b) ^ mul(z, c)) == 0) for a, b, c in pts]
    assert len(set(blocks)) == 21 and all(pop(L) == 5 for L in blocks)
    assert all(pop(B & C) == 1 for B, C in combinations(blocks, 2))
    full = (1 << 21)-1
    count = 0
    for I in combinations(range(21), 6):
        S = mask(I)
        if all(pop(L & S) <= 2 for L in blocks):
            assert sum(bool(L & S) for L in blocks) == 15
            count += 1
    triangles = [full ^ (A|B|C) for A, B, C in combinations(blocks, 3) if not A&B&C]
    assert count and len(triangles) == comb(21, 3)-21*comb(5, 3)
    assert all(pop(S) == 9 and sum(0 < (L & S) < L for L in blocks) == 18 for S in triangles)
    assert 2*15+3*18 == 4*21 and 2*90+3*108 == 504
    print(count, 'hyperovals and', len(triangles), 'triangles PASS')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    # Graph stars on the edges of K5 give degree two with triangles.
    edges = list(combinations(range(5), 2))
    check(10, [mask(i for i, e in enumerate(edges) if v in e) for v in range(5)], 2)
    # Six-point block, two transversal partitions, degree three.
    check(12, [63, 63 << 6]+[(1 << i) | (1 << (6+(i+j) % 6))
                             for i in range(6) for j in range(2)], 3)
    planes()

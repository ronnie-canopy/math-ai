"""Codex. Exact parity bound and ternary projective-plane orbit tests."""
from fractions import Fraction as Q
from itertools import combinations, product


def normalize(v):
    a = next(x for x in v if x)
    return tuple(a*x % 3 for x in v)


points = [x for x in product(range(3), repeat=3) if any(x) and normalize(x) == x]
lines = [sum(1<<i for i, x in enumerate(points) if sum(a*b for a, b in zip(x, y)) % 3 == 0)
         for y in points]


def ternary():
    gens = [[points.index(normalize(f(*x))) for x in points]
            for f in (lambda a, b, c: (b, c, a), lambda a, b, c: ((a+b) % 3, b, c),
                      lambda a, b, c: ((-a) % 3, b, c))]
    reps = [0, 1, 3, 7, 19, 15, 23, 275, 31, 55, 535, 63, 183, 311, 2583, 127, 191,
            439, 695, 255, 447, 2743, 511, 1279, 6839, 1023, 1535, 2047, 4095, 8191]
    labels = {}
    for i, S in enumerate(reps):
        assert S not in labels
        labels[S] = i
        queue = [S]
        for A in queue:
            for perm in gens:
                T = sum(1<<perm[k] for k in range(13) if A>>k&1)
                if T not in labels:
                    labels[T] = i
                    queue.append(T)
                assert labels[T] == i
    assert len(labels) == 8192
    assert all(labels[L] == 5 for L in lines)
    return labels


def parity():
    best = Q(0)
    for S in range(1, 2**13-1):
        k = bin(S).count('1')
        split = sum(0 < (L&S) < L for L in lines)
        odd = sum(bin(S&L).count('1') % 2 for L in lines)
        assert 4*split == k*(13-k)+odd and odd >= 2
        best = max(best, Q(k*(13-k), 6*split))
    assert best == Q(7, 11)
    print('All nontrivial cuts, parity ratio', best)


# Each row gives multiplier, intersection, two one-site extensions, union.
proof = [
    (10, 22, 26, 26, 27), (20, 20, 22, 23, 26), (15, 18, 19, 20, 23),
    (10, 17, 20, 20, 22), (5, 16, 19, 19, 23), (15, 14, 15, 18, 19),
    (10, 13, 16, 16, 19), (15, 12, 16, 17, 20), (30, 10, 11, 12, 16),
    (5, 9, 13, 13, 17), (37, 9, 11, 11, 15), (7, 7, 10, 10, 14),
    (15, 7, 10, 10, 12), (10, 6, 8, 10, 11), (94, 6, 8, 9, 11),
    (24, 4, 7, 7, 10), (52, 4, 6, 6, 9), (104, 3, 5, 6, 8),
    (26, 2, 4, 4, 7), (104, 2, 3, 4, 6), (80, 1, 2, 2, 4), (40, 0, 1, 1, 2)
]


def check():
    lab = ternary()
    full = 8191
    values = []
    for S in range(full+1):
        k = bin(S).count('1')
        contained = sum(S&L == L for L in lines)
        if k <= 9:
            values.append(min(4*k-5*contained, 80-6*k))
        else:
            values.append(0 if S == full else 80-6*k)
    assert all(values[L] == 11 for L in lines)
    rows = set()
    cuts = set()
    for S in range(full+1):
        k = bin(S).count('1')
        assert values[S]+values[full^S] >= k*(13-k)
        cuts.add((lab[S], lab[full^S], k*(13-k)))
        for i, j in combinations([1<<i for i in range(13) if not S>>i&1], 2):
            assert values[S|i]+values[S|j] >= values[S]+values[S|i|j]
            b, c = sorted((lab[S|i], lab[S|j]))
            rows.add((lab[S], b, c, lab[S|i|j]))
    co = [0]*30
    for w, a, b, c, d in proof:
        assert w > 0 and (a, b, c, d) in rows
        co[a] -= w
        co[d] -= w
        co[b] += w
        co[c] += w
    rhs = 0
    for w, i, j, v in [(22, 14, 15, 42), (10, 2, 27, 22)]:
        assert (i, j, v) in cuts
        co[i] += w
        co[j] += w
        rhs += w*v
    assert co[1:-1] == [104*int(i == 5) for i in range(1, 29)]
    assert rhs == 104*11
    print('24-term lower certificate and integer submodular witness PASS')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    parity()
    check()

"""Exact modular and integer checks of complementary rank comparisons."""
from itertools import product
from math import prod


def independent_degrees(rows, exps, p):
    basis = {}
    chosen = []
    for col in rows:
        v = col[:]
        for i in range(len(v)):
            if not v[i]:
                continue
            if i in basis:
                v = [(x-v[i]*y) % p for x, y in zip(v, basis[i])]
            else:
                basis[i] = [x*pow(v[i], -1, p) % p for x in v]
                chosen.append(sum(exps[i]))
                break
    return chosen


def tent(n, j, x):
    return min(j*(n-x), x*(n-j))


def check(sizes, p):
    points = list(product(*(range(d) for d in sizes)))
    n = len(points)
    exps = sorted(points, key=lambda a: (sum(a), a))
    degrees = [sum(a) for a in exps]
    L = max(degrees)
    rows = [[prod(pow(x, j, p) for x, j in zip(X, a)) % p for a in exps] for X in points]
    K = [degrees.count(s) for s in range(L+1)]
    k = [sum(K[:s+1]) for s in range(L)]
    ranks = []
    for mask in range(1<<n):
        chosen = independent_degrees([r for i, r in enumerate(rows) if mask>>i&1], exps, p)
        assert len(chosen) == bin(mask).count('1')
        a = [chosen.count(s) for s in range(L+1)]
        assert all(a[s]*K[s+1] >= a[s+1]*K[s] for s in range(L))
        ranks.append([sum(a[:s+1]) for s in range(L)])
    weights = [1+(s*3) % 5 for s in range(L)]
    ratios = [(sum(w*tent(n, j, n-x) for w, x in zip(weights, k)),
               sum(w*tent(n, j, x) for w, x in zip(weights, k))) for j in k]
    for mask, r in enumerate(ranks):
        a = bin(mask).count("1")
        g = [n*t-x*a for t, x in zip(r, k)]
        assert all(v >= 0 for v in g)
        for s, x in enumerate(k):
            assert ranks[~mask][s] == x-a+r[L-1-s]
            assert min(x, n-x)*g[L-1-s] <= max(x, n-x)*g[s]
        fwd = sum(w*u for w, u in zip(weights, g))
        rev = sum(w*u for w, u in zip(weights, g[::-1]))
        assert any(bot*rev <= top*fwd for top, bot in ratios)
    print(sizes, 'mod', p, len(ranks), 'subsets PASS')
    return ranks


def binary_degree_two(mask):
    # Direct polynomial evaluation on four binary coordinates.
    inputs = list(product(range(2), repeat=4))
    pivots = {}
    for i, x in enumerate(inputs):
        if not mask >> i & 1:
            continue
        row = 1 | (i<<1)
        bit = 5
        for a in range(4):
            for b in range(a):
                row |= (x[a]*x[b])<<bit
                bit += 1
        while row:
            k = row.bit_length()
            if k not in pivots:
                pivots[k] = row
                break
            row ^= pivots[k]
    return len(pivots)


def overlap(plane):
    # Ternary degree one and binary degree two, unequal labels and nested supports.
    labels = [12, 5, 9, 1, 14, 2, 7, 11, 0]
    gaps = []
    for mask in range(1<<16):
        tag = sum(((mask>>i)&1)<<j for j, i in enumerate(labels))
        g1 = 9*plane[tag][1]-3*bin(tag).count('1')
        g2 = 16*binary_degree_two(mask)-11*bin(mask).count('1')
        gaps.append(16*g1+9*g2)
    assert all(5*y <= 11*x for x, y in zip(gaps, reversed(gaps)))
    print('Overlapping grids: all 65536 cuts PASS')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    for grid, prime in [((2, 3), 3), ((3, 3), 3), ((2, 2, 3), 5), ((3, 4), 7), ((2, 5), 5)]:
        ranks = check(grid, prime)
        if grid == (3, 3):
            overlap(ranks)

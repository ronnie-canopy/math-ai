"""Exact spectral readings, multiplicative entropy identities and Catalan counts.

The orbit helper compares all swap paths reaching the same order. Use integer
ratios of fiber sizes so logarithm rounding cannot merge vertices.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, pairwise, permutations
from math import comb, factorial, prod
from random import Random

from check_span_measurements import orbit


def remaining(d, marked):
    bounds = [-1, *sorted(marked), d]
    return prod(factorial(b-a-1) for a, b in pairwise(bounds))


def check_orbit(n, r, d, rng):
    arrays = list(orbit(tuple(tuple(rng.randrange(1, 10000) for _ in range(r+1))
                              for _ in range(n))).values())
    assert len(arrays) == factorial(d)
    for mask in range(1 << d):
        marked = [i for i in range(d) if mask & (1 << i)]
        counts = Counter(tuple(a[i+1][0] for i in marked) for a in arrays)
        assert set(counts.values()) == {remaining(d, marked)}
    print(f"N={n}, r={r}: all {len(arrays)} orders and {2**d} subsets")


def check_path(d):
    sizes = {}
    for k in range(d+1):
        best = factorial(d)
        for marked in combinations(range(d), k):
            mask = sum(1 << j for j in marked)
            sizes[mask] = remaining(d, marked)
            best = min(best, sizes[mask])
            gain = prod(Fraction(length, length-1)
                        for length in range(2, d+1) for i in range(d-length+1)
                        if mask & (((1 << length)-1) << i))
            assert gain*sizes[mask] == factorial(d)
        q, s = divmod(d-k, k+1)
        assert best == factorial(q)**(k+1-s)*factorial(q+1)**s
    vertices = set()
    for order in permutations(range(d)):
        mask = 0
        point = [0]*d
        for i in order:
            new = mask | (1 << i)
            assert sizes[mask] % sizes[new] == 0
            point[i] = sizes[mask]//sizes[new]
            mask = new
        vertices.add(tuple(point))
    assert len(vertices) == comb(2*d, d)//(d+1)
    print(f"d={d}: {factorial(d)} orders, {len(vertices)} distinct marginal vectors")


def main():
    rng = Random(222)
    for n, r, d in ((5, 5, 4), (6, 6, 5), (10, 5, 4), (8, 12, 3)):
        check_orbit(n, r, d, rng)
    for d in range(1, 9):
        check_path(d)
    a, b = {0, 2}, {1, 3}
    assert remaining(4, a) == remaining(4, b) == 1
    assert all(remaining(4, (a-{2}) | {i}) > 1 for i in b)
    assert min(remaining(8, [3, i]) for i in range(8) if i != 3) == 12
    assert remaining(8, [2, 5]) == 8
    print("ALL PASS")


if __name__ == "__main__":
    main()

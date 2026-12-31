"""Exact sparse-site tests for notes/span-sparse.md.

Check every placement on paired shear orbits, including antipodal failure.
An independent triangular flag calculation tests the prefix minor formula.
These examples do not test monodromy between unrelated divisor halves.
"""

from collections import Counter
from itertools import combinations, pairwise, permutations
from math import factorial, gcd, prod
from random import Random

from check_span_measurements import orbit, reflect
from sympy import Matrix, diag, eye


def flags(d, rng):
    v = Matrix(d, d, lambda i, j: rng.randrange(1, 1000) if i < j else int(i == j))
    c = v*diag(*range(1, d+1))*v.inv()
    h = Matrix(d, d, lambda i, j: int(j == i+1))
    lookup = [{} for _ in range(d+1)]
    for order in permutations(range(d)):
        s = eye(d)
        for k in range(1, d):
            cols = order[:k]
            block = v[:, cols]
            s[:, k-1] = block*block[:k, :].inv()[:, -1]
            key = frozenset(cols)
            assert lookup[k].setdefault(key, s[k, k-1]) == s[k, k-1]
        u = s.inv()*c*s
        assert u.is_upper and tuple(u.diagonal()) == tuple(i+1 for i in order)
        t = [0]+[s[k, k-1] for k in range(1, d)]+[0]
        assert tuple((s.inv()*h*s).diagonal()) == tuple(t[i+1]-t[i] for i in range(d))
    assert all(len(set(table.values())) == len(table) for table in lookup)
    print(f"All {factorial(d)} triangular flags and prefix minors passed")


def placements(n, r, rng):
    h = gcd(n, r)
    rows = tuple(tuple(rng.randrange(1, 10000) for _ in range(r+1)) for _ in range(n))
    arrays = list(orbit(rows).values())+list(orbit(reflect(rows)).values())
    best = n
    for size in range(n):
        for sites in combinations(range(1, n), size):
            counts = Counter(tuple(a[j][0] for j in sites) for a in arrays)
            cuts = {i for j in sites for i in (j % h-1, j % h) if 1 <= i <= h-2}
            boundaries = sorted({0, h-1} | cuts)
            predicted = prod(factorial(b-a) for a, b in pairwise(boundaries))
            if all(2*j == n for j in sites):
                predicted *= 2
            assert set(counts.values()) == {predicted}, (n, r, sites, counts, predicted)
            if predicted == 1:
                best = min(best, size)
    assert best == (2 if n == h == 4 else max(1, (h-1)//2))
    print(f"N={n}, r={r}: {2**(n-1)} placements, minimum {best} extra sites")


def main():
    rng = Random(2917)
    flags(5, rng)
    for n, r in ((3, 3), (4, 8), (5, 5), (6, 6), (8, 4), (10, 5), (6, 9), (5, 3), (6, 4)):
        placements(n, r, rng)
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""Check consecutive observations on exact shear and reflected-transpose orbits.

Use period blocks with arbitrary backward span, including ramified ends.
The orbit check tests complementary halves and label permutations only.
The split period-three example separately covers all halves.
"""

from collections import Counter
from itertools import combinations, permutations
from math import factorial, gcd, prod
from random import Random

from check_span_three import example, recover
from sympy import Matrix, zeros


def reflect(rows):
    n = len(rows)
    return tuple(tuple(rows[(k-j) % n][k] for k in range(len(rows[0]))) for j in range(n))


def orbit(rows):
    n, r = len(rows), len(rows[0])-1
    h = gcd(n, r)
    seen = {}
    stack = [rows]
    while stack:
        a = stack.pop()
        order = tuple(prod(a[j][r] for j in range(i, n, h)) for i in range(h))
        if order in seen:
            assert seen[order] == a
            continue
        seen[order] = a
        for i in range(1, h-1):
            sites = list(range(i, n, h))
            mat = zeros(len(sites))
            for v, j in enumerate(sites):
                mat[v, v] += a[j+1][r]
                mat[v, sites.index((j-r) % n)] -= a[j][r]
            x = mat.inv()*Matrix([a[j][r-1] for j in sites])
            t = [0]*n
            for j, value in zip(sites, x):
                assert value
                t[j] = 1/value

            def entry(j, k, a=a, t=t):
                def coeff(row, index):
                    if index < 0:
                        return int(index == -1)
                    return a[row % n][index]

                u, v = t[(j-k) % n], t[j-1]
                return (coeff(j, k)+u*coeff(j, k-1)-v*coeff(j-1, k-1)
                        - u*v*coeff(j-1, k-2))

            stack.append(tuple(tuple(entry(j, k) for k in range(r+1)) for j in range(n)))
    assert len(seen) == factorial(h-1)
    return seen


def period_two():
    # Factor 1+u*x on each side of the two-site pencil, with unique subset sums.
    for r in range(2, 10):
        g = (r+1)//2
        roots = [2**j for j in range(2*g)]
        readings = set()
        for subset in combinations(roots, g):
            factors = []
            for group in (subset, set(roots)-set(subset)):
                coeff = [1]
                for u in group:
                    coeff = [a+u*b for a, b in zip(coeff+[0], [0]+coeff)]
                factors.append(coeff)
            a, b = factors
            readings.add(a[1])
            for x in range(1, 2*g+2):
                assert (sum(c*x**j for j, c in enumerate(a))*sum(c*x**j for j, c in enumerate(b))
                        == prod(1+u*x for u in roots))
        assert len(readings) == factorial(2*g)//factorial(g)**2
    print("Period two: factor products identical, first backward coefficients distinct")


def main():
    period_two()
    rows, points = example()
    split = {(triple, e): recover(rows, triple, e, i) for triple in combinations(points, 3)
             for e, i in permutations((3, 5))}
    for (triple, e), a in split.items():
        other = tuple(p for p in points if p not in triple)
        # Convert (bottom, diagonal, -1, -2) to shift order.

        def standard(data):
            return tuple((b, c, d, lead) for lead, b, c, d in data)
        assert reflect(standard(a)) == standard(split[other, 8-e])
    print("All 40 reflected transposes match complementary triples and reversed labels")
    rng = Random(121)
    for n, r in ((2, 4), (5, 5), (10, 5), (8, 12), (6, 9), (5, 3)):
        h = gcd(n, r)
        data = tuple(tuple(rng.randrange(1, 1000) for _ in range(r+1)) for _ in range(n))
        direct, dual = orbit(data), orbit(reflect(data))
        changed = [list(row) for row in data]
        changed[1][0] += 1
        shifted = orbit(tuple(map(tuple, changed)))
        for order, a in direct.items():
            assert reflect(a) == dual[order[:1]+order[:0:-1]]
            assert all(shifted[order][j][0]-a[j][0] == int(j == 1) for j in range(n))
        for k in range(2, max(3, h+1)):
            counts = Counter(tuple(row[0] for row in a[1:k])
                             for family in (direct, dual) for a in family.values())
            assert set(counts.values()) == ({2} if n == 2 else {factorial(max(0, h-k))})
        print(f"N={n} r={r}: {len(direct)} orders per half, prefix counts verified")
    print("ALL PASS")


if __name__ == "__main__":
    main()

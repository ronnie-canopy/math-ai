"""Check opposite-site pairing, canonical jet exponents and even-period marginal vectors.

Only the N=4 trigonal sample reconstructs all halves. The remaining checks
are arithmetic consequences, not tests of the Picard variety argument.
"""

from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial, gcd

from check_discrete_general import data, recover, zeros
from check_span_entropy import remaining


def opposite():
    rows = [(541699481, 768113891, 55806764), (240660391, 2636287, 948609344),
            (431447875, 94330666, 953571317), (185037324, 820145890, 69028608)]
    fixed = data(rows)
    pts = zeros(rows)
    answers = [recover(4, fixed, d) for d in combinations(pts, 4)]
    assert len(set(answers)) == 70
    counts = Counter(a[2][0] for a in answers)
    assert len(counts) == 35 and set(counts.values()) == {2}
    assert all(a[2][0] == b[2][0] for a, b in zip(answers, reversed(answers)))
    print("70 exact lifts, 35 antipodal pairs")


def jets():
    for n in range(4, 102, 2):
        for r in range(2, 101):
            h = gcd(n, r)
            m, e = n//h, r//h
            j = n//2
            if h == 1:
                assert n-2-(n-j-1) == j-1
                continue
            assert n-2 >= j and n-2-(n-j-2) == j
            assert any(l*m-e*(k+1) == 1 and n*(r-l+1)-k-2 >= j
                       for l in range(1, r+1) for k in range(m))
    print("Canonical jet exponents through N,r=100")


def catalan(d):
    return comb(2*d, d)//(d+1)


def vectors(n):
    d, p = n-1, n//2
    half_count = comb(n*(n-1), n*(n-1)//2)
    points = set()
    for order in permutations(range(d)):
        point = [0]*d
        old = half_count*factorial(d)
        for k, i in enumerate(order):
            new = remaining(d, order[:k+1])
            if k == 0 and i == p-1:
                new *= 2
            assert old % new == 0
            point[i] = old//new
            old = new
        points.add(tuple(point))
    assert len(points) == catalan(d)+catalan(p-1)**2
    print(f"N=r={n}, {len(points)} marginal vectors")


def main():
    opposite()
    jets()
    for n in (4, 6, 8):
        vectors(n)
    print("ALL PASS")


if __name__ == "__main__":
    main()

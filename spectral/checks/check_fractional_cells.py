"""Finite tests of the fractional-cell construction. Exact arithmetic on
integer paths and rational transfer matrices, no simulation of a DOS limit.
"""
from itertools import combinations, pairwise, product
from math import floor, gcd

from check_dyson_peaks import partition
from sympy import Matrix, Rational, diag


def count(path, height):
    return partition(path, height)[2]


def encode(path, u):
    lower = [min(v+abs(i-j) for j, v in enumerate(path)) for i in range(len(path))]
    return [i+2*floor((y+u-i)/2) for i, y in enumerate(lower)]


def paths():
    for steps in product((-3, -1, 0, 1, 3), repeat=5):
        path = [0]
        for dx in steps:
            path.append(path[-1]+dx)
        for u in (0.25, 1.75):
            walk = encode(path, u)
            assert all(abs(x-y) == 1 for x, y in pairwise(walk))
            # Reindex the same window with the old first point at -1.
            lower = [min(v+abs(i-j) for j, v in enumerate(path)) for i in range(len(path))]
            translated = [i-1+2*floor((y-path[1]+(u+path[1]-1) % 2-i+1)/2)
                          for i, y in enumerate(lower)]
            assert all(translated[i]-translated[1] == walk[i]-walk[1] for i in range(len(path)))
        for a in (1, 2, 4):
            k = count(path, a)
            for i in range(1, 5):
                assert abs(k-count(path[:i+1], a)-count(path[i:], a)) <= 2


def masks():
    a = diag(2, Rational(1, 2))
    b = Matrix([[0, -3], [1, 0]])
    b[1, 0] = -1/b[0, 1]
    c = b*b
    for d in range(1, 6):
        r = d+1
        length = 2*r+1
        assert gcd(length, length+1) == 1
        # Size-biased tower with a fair choice at each renewal.
        states = [(n, j) for n in (length, length+1) for j in range(n)]
        mass = Rational(1, 2*length+1)
        after = dict.fromkeys(states, 0)
        for n, j in states:
            if j+1 < n:
                after[n, j+1] += mass
            else:
                for k in (length, length+1):
                    after[k, 0] += mass/2
        assert set(after.values()) == {mass} and sum(after.values()) == 1
        for parity in (0, 1):
            words = [w for w in product((0, 1), repeat=r) if sum(w) % 2 == parity]
            for js in combinations(range(r), d):
                assert len({tuple(w[j] for j in js) for w in words}) == 2**d
            transfers = {sum(w) for w in words}
            for j, k in product(transfers, repeat=2):
                t = b**j*c**(r-j)*a*b**k*c**(r-k)
                for padded in (t, t*c):
                    assert padded == a**((-1)**parity) or padded == -a**((-1)**parity)
        assert len({tuple(w) for w in words}) < 2**r


if __name__ == "__main__":
    paths()
    masks()
    print("ALL PASS")

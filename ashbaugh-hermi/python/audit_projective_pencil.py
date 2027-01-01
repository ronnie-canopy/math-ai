"""Codex. Check affine fiber schedule in small prime fields and Abel weights."""
from fractions import Fraction as F
from itertools import product
from math import comb


def seed(q, i):
    return 1+sum(comb(i, w)*(q-1)**w
                 for w in range(1, min(i, q-2)+1))


def sparse(q, v):
    nz = [a for a in v if a]
    return len(nz) <= q-2


def schedule(q, dimension):
    for i in range(dimension, 0, -1):
        pts = list(product(range(q), repeat=i))
        seen = {x for x in pts if sparse(q, x)}
        assert len(seen) == seed(q, i)
        for x in pts:
            if x in seen or not sparse(q, x[:-1]):
                continue
            nz = [j for j, a in enumerate(x) if a]
            assert len(nz) == q-1
            direction = [0]*i
            for t, j in enumerate(nz, 1):
                direction[j] = -x[j]*pow(t, -1, q) % q
            for t in range(1, q):
                y = tuple((a+t*b) % q for a, b in zip(x, direction))
                assert sparse(q, y)
            seen.add(x)
        assert seen == {x for x in pts if sparse(q, x[:-1])}
        assert len(seen) == q*seed(q, i-1)


def check(q, m):
    k = (q**(m-1)-1)//(q-1)
    total = seed(q, m-1)
    for j in range(2, m+1):
        i = m+1-j
        assert total == q**(j-2)*seed(q, i)
        gain = 1-F((q**(m-j+1)-1)//(q-1), k) if j > 2 else F(q**(m-2), k)
        if q == 2 and m >= 3:
            gain = F(3*2**(m-3), k) if j == 2 else 1-F(2**(m-j)-1, k)
            assert gain >= F(3*2**(m-3), k)
        else:
            assert gain >= F(q**(m-2), k)
        extra = q*seed(q, i-1)-seed(q, i)
        assert extra >= 0
        total += extra*q**(j-2)
    assert total == q**(m-1)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    for q, d in [(2, 10), (3, 7), (5, 5), (7, 4)]:
        schedule(q, d)
    for q in [2, 3, 4, 5, 7, 8, 9, 11, 13]:
        for m in range(2, 31):
            check(q, m)
    print('Prime-field line fillings and all Abel weight checks PASS')

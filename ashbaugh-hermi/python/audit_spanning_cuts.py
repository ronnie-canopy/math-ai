"""Optional integer and rational checks for notes/spanning-cuts.md."""
from fractions import Fraction as F
from itertools import product


def test(q, r):
    z = q**(r-1)
    p = z*z
    k = (q*p-1)//(q-1)
    n, e, d = k+q*p, k+z, k+z-p
    t = (q+2)//2
    C = F(2*t*p*(n-t*p)*(k-d), q*k*e*(n-e))
    assert C >= F(2*t*(q*q-(q-1)*t), (q+1)**3) >= F(8, 27)
    assert q*d >= k
    assert k-d == z*(z-1)
    if (q, r) in [(2, 2), (2, 3), (3, 2), (3, 3), (5, 2)]:
        pts = [a for a in product(range(q), repeat=2*r)
               if any(a) and next(i for i in a if i) == 1]
        assert len(pts) == n
        H = {x for x in pts if x[0] == 0}
        blocks = [{x for x in pts if (sum(x[i]*x[i+r] for i in range(r))
                   + c*x[0]**2) % q == 0} for c in range(q)]
        core = H & blocks[0]
        assert len(core) == d and len(H) == k
        assert all(len(B) == e and B&H == core for B in blocks)
        assert set.union(*blocks)-H == set(pts)-H


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    for q in range(2, 101):
        for r in range(2, 20):
            test(q, r)
            p = q**(r-1)
            n = (q**(r+1)-1)//(q-1)
            k = n-q*p
            assert p+q*k-(q-1)*(k-p) == n
            if q == 2:
                assert 2*p*(n-2*p) == n*n//4
    print('Pencil and quadric checks PASS')

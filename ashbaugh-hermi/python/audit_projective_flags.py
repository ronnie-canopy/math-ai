"""Codex. Binary flag identity on the normalized line parity example."""
from fractions import Fraction as Q


def check(m):
    v = 2**(m-3)
    n = 8*v-1
    k = 4*v-1

    def value(t, lines, core=True):
        size = t*v
        inside = lines*v*v
        if core:
            size += v-1
            # Lines in the kernel, then lines meeting it once.
            inside += (v-1)*(v-2)//6 + t*v*(v-1)//2
        return Q((n-1)*size, 3)-2*inside

    d, p, a = value(0, 0), value(1, 0), value(3, 1)
    b, q, c = value(4, 0), value(5, 2), value(6, 4)
    e6, e4 = value(6, 4, False)-c, value(4, 0, False)-b
    s1, s2, s3 = 2*a-p-q, 2*q-b-c, 4*p-3*d-b
    r1, r3 = p+c+e6-(2*v-1)*6*v, a+b+e4-k*4*v
    assert value(7, 7) == 0 and 3*a == k*4*v
    assert 21*a == 4*(p+c)+5*(a+b)+3*d+8*s1+4*s2+s3
    assert (s1, s2, s3, r1, r3) == (0,)*5
    assert 4*e6+5*e4-3*d == 16*v*(v-1)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    for m in range(3, 33):
        check(m)
    print('Binary parity flag checks PASS for m=3 through 32')

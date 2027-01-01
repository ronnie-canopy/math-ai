"""Exact arithmetic for Lotfi Hermi. Check the forward differences independently."""
import sys
from fractions import Fraction as F
from math import comb


def constants(N):
    # Scale s_j by (-8/5)^j, then invert via ordinary convolution.
    a = [F(1)]
    c = [F(1)]
    b = [F(1)]
    weight = F(1)
    for n in range(1, N+1):
        a.append(a[-1]*F((6*n-5)*(2*n-1)*(6*n-1), 5*n))
        c.append(-sum(a[k]*c[n-k] for k in range(1, n+1)))
        b.append((1-6*n)*c[n]/a[n])
        delta = sum((-1)**(n-j)*comb(n, j)*b[j] for j in range(n+1))
        weight *= F(2*n-1, -2*n)
        yield delta, weight*delta


def check(N):
    if not __debug__ or N < 3:
        raise ValueError("Enable assertions and use N >= 3")
    for n, (delta, value) in enumerate(constants(N), 1):
        if n <= 3:
            assert delta == [4, F(32, 21), F(-1024, 1001)][n-1]
        err = value+2
        r = (n+2)//3
        assert value.denominator % 3 and value.numerator % 3
        assert err.numerator % 9**r == 0, n
        if n % 3 == 2:
            # [u^r] at t^(3r-1) is (-1)^(r-1) mod 3.
            assert (err.numerator//9**r + err.denominator) % 3 == 0, n
    print('PASS through shift', N)


if __name__ == '__main__':
    check(int(sys.argv[1]) if len(sys.argv) > 1 else 150)

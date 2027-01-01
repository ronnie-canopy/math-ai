"""Codex. Rational endpoint checks for the discrete Weyl sum, Paper 3b, Section 7.

No special functions. Pi and e are enclosed by alternating arctangent
sums and the exponential series. All positive roots use integer bisection.
The inherited heat estimates have their own checks in Paper II.
"""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def root(x, n, upper=False):
    """Bound the positive nth root to 12 places, checking both sides."""
    scale = 10**12
    a = int(x * scale**n)
    l, r = 0, 1 << ((a.bit_length() + n - 1) // n)
    while r - l > 1:
        mid = (l+r)//2
        if mid**n <= a:
            l = mid
        else:
            r = mid
    assert l**n <= a < r**n
    return Q(r if upper else l, scale)


def atan(x, n):
    return sum((-1)**j * x**(2*j+1)/(2*j+1) for j in range(n))


pl, ph = Q('3.14159265'), Q('3.14159266')
el, eh = Q('2.71828182'), Q('2.71828183')
assert pl < 16*atan(Q(1, 5), 10) - 4*atan(Q(1, 239), 3)
assert ph > 16*atan(Q(1, 5), 11) - 4*atan(Q(1, 239), 4)
exp1 = sum(Q(1, factorial(j)) for j in range(13))
assert el < exp1 < exp1+Q(2, factorial(13)) < eh
b = Q('1.424')
assert ph*eh/6 < b


def unit(d):
    """Upper bounds for P1 and R^2, lower bound for lambda_1."""
    p = Q(d, 2)
    if d % 2:
        g2 = ph * Q(factorial(d+1), 4**((d+1)//2)*factorial((d+1)//2))**2
    else:
        g2 = Q(factorial(d//2)**2)
    power = root(g2, d, True)
    R2 = power/pl
    eig = root(256*p**4*(p+1)**2*(p+2)*(p+3)/(5*p+6), 4)/R2
    return 4*ph*power, R2, eig


def check_finite():
    for d in range(2, 45):
        P, R2, eig = unit(d)
        p, n = Q(d, 2), Q(d+2, 2)
        if d <= 6:
            assert (eig-P)/d > Q('2.79')
            continue
        K = Q([17, 24, 38, 64][d-7]) if d <= 10 else 13*n
        assert eig/d - P*root((n/2)**2, d, True)/d - b > Q('.4')
        gain = eig*(1+(1-1/K)*(root(Q(4), d)-1))/d
        assert gain - P*root(K*K, d, True)*(p/n+1/(2*K))/d - b > Q('.08')
        if d <= 10:
            x = P*root(K*K, d, True)
            z = x+b*d
            # For fixed K, (1-bd/z)^n increases with z. Use a lower
            # enclosure in this factor and an upper one in Lambda.
            g2low = (pl*Q(factorial(d+1), 4**((d+1)//2)*factorial((d+1)//2))**2
                     if d % 2 else Q(factorial(d//2)**2))
            xlow = 4*pl*root(g2low*K*K, d)
            fraction = xlow/(xlow+b*d)
            j = K
        else:
            z = d*(10 if d <= 14 else 14 if d <= 23 else 18 if d <= 32 else Q('23.5'))
            fraction = 1-b*d/z
            j = root(((z-b*d)/P)**d, 2)
            assert j > K
        y = root(fraction**(d+2), 2)*(1-n/(2*j))
        assert 0 < y < 1
        assert 12*z*R2*(1-y)**2 < Q('.992')*d*d*(d+2)*y
    assert Q(26, 25) < 1+Q('.041')  # exp(.041)>26/25
    print('PASS d=2..44, both rank endpoints and high energies')


def check_large():
    # G^d = pi*d*exp(1/(3d)), with exp(x) <= 1/(1-x).
    for d, end, G, low, high in [(45, 60, '1.117', '5', '4.89'),
                              (60, 100, '1.092', '4.74', '4.60'),
                              (100, None, '1.0593', '4.269', '4.26')]:
        G = Q(G)
        assert G**d > ph*d/(1-Q(1, 3*d))
        P = 2*ph*G/el
        assert P < Q('2.59')
        assert P*root((15*(d+2))**2, d, True)+b < Q(high)
        if end:
            v = Q(1, 2)-Q(1, d)
            assert 2*pl*el/G*(v+Q('1.855')*root(v/end**2, 3))**2 > Q(low)
        else:
            assert pl*el/2 > Q(low)
    n = Q(47, 2)
    assert pl*el/Q('8.5') > 1 and (n/Q('2.59'))**22 > 500*n
    x = Q(17, 12)
    assert Q('.999')*sum((-x)**j/factorial(j) for j in range(12)) > Q('.242')
    assert 3*Q('1.117')*(Q(2, 17)+1/(6*n))*Q('.758')**2 < Q('.242')
    assert 1+Q('.02') > Q(60, 59)
    print('PASS d>=45, ground state ranges and both transitions')


if __name__ == '__main__':
    check_finite()
    check_large()

"""Rational checks for Lotfi Hermi. See notes/moment-proof.md."""
from fractions import Fraction as Q
from math import factorial, floor, isqrt, prod


def atan_inv(m, n):
    return sum(Q((-1)**i, (2*i+1)*m**(2*i+1)) for i in range(n+1))


def exp_sum(x, n):
    return sum(x**i / factorial(i) for i in range(n+1))


def moments(n):
    K = [Q(-1, 2)]
    for j in range(1, n+1):
        K.append(Q(3*j-4, 4)*K[-1]+sum(K[i]*K[j-i] for i in range(1, j)))
    return K


def polynomials(x, n):
    # P_n = E - sqrt(2 pi x) O by the half-integer gamma formula.
    E, O = Q(1), Q(0)
    for j, k in enumerate(moments(n)[1:], 1):
        if j % 2:
            O += 4*k*(2*x)**(j//2)/factorial((3*j-3)//2)
        else:
            E += 4*k*(2*x)**(j//2)/prod(Q(2*i+1, 2) for i in range(3*j//2-1))
    return E, O


def check(c, x, n):
    pi0 = 16*atan_inv(5, 19)-4*atan_inv(239, 6)
    pi1 = 16*atan_inv(5, 20)-4*atan_inv(239, 5)
    a = Q(2)
    e0 = exp_sum(a, 40)
    e1 = e0 + 2*a**41/factorial(41)
    E, O = polynomials(x, n)
    scale = 10**22
    r = Q(isqrt(floor(2*x*pi0*scale**2)), scale)
    assert r*r <= 2*x*pi0 and (r+Q(1, scale))**2 > 2*x*pi1
    assert O > 0
    if n % 2 == 0:
        assert 4*c*x < e0
        gap = 2*exp_sum(x/6-2, 35) - (E-r*O)
    else:
        assert 4*c*x > e1
        gap = E-(r+Q(1, scale))*O-2*exp_sum(x/6-2, 36)
    assert gap > Q(1, 10**19)
    print(c, x, n, 'gap exceeds', floor(gap*10**19), 'times 10^-19')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check(Q('2.028'), Q('.91087'), 8)
    check(Q('2.0288589'), Q('.910494083'), 16)
    check(Q('2.0288590'), Q('.91049404'), 15)
    check(Q('2.028858908661937'), Q('.910494079625754'), 26)
    check(Q('2.028858908661938'), Q('.91049407962575383'), 27)

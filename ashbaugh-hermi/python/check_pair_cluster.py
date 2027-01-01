"""Rational certificate for the pair inequality application."""
from math import comb, factorial, isqrt

from check_moments import Q, atan_inv, exp_sum, polynomials
from sympy import Poly, diff, integrate, symbols
from sympy import Rational as R

t = symbols('t')


def certify(expr, lo, hi, pieces):
    P = Poly(expr.cancel(), t, domain='QQ')
    for j in range(pieces):
        L = lo + j*(hi-lo)/pieces
        U = L + (hi-lo)/pieces
        pp = Poly(P.as_expr().subs(t, L+(U-L)*t), t)
        n = pp.degree()
        coeff = [sum(pp.nth(k)*R(comb(i, k), comb(n, k)) for k in range(i+1))
                 for i in range(n+1)]
        print(L, U, float(min(coeff)))
        assert min(coeff) > R(4, 1000)


def verify():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    B, s, w, h = R(6, 5), R(6, 13), R(129, 50), R(41, 80)
    c, K = R(673, 1000), R(73, 25)
    assert Q('.673')*(exp_sum(Q(3), 20)+2*Q(3**21, factorial(21))) < Q(338, 25)
    b = 1/(1-5*h/8)
    f = b*(t**2/(8*h)+t**3/(4*h**2))
    g = 1-b*(1-t)
    assert f.subs(t, h) == g.subs(t, h) and diff(f, t).subs(t, h) == b
    certify(diff((1-t)/(1-f), t, 2)*(1-f)**3, 0, h, 1)
    H0 = (1-t)*integrate((2*f-f*f)*sum((j+1)*t**j for j in range(6)), (t, 0, t))
    H1 = 1-(1-t)*((1-H0.subs(t, h))/(1-h)+b*b*(t-h))
    a = 0
    for F, H, lo, hi in [(f, H0, 0, h), (g, H1, h, 1)]:
        A = a+4/w*integrate(diff(F, t)**2, (t, lo, t))
        x = w*(1-t)
        gap = K*t**2-A+4*B*F**2-B**2*(2*F**2+4*F-(4+2*x)*H)+2*c*(1-s*x)*F
        certify(gap/t**2 if lo == 0 else gap, lo, hi, 3)
        a = A.subs(t, hi)
    assert K/w > B**2-c*s
    lower = 1+(c+4*B-2*B**2-a)/K
    print('A(0)', a, 'lower', float(lower))
    x = Q('.779436')
    assert 4*Q('2.37')*x < exp_sum(Q(2), 16)
    pi0 = 16*atan_inv(5, 9)-4*atan_inv(239, 4)
    E, O = polynomials(x, 8)
    root = Q(isqrt(int(2*x*pi0*10**20)), 10**10)
    assert root**2 < 2*x*pi0 and O > 0
    w0 = Q(129, 50)
    z = w0-x/6
    bound = 2/w0**2*(E-root*O)*(exp_sum(z, 18)+2*z**19/factorial(19))
    print('upper', float(bound))
    assert 0 < bound < Q('1.19291') and lower > R(11939, 10000)


if __name__ == '__main__':
    verify()

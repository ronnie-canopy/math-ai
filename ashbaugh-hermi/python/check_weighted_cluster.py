"""Rational checks for notes/weighted-cluster.md. Run with assertions."""
from math import comb, factorial, isqrt

from check_moments import Q, atan_inv, exp_sum, polynomials
from sympy import Poly, diff, exp, integrate, oo, symbols
from sympy import Rational as R


def verify():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    t = symbols('t', real=True)
    # General adjoint certificate in u=T-y below T.
    q = symbols('q', positive=True)
    B = 1+q
    m = (t-(1-exp(-q*t))/q)/(B*q)
    test = ((1/B+1/q)*(1-exp(-q*t))-t)/q
    assert (diff(m, t)-B*m-test).simplify() == 0
    assert (-diff(test, t)-q*test-t+1/B).simplify() == 0
    assert (integrate(m*(t-1/B)*exp(-t), (t, 0, oo))-2/B**2).simplify() == 0
    B, s, w, h = R(5, 4), R(5, 11), R(49, 20), R(11, 20)
    phi = s*(R(96, 5)*(1-exp(-t/4))-4*t)
    assert (-diff(phi, t)+(1-B)*phi-1+s*(3-t)).expand() == 0
    assert integrate(phi*exp(-B*t), (t, 0, oo)) == 0
    assert integrate((phi**2*exp(-t)).expand(), (t, 0, oo)) == R(32, 121)
    c, K = R(753, 1000), R(459, 100)
    assert Q('.753')*(exp_sum(Q(3), 20)+2*Q(3**21, factorial(21))) < Q(121, 8)
    slope = 1/(1-7*h/12)
    f = slope*(t**2/(4*h)+t**3/(6*h**2))
    g = 1-slope*(1-t)
    assert f.subs(t, h) == g.subs(t, h) and diff(f, t).subs(t, h) == slope
    a = b = 0
    for F, lo, hi in [(f, 0, h), (g, h, 1)]:
        A = a + 4/w*integrate(diff(F, t)**2, (t, lo, t))
        G = b + w*integrate(2*F-F**2, (t, lo, t))
        gap = K*t**2-A+4*B*F**2-B**2*(2*F**2+4*F-2*G)+2*c*(1-s*w*(1-t))*F
        if lo == 0:
            gap = (gap/t**2).cancel()
        P = Poly(gap, t, domain='QQ')
        assert P.eval(lo) > 0 and P.count_roots(lo, hi) == 0
        for j in range(3):
            L = lo+j*(hi-lo)/3
            U = L+(hi-lo)/3
            pp = Poly(P.as_expr().subs(t, L+(U-L)*t), t)
            n = pp.degree()
            coeff = [sum(pp.nth(k)*R(comb(i, k), comb(n, k)) for k in range(i+1))
                     for i in range(n+1)]
            print(L, U, float(min(coeff)))
            assert min(coeff) > R(7, 1000)
        a, b = A.subs(t, hi), G.subs(t, hi)
    assert K/w > B**2-c*s
    lower = 1+(c+4*B-2*B**2-a)/K
    print('A(0)', a, 'lower', float(lower))
    assert lower > R(111597, 100000)
    x = Q('.828369')
    assert 4*Q('2.23')*x < exp_sum(Q(2), 16)
    pi0 = 16*atan_inv(5, 9)-4*atan_inv(239, 4)
    E, O = polynomials(x, 8)
    root = Q(isqrt(int(2*x*pi0*10**20)), 10**10)
    assert root**2 < 2*x*pi0 and O > 0
    width = Q(49, 20)
    z = width-x/6
    bound = 2/width**2*(E-root*O)*(exp_sum(z, 18)+2*z**19/factorial(19))
    print('upper', float(bound))
    assert 0 < bound < Q('1.11586')


if __name__ == '__main__':
    verify()

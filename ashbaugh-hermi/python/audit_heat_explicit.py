"""Exact rational certificate for the quadratic heat-envelope crossing."""
from fractions import Fraction as Q
from math import factorial


def log_bounds(x, terms=180):
    # x >= 1. Use twice atanh of (x-1)/(x+1).
    assert x >= 1
    z = (x-1)/(x+1)
    v = sum(2*z**(2*k+1)/(2*k+1) for k in range(terms))
    return v, v+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))


def exp_bounds(x, n=90):
    assert 0 < x < n
    s = sum(x**k/factorial(k) for k in range(n+1))
    return s, s+x**(n+1)/factorial(n+1)/(1-x/(n+2))


def bracket(y):
    # D-Q at trial v=y, plus the strong-concavity upper error.
    el, eu = exp_bounds(2*y)
    ql, qu = 1/eu, 1/el
    a, b = log_bounds(Q(2))
    l, h = log_bounds(y/8)
    base = y/3+Q(1, 2)-y*y/45
    # -q/(1-q) <= log(1-q) <= -q
    lo = base-(5*b+h)/2-qu/(1-qu)
    hi = base-(5*a+l)/2-ql+2*y/(el-1)**2
    return lo, hi


def run():
    y = Q(25, 12)
    assert 4*y**4+66*y**3+333*y**2+8208*y < 19440
    assert Q(1, 3)-1/(2*y)-2*y/45 == Q(1, 1350)
    assert log_bounds(Q(2))[1] < Q(694, 1000)
    for t, sign in [('8.1328170201', 1), ('8.1328170202', -1)]:
        lo, hi = bracket(Q(t))
        assert lo <= hi and (lo > 0 if sign == 1 else hi < 0)
        print(t, 'sign certified; approximate bounds', float(lo), float(hi))
    print('PASS')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    run()

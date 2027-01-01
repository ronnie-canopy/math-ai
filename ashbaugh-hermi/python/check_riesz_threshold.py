"""Rational checks for the Riesz threshold. Requires only Python 3."""
from fractions import Fraction as Q
from math import factorial


def disk(order, lo, hi):
    # J_m(sqrt(x)) divided by its positive leading term.
    def partial(x, n):
        return sum((-x/4)**j * factorial(order) /
                   (factorial(j)*factorial(order+j)) for j in range(n+1))
    assert partial(lo, 17) > 0 and partial(hi, 18) < 0
    assert hi < (8 if order == 0 else 16)
    return lo, hi


def log_bounds(x):
    v = (x-1)/(x+1)
    assert 0 < v < 1
    s = 2*sum(v**(2*j+1)/(2*j+1) for j in range(64))
    return s, s+2*v**129/(129*(1-v*v))


def verify():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    a, A = disk(0, Q('5.78318596'), Q('5.78318597'))
    b, B = disk(1, Q('14.68197064'), Q('14.68197065'))
    r = 2*b*b/((B-a)*A*(A-2))
    R = 2*B*B/((b-A)*a*(a-2))
    c, C = (b-A)/4, (B-a)/4
    assert r**3 > 4+3*C
    for t in [Q('.3372315'), Q('.3372317')]:
        lower = log_bounds(r)[0]-t*log_bounds((1+t+C)/t)[1]
        upper = log_bounds(R)[1]-t*log_bounds((1+t+c)/t)[0]
        print(float(t), float(lower), float(upper))
        assert (lower > 0 if t < Q('.3372316') else upper < 0)
    for d in (3, 4, 5):
        lo = Q(d*(d+8), 4)
        G = max(d-1, Q((d+2)*(d+10), 4)-Q(d*(d+8), 3))
        U = 2*d*d*max(lo/G+2+G/lo, Q(d, 4)+2+Q(4, d))/((d+2)*(lo-d))
        print(d, float(U))
        assert U < (3 if d == 3 else 4)


if __name__ == '__main__':
    verify()

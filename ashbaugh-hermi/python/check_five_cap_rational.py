"""Rational cone check for k=d=5. No quadrature or special functions."""
from fractions import Fraction as F
from math import factorial, isqrt


def survival(j, scale):
    """Upper bound for the S^3 coordinate tail at j/scale."""
    if j >= scale:
        return F(0)
    if j <= -scale:
        return F(1)
    x = F(j, scale)

    def primitive(y):
        return y-y**3/6-y**5/40
    factor = F(100, 157)
    if j < 0:
        return min(F(1), F(1, 2)-factor*primitive(x))
    return min(F(1, 2), factor*(primitive(F(1))-primitive(x)))


def check(m=40, n=30, scale=1000):
    """m intervals for t, n intervals for v in [3/5,1]."""
    table = [survival(i, scale) for i in range(-scale, scale+1)]

    def primitive(v):
        return -v**5/5+3*v**4/10+F(16, 75)*v**3-F(3, 5)*v**2+F(9, 25)*v
    N = 5*n
    points = range(3*n, N+1, 2)
    integral = [primitive(F(i, N)) for i in points]
    mass = integral[-1]-integral[0]
    assert mass == F(184, 46875)
    weights = [(r-l)/mass for l, r in zip(integral, integral[1:])]
    assert min(weights) > 0
    ratios = []
    for i in range(1, m+1):
        total = F(0)
        for j, w in zip(points, weights):
            numerator = (3*n*m-i*(j+2))*scale
            v = j if numerator >= 0 else j+2
            rad = (m*m-i*i)*(N*N-v*v)
            if rad == 0:
                prob = F(1)
            else:
                denom = isqrt(rad)+(numerator >= 0)
                lower = max(-scale, min(scale, numerator//denom))
                prob = table[lower+scale]
            total += w*prob
        ratios.append((F(i-1, m)**2, total))
    return ratios


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    # Integrate (1-v^2)^2 for g'(v)^2=1 on [3/5,1].
    c = F(3, 5)
    energy = F(8, 15)-(c-2*c**3/3+c**5/5)
    L = energy/(4*F(184, 46875))
    assert L == F(181, 46)
    slack = min(F(1, 40)+F(9, 8)*x-y for x, y in check())
    assert slack > 0
    # For k=5, f=lambda_B/M_* > 749/1000.
    f = F(749, 1000)
    rhs = F(9, 10)+L/10
    assert 16*f**5 > rhs**5
    # Check f and the k=4 HKS reduction using only lambda_B>20.19,
    # P1 < 10.46 and simple rational upper bounds for k^(2/5).
    # sin(x)/x-cos(x) at x=sqrt(20.19), lower alternating sum.
    # sin(x)-x cos(x) increases up to pi and decreases from pi to 2 pi.
    assert sum((-1)**(j+1)*2*j*F(2019, 100)**j/factorial(2*j+1)
               for j in range(1, 11)) > 0
    # P1^5 = 4^5 * (15/8)^4 * pi^2 in dimension five.
    assert 4**5*F(15, 8)**4*F(22, 7)**2 < F(1046, 100)**5
    assert F(1742, 1000)**5 > 16 and F(1904, 1000)**5 > 25
    assert F(1319, 1000)**5 < 4

    def fraction_lower(root_upper):
        return 1/(1+F(5, 7)*F(1046, 2019)*(root_upper-1))
    assert fraction_lower(F(1904, 1000)) > f
    assert F(1319, 1000)*fraction_lower(F(1742, 1000)) > F(31, 30)
    assert slack > F(66635, 10**8)
    print('Cap certificate PASS. Minimum rational margin exceeds 0.00066635')

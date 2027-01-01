"""For Lotfi Hermi. Exact four-dimensional comparison. Python standard library."""
from fractions import Fraction as Q
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Enable assertions")
w, h, r = Q(5, 8), Q(17, 50), Q(23, 8)
c = 1-w-h
assert c == Q(7, 200)


def bernstein(poly, left, right):
    # Power coefficients after u = left + (right-left) x, divided by C(n,i).
    n = len(poly)-1
    b = [sum(poly[j]*comb(j, i)*left**(j-i) for j in range(i, n+1))
         * (right-left)**i/comb(n, i) for i in range(n+1)]
    return [sum(comb(k, i)*b[i] for i in range(k+1)) for k in range(n+1)]


def check():
    # Odd Taylor truncations give lower bounds for averaged cos and exp.
    p = [w*2*(-r*r/4)**j/(factorial(j)*factorial(j+2))
         + h*Q(-1, 5)**j/factorial(j) for j in range(24)]
    p[0] += c
    inner = p.copy()
    for i, g in enumerate([1, Q(-1, 2), Q(1, 10), Q(-1, 140)]):
        inner[i] -= g
    assert inner[0] == 0
    a = bernstein(inner[1:], 0, 4)
    b = bernstein([-Q(4, 7)]+p, 4, 36)
    assert len(a) == 23 and min(a) > Q(14, 10000)
    assert len(b) == 25 and min(b) > Q(75, 10000)
    assert 36*c > 8*w/r**2+Q(4, 7)
    print("Bernstein minima", float(min(a)), float(min(b)))

    # pi bounds via Machin's identity, alternating remainders.
    def atan(q, n):
        return sum((-1)**j*q**(2*j+1)/(2*j+1) for j in range(n+1))
    pl = 16*atan(Q(1, 5), 7)-4*atan(Q(1, 239), 2)
    pu = 16*atan(Q(1, 5), 6)-4*atan(Q(1, 239), 3)
    assert Q(7926, 10000)**2*5 < pl < pu < Q(31416, 10000)
    P, z = Q(295), Q(613, 2)
    assert 64*1360 >= P**2 and 3*(z-P) < 2*P
    assert Q(1751, 100)**2 > z
    loss = 8/(3*Q(31416, 10000)*Q(1751, 100))*(
        w*(4*r/5-r**3/(14*z)) + h*Q(3, 2)*Q(7926, 10000)*(1-1/(4*z)))
    assert loss > Q(89, 1000)
    val = z-z**3/(3*P**2)*(1-Q(89, 1000))-2*P/3+Q(16, 3)
    assert val > Q(1469, 100)
    assert sum((-Q(14683, 4000))**j/(factorial(j)*factorial(j+1))
               for j in range(9)) < 0
    print("Upper range starts at 1360. Comparison", float(val))
    print("PASS")


if __name__ == '__main__':
    check()

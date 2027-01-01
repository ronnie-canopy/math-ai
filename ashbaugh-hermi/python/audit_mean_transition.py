"""Exact arithmetic for Section 5. Independent of the sweep of the individual dimensions."""
from fractions import Fraction as F

from check_boxes_referee import exp_hi, exp_lo

if not __debug__:
    raise RuntimeError("Enable assertions")

pi0, pi1 = F("3.14159"), F("3.14160")
e0, e1 = exp_lo(F(1)), exp_hi(F(1))


def partial(y):
    q = (y-1)/(y+1)
    assert 0 <= q <= F(1, 3)
    assert 2*q**25/(25*(1-q*q)) < F(1, 10**12)
    return sum(2*q**k/k for k in range(1, 25, 2))


def log_bounds(y):
    n = 0
    while y > 2:
        n += 1
        y /= 2
    lo = n*partial(F(2))+partial(y)
    # Round to a coarser grid to keep exponentials inexpensive.
    k = lo*10**10//1
    assert n < 10
    return F(k, 10**10), F(k+2, 10**10)


def inputs(d):
    L, U = log_bounds(d+1)
    return L, U, 2*log_bounds(pi0*d)[0]+L, 2*log_bounds(pi1*d)[1]+U, 1+2/((d-1)*(d+2))


def sign_check(nu, y, sign):
    r = nu+1
    assert max(0, y-3)**8*(5*r+6) < 256*r**4*(r+1)**2*(r+2)*(r+3)
    term = total = F(1)
    for i in range(1, 41):
        term *= -y*y/(4*i*(nu+i))
        total += term
    assert y*y < 4*41*(41+nu)
    assert sign*total > F(1, 10**11) and abs(term) < F(1, 10**24)


for row in """2 2 7 2.4049 3.8317
3 4 3.7 3.8318 5.1356
5 8 2.38 6.3802 7.5883
9 16 1.766 11.0864 12.2250
17 27 1.504 17.2505 18.3512
28 34 1.424 21.0852 22.1724
35 35 1.413 21.6293 22.7150
36 36 1.4078 22.1724 23.2568""".splitlines():
    a, b, C, u, w = map(F, row.split())
    sign = -1 if b == 36 else 1
    sign_check(b/2-1, u, -sign)
    sign_check(b/2, w, sign)
    assert sign*((w*w-u*u)/(b-1)-C) > 0
    L, U, A, B, W = inputs(a)
    if a in (3, 35):
        assert A > 3+a/L
    if a < 36:
        x = U/a
        sinh = (exp_hi(x)-1/exp_hi(x))/2
        assert 2*U/e0**2*exp_hi(B/a+2/(3*a*a))*W*sinh/x < C
    print("PASS", a, b)

d = F(41)
L, U, A, B, W = inputs(d)
v = d/(d+1)


def derivative(l, a):
    return (d*v/l+2+v-a-l*(l-v)/(3*d*(1+(l/d)**2/6))
            - 2*d*(2*d+1)/((d-1)*(d+1)*(d+2)))


assert 0 < derivative(U, B) < derivative(L, A) < F(".054")
assert 2*L/e1**2*exp_lo(A/d)*W*(1+(L/d)**2/6) > F("1.4081")
assert F("1.4081")/exp_hi(F(".054")*(F(1, 36)-1/d)) > F("1.4078")
print("PASS lower envelope")

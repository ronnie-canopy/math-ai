"""Arb certificate for the interval and exact rational checks for the square."""
from fractions import Fraction as Q
from math import comb, factorial

from flint import arb, ctx

ctx.prec = 100
h = arb(1).exp() / (6 * arb.pi())
N = 10000
if not __debug__:
    raise SystemExit("Certificate requires assertions. Run without -O.")
assert h < arb("0.145")


def rectangles(m, numerator, right):
    t = arb(numerator) / 1000
    value, slope = arb(0), arb(0)
    for i in range(right, 11*N//10 + right):
        g = 1 - ((arb(i)/N)**2 + h)**m
        y = (t*g).exp()
        value += y
        slope += g*y
    return value/N, slope/N


left, dl = rectangles(33, 17, 1)
right, dr = rectangles(33, 18, 1)
print(left, dl, right, dr)
assert arb('1.00065') < left < arb('1.00066')
assert arb('1.00066') < right < arb('1.00067')
assert arb('-0.025') < dl < arb('-0.024')
assert arb('0.032') < dr < arb('0.033')
assert left + dl/1000 > arb('1.0004') and right > arb('1.0004')
upper, _ = rectangles(34, 17, 0)
tail = (arb(17)/1000).exp() * (-(arb(17)/1000)*arb('1.1')**68).exp()
tail /= (arb(17)/1000)*68*arb('1.1')**67
print(upper, tail)
assert arb('.9989') < upper < arb('.9990') and tail < arb('3e-8')
assert (-(arb(17)/1000)).exp() > arb('.98')
assert (-arb('9.99')).exp()/(1-(-arb('9.99')).exp()) < arb('.00005')
assert (arb('1.145')**33) < 100
assert sum(Q(2*comb(33, k), 2*k+1)*Q(145, 4000)**(33-k)
           for k in range(34)) < Q(101, 1000)


def integral(p, n, b):
    # Integral from 0 to b^2 of x^p (x^2-1) times the Taylor polynomial.
    return sum(Q((-1)**k, 2**k*factorial(k)) *
               (b**int(2*p+6+4*k)/(p+3+2*k) -
                b**int(2*p+2+4*k)/(p+1+2*k)) for k in range(n+1))


for p, lower in [(Q(3, 2), Q(118, 10)), (Q(2), Q(238, 10)), (Q(3), 91)]:
    ratio = (integral(p, 37, 2)-integral(p, 37, 1))/(-integral(p, 4, 1))
    assert ratio > lower
    print(p, 'ratio exceeds', lower)

# Lower shifts from the ball in the low-dimensional mean estimate.
pi = arb.pi()
beta = pi * arb(1).exp() / 6
for d, floor in [(2, 4), (3, 5), (4, 3), (5, 3), (6, 3)]:
    p = arb(d)/2
    radius2 = (1+p).gamma()**(1/p)/pi
    base = pi**2 if d == 3 else p**2 + 2*d
    shift = (base/radius2 - p/(p+1)*4*pi**2*radius2)/d
    assert shift > floor
    ratio = {2: arb(14), 3: arb(23)/2}.get(d, arb(23))
    assert floor*(1-7/ratio) > beta
    print(d, 'ball shift per dimension at least', shift)
# Weighted numerator for p=7/2, using the minimum weight on each cell.
p = Q(7, 2)
grid = [Q(i, 4) for i in range(4, 9)]
weighted = sum((integral(p, 37, b)-integral(p, 37, a))/(6+1/a**2)
               for a, b in zip(grid, grid[1:])) / -integral(p, 4, 1)
print("Weighted lower bound at d=7:", float(weighted))
assert weighted > 27
assert beta*(1-arb(1)/27) > arb('1.37')
assert 1+1/(arb('1.5')*(-arb(1)/3).exp()-1) > 14
# J0(12/5) is positive by its alternating series through k=5.
assert sum((-Q(36, 25))**k/factorial(k)**2 for k in range(6)) > 0
q_plane = 1+1/(2*arb('-0.5').exp()-1)
assert q_plane < 6
assert q_plane*(1-arb(1).exp()/(3*(arb('2.4')**2-2))) > arb('4.32')

# Real endpoint bracket. Integrate at three fixed times using trapezoids.


def trapezoids(m, t):
    n = 20000
    value, slope = arb(0), arb(0)
    for i in range(11*n//10 + 1):
        g = 1 - ((arb(i)/n)**2 + h)**m
        y = (t*g).exp()
        if i in (0, 11*n//10):
            y /= 2
        value += y
        slope += g*y
    return value/n, slope/n


lo = arb('33.385')
hi = arb('33.386')
u, du = trapezoids(lo, arb('.01721'))
v, dv = trapezoids(lo, arb('.01722'))
w, _ = trapezoids(hi, arb('.017213'))
print(u, du, v, dv, w)
assert du < 0 < dv and u+du/100000 > arb('1.0000015') and v > arb('1.0000015')
assert w < arb('.99999990')
assert arb('1.186')**35/(35*arb('1.02')) < 11
assert arb('1.145')**34 < 100
assert (arb('.017213')*(1-(arb('1.1')**2+h)**hi)).exp() < arb('1e-20')
assert 34/h.sqrt()*arb(1).exp() < 250
assert 34/h.sqrt()*arb('-.97').exp() < 36

assert Q(72, 8*20000**2) < Q(3, 10**8)
assert Q(500, 8*20000**2) < Q(2, 10**7)
b = arb('1.1')
assert 2*b*hi*arb('.017213')*(b*b+h)**(hi-1) > 1
assert Q(101, 1000)*(1+Q(145, 4000)) < Q(11, 100)

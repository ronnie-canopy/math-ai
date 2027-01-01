"""Independent arithmetic checks for half-order-shift.tex. No external proofs tested."""
from fractions import Fraction as Q
from math import factorial

import sympy as sp

if not __debug__:
    raise RuntimeError("Use Python without -O")

w = sp.Symbol('w')
r = sp.Rational
c, L = r(137, 1000), 1-w
assert c > (4/r(314, 100)-1)/2 and 1-c > r(31, 36)
assert sum(r(694, 1000)**j/factorial(j) for j in range(6)) > 2
# Integrate G and H from their definitions, replacing log(w/2) explicitly.
s = sp.Symbol('s', positive=True)


def psi(u):
    return (1-u)**3*(1+3*u+u**2)


H = 0
for j, weight in [(1, 11), (3, 42), (5, 43)]:
    G = sp.integrate((j+1)*s**j*psi(w/s), (s, w, 1)).expand()
    if j == 5:
        assert sp.integrate(G, (w, 0, 1)) == r(5, 14)
        part = sp.integrate(G, (w, 0, w))/w
    else:
        part = G.subs(w, w/2)
    H += r(weight, 100)*(1+G-2*part)
H = sp.expand_log((H/w**2).expand(), force=True)
U = c*(-sp.log(w)-L)+(r(1, 2)-31*w/252)*L**2
T = r(11, 280)*(24-32*w+9*w**2+w**3)
P = (3-2*w-4*U-4*T-H).expand()
assert P.coeff(sp.log(w)) == -r(1, 500)
P = P.subs({sp.log(2): r(694, 1000), sp.log(w): -L-L**2/2})
gap = sp.integrate(w**2*(s-1/s)**2/(8*s), (s, w, 1))
assert sp.simplify(16*gap - (1-w**4+4*w**2*sp.log(w))) == 0
P = sp.cancel(P + 4*c*gap.subs(sp.log(w), -L-L**2/2-L**3/(3*w)))
assert P == r(62491, 420000)-11057*w/15750+13187*w**2/12600+138139*w**3/252000-13859*w**4/16800
a = r(31, 100)
assert P.subs(w, a) > r(404, 10000) and 0 < sp.diff(P, w).subs(w, a) < r(7, 1000)
q, rem = sp.div(P, (w-a)**2)
assert sp.degree(q, w) == 2 and q.diff(w, 2) < 0
assert min(q.subs(w, i) for i in [0, 1]) > r(36, 100)
assert r(404, 10000)-r(7, 1000)**2/(4*r(36, 100)) > r(1, 25)
assert r(43, 100)*5/7 > 8*(r(10, 3)-r(314159, 100000))/5
print("PASS three kernels, AM-GM error, quartic and tail")

delta = Q(1, 10**4)
assert 12**2*10*64 < 59**2*27
assert all(c > 0 for c in sp.Poly((w+3)*(w+r(3, 4))**2-w*(w+2)**2, w).all_coeffs())
assert 59*Q(5, 4) > 71
assert Q('.03')*(1-Q('3.5')*delta)-71*Q('3.25')*delta > Q(1, 150)
# For log bounds use finite lower sums for exp.


def exp_lower(t):
    return sum(t**i/factorial(i) for i in range(12))


assert exp_lower(Q('2.1')) > 8
assert Q('2.71829')**3 < Q('4.4999')**2
assert sum(1/(i+Q('.4999')) for i in range(5)) < Q('3.6')
assert exp_lower(Q('1.15')) > Q('3.1') and exp_lower(Q('.25')) > Q(5, 4)
# pi > 3.14159 and 2.71828 < e < 2.71829.
assert 2*Q('2.71829')/Q('3.14159')/(1-3*delta)**2 < Q('1.316')**2
assert Q('8.54') < 3*3 and exp_lower(Q(3)) > 9
assert Q('1.3')**2 > Q(20, 12)
for x, root_upper, b1, denoms in [
        (Q('.9'), Q('.949'), Q(1, 2), (1200, 250)),
        (Q('2.5'), Q('1.582'), Q('3.14159')*Q('2.71828')/6, (560, 125))]:
    assert root_upper**2 > x
    for C, denom in zip((Q(1, 300), Q(3, 200)), denoms):
        b = Q(1, denom)
        assert 3*b/4 < C*x/(2*(1+Q('1.3')*root_upper))
        assert exp_lower((b1-b)/(2*x)) > Q('1.316')
assert Q(3, 4)**2 < Q(9, 10)**5  # sigma >= 2/5
print("PASS beta comparison and low/high energy constants")

# Heat content comparison, Section 5.
assert Q('3.1')*32 < 100  # sqrt(3.1)*4*sqrt(2)/3 < 10/3
assert Q(10, 3)+Q(7, 3)*71/Q('.03') < 5600


def bracket(t):
    return 1-(Q('3.5')+71*Q('3.25')/Q('.03'))*t


assert bracket(delta) == Q(13829, 60000) and 5600/bracket(delta) < 25000
small = Q(1, 8000)
assert bracket(small) == Q(1829, 48000) and 5600/bracket(small) < 150000
assert Q('2.71829')**3 < Q('4.499875')**2
assert sum(1/(i+Q('.499875')) for i in range(5)) < Q('3.6')
assert Q('.03')*bracket(small) > Q(1, 900)
for x, root_upper, b1, denom in [(Q('.9'), Q('.949'), Q(1, 2), 7000),
                              (Q('2.5'), Q('1.582'), Q('3.14159')*Q('2.71828')/6, 3400)]:
    b = Q(1, denom)
    assert 3*b/4 < x/(3600*(1+Q('1.3')*root_upper))
    assert exp_lower((b1-b)/(2*x)) > Q('1.316')
assert 2*Q('2.71829')/Q('3.14159')/(1-3*small)**2 < Q('1.316')**2
print("PASS heat content comparison and third starting order")

# Arithmetic used to eliminate the row list in Appendix A.
pl, ph = Q('3.14159'), Q(22, 7)
assert Q(42, 51)**2 < Q(3, 4)
assert 42/(1+2500/(50*pl+2)) > Q(5, 2)
assert Q(42**2, 104) < 17
assert sp.expand(3*((9*w**2+225*w-200)*(w+24)-850*w**2)
                 - (w-1)*(25*(w-24)**2+2*w**2)) == 0
assert 1/(2*pl)+Q(9, 100) < Q(1, 4)
assert Q(1, 64)+Q(81, 20000) < Q(1, 16)

# Chord bounds in Appendix B, including the two short transitions.
lo, hi = Q('1.4142'), Q('1.4143')
assert lo**2 < 2 < hi**2
assert 8*hi+3*ph*hi/2 < 18
assert 3/hi+3*pl/2+3*pl*lo/5 > Q('9.4')
x = Q(86, 141)
assert 18+Q('4.3')*x*x-Q('4.7')*x**3 < 6*pl
for x, b in [(Q('1.1'), Q('1.3')), (Q('1.5'), Q('1.4'))]:
    assert 32*x**3*(1-2*x/5)**2 < 9*b**2
    assert Q(3, 2)+9*b/8 < (3 if x == Q('1.1') else Q('3.1'))
assert Q('1.1')**3 > Q(31, 29)**2
print("PASS section and counting appendix scalar constants")

"""Paper III #343. Exact polynomial identities and a periodic upper bound."""
from fractions import Fraction as Q

import sympy as s

t, x, y, h, v, a = s.symbols("t x y h v a", real=True)
assert s.expand(t**3/16+4*t-t**2-t*(t-8)**2/16) == 0
assert s.expand((3*t**3/2-t**2-4*t+4).subs(t, 1+x) -
                (s.Rational(1, 2)-3*x/2+2*x*x+3*(1+x)*x*x/2)) == 0
r = x-5*y
assert s.expand((x/2-y)**2+3*y*y-r*r/7-3*(x+2*y)**2/28) == 0
for c in [-s.Rational(1, 16), s.Rational(3, 2)]:
    poly = (1/s.Integer(7)-1/s.Integer(16))*r*r+y*y+c*x*y
    mat = s.hessian(poly, (x, y))/2
    b = s.Matrix([1, 2])
    sharp = 3*(s.Rational(3, 28)+1/(b.dot(mat.inv()*b)))
    print("branch", c, "coefficient", sharp)
    diff = mat-(s.Rational(611, 5184)-s.Rational(3, 28))*b*b.T
    assert diff[0, 0] > 0 and diff.det() >= 0
# Exact Fourier coefficients of q=-3(a'+a^2), a=-sum b_j sin(jx)/1000.
b = [0, 1549, 424, 469, 305, 245, 185, 145, 113, 88, 69, 54, 43, 34, 27, 21, 17,
     13, 10, 8, 6, 5, 4, 3, 3, 2, 2, 1, 1, 1, 1]
p = {j: Q(b[abs(j)]*(1 if j > 0 else -1), 2000) for j in range(1-len(b), len(b))}
q = {j: 3*(j*p.get(j, 0)+sum(w*p.get(j-l, 0) for l, w in p.items()))
     for j in range(-60, 61)}
cube = sum(x*y*q.get(-j-l, 0) for j, x in q.items() for l, y in q.items())
norm = sum(j*j*x*x for j, x in q.items())
upper = Q(3, 4)-(cube-q[0]**3)/norm
assert Q(611, 1728) < upper < Q(407, 1000)
print("upper", upper, float(upper))

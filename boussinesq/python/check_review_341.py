"""Finite algebra controls for the individual review notes III–XII."""
from math import factorial

import numpy as np
import sympy as sp

# III. Minimize the normalized square remainder.
u, v, a = sp.symbols("u v a", positive=True)
assert sp.expand(u**2/a+14*a*(v-u)-(u-7*a*a)**2/a-14*a*v+49*a**3) == 0
# IV. Padded power sums and sharpness of the initial count.
z = sp.Symbol("z")
roots = (-4, -1, 2, 7, 0, 0)
terms = [sum(x**j for x in roots) for j in range(1, 7)]
poly = [sp.Integer(1)]
for j in range(1, 7):
    poly.append(-sum(poly[j-i]*terms[i-1] for i in range(1, j+1))/j)
assert sp.expand(sum(p*z**i for i, p in enumerate(poly))-sp.prod(1-x*z for x in roots)) == 0
# V. Recover the insertion scale and check the one-site involution.
b = sp.Symbol("b", positive=True)
ratio = (a+b)/(a+v)
assert sp.cancel((ratio*v-b)/(1-ratio)-a) == 0
weight = a/(a+v)**2
assert sp.cancel(weight.subs(a, v**2/a)-weight) == 0
# VII. Tied pairs in a normalized exponential evaluation determinant.
for r in (2.4+0.1j, 10.1-0.2j):
    beta = np.array([1., np.sqrt(2), np.sqrt(3)])
    exp = np.exp(1j*beta*r)
    assert abs(np.prod(exp-1/exp)-(2j)**3*np.prod(np.sin(beta*r))) < 1e-12
# XII. Constant background Q=-1. Integrate the first convolution at r=1.
x = sp.Symbol("x", positive=True)
g = sp.Rational(1, 2)
assert sp.integrate(2*g**4*(sp.exp(-2*x)/2)*(1-sp.exp(-2*x)/2), (x, 0, sp.oo)) == sp.Rational(3, 128)
for r in range(1, 6):
    coeffs = [(-1)**(p+1)*factorial(r)**2/(factorial(r+p)*factorial(r-p))
              for p in range(1, r+1)]
    assert abs(sum(coeffs)-.5) < 1e-13
    for t in np.linspace(.01, 1, 50):
        y = sum(c*t**(i+1) for i, c in enumerate(coeffs))
        assert 0 < y <= .500000000001
print("PASS III, IV, V, VII and XII algebra")

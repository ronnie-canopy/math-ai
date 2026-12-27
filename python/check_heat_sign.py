"""Rational scalar checks, plus a first Airy zero enclosure via Arb."""

from fractions import Fraction as Q
from math import comb, factorial

from flint import arb as A
from flint import ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 128
# Moment lower bound and the exponential upper bound at the worst point.
mu = Q(3069, 1000)
assert 3 * Q(314, 100) > mu**2
c = Q(10, 3)
u = Q(58, 100)
k = Q(108, 100)
x = c * u
upper = sum(x**j / factorial(j) for j in range(10)) + x**10 / factorial(10) / (
    1 - x / 11
)
assert upper < 1 + x + k * x * x
slope = Q(5, 2) * (c * mu - 10) - 10 * k * (10 - 2 * c * mu + c * c)
margin = Q(5, 4) * mu + u * slope
assert slope < 0 and margin > 0
print("Small u lower margin after division by u", float(margin))

# Jensen and the first Airy zero.
a = -A.airy_ai_zero(1)
b = Q(356, 100)
assert a > A(2338) / 1000 and Q(2, 3) ** 3 * 12 * Q(2338, 1000) ** 3 > b**3
v = Q(69, 100)
assert v**3 < u**2 and b * v > 1
coeff = [Q(1), -2 * b, b**2, -Q(25, 2), Q(5, 2) * b]
shift = [
    sum(comb(j, i) * coeff[j] * v ** (j - i) for j in range(i, 5)) for i in range(5)
]
print("Translated polynomial", list(map(float, shift)))
assert min(shift) > 0
print("PASS")

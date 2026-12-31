"""Rational checks of the seven tangents and scalar comparisons. Python standard library."""

from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def atan_bounds(n):
    s = sum(F((-1) ** j, (2 * j + 1) * n ** (2 * j + 1)) for j in range(10))
    return s, s + F(1, 21 * n**21)


a, b = atan_bounds(5)
c, d = atan_bounds(239)
lo, hi = F("3.14159"), F("3.14160")
assert lo < 16 * a - 4 * d < 16 * b - 4 * c < hi


def root(x):
    den = 10**9
    i = isqrt(x.numerator * den**2 // x.denominator)
    return F(i, den), F(i + 1, den)


def tangent(m, y, x):
    # Lower interval endpoint for d(y)+(x-y)d'(y).
    p = lo * x / 4
    for j in range(1, m + 1):
        u, v = root(1 - (j / y) ** 2)
        p -= v + (x - y) * j * j / (y**3 * (u if x > y else v))
    return p


for m in range(1, 8):
    y = F("1.273") if m == 1 else F("2.286") if m == 2 else m + F(".29")
    bound = min(tangent(m, y, F(m)), tangent(m, y, F(m + 1)))
    threshold = F(".38") if m == 1 else F(".41") if m == 2 else F(".42")
    assert bound > threshold
    print(m, "tangent minimum exceeds", float(threshold))
# The two-row inequality at k=4. For higher k divide by k^2.
C = 1 - 4 / hi**2
assert 4 - C - 64 / (lo**2 * (F(5, 2) - C)) > 0
assert (1 - F(".57")) * (1 - F(".57") / 9) < 4 / hi**2
assert (5 - 12 / lo) / 2 > F(".57")
assert 6 * F(".41") / hi > C
# Diameter comparisons, all positive expressions.
B = (5 * hi - 12) ** 2 / 10
assert (hi - 2) ** 2 < (5 * lo - 12) ** 2 / 10
for D, t in [(F(".38"), F(5, 4)), (F(".41"), F(21, 20)), (F(5, 12), F(1))]:
    assert 16 * D**2 / (1 + 1 / t**2) > B
assert lo * root(F(89, 41))[0] - F(8, 3) > root(B)[1]
assert 2 * lo - 4 > root(B)[1]
print("PASS")

# Compare the uniform box coefficient with the proposed ball shift.
from math import factorial


def complement(d):
    return (1 - F(2, d)) * 4 / lo**2 + F(2, d) * 2 / lo


for d in range(2, 128):
    p = F(d, 2)
    j2 = p * (1 + root(1 + p)[1]) ** 2
    if d % 2:
        n = (d + 1) // 2
        gamma4 = F(factorial(2 * n), 4**n * factorial(n)) ** 4 * lo**2
    else:
        gamma4 = F(factorial(d // 2)) ** 4
    assert (complement(d) * j2 / 4) ** d < gamma4, d
assert complement(128) * F(8, 7) * F(9, 8) < 4 / F("2.719") ** 2
print("Ball comparison passed")

"""Rational checks for the effective contour estimates. No spectral data needed."""

from fractions import Fraction as F
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")
# Coefficients of E[c^3+6vTc^2], c=1-v(1-T).
M = [F(comb(2 * j, j), (j + 1) * 4**j) for j in range(4)]


def moment(j, k):
    return sum((-1) ** i * comb(k, i) * M[j + i] for i in range(k + 1))


p = [
    (-1) ** i * comb(3, i) * moment(0, i)
    + (6 * (-1) ** (i - 1) * comb(2, i - 1) * moment(1, i - 1) if i else 0)
    for i in range(4)
]
assert sum(p) == F(35, 64) and p[1] + 2 * p[2] == 0 and p[3] < 0
assert F(314, 100) / 16 * sum(p) > F(107, 1000)
assert F(314, 100) / 16 * (1 + p[1] / 100 + p[3] / 100**3) > F(19, 100)
assert F(4, 15) + F(1, 3 * 10**2) <= F(27, 100)
# Angular bounds
assert F(113, 100) ** 6 > 2
assert F(113, 100) * F(3 + F(6, 7), 2) < F(22, 10)
assert 7 * 432 * F(22, 10) < 6700
assert 7 * 4 * 18 * F(6, 5) < 605 and 7 * 324 * F(21, 10) < 4763
assert (2 * 34 + 81) ** 2 < 2 * 106**2 and 212 + 24 * F(142, 100) < 250
# High modes
q = 7000
assert F(637, q) + F(4763 + 5400, q * q) < F(107, 1000)
# High energies
R = 10**24
assert 14**2 * 10**45 <= R * R
e = F(6700, 10**5) + F(16, R)
for n, k in [(2, 19), (3, F(107, 10))]:
    gap = k / 100 - e - (F(27, 100) + e) / n**2
    assert gap > 0
    print(n, "margin exceeds", float(gap))
print("PASS")

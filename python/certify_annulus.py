"""Exact rational arithmetic for the annular counterexample. No third-party packages."""

from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Run without -O")
a = Q(1, 15)


def log_series(t):
    s = sum(2 * t ** (2 * i + 1) / (2 * i + 1) for i in range(14))
    return s, 2 * abs(t) ** 29 / (29 * (1 - t * t))


l, e = log_series(Q(1, 3))
b, c = log_series(-Q(1, 31))
L = Q("2.7080502011")
assert abs(4 * l + b - L) + 4 * e + c < Q("0.0000000001")


# The alternating series for J_0 and its monotone lower polynomial.
def P(x, n):
    return sum((-x) ** i / factorial(i) ** 2 for i in range(n + 1))


assert P(Q("5.78318") / 4, 9) > 0
# Tail bound for U,W and r times their derivatives.
assert 2 * 2 * 13 * (13 + 4) * Q(4**13, factorial(13) ** 2) < Q(1, 10**8)


def pair(r, x, m):
    u = w = h = Q(0)
    for i in range(13):
        if i:
            h += Q(1, i)
        term = (-x * r * r / 4) ** i / factorial(i) ** 2
        z = (-L if r == a else 0) - h
        u += term * (2 * i if m else 1)
        w += term * (1 + 2 * i * z if m else z)
    assert max(abs(u), abs(w)) < 10
    return u, w


def det(x, m):
    u, w = pair(a, x, m)
    U, W = pair(Q(1), x, m)
    return u * W - w * U


for m, lo, hi in [(0, Q("9.92501"), Q("9.92504")), (1, Q("15.06842"), Q("15.06845"))]:
    dl, dh = det(lo, m), det(hi, m)
    print(m, float(dl), float(dh))
    assert dl * dh < 0 and min(abs(dl), abs(dh)) > Q(1, 1000000)
gap = 12 / (1 - a * a) + (1 - 4 / Q("5.78318")) * Q("9.92501") - Q("15.06845")
assert gap > Q("0.045")
print("Deficit exceeds", gap, "PASS")
assert (Q("15.06845") - 12 / (1 - a * a)) / Q("9.92501") < Q("0.303766")

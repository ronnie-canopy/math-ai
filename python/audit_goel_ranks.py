"""Check the three numerical rows in Goel, Hexagon 2612.09361v1, pp. 8–9.

All comparisons are rational. The analytic Airy zero bound is an input.
"""
from fractions import Fraction as Q
from math import ceil


def floor_cube_scaled(r):
    """Round the positive cube root down to six decimal places."""
    target = r * 10**18
    lo, hi = 0, 1
    while hi**3 <= target:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**3 <= target:
            lo = mid
        else:
            hi = mid
    return Q(lo, 10**6)


def exp_upper(x):
    """Upper bound for exp(-x) by a reciprocal Taylor polynomial."""
    total = Q(1)
    for i in range(40, 0, -1):
        total = 1 + total*x/i
    return Q(ceil(10**12/total), 10**12)


def check(a, b, factor, finite_units, tail_units, h_bound, product_bound):
    a, b = Q(a), Q(b)
    finite = 0
    for j in range(1, 13):
        u = Q('3.14159') * 3 * (j - Q(1, 4)) / 2
        x = floor_cube_scaled(a*a*u*u/2)
        finite += exp_upper(x*(1 + 5/(48*u*u) - 5/(36*u**4)))
    tail = exp_upper(x) * 3 * Q(47, 4)/(2*x) * (1 + 1/(2*x))
    assert finite*10**12 == finite_units
    assert ceil(tail*10**12) == tail_units
    h = Q('2.50664')*a*exp_upper(a*a/24)*(finite + Q(tail_units, 10**12))
    assert h < Q(h_bound)
    assert factor*h < Q(product_bound) < 1
    assert a*b < Q('2.71828')
    print(f"a = {a}, H < {h_bound}, product < {product_bound}, ab = {a*b}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    e = Q('2.71829')
    check('1.4894', '1.825', e, 108072993467, 356726, '.367859', '.99995')
    check('1.6882', '1.610', 2*e/Q('1.73205'), 84771370130, 88311, '.318562', '.99991')
    check('1.9100', '1.423', e**2/2, 65778085615, 19967, '.270516', '.99944')

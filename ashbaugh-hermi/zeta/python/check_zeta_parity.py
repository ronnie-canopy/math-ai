"""Exact parity checks. Append 600 for an offset-four diagnostic."""

import sys
from fractions import Fraction as F
from math import isqrt

from check_zeta_congruence import constants


def valuation(x):
    assert x and x.denominator % 3
    k = 0
    n = x.numerator
    while n % 3 == 0:
        k += 1
        n //= 3
    return k


def test(limit):
    prev = Eprev = F(1)
    for m, (d, E) in enumerate(constants(limit), 1):
        r, i = divmod(m, 3)
        v = 2 * r + [0, 1, 2][i]
        assert valuation(E - Eprev) == v
        if not i:
            y = (E + 2) / 3 ** (2 * r + 1)
            assert (
                valuation(E + 2) == 2 * r + 1 and (y.numerator - y.denominator) % 3 == 0
            )
        g = m * (1 + prev / d)
        b = 6 * g - 4
        c = ((24 + 18 * m) * g - 9 * m * (m + 4)) / 5
        z = b * b - 4 * c
        if b < 0 or c < 0:
            assert z < 0 or any(
                isqrt(t) ** 2 != t for t in (z.numerator, z.denominator)
            ), m
        prev, Eprev = d, E
    print(
        "Exact differences and positive rational root exclusions through",
        limit,
        flush=True,
    )


def offset_four(n):
    """Column zero at offset 4 up to order n, from the power series in check_zeta_phase_claude.py."""
    from check_zeta_phase_claude import N, Q, columns, mp, real

    assert n == N                 # both programs read the order from the command line
    mp.mp.dps = 50
    column = columns(Q(4))[0]
    pi = mp.pi
    b = mp.mpf(27) / 2
    goal = -120 * pi**3 + 980 * pi / 3
    for j in (n // 4 * 2, n // 2 * 2):
        amp = 3 * mp.sqrt(2) / 4 * pi ** (2 - b) * (9 * pi**2 / 8) ** mp.mpf("3.5")
        amp *= mp.gamma(j + 9) * pi ** (-j) / mp.gamma(b)
        actual = real(column[j]) / amp * (-1) ** (1 + j // 2)
        print("offset 4", j, float(actual), "limit", float(goal))
        assert abs(actual / goal - 1) < mp.mpf(".01")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    test(200)
    if len(sys.argv) > 1:
        offset_four(int(sys.argv[1]))

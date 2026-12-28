"""Rational checks of scalar majorants and finite diagnostics for the full rows."""

from fractions import Fraction as F
from math import factorial

from check_zeta_whole import Q, logzeros, rows


def scalar():
    x = F(1, 50)
    t = F(1, 1000)
    k = 20000
    # Sum of the nonlinear derivative-free terms in the scaled equation.
    geom = 4 * t * (1 + x) ** 6 / (1 - 2 * t * (1 + x))
    rhs = (
        2 * x * x
        + 2 * ((1 + x) ** 5 - 1 - 5 * x)
        + geom
        + (1 + x) * x / 2
        + 3 * x * x / 4
    )
    assert rhs / 2 < x
    print("Schwarzian majorant at .02", float(rhs / 2))
    radial = 16 * x + 32 * (1 + x) / k
    angular = (
        6 * (F(96, 3) * F(10, k) + F(96**2, 10 * k) / (1 - F(96, k))) / (1 - F(10, k))
    )
    gamma = 96 * F(8, k) / (1 - F(8, k))
    assert radial + angular + gamma < 1
    print("Log weight per order", float(radial), float(angular), float(gamma))


def replay(n):
    U = logzeros(n)
    for l, u in enumerate(U[1:], 1):
        total = Q(0)
        for j, v in enumerate(u):
            if v:
                assert (l + 1 - j) % 3 == 0 and j <= l + 1
                total += (j + 1) * abs(v) / l ** (2 * ((l + 1 - j) // 3))
        assert total <= Q(1000**l, 50)
    for a in (Q(1, 2), Q(1), Q(4)):
        for l, row in enumerate(rows(n, a, U), 1):
            norm = sum(abs(v) * factorial(i) for i, v in enumerate(row))
            if l >= int(a):
                assert norm <= (180000**l) * factorial(l)
        print(
            "Row",
            n,
            "offset",
            a,
            "absolute factorial-weighted root",
            float(norm / factorial(n)) ** (1 / n),
        )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    scalar()
    replay(24)

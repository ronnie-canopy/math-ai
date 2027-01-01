"""Finite checks for notes/weyl-singular.md.

Use exact Fourier coefficients at the first four actual frequencies, without
sampling their rapidly oscillating product. Check the two-cell contact window,
the numerical lower bound and the polynomial sampling estimate. The infinite
singularity argument and weak convergence are analytical.
"""

from fractions import Fraction as F
from math import isqrt


def moments():
    coeff = {0: F(1)}
    modes = []
    N = 20000
    for j in range(1, 5):
        a = F(1, 2 * (1 + isqrt(j - 1)))
        assert N > 4 * sum(k for k, _ in modes)
        modes.append((N, a))
        new = {}
        for k, w in coeff.items():
            for h, v in [(-N, a / 2), (0, 1), (N, a / 2)]:
                assert k + h not in new
                new[k + h] = w * v
        coeff = new
        if j < 4:
            N = N**32
    assert coeff[0] == 1 and len(coeff) == 81
    assert all(k % 20000 == 0 for k in coeff)
    for k, a in modes:
        assert coeff[k] == a / 2 and 2 * k not in coeff
        for h, b in modes:
            if k != h:
                assert (coeff[k + h] + coeff[k - h]) / 2 == a * b / 4
    print("Exact Fourier moments and mixed moments passed")


def constants():
    d = F(4, 25)
    left, right = [1 - d + 2 * d * F(j, 20000) for j in (4999, 5001)]
    assert (left, right) == (F(92, 100) - F(16, 10**6), F(92, 100) + F(16, 10**6))
    assert 2 * (right - left) / (9 * right**4) > F(3, 1000) ** 2
    # n <= 5L, (n+1) <= 6L, length = 2d. Markov + Legendre.
    C = 2 * 25 * 36 / (2 * d * d)
    assert (2 * d) ** 2 * C < 10000
    assert (2 * d) ** 4 * 55 < 1  # (2d)^(4L) beats exp(2L)
    print(
        "Mass on contact interval", right - left, "sampling constant", (2 * d) ** 2 * C
    )


def main():
    moments()
    constants()
    print("ALL PASS")


if __name__ == "__main__":
    main()

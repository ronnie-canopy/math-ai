"""Checks for notes/weyl-local.md.

Check adjacent ternary cells across carries with exact integer weights.
Stress the localized polynomial bound with a peak in a light cell and
with random polynomials. Samples illustrate the estimate only. The analytic
argument uses the interval certificate from check_weyl_barrier.py.
"""

import itertools
import math

import numpy as np


def cells():
    # Multiplying every weight at a level by the same integer preserves ratios.
    weights = [1]
    for j in range(10):
        m = 98 if j % 2 else 8
        weights = [w * v for w in weights for v in (1, m, 1)]
        assert all(max(a, b) <= 98 * min(a, b) for a, b in itertools.pairwise(weights))
        assert len(weights) == 3 ** (j + 1)
    assert max(weights) > 10**10 * min(weights)
    for p in (0.1, 0.01, 0.001):
        exponent = -(
            2 * p * math.log(p) + (1 - 2 * p) * math.log(1 - 2 * p)
        ) / math.log(3)
        print("Outer probability and dimension", p, exponent)
        assert 0 < exponent < 1


def binary_boundaries():
    # An asymmetric split with non-comparable consecutive cells.
    # Cell mass is its integer weight divided by 4**level.
    level = 16
    weights = [3 ** i.bit_count() for i in range(2**level)]
    assert weights[2**15 - 1] == 3**14 * weights[2**15]
    bad = set()
    for j in range(10, level + 1):
        length = 2**j
        edge = {
            i
            for i in range(2**level)
            if min(2 * (i % length) + 1, 2 * length - 2 * (i % length) - 1) ** 2
            < 4 * length
        }
        assert (
            sum(weights[i] for i in edge) * 4 ** (j // 2)
            <= 2 * 3 ** (j // 2) * 4**level
        )
        bad.update(edge)
    print(
        "Mass avoiding the tested ancestor boundaries",
        1 - sum(weights[i] for i in bad) / 4**level,
    )


def localization():
    # Test in the coordinate u=cos(theta) on [-1,1].
    rng = np.random.default_rng(143)
    theta = np.linspace(0, np.pi, 50001)
    u = np.cos(theta)
    n, k = 48, 6
    worst = 0.0
    for j in range(6):
        x = (-0.7, 0.0, 0.63)[j % 3]
        if j < 3:
            coeff = np.cos(np.arange(n + 1) * math.acos(x + 0.08))
        else:
            coeff = rng.standard_normal(n + 1) + 1j * rng.standard_normal(n + 1)
        p = np.polynomial.chebyshev.chebval(u, coeff)
        i = np.argmax(abs(p) / (1 + n * abs(u - x)) ** k)
        y = u[i]
        assert abs(y) < 0.9
        dist = theta - theta[i]
        taper = (np.sinc(n * dist / (2 * np.pi)) / np.sinc(dist / (2 * np.pi))) ** (
            2 * k
        )
        assert np.max(abs(p) / (abs(p[i]) * (1 + n * abs(u - y)) ** k)) < 1 + 1e-10
        assert np.max(abs(p) * taper) < (1 + np.pi) ** k * abs(p[i])
        nearby = abs(dist) <= 0.05 / n
        worst = max(worst, float(np.max(abs(p[nearby] - p[i])) / abs(p[i])))
    assert worst < 0.5
    print("Sample relative variation on the small arc", worst)


def main():
    cells()
    binary_boundaries()
    localization()
    print("ALL PASS")


if __name__ == "__main__":
    main()

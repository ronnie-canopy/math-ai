"""Check the two spectral bands in notes/weyl-band.md.

Bound the two exponential margins by rational arithmetic. Test the contour
formula on the growing rays including the endpoints, then test the relative
Gram estimate with the atomic check from #138 using a wider set of nodes.
"""

from fractions import Fraction as F
from math import factorial
from unittest.mock import patch

import check_weyl_cantor as cantor
import mpmath as mp
import numpy as np


def margins():
    # ell > .0214 and u < .00628. Square to remove radicals.
    v = F(866025, 10**6)
    V = v + F(1, 10**6)
    assert v * v < F(3, 4) < V * V
    R, d = F(1, 10), F(1, 25)
    ell = F(214, 10000)
    u = F(628, 100000)
    assert ell**2 * ((2 * V + R) ** 2 + d**2) * ((2 + R) ** 2 + d**2) < (
        R**2 - d**2
    ) * ((1 - R) ** 2 - d**2)
    assert d**2 * (1 + 3 * d**2) < (8 * v * (1 - d) * u) ** 2
    rate = F(179, 1000)

    def partial(x):
        return sum(x**k / factorial(k) for k in range(36))

    x = (1 - 2 * R) * v / rate
    y = (1 + d) * V / rate
    assert partial(x) * ell > 1
    assert u * (partial(y) + y**36 / factorial(36) / (1 - y / 37)) < 1
    print(
        "certified margins", float(x) + np.log(float(ell)), -float(y) - np.log(float(u))
    )


def contour():
    # Fourier trapezoidal rule on each contour, degree 8 per band.
    rays = np.exp(1j * np.array([1, -1]) * np.pi / 6)
    n = 8
    centers = (
        rays[:, None] * (1 + 0.04 * np.cos(np.pi * (np.arange(n) + 0.5) / n))
    ).ravel()

    def product(z):
        return np.prod(
            (z[..., None] - centers) / (z[..., None] + centers.conj()), axis=-1
        )

    w = (rays[:, None] * np.linspace(0.96, 1.04, 33)).ravel()
    t = 0.1 * np.exp(2j * np.pi * np.arange(512) / 512)
    z = rays[:, None] + t
    assert np.min(abs(product(z))) > 0.0214**n
    assert np.max(abs(product(w))) < 2 * 0.00628**n
    L = 45
    for rotation in [-1, np.exp(2j * np.pi / 3), np.exp(-2j * np.pi / 3)]:
        for s in [0, L / 2, L]:

            def phi(a, rotation=rotation, s=s):
                return np.exp((rotation * s - L) * a)

            def evaluate(a):
                return np.mean(
                    t
                    * phi(z)
                    * (1 - product(a)[:, None, None] / product(z))
                    / (z - a[:, None, None]),
                    axis=2,
                ).sum(axis=1)

            error = max(abs((evaluate(w) - phi(w)) * np.exp(L * w)))
            print("weighted interpolation error", error)
            assert error < 0.01


def main():
    margins()
    contour()
    with (
        mp.workdps(145),
        patch.object(
            cantor,
            "centers",
            lambda depth: [mp.mpf(x) for x in [".96", ".983", "1.014", "1.04"]],
        ),
    ):
        gram, coeff = cantor.compare(2, (-1, 1), 64)
        assert max(gram, coeff) < mp.mpf("1e-14")
    print("ALL PASS")


if __name__ == "__main__":
    main()

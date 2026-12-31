"""Numerical checks only. Compare Bessel shifts, a circle integral and its limiting profile."""

import numpy as np
from scipy.special import jn_zeros, beta
from scipy.integrate import quad
from scipy.special import roots_legendre
from check_alexa import second


def direct(R, n, t):
    total = 0.0
    for m in range(int(R) + 1):
        for k in jn_zeros(m, int(R) + 1):
            if k >= R:
                break
            x = k * k
            total -= (1 + (m > 0)) * second(k, m, n) * (R * R - x) ** (1 + t)
            if 2 * m == n:
                total += (1 + t) * x * x * (R * R - x) ** t
    return total / R ** (5 + 2 * t)


def circle(R, n, t):
    # Modes beyond cutoff have no poles in either layer, so integrate a finite sum.
    M = int(R) + n + 3
    X, W = roots_legendre(400)
    theta = np.pi * ((1 + X) / 2) ** 4
    v = np.exp(1j * theta)
    u = R * R * v
    j = np.arange(-M, M + 1)
    F = np.zeros((M + n + 1, len(X)), complex)
    a = 0
    for m in range(M + n + int(R) + 45, -1, -1):
        a = u / (2 * (m + 1) - a)
        if m < len(F):
            F[m] = m - a

    def diff(q):
        return ((F[abs(j + q)] - F[abs(j)]) ** 2).sum(axis=0)

    val = (diff(n) - diff(1)) * (1 - v) ** (1 + t) * v
    return np.dot(W, 2 * ((1 + X) / 2) ** 3 * val.real) / (8 * R)


def profile(a, t):
    # Integrate first in s after shifting s by a times the mixture parameter.
    p = 1 + t

    def integrand(b):
        c = max(0, 1 - a * a * b * (1 - b))
        return np.sqrt(b * (1 - b)) * (
            4 * beta(1.5, p + 1) * c ** (p + 1.5)
            + (1 - 2 * b) ** 2 * a * a * beta(0.5, p + 1) * c ** (p + 0.5)
        )

    return 2 / np.pi * quad(integrand, 0, 1, epsabs=1e-12)[0]


if __name__ == "__main__":
    for t in (0.0, 0.3372316):
        assert abs(profile(0, t) - beta(1.5, t + 2)) < 1e-12
        for n in [2, 3, 4, 7, 16, 27]:
            d = direct(13.31, n, t)
            c = circle(13.31, n, t)
            print(n, d, c)
            assert abs(d - c) < 1e-8
        for R in [20.2, 50.2, 100.2, 200.2]:
            for n in [2, 3, 4, int(0.5 * R), int(R), int(1.9 * R)]:
                d = direct(R, n, t) if n <= 4 else circle(R, n, t)
                limit = -(n * n * profile(n / R, t) - profile(1 / R, t)) / 8
                print(R, n, "ratio", round(d / limit, 6))

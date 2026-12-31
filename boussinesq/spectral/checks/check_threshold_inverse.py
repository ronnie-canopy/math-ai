"""Tests for notes/threshold-inverse.md on unequal tails and exact half-lines."""

from functools import lru_cache

import mpmath as mp
import numpy as np
from check_slow_density import endpoint
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import beta

LEFT, RIGHT = (0.45, 0.75), (0.65, 1.4)


def moment(side, k):
    a, c = side
    return c ** (k + 1) / 4 * beta((k + 1) / 4, (2 - a - k) / 4)


def jets(side, energy, cut):
    a, c = side

    def weight(s):
        return np.exp(s - (3 - a) / 4 * np.logaddexp(0.0, 4 * (s - np.log(c))))

    scale = brentq(lambda s: np.log(energy * weight(s)) + 2 * s, 0.0, 100.0)
    return endpoint(scale, 0, 1j, cut, profile=weight) * np.exp(
        -scale * np.array([1, 2])
    )


def q(t):
    a, c = LEFT if t < 0 else RIGHT
    return (1 + (t / c) ** 4) ** ((a - 3) / 4)


def transfer(t, energy):
    def equation(s, y):
        u, v, w = y.reshape(3, 3)
        return np.array([v, w, -1j * energy * q(s) * u]).ravel()

    sol = solve_ivp(
        equation,
        (0.0, t),
        np.eye(3, dtype=complex).ravel(),
        method="DOP853",
        rtol=1e-13,
        atol=2e-16,
    )
    assert sol.success
    return sol.y[:, -1].reshape(3, 3)


def kernel(points, energy, cut):
    r, z = jets(LEFT, energy, cut)
    s, u = jets(RIGHT, energy, cut)
    # Evaluate the small real part by flux to avoid pole cancellation.
    b = abs(r + s.conjugate()) ** 2 / 2 - 1j * (z + u + r * s).imag
    phi = np.array([transfer(t, energy) for t in points])
    left = phi[:, 0] @ np.conj([1, -r, z])
    right = np.conj(phi[:, 0] @ [1, s, u])
    green = (1j / b) * np.outer(left, right)
    for i, j in zip(*np.tril_indices(len(points), -1)):
        green[i, j] -= 1j * (phi[i] @ np.linalg.inv(phi[j]))[0, 2]
    factor = np.cbrt([q(t) for t in points])
    return np.outer(factor, factor) * (green - green.conj().T) / (2j * np.pi)


def asymmetric():
    center = (moment(RIGHT, 1) - moment(LEFT, 1)) / (moment(RIGHT, 0) + moment(LEFT, 0))
    points = np.array([-1.0, 0.0, center, center + 2])
    f = np.cbrt([q(t) for t in points]) * (points - center)
    target = np.outer(f, f) / (2 * np.pi)
    print("center", center, "target at origin", target[1, 1])
    for energy in [1e-2, 1e-4, 1e-6]:
        result = kernel(points, energy, 1e5)
        error = np.max(abs(result - target))
        drift = np.max(abs(result - kernel(points, energy, 2000)))
        print(energy, error, drift, result[2, 2].real)
        assert drift < 1e-8
        assert error < 2 * energy**0.5
        assert 0 < result[2, 2].real < 4 * energy
    assert target[0, 3] < 0


@mp.workdps(85)
def inverse(exponent):
    a = 1 / mp.mpf(exponent)
    c = mp.mpf("1.2")

    @lru_cache(None)
    def sample(n):
        x = c * mp.power(2, -n) / a**3

        def g(j):
            return mp.meijerg([[], []], [[j, exponent, 2 * exponent], []], x)

        return 3 - a * g(1) / g(0)

    def filtered(n):
        total, b = mp.mpf(0), mp.mpf(1)
        for k in range(n + 1):
            total += b * sample(n - k)
            b *= -2 / (mp.power(2, k + 1) - 1)
        return total

    n = 48
    value = filtered(n)
    estimate = mp.log(filtered(n - 1) / value, 2)
    amplitude = value * mp.power(2, n * exponent)
    product = mp.fprod(
        1 - mp.power(2, exponent - j) for j in range(150) if j != exponent
    )
    if exponent == int(exponent):
        factor = (-1) ** exponent * mp.log(2) / mp.factorial(exponent)
    else:
        factor = mp.gamma(-exponent)
    expected = product * factor * (c / a**3) ** exponent / mp.gamma(2 * exponent)
    print(exponent, float(estimate), float(amplitude), float(amplitude / expected - 1))
    assert abs(estimate - exponent) < 1e-9
    assert abs(amplitude / expected - 1) < 1e-9


if __name__ == "__main__":
    asymmetric()
    for order in (1.5, 2, 3.25):
        inverse(order)

"""Independent quadrature diagnostics for the d=3, k=6 cone test."""

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
from scipy.special import spherical_jn

t, z1, rho = 0.0438, 110.36, 37.768
mu = (36 * np.pi**2) ** (2 / 3)
radius = (3 / (4 * np.pi)) ** (1 / 3)
s0, h = 0.574, 0.4
alpha = np.arccos(s0)


def heat():
    x = np.arange(0.5, 40.5, 0.5)
    ball = 0.0
    for m in range(40):
        v = spherical_jn(m, x)
        for i in np.where(v[1:] * v[:-1] < 0)[0]:
            k = brentq(lambda u: spherical_jn(m, u), x[i], x[i + 1])
            ball += (2 * m + 1) * np.exp(-t * (k / radius) ** 2)

    def raw(z):
        return max(0, z - rho) ** 2 + 5 * max(0, z - mu) ** 2

    def f(z):
        return (
            t**3
            / 2
            * np.exp(-t * z)
            * (raw(z) if z < z1 else raw(z1) * (z / z1) ** 3.5)
        )

    domain = sum(
        quad(f, l, r, epsabs=1e-13)[0] for l, r in [(rho, mu), (mu, z1), (z1, np.inf)]
    )
    print("domain, ball, excess", domain, ball, domain - ball)
    assert domain > ball


def weight(u):
    return ((np.cos(u) - s0) * (np.cos(u) + h)) ** 2 * np.sin(u) ** 4


mass = quad(weight, 0, alpha)[0]
lam = quad(lambda u: (2 * np.cos(u) + h - s0) ** 2 * np.sin(u) ** 6, 0, alpha)[0] / mass


def slack(psi):
    # A coordinate on S^4 has density 3(1-v^2)/4.
    def integrand(u):
        v = np.clip((s0 - np.cos(u) * np.cos(psi)) / (np.sin(u) * np.sin(psi)), -1, 1)
        return weight(u) * (1 - v) ** 2 * (2 + v) / 4

    kap = (
        1
        if psi == 0
        else quad(integrand, 0, alpha, points=[abs(alpha - psi)], epsabs=1e-14)[0]
        / mass
    )
    return 0.009119 + 1.092669 * np.cos(psi) ** 2 - kap


def cone():
    grid = np.linspace(0, np.pi / 2, 501)
    values = [slack(x) for x in grid]
    mins = [
        minimize_scalar(slack, bounds=(grid[i - 1], grid[i + 1]), method="bounded").fun
        for i in range(1, len(grid) - 1)
        if values[i] <= min(values[i - 1], values[i + 1])
    ]
    lower = (np.pi / radius) ** 2 * (0.009119 + 1.092669 / 6) ** (-2 / 3)
    upper = rho + (mu - rho) * lam / 6
    print("Lambda, minimum slack estimate", lam, min(values + mins))
    print("energy lower, upper, gap", lower, upper, lower - upper)
    assert min(values + mins) > 0 and lower > upper


if __name__ == "__main__":
    heat()
    cone()

"""Tests for notes/sharp-stability.md.

1. The covariance comparison behind the split into a slower loop, for finite cycles.
2. The bound J <= N^(beta p) for Gaussian inputs, in closed form.
3. The log deficit divided by (beta - 1) times the squared distance, for Gaussian and for other traps in dimension one.
Floating point. Not a proof.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
from scipy.optimize import minimize_scalar

if not __debug__:
    raise SystemExit("Assertions required")


def beta_of(u):
    return u / np.tanh(u)


def split(u):
    """Slower loop with parameter u/2. Returns beta, beta', a, q, p, R."""
    b, b1 = beta_of(u), beta_of(u / 2)
    kappa = (u**2 / 4 + np.pi**2) / (u**2 + np.pi**2)
    a = kappa * b1 / b
    q = (1 - kappa) / (1 - a)
    p, r = 1 / q, b / (q * b1)
    assert abs(r - 1 - (p - 1) / a) < 1e-9 * r
    return b, b1, a, q, p, r


def covariance():
    for u in (0.05, 0.5, 2, 8, 40):
        for m in (3, 8, 65, 1024):
            big, small = (np.fft.fft(np.cosh(w * (1 - 2 * np.arange(m) / m)) / np.cosh(w)).real for w in (u, u / 2))
            s = np.sin(np.pi / m)**2
            kappa = (np.sinh(u / 2 / m)**2 + s) / (np.sinh(u / m)**2 + s)
            a = kappa * big[0] / small[0]
            rest = big - a * small
            assert rest.min() > -1e-9 * big[0]
            assert rest.max() <= rest[0] * (1 + 1e-9)
            assert abs(rest[0] - (1 - kappa) * big[0]) < 1e-9 * big[0]
            assert rest[0] / (1 - a) >= 1 - 1e-9
    return "covariance comparison holds for 20 finite cycles"


def loop(u, v):
    """log J for the density ratio of N(0, v) to N(0, 1)."""
    w = u / np.sqrt(v)
    return u - w + np.log1p(-np.exp(-2 * u)) - np.log1p(-np.exp(-2 * w)) - beta_of(u) / 2 * np.log(v)


def gaussian():
    ratios = []
    for u in np.geomspace(0.02, 60, 40):
        b, _, a, q, p, r = split(u)
        for v in np.r_[np.geomspace(1e-3, 0.98, 25), np.geomspace(1.02, 1e3, 25)]:
            c = q * (1 / v - 1)
            d = 1 + c * (1 - a)
            log_n = -q / 2 * np.log(v) - np.log(d) / 2 - np.log1p(r * c * a / d) / (2 * r)
            assert loop(u, v) <= b * p * log_n + 1e-9 <= 1e-9
            dist = 2 - 2 * np.sqrt(2 * np.sqrt(v) / (1 + v))
            ratios.append(-loop(u, v) / ((b - 1) * dist))
    return f"J <= N^(beta p) for 2000 Gaussian inputs, log deficit / ((beta-1) distance^2) at least {min(ratios):.4f}"


def trap(item):
    """W(x) = x^4 etc. with t = 1, so e^{-W/beta} is the reference density."""
    name, u = item
    W = {"quartic": lambda x: x**4 + 0 * x, "modulus": lambda x: 4 * abs(x), "double well": lambda x: 3 * (x**2 - 3)**2,
         "tilted": lambda x: x**2 + 2 * np.sin(2 * x)}[name]
    b = beta_of(u)
    half = 1.0
    while W(half) / b < 45 or W(-half) / b < 45:
        half *= 1.1
    x, h = np.linspace(-half, half, 12001, retstep=True)
    lam = eigvalsh_tridiagonal(2 / h**2 + W(x), np.full(len(x) - 1, -1 / h**2), select="i", select_range=(0, 120))
    assert lam[-1] - lam[0] > 30
    log_trace = -lam[0] + np.log(np.exp(-(lam - lam[0])).sum())
    weight = np.exp(-W(x) / b)
    mass = weight.sum() * h
    log_c = b / 2 * np.log(u**2 / (np.pi * b)) - u - np.log1p(-np.exp(-2 * u))
    gap = log_c + b * np.log(mass) - log_trace
    var = 1 / np.tanh(u) / (2 * u)

    def overlap(c):
        return -np.sqrt(weight / mass * np.exp(-(x - c)**2 / (2 * var)) / np.sqrt(2 * np.pi * var)).sum() * h
    best = min(minimize_scalar(overlap, bounds=(c - 1, c + 1), method="bounded").fun for c in np.arange(-3, 3.5, 0.5))
    dist = 2 + 2 * best
    assert gap > 0
    return f"  {name:12} beta {b:8.3f}: log deficit {gap:10.4f}, squared distance {dist:.4f}, ratio {gap / ((b - 1) * dist):.3f}"


if __name__ == "__main__":
    print(covariance())
    print(gaussian())
    print("other traps in dimension one, t = 1")
    with ProcessPoolExecutor(6) as pool:
        for line in pool.map(trap, [(n, u) for n in ("quartic", "modulus", "double well", "tilted")
                                    for u in (0.3, 1, 4, 20)]):
            print(line)
    print("PASS")

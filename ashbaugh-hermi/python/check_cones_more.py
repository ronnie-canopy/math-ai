"""Floating-point check of the table rows of certify_cones_more.py with separate code. Needs numpy and scipy.
Quadrature in s for Lambda and kappa, SciPy Bessel zeros for the ball trace, and numerical integration of the
piecewise lower bound for the second Riesz mean. Nothing is imported from the certificate."""
from math import comb, gamma, pi

import numpy as np
from scipy.integrate import quad
from scipy.special import betainc, jv

ROWS = [(5, 53, 79.232, .02909, 178.27, .33282, -.25806, .003306, 1.081914),
        (6, 200, 109.895, .02429, 222.12, .20957, -.18482, .001047, 1.062240),
        (7, 851, 148.317, .02069, 273.59, .11696, -.10843, 2.919e-4, 1.047207),
        (8, 3974, 188.425, .01795, 331.25, .06062, -.05781, 6.451e-5, 1.034608),
        (9, 20022, 242.834, .01581, 395.16, .02997, -.02904, 1.182e-5, 1.028056),
        (10, 107845, 294.578, .01410, 465.30, .01397, -.01363, 2.431e-6, 1.022423)]
X, W = np.polynomial.legendre.leggauss(400)


def zeros(nu, top):
    x = np.arange(nu * .999, top + .3, .3)
    f = jv(nu, x)
    i = np.where(f[:-1] * f[1:] < 0)[0]
    lo, hi, s = x[i], x[i + 1], f[i]
    for _ in range(50):
        m = (lo + hi) / 2
        same = jv(nu, m) * s > 0
        lo, hi = np.where(same, m, lo), np.where(same, hi, m)
    return lo


for d, k, r, t, z1, s0, h, a, c in ROWS:
    p, mu = d / 2, 4 * pi * (gamma(1 + d / 2) * k) ** (2 / d)
    r2 = gamma(1 + p) ** (2 / d) / pi
    top = (60 / t * r2) ** .5
    c0 = zeros(p - 1, 12)[0] ** 2 / r2
    # A. t rounded in the table, so scan nearby times and keep the largest difference of the traces
    levels = [(comb(d + l - 1, l) - (comb(d + l - 3, l - 2) if l > 1 else 0), zeros(l + p - 1, top) ** 2 / r2)
              for l in range(int(top))]
    best = -9
    for u in t * np.linspace(.9985, 1.0015, 31):
        ball = sum(m * np.exp(-u * x).sum() for m, x in levels)
        level = ((z1 - r) ** 2 + (k - 1) * (z1 - mu) ** 2) / z1 ** (2 + p)

        def low(z):
            return (z - r) ** 2 + (k - 1) * max(z - mu, 0) ** 2 if z < z1 else level * z ** (2 + p)

        def f(z):
            return low(z) * np.exp(-u * (z - mu))
        cuts = [r, mu, z1, z1 + 15 / u, z1 + 80 / u]
        omega = u ** 3 / 2 * np.exp(-u * mu) * sum(quad(f, x, y, epsabs=0, epsrel=1e-12, limit=200)[0]
                                                   for x, y in zip(cuts, cuts[1:]))
        best = max(best, omega / ball - 1)
    # B. Lambda and kappa
    s1 = min(1 - 1e-12, s0 + 11 / k ** .5)
    s = s0 + (s1 - s0) * (X + 1) / 2
    w = W * np.exp((k - 3) / 2 * (np.log1p(-s * s) - np.log1p(-s0 * s0)))
    g = (s - s0) * (s + h)
    G = (g * g * w).sum()
    lam = ((2 * s + h - s0) ** 2 * (1 - s * s) * w).sum() / G
    psi = np.linspace(1e-3, pi / 2, 3001)[:, None]
    q = np.clip((s0 - s * np.cos(psi)) / (np.sqrt(1 - s * s) * np.sin(psi)), -1, 1)
    b = betainc((k - 2) / 2, .5, 1 - q * q) / 2
    kap = (np.where(q < 0, 1 - b, b) * g * g * w).sum(1) / G
    slack = ((a + c * np.cos(psi[:, 0]) ** 2 - kap) * k).min()
    # C. conclusion
    left, right = r + (mu - r) * lam / k, c0 * (a + c / k) ** (-2 / d)
    print(f"d={d} k={k}: trace excess {best:.2e}  Lambda {lam:.2f}  smallest k*(majorant - kappa) {slack:.5f}  {left:.3f} < {right:.3f}")
    assert best > 0 and slack > 0 and left < right
print("PASS")

"""Floating-point check. Direct finite angular and radial sums vs Gaussian expansion."""

from math import cosh, log, pi, sqrt, tanh

import numpy as np
import sympy as sp
from scipy.optimize import brentq
from scipy.special import ai_zeros, gammaln, jv, logsumexp

Y, R, Z = sp.symbols("y r Z", positive=True)
q = R / Y
phase1 = sp.atanh(q) / R - Y
amp = (
    -2 * sp.log(Y) - sp.Rational(3, 2) * sp.log(1 - q * q) - Z * Y ** sp.Rational(4, 3)
)
derivs = sp.lambdify(
    (Y, R, Z),
    [
        -sp.diff(phase1, Y),
        sp.diff(phase1, Y, 2),
        sp.diff(phase1, Y, 3),
        sp.diff(amp, Y),
        sp.diff(amp, Y, 2),
    ],
    "numpy",
)
alpha = -ai_zeros(40)[0]


def model(d, t):
    r = sqrt(6 * t / d)
    u = brentq(lambda v: v * tanh(v) - r * r, 0, 4)
    y = u / r
    q = tanh(u)
    z = alpha * (12 * t) ** (1 / 3)
    k, p3, p4, a1, a2 = derivs(y, r, z)
    weights = np.exp(-(z - z[0]) * y ** (4 / 3))
    f = log(y) + (1 - y * y) / 2 - (1 - u / q - 0.5 * log(1 - q * q))
    h = (
        d * f
        + log(
            sqrt(48 * t)
            * sqrt(2 * pi / k)
            * y ** (-2)
            * (1 - q * q) ** (-1.5)
            * weights.sum()
        )
        - z[0] * y ** (4 / 3)
    )
    corr = (
        -11 / 12
        - 13 / 3 * q * q / (1 - q * q)
        - 0.8 * z * z * y ** (2 / 3)
        + (a1 * a1 + a2) / (2 * k)
        + p3 * a1 / (2 * k * k)
        + p4 / (8 * k * k)
        + 5 * p3**2 / (24 * k**3)
    )
    return (
        h,
        h + weights @ corr / weights.sum() / d,
        u / tanh(u) - 1 + 0.5 * log(u / tanh(u) / cosh(u) ** 2),
    )


def direct(d, t):
    p = d / 2
    r = sqrt(6 * t / d)
    nu = np.arange(p - 1, 4 * p / r + 10)
    ell = nu - p + 1
    mult = np.log(2 * nu) + gammaln(ell + d - 2) - gammaln(d - 1) - gammaln(ell + 1)
    logs = []
    for j, ak in enumerate(alpha[:5]):
        h = ak * (nu / 2) ** (1 / 3)
        center = nu + h + 0.3 * h * h / nu
        lo, hi = center - 0.1 * nu ** (1 / 3), center + 0.1 * nu ** (1 / 3)
        sign = (-1) ** j
        assert np.all(sign * jv(nu, lo) > 0) and np.all(sign * jv(nu, hi) < 0)
        for _ in range(36):
            mid = (lo + hi) / 2
            mask = sign * jv(nu, mid) > 0
            lo = np.where(mask, mid, lo)
            hi = np.where(mask, hi, mid)
        logs.append(logsumexp(mult - 12 * t / d**2 * ((lo + hi) / 2) ** 2))
    return gammaln(p + 1) + p * log(48 * t / d**2) + logsumexp(logs)


if __name__ == "__main__":
    for d in [128, 512, 2048]:
        for t in [log(d), sqrt(d), d / 3]:
            h, c, rate = model(d, t)
            h2, c2, _ = model(d + 1, t)
            x = direct(d, t)
            delta = direct(d + 1, t) - x
            print(
                f"{d=} {t=:.4f} gap {delta:.7g} rate {rate:.7g} approx {c2 - c:.7g} log errors {x - h:.5g} {x - c:.5g}",
                flush=True,
            )
            assert delta > 0 and rate > 0

"""Floating-point test of the four-term expansion of the best heat shift c_d.

c_d is the minimum over t of -log T(t)/(d t), where T is the normalized heat
trace of the ball of volume one. The trace is summed over Bessel zeros from
Olver's uniform expansion (DLMF 10.21.41-43). This is not a certificate.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import ai_zeros, gammaln, jn_zeros

AIRY = -ai_zeros(12)[0]
KAPPA = np.pi * np.e
XS = (30 * 2 ** (1 / 3) * AIRY[0]) ** 0.6


def phase(s):
    """s - arctan(s), by its series for small s to avoid cancellation."""
    small = np.minimum(s, 0.2)
    series = sum((-1) ** (k + 1) * small ** (2 * k + 1) / (2 * k + 1) for k in range(1, 14))
    return np.where(s < 0.2, series, s - np.arctan(s))


def bessel_zero(nu, a):
    nu = np.asarray(nu, dtype=float)
    zeta = nu ** (-2 / 3) * a
    rhs = 2 / 3 * zeta ** 1.5
    s = (3 * rhs) ** (1 / 3)
    for _ in range(12):
        s = s - (phase(s) - rhs) * (1 + s * s) / (s * s)
    z = np.sqrt(1 + s * s)
    h2 = 2 * np.sqrt(zeta) / s
    b0 = -5 / (48 * zeta ** 2) + (5 / (24 * s ** 3) + 1 / (8 * s)) / np.sqrt(zeta)
    # Near the turning point use the limit, since the terms above cancel.
    b0 = np.where(zeta < 1e-3, 2 ** (1 / 3) / 70, b0)
    return nu * z + z * h2 * b0 / (2 * nu)


def log_trace(x, d, points):
    p, t = d / 2, x * d ** -0.4 / KAPPA
    tau = t * np.exp(-(gammaln(p + 1) - p * np.log(np.pi)) / p)
    # The peak lies within O(d^(-2/5)) of n0 relatively, so the window allows for that.
    n0, w = np.sqrt(p / tau), 10 / np.sqrt(d) + 6 * d ** -0.4
    lo = max(0, int(n0 * (1 - w) - p))
    hi = max(int(n0 * (1 + w) - p + 5), lo + 400)
    step = max(1, (hi - lo) // points)
    l = np.arange(lo, hi, step, dtype=float)
    nu = l + p - 1
    e = np.full(l.shape, -np.inf)
    for a in AIRY:
        e = np.logaddexp(e, -tau * bessel_zero(nu, a) ** 2)
    e += np.log(2 * nu) - gammaln(d - 1) + gammaln(l + d - 2) - gammaln(l + 1)
    m = e.max()
    return p * np.log(4 * np.pi * t) + m + np.log(np.exp(e - m).sum() * step)


def row(d, points=3000):
    c = minimize_scalar(lambda x: -log_trace(x, d, points) * KAPPA / (x * d ** 0.6),
                        bounds=(3, 40), method="bounded", options={"xatol": 1e-5}).fun
    two = KAPPA / 6 + KAPPA * XS / 18 * d ** -0.4
    four = two - KAPPA * np.log(8 * np.pi * XS * d ** 0.6) / (2 * XS) * d ** -0.6
    return d, c, d ** 0.6 * (c - two), d ** 0.6 * (c - four)


if __name__ == "__main__":
    for n in (30, 60):
        assert np.allclose(bessel_zero(float(n), AIRY[:5]), jn_zeros(n, 5), rtol=1e-6)
    # mpmath value of the leading term at nu = 5e7
    assert abs(bessel_zero(5e7, AIRY[0]) - 50000683.6695586) < 1e-6
    dims = [1e3, 1e4, 1e5, 1e6, 1e7, 1e8]
    with ProcessPoolExecutor(4) as pool:
        rows = list(pool.map(row, dims))
        finer = list(pool.map(row, dims[3:5], [9000] * 2))
    print("       d       c_d   d^.6*(c_d - two terms)   d^.6*(c_d - four terms)")
    for d, c, r2, r4 in rows:
        print(f"{d:8.0e}  {c:.6f}  {r2:12.4f}  {r4:22.4f}")
    for a, b in zip(rows[3:5], finer):
        assert abs(a[3] - b[3]) < 1e-3
    r = [q[3] for q in rows]
    ratios = [float(b / a) for a, b in zip(r, r[1:])]
    print("ratios of the last column", [round(q, 3) for q in ratios], " 10^(-1/5) =", round(10 ** -0.2, 3))
    assert all(0.6 < q < 0.72 for q in ratios)
    print("PASS (floating point)")

"""Floating-point tests of notes/ball-airy.md. Truncated Bessel sums, no certification.

1. The ball heat trace at fixed temperature against its proposed asymptotic formula. The residual is
   compared with a predicted next term of order d^(-1/3).
2. The eigenvalue of index kappa^d on the unit-volume ball against the proposed two-term formula.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from ball import zeros
from scipy.optimize import brentq
from scipy.special import ai_zeros, gammaln, logsumexp

K = np.pi * np.e
AIRY = -ai_zeros(60)[0]
ALPHA = AIRY[0]


def radius2(d):
    return np.exp(2 * gammaln(1 + d / 2) / d) / np.pi


def log_mult(d, ell):
    return np.log(2 * ell + d - 2) + gammaln(ell + d - 2) - gammaln(ell + 1) - gammaln(d - 1)


def saddle(y):
    return brentq(lambda u: u * np.tanh(u) - y, 1e-9, y + 2, xtol=1e-15)


def log_trace(d, s, modes=8, width=13):
    u = saddle(K * s)
    mid, sd = d / np.expm1(2 * u), np.sqrt(d) / (2 * np.sinh(u))
    ell = np.arange(max(0, int(mid - width * sd - 40)), int(mid + width * sd + 40))
    levels = zeros(ell[:, None] + d / 2 - 1, modes)**2 / radius2(d)
    return logsumexp(log_mult(d, ell)[:, None] - s * levels)


def trace_formula(d, s):
    y = K * s
    u = saddle(y)
    w = u * (2 * d / np.tanh(u))**(1 / 3)
    main = d * (u / np.tanh(u) / 2 - np.log(2 * np.sinh(u)))
    pre = np.log(2 * np.sinh(2 * u)) - np.log1p(2 * u / np.sinh(2 * u)) / 2
    value = main + pre + u / np.tanh(u) * np.log(np.pi * d) / 2 + logsumexp(-w * AIRY)
    # expected residual: Gaussian fluctuation of the angular shift minus the quadratic radial term
    b, var = 2 * y / d, u / np.sinh(2 * u)
    g = 4 / 3 * w * np.sqrt(b) / u
    v = u / b
    residual = ALPHA**2 * (g**2 * var / (2 * (1 + 2 * var)) - 0.8 * w / (2 * v**2)**(1 / 3))
    return value, residual


def log_count(d, energy):
    """log of the number of unit-ball eigenvalues at most energy, at large dimension."""
    top = np.sqrt(energy * radius2(d))
    last = int(top - d / 2 + 1)
    ell = np.arange(max(0, last - 1500), last + 1)
    ell = ell[ell + d / 2 - 1 < top]
    j = zeros(ell[:, None] + d / 2 - 1, 6)
    n = (j <= top).sum(axis=1)
    keep = n > 0
    return logsumexp(log_mult(d, ell[keep]) + np.log(n[keep]))


def eigenvalue(d, kappa):
    """Smallest energy where the count reaches kappa^d, by bisection."""
    def h(a):
        return (1 + a) * np.log1p(a) - a * np.log(a)
    a = brentq(lambda a: h(a) - np.log(kappa), 1e-12, 1e6, xtol=1e-15)
    c = 2 * a + 1
    lead = K / 2 * d * c**2
    second = K * ALPHA * 2**(1 / 3) * c**(4 / 3) * d**(1 / 3)
    lo, hi = lead, lead + 3 * second
    for _ in range(32):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if log_count(d, mid) >= d * np.log(kappa) else (mid, hi)
    return hi, lead, second


DIMS = (400, 3200, 25600, 204800)


def trace_row(item):
    s, d = item
    exact, wide = log_trace(d, s), log_trace(d, s, 10, 16)
    assert abs(exact - wide) < 1e-6
    value, residual = trace_formula(d, s)
    ratio = (exact - value) / residual
    return ratio, f"{s:5} {d:7} {exact:14.5f} {exact - value:9.5f} {residual:9.5f} {ratio:7.3f}"


def index_row(item):
    kappa, d = item
    lam, lead, second = eigenvalue(d, kappa)
    rest = (lam - lead - second) / np.log(d)
    return rest, f"{kappa:4} {d:7} {lam / d:9.5f} {lead / d:9.5f} {(lam - lead) / second:8.4f} {rest:8.4f}"


if __name__ == "__main__":
    with ProcessPoolExecutor(6) as pool:
        rows = [pool.submit(trace_row, (s, d)) for s in (0.02, 0.1, 0.4) for d in DIMS]
        index = [pool.submit(index_row, (k, d)) for k in (1.5, 3.0) for d in DIMS]
        print("trace: s, d, log Z, error of formula, predicted error, ratio")
        ratios = []
        for row in rows:
            ratio, text = row.result()
            ratios.append(ratio)
            print(text)
        print("index kappa^d: kappa, d, lambda/d, leading, (lambda - lead)/second, remainder/log d")
        for row in index:
            rest, text = row.result()
            assert abs(rest) < 8
            print(text)
    for i in range(0, 12, 4):
        assert all(a < b < 1 for a, b in zip(ratios[i:i + 3], ratios[i + 1:i + 4]))
    print("PASS")

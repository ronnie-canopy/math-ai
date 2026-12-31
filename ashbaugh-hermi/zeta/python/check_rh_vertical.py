"""Finite spectral checks for the differentiated heat expansion. Not interval proofs."""

from functools import lru_cache

import numpy as np
from scipy.special import ai_zeros, gammaln, jn_zeros, logsumexp


@lru_cache(None)
def radial(nu):
    return jn_zeros(nu, 12) ** 2


def heat(d, t):
    p = d // 2
    # Truncate at twice the classical angular peak plus 10 Gaussian widths.
    b = d * d / 12
    end = int((np.sqrt(2 * d) + 10) * np.sqrt(b / t))
    nu = np.arange(p - 1, end)
    mult = np.log(2 * nu) + gammaln(nu + p - 1) - gammaln(d - 1) - gammaln(nu - p + 2)
    weight = p * np.log(4 * t / b) + gammaln(p + 1) + mult[:, None]
    lam = np.array([radial(int(k)) for k in nu]) * t / b
    a = weight - lam
    h = np.exp(logsumexp(a))
    return h, np.sum(np.exp(a) * (lam - p))


def profiles(t):
    y = -ai_zeros(100)[0] * (12 * t) ** (1 / 3)
    h = np.sqrt(48 * np.pi * t) * np.exp(-t - y)
    u = t + y / 3 - 0.5
    v = t + y / 9
    w = t + y / 27
    h0 = h.sum()
    h1 = (h * u).sum()
    h2 = (h * (u * u - v)).sum()
    h3 = (h * (u**3 - 3 * u * v + w)).sum()
    c = 12 / 5 * t * (h0 + h1) - 8 / 5 * (2 * h2 + h1)
    dc = 12 / 5 * t * (h2 - h0) - 8 / 5 * (2 * h3 + h2)
    return np.array([h0, h1]), np.array([c, dc])


if __name__ == "__main__":
    for t in [1.0, 2.0]:
        base, goal = profiles(t)
        print(
            "t",
            t,
            "predicted d times error in heat and minus log derivative",
            goal,
            flush=True,
        )
        for d in [32, 64, 128, 256]:
            x = d * (np.array(heat(d, t)) - base)
            print(d, x, "scaled remainder", d * (x - goal), flush=True)

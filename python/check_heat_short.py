"""Floating-point heat diagnostic. Root and roundoff errors are not enclosed."""

from functools import lru_cache
from math import comb, log, pi

import numpy as np
from scipy.special import gammaln, jv, logsumexp


@lru_cache(None)
def zeros(twice):
    if twice == -1:
        return (np.arange(300) + 0.5) * pi
    nu = twice / 2
    x = np.arange(nu, 950, 2.0)
    v = jv(nu, x)
    i = np.flatnonzero(np.signbit(v[1:]) != np.signbit(v[:-1]))
    lo, hi = x[i], x[i + 1]
    signs = np.signbit(v[i])
    for _ in range(44):
        mid = (lo + hi) / 2
        match = np.signbit(jv(nu, mid)) == signs
        lo = np.where(match, mid, lo)
        hi = np.where(match, hi, mid)
    return (lo + hi) / 2


def profile(d, times):
    p = d / 2
    time = 12 * times / d**2
    # Omitted trace beyond R is bounded by the free trace at half time.
    R = (180 / time.min()) ** 0.5
    assert R < 900
    vals = []
    weights = []
    for ell in range(2 if d == 1 else int(R) + 1):
        roots = zeros(2 * ell + d - 2)
        vals.extend(roots[roots < R] ** 2)
        mu = comb(ell + d - 1, d - 1) - (comb(ell + d - 3, d - 1) if ell >= 2 else 0)
        weights.extend([log(mu)] * np.count_nonzero(roots < R))
    x = np.array(vals)
    w = np.array(weights)
    return np.array(
        [gammaln(p + 1) + p * log(4 * t) + logsumexp(w - t * x) for t in time]
    )


if __name__ == "__main__":
    times = np.geomspace(0.003, 100, 101)
    last = profile(1, times)
    for d in range(2, 13):
        now = profile(d, times)
        delta = now - last
        assert delta.min() > 0
        ratio = (np.exp(now[0]) - np.exp(last[0])) * d * (d - 1) / (4 * times[0])
        print(
            "pair",
            d - 1,
            d,
            "min log gap",
            float(delta.min()),
            "short-time ratio",
            float(ratio),
            flush=True,
        )
        last = now

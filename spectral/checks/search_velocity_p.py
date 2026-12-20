"""Look for negative Bloch velocities under the sufficient condition of II.4.3.

Usage from spectral/checks: python search_velocity_p.py 5000 1219
Arguments are number of trials and seed. Set PARALLEL=0 to run serially.
The Fourier l1 bounds include every mode of the trial Riccati residual.
Probe both sides of h=0 and nonzero means. Refine suspect velocities at
higher cutoff. A clean search is not an exclusion proof.
"""

import argparse
import json

import numpy as np
from lax3 import TWO_PI as d
from parallel import pmap
from scipy.optimize import minimize_scalar


def modes(mean, *positive):
    z = np.asarray(positive, dtype=complex)
    return np.r_[z[::-1].conj(), mean, z]


def frequencies(z):
    return d * (np.arange(len(z)) - len(z) // 2)


def inverse(z, power):
    t = frequencies(z)
    middle = len(z) // 2
    t[middle] = 1
    result = z / t**power
    result[middle] = 0
    return result


def pad(z, size):
    return np.pad(z, (size - len(z)) // 2)


def certificate(q, p):
    """Return squared margin, left and right norms, K and delta. p is centered here."""
    p = p.copy()
    p[len(p) // 2] = 0
    A, P = np.abs(q).sum(), np.abs(p).sum()
    b = inverse(q, 1)
    first = 1j * b / 3
    second = 1j * inverse(np.convolve(first, first), 1)
    a = pad(first, len(second)) + second
    # q/3 + a' + a^2, with the two exact cancellations done analytically.
    rest = np.convolve(second, second) + pad(2 * np.convolve(first, second), 2 * len(a) - 1)
    mid = len(rest) // 2
    constant = q[len(q) // 2].real / 3 + np.vdot(first, first).real + rest[mid].real
    rest[mid] = 0
    delta = np.sqrt(max(0., constant + np.abs(rest).sum()))
    C = np.abs(a).sum()
    K = C + delta
    left = np.hypot(np.linalg.norm(pad(b, len(a)) / 2 + 1j * a), np.linalg.norm(inverse(p, 2)))
    if not delta:
        return left**2, left, 0., K, delta
    if K >= d / 2:
        return -np.inf, left, np.inf, K, delta
    R = K / np.sqrt(1 - 2 * K / d)
    L = K * abs(q[len(q) // 2]) + (A / 2 + (K * A + P) / d) * R
    T = K * A / d**2 + (3 * K / d + (3 * K**2 + A) / d**2 + (K * A + P + L) / d**3) * R
    right = delta * np.hypot(1, R / d) + (K + C) * R / d + T
    return left**2 - right**2, left, right, K, delta


def potential_matrix(z, n):
    indices = np.arange(-n, n + 1)
    j = indices[:, None] - indices[None, :] + len(z) // 2
    return np.where((j >= 0) & (j < len(z)), z[j.clip(0, len(z) - 1)], 0)


def probe(q, p, n=9):
    """Sample all bands, then minimize the least current near its best sample."""
    Q, P = potential_matrix(q, n), potential_matrix(p, n)
    t = d * np.arange(-n, n + 1)

    def band(k):
        w = t + k
        energy, U = np.linalg.eigh(np.diag(w**3) - (w[:, None] + w[None, :]) * Q / 2 - P)
        currents = (U.conj() * ((3 * w**2)[:, None] * U - Q @ U)).real.sum(axis=0)
        j = currents.argmin()
        return currents[j], energy[j], k

    limit = min(d / 2, np.sqrt(np.abs(q).sum() / 3))
    grid = np.linspace(-limit, limit, 17)
    best = min(map(band, grid))
    if limit:
        lo, hi = max(-limit, best[2] - limit / 8), min(limit, best[2] + limit / 8)
        fit = minimize_scalar(lambda k: band(k)[0], bounds=(lo, hi), method="bounded",
                              options={"xatol": 1e-10})
        best = min(best, band(fit.x))
    return best


def trial(pair):
    seed, i = pair
    rng = np.random.default_rng([seed, i])
    n = rng.integers(1, 5)

    def shape():
        return modes(0., *((rng.normal(size=n) + 1j * rng.normal(size=n)) / np.arange(1, n + 1)))

    q, p = shape(), shape()
    q *= 10**rng.uniform(-2, 0.8) / np.abs(q).sum()
    b = np.linalg.norm(inverse(q, 1))
    ratio = rng.choice([rng.uniform(0.95, 1.05), 10**rng.uniform(-0.6, 1.1)])
    p *= ratio * b / np.sqrt(12) / np.linalg.norm(inverse(p, 2))
    if i % 2:
        q[n] = b**2 * rng.uniform(-0.55, 1)
    margin, _, _, _, delta = certificate(q, p)
    v, energy, k = probe(q, p)
    if margin >= 0 and v <= 1e-8:
        v, energy, k = probe(q, p, 18)
    return {"index": i, "certified": bool(margin >= 0), "uses_p": bool(delta and margin >= 0),
            "velocity": float(v), "energy": float(energy), "k": float(k)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("count", type=int)
    parser.add_argument("seed", type=int)
    args = parser.parse_args()
    if args.count < 1:
        parser.error("positive count required")
    rows = pmap(trial, [(args.seed, i) for i in range(args.count)])
    passed = [r for r in rows if r["certified"]]
    suspects = [r for r in passed if r["velocity"] < -1e-9]
    print(json.dumps({
        "seed": args.seed, "count": len(rows), "passed": len(passed),
        "via_p": sum(r["uses_p"] for r in rows),
        "negative": sum(r["velocity"] < -1e-9 for r in rows),
        "least": min(passed, key=lambda r: r["velocity"], default=None),
        "suspects": suspects,
    }, indent=2))
    if suspects:
        raise SystemExit("inspect the indicated (seed, index) pairs")


if __name__ == "__main__":
    main()

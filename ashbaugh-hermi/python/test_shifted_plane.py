"""Exploratory planar scores. Finite differences give no one-sided guarantee."""

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from scipy.special import jn_zeros

shift = 1 - 4 / jn_zeros(0, 1)[0] ** 2


def score(vals, area):
    v = np.sort(vals)[:12]
    s = (v - 4 * np.pi * np.arange(1, len(v) + 1) / area) / v[0] - shift
    return min((float(x), i + 1) for i, x in enumerate(s) if i >= 2)


def annulus(a, N):
    h = (1 - a) / N
    r = a + h * np.arange(1, N)
    vals = []
    for m in range(13):
        v = eigh_tridiagonal(
            2 / h**2 + (m * m - 0.25) / r**2,
            np.full(N - 2, -1 / h**2),
            select="i",
            select_range=(0, 11),
            eigvals_only=True,
        )
        vals.extend(list(v) * (1 + (m > 0)))
    return score(vals, np.pi * (1 - a * a))


def chain(radii, gap, neck, N):
    # Three disk centers on the horizontal axis. Add a strip between centers.
    centers = np.cumsum([0] + [u + v + gap for u, v in zip(radii, radii[1:])])
    x = np.arange(-radii[0], centers[-1] + radii[-1] + 1 / N, 1 / N)
    y = np.arange(-int(max(radii) * N), int(max(radii) * N) + 1) / N
    h2 = np.maximum.reduce([a * a - (x - b) ** 2 for a, b in zip(radii, centers)])
    h2 = np.maximum(h2, np.where((x > 0) & (x < centers[-1]), neck**2, 0.0))
    mask = y[:, None] ** 2 < h2[None, :] - 1e-12
    ids = np.full(mask.shape, -1)
    n = mask.sum()
    ids[mask] = np.arange(n)
    i, j = [np.arange(n)], [np.arange(n)]
    # Extend the last axial difference to the actual boundary.
    iy, ix = np.where(mask)
    X, Y = x[ix], y[iy]
    diag = np.full(n, 4.0)
    for axis in (0, 1):
        for direction in (-1, 1):
            dx = direction if axis == 0 else 0
            dy = direction if axis == 1 else 0
            outer = ~np.pad(mask, 1)[iy + 1 + dy, ix + 1 + dx]
            xx, yy = X[outer], Y[outer]
            reach = np.zeros(len(xx))
            for a, b in zip(radii, centers):
                along = dx * (xx - b) + dy * yy
                disc = a * a - (dy * (xx - b) - dx * yy) ** 2
                reach = np.maximum(
                    reach,
                    np.where(
                        (xx - b) ** 2 + yy**2 < a * a,
                        np.sqrt(np.maximum(0, disc)) - along,
                        0,
                    ),
                )
            inside = (xx > 0) & (xx < centers[-1]) & (abs(yy) < neck)
            reach = np.maximum(
                reach,
                np.where(
                    inside,
                    (centers[-1] - xx if direction > 0 else xx)
                    if axis == 0
                    else neck - direction * yy,
                    0,
                ),
            )
            assert np.all(reach > 0)
            diag[outer] += 1 / (N * reach) - 1
    w = [diag]
    for a, b in [(ids[:-1, :], ids[1:, :]), (ids[:, :-1], ids[:, 1:])]:
        both = (a >= 0) & (b >= 0)
        i.extend([a[both], b[both]])
        j.extend([b[both], a[both]])
        w.extend([np.full(both.sum(), -1.0)] * 2)
    H = coo_matrix(
        (np.concatenate(w), (np.concatenate(i), np.concatenate(j))), shape=(n, n)
    ).tocsc()
    vals = eigsh(
        H,
        k=12,
        sigma=0,
        return_eigenvectors=False,
        v0=np.random.default_rng(42).normal(size=n),
    )

    def height(x):
        return 2 * np.sqrt(
            max(
                [neck**2 if 0 < x < centers[-1] else 0]
                + [a * a - (x - b) ** 2 for a, b in zip(radii, centers)]
            )
        )

    area = quad(height, -radii[0], centers[-1] + radii[-1], points=centers, limit=250)[
        0
    ]
    return score(vals, area * N * N)


if __name__ == "__main__":
    for N in [500, 1500]:
        print(
            "annuli",
            N,
            min((annulus(a, N), a) for a in np.linspace(0.01, 0.95, 48)),
            flush=True,
        )
    for r in [(1, 1, 1), (1, 0.98, 0.96), (1, 0.9, 0.8)]:
        for N in [20, 40]:
            print(
                "chain",
                r,
                N,
                min(
                    (chain(r, g, w, N), g, w)
                    for g, w in [
                        (-0.1, 0),
                        (-0.3, 0),
                        (-0.6, 0),
                        (0.2, 0.1),
                        (0.2, 0.2),
                        (0.2, 0.4),
                    ]
                ),
                flush=True,
            )

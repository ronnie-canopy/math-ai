"""Screen disk shape Hessians at regular energies. Floating point only."""

import numpy as np
from check_alexa import second
from scipy.special import jn_zeros


def scan(kmax=60, nmax=30, subdivisions=15):
    modes = sorted(
        (k * k, m) for m in range(kmax) for k in jn_zeros(m, kmax // 3 + 2) if k < kmax
    )
    lam, angular = np.array(modes).T
    z = (
        lam[:-1, None] + np.diff(lam)[:, None] * np.linspace(0.005, 0.995, subdivisions)
    ).ravel()
    support = np.maximum(0, 1 - lam[None, :] / z[:, None])
    coefficients = np.array(
        [
            [(1 + (m > 0)) * second(np.sqrt(x), m, n) / x for x, m in modes]
            for n in range(2, nmax + 1)
        ]
    )
    print(len(lam), "clusters", len(z), "energies")
    for sigma in [2.0, 2.3, 2.337232, 2.4, 2.5, 3]:
        # Hessian coefficient divided by sigma z^(sigma-1).
        p = np.where(support > 0, support ** (sigma - 2), 0)
        row = p * (lam / z[:, None])
        loss = (row * support) @ coefficients.T
        gain = (
            (sigma - 1)
            * (row * (lam / z[:, None]))
            @ (2 * angular[:, None] == np.arange(2, nmax + 1))
        )
        score = gain - loss
        for region in [z < lam[2], z > lam[2]]:
            mask = region & (z > lam[1])
            i, j = np.unravel_index(np.argmax(score[mask]), score[mask].shape)
            print(
                sigma,
                "z",
                round(z[mask][i], 5),
                "n",
                j + 2,
                "score",
                round(score[mask][i, j], 7),
            )


if __name__ == "__main__":
    scan()

"""Recovery III, Theorem 3.3: the full kernel difference of the oscillating pair, not only its first order.

Compare D^n with D^n + (f D^m + D^m f)/2, f = delta N^(-m-1) cos(N x). The perturbed operator couples the
frequencies xi + k v, v = h N. A truncated matrix in k gives the inverse, and an integral over xi the kernel.
The product N^(n+1) sup |Delta R_h| has to stay bounded over h, c and x while N grows.
"""
import numpy as np

DELTA, K = 0.2, 4


def difference(n, m, big_n, h, count=1500):
    lam = 1j if n % 2 else -1
    v = h * big_n
    k = np.arange(-K, K + 1)
    grid, w = np.polynomial.legendre.leggauss(count)
    # xi = tan-type map, centred between the two peaks; both peaks have width one
    scale = 1 + v / 2
    s = np.pi / 2 * grid
    xi = scale * np.tan(s)
    w = w * np.pi / 2 * scale / np.cos(s) ** 2
    eta = xi[:, None] + v * k
    amp = DELTA * big_n ** (-m - 1.0) * h ** (n - m) / 2
    out = 0.0
    for phase in (0, 0.7, np.pi / 2, 2.2):  # N x
        pot = np.zeros((count, len(k), len(k)), complex)
        for a in range(len(k) - 1):
            sym = (eta[:, a] ** m + eta[:, a + 1] ** m) / 2 * amp
            pot[:, a + 1, a] = sym * np.exp(1j * phase)
            pot[:, a, a + 1] = sym * np.exp(-1j * phase)
        full = pot.copy()
        full[:, range(len(k)), range(len(k))] += eta ** n - lam
        rhs = -pot[:, :, K] / (xi ** n - lam)[:, None]
        sol = np.linalg.solve(full, rhs[:, :, None])[:, :, 0]
        for c in (0, 0.3, 1.0, -0.6, 3.0):
            wave = np.exp(1j * (eta + xi[:, None]) * c / 2)
            out = max(out, abs(np.sum(w[:, None] * wave * sol) / (2 * np.pi)))
    return out


for n, m in ((2, 0), (3, 0), (3, 1), (4, 1), (4, 2), (5, 3), (6, 4)):
    sizes = []
    for big_n in (4, 16, 64):
        vals = [difference(n, m, big_n, h) for h in (1, 0.5, 0.2, 0.05, 1 / big_n, 0.2 / big_n)]
        again = difference(n, m, big_n, 1 / big_n, 2200)
        assert abs(vals[4] - again) < 1e-6 * again
        sizes.append(max(vals) * big_n ** (n + 1) / DELTA)
    print(n, m, "N^(n+1) sup |Delta R| / delta:", np.round(sizes, 4))
    assert max(sizes) < 3 and sizes[2] < 1.5 * sizes[1]
print("PASS")

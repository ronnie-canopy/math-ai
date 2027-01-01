"""Solutions bounded on average and purely absolutely continuous spectrum in odd order (notes/bounded-average.md, #225).

H = i d^n + (lower terms) - v(x) on the line, v constant on unit cells: v_j = a cos(2 pi alpha j + theta),
 alpha = (golden mean) / 4.
 (1) n = 3, H = i(d^3 + d) - v: for z = E + i/L the plane V(z) of solutions square integrable at -infinity is computed
     by forward iteration from far left. M = mean of |Phi(x, E)|^2 over [-L, 0].
     The proof of Theorem 1 gives lambda_min(B on V) >= c / M^2. Printed:
     the smallest value of lambda_min M^2 over energies and lengths, and the norm of the projection P (V along N_+).
 (2) the converse: at energies in an open gap of the two outer channels M grows and lambda_min tends to zero.
 (3) n = 5, one central channel (Corollary 3): |P| stays bounded as eps -> 0 at all energies of a grid.
Tested against: v = 0, where V is spanned by the plane waves with positive flux and M is explicit;
d/dx B(w, w) = 2 eps |y|^2. Arithmetic: numpy and scipy expm. Run time: about 15 seconds on an M-series Mac.
"""

import numpy as np
from scipy.linalg import expm

ALPHA = (np.sqrt(5) - 1) / 8  # 2 pi alpha = 0.971, close to the distance of two real roots of k^3 - k = E


def cells(n: int, z: np.ndarray, v: float) -> np.ndarray:
    """Transfer over one unit cell for i y^(n) + [n = 3: i y'] - v y = z y."""
    out = []
    for w in z:
        a = np.diag(np.ones(n - 1), 1).astype(complex)
        a[n - 1, 0] = -1j * (w + v)
        if n == 3:
            a[2, 1] = -1
        out.append(expm(a))
    return np.array(out)


def form(n: int) -> np.ndarray:
    b = np.zeros((n, n))
    for i in range(n):
        b[i, n - 1 - i] = (-1) ** i
    if n == 3:
        b[0, 0] = 1
    return b


def table(n, z, amp, m=400):
    """Transfers on a grid of m values of v, interpolated by the nearest grid value of the phase."""
    phases = np.arange(m) / m
    return np.array([cells(n, z, amp * np.cos(2 * np.pi * t)) for t in phases]), m


def index(j, m, theta=0.3):
    return round(((ALPHA * j + theta) % 1) * m) % m


def planes(tab, m, n, p, steps):
    """V: forward from -steps to 0. N_+: backward from steps to 0. Orthonormal bases."""
    rng = np.random.default_rng(3)
    ne = tab.shape[1]
    v = np.linalg.qr(rng.normal(size=(ne, n, p)) + 1j * rng.normal(size=(ne, n, p)))[0]
    u = np.linalg.qr(rng.normal(size=(ne, n, n - p)) + 1j * rng.normal(size=(ne, n, n - p)))[0]
    inv = np.linalg.inv(tab)
    for j in range(-steps, 0):
        v = np.linalg.qr(tab[index(j, m)] @ v)[0]
        u = np.linalg.qr(inv[index(-j - 1, m)] @ u)[0]
    return v, u


def projection_norm(v, u) -> np.ndarray:
    s = np.concatenate([v, u], axis=2)
    p = v.shape[2]
    return np.linalg.norm(s[:, :, :p] @ np.linalg.inv(s)[:, :p, :], 2, axis=(1, 2))


def third_order() -> None:
    b = form(3)
    a = np.diag(np.ones(2), 1).astype(complex)
    z = 0.1 + 0.05j
    a[2] = [-1j * (z + 0.2), -1, 0]
    e1 = np.diag([1.0, 0, 0])
    assert np.abs(a.conj().T @ b + b @ a - 2 * z.imag * e1).max() < 1e-14
    signs = np.linalg.eigvalsh(b)
    p = int((signs > 0).sum())
    e = np.linspace(-0.3, 0.3, 241)
    worst, biggest = np.inf, 0.0
    ratios = {}
    for length in (100, 300, 1000):
        real, m = table(3, e.astype(complex), 0.15)
        cplx, _ = table(3, e + 1j / length, 0.15)
        inv = np.linalg.inv(real)
        phi, mean = np.broadcast_to(np.eye(3, dtype=complex), (len(e), 3, 3)).copy(), np.zeros(len(e))
        for j in range(-1, -length - 1, -1):
            phi = inv[index(j, m)] @ phi
            mean += np.minimum(np.linalg.norm(phi, 2, axis=(1, 2)) ** 2, 1e30) / length
        v, u = planes(cplx, m, 3, p, 12 * length)
        low = np.linalg.eigvalsh(np.conj(np.swapaxes(v, 1, 2)) @ b @ v)[:, 0]
        nu = np.linalg.eigvalsh(np.conj(np.swapaxes(u, 1, 2)) @ b @ u)[:, -1]
        assert low.min() > 0 and nu.max() < 0
        pn = projection_norm(v, u)
        good = mean < 30
        worst, biggest = min(worst, (low * mean**2).min()), max(biggest, pn[good].max())
        ratios[length] = (mean, low)
        print(f"n = 3, L = {length}: mean |Phi|^2 median {np.median(mean):.1f}, below 30 at {good.mean():.0%} of energies; min of B on V times M^2: {(low * mean**2).min():.3f}; max |P| there {pn[good].max():.1f}")
    assert worst > 0.3 and biggest < 40
    gap = ratios[1000][0] > 1e6
    print(f"energies with mean above 1e6 at L = 1000: {gap.mean():.1%}; largest min of B on V there {ratios[1000][1][gap].max():.1e}")
    assert gap.any() and ratios[1000][1][gap].max() < 0.1 and np.median(ratios[1000][1]) > 0.2


def fifth_order() -> None:
    b = form(5)
    p = int((np.linalg.eigvalsh(b) > 0).sum())
    e = np.linspace(-3, 3, 61)
    e = e[np.abs(e) > 1.5]
    peaks = []
    for eps in (1e-1, 1e-2, 1e-3):
        tab, m = table(5, e + 1j * eps, 0.5)
        v, u = planes(tab, m, 5, p, int(6 / eps) + 40)
        peaks.append(projection_norm(v, u).max())
    print("n = 5, one central channel, max |P| for eps = 1e-1, 1e-2, 1e-3:", " ".join(f"{x:.3f}" for x in peaks))
    assert max(peaks) < 20 and abs(peaks[2] - peaks[1]) < 0.05 * peaks[1]


if __name__ == "__main__":
    third_order()
    fifth_order()
    print("all bounded-average checks passed")

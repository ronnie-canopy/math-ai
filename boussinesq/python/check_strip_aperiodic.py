"""Transport on quasi-periodic strips: VII, cor:stripmotion and notes/block-transport.md (#312).

Blocks of size d = 2 with r = 1 side orbital (or r = 0), all depending on cos and sin of 2 pi (w n + th). The speeds
come from Bloch theory for the approximant w = 34/55 and, as a control, 55/89. The motion is computed directly for the
golden mean, with no periodicity. The backbone levels are far apart, so that at many energies one channel is open and
the other has a positive exponent. Convergence in time is slow: a gap of width s is felt only after the time 1/s.
So the test asks for small errors at t = 1600 and for a clear decrease from t = 200.
"""

from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply

GOLDEN = (np.sqrt(5) - 1) / 2
B0 = np.diag([-0.9, 0.9])


def blocks(phase, side):
    c, s = np.cos(2 * np.pi * phase), np.sin(2 * np.pi * phase)
    a = np.eye(2) + 0.12 * np.array([[c, 0.6j * s], [0.4, -s + 0.5j * c]])
    b = B0 + 0.15 * np.array([[s, c + 0.5j], [c - 0.5j, -c]])
    if not side:
        return a, b
    col = np.array([[0.5 + 0.1 * c], [0.3j + 0.1 * s]])
    m = 2 + side
    full = np.zeros((m, m), complex)
    full[:2, :2], full[:2, 2:], full[2:, :2], full[2, 2] = b, col, col.conj().T, 0.1 * s
    hop = np.zeros((m, m), complex)
    hop[:2, :2] = a
    return hop, full


def source(m):
    g = np.zeros((2, m), complex)
    g[0, :2], g[1, 0], g[1, -1] = (0.6, 0.3j), 0.5 + 0.2j, 0.4
    return g / np.linalg.norm(g)


def predicted(p, q, th, side, nk=24):
    """First two moments of the velocity and the weight of energies at which only one channel is open."""
    m = 2 + side
    g = source(m)
    out = np.zeros(3)
    es, vs, ws = [], [], []
    for k in 2 * np.pi * (np.arange(nk) + 0.5) / (nk * q):
        h, dh = np.zeros((q * m, q * m), complex), np.zeros((q * m, q * m), complex)
        for n in range(q):
            a, b = blocks(p * n / q + th, side)
            i, j = slice(n * m, n * m + m), slice((n + 1) % q * m, (n + 1) % q * m + m)
            h[i, i] += b
            t = a * np.exp(1j * k)
            h[i, j] += t
            h[j, i] += t.conj().T
            dh[i, j] += 1j * t
            dh[j, i] += (1j * t).conj().T
        e, u = np.linalg.eigh(h)
        v = np.einsum("ij,ij->j", u.conj(), dh @ u).real
        # u_n = exp(ikn) times the periodic part
        w = abs(u[:m].conj().T @ g[0] + np.exp(-1j * k) * (u[m:2 * m].conj().T @ g[1])) ** 2 / nk
        out += [w.sum(), w @ v, w @ v**2]
        es.append(e)
        vs.append(v)
        ws.append(w)
    es, ws = np.array(es), np.array(ws)
    # number of bands (over +k, half of the channels) covering each energy
    lo, hi = es.min(0), es.max(0)
    count = ((es[..., None] >= lo) & (es[..., None] <= hi)).sum(-1)
    return out, ws[count == 1].sum()


def evolved(th, side, times, size):
    m = 2 + side
    n = np.arange(-size, size + 1)
    rows, cols, vals = [], [], []
    for i, site in enumerate(n):
        a, b = blocks(GOLDEN * site + th, side)
        for x in range(m):
            for y in range(m):
                rows.append(i * m + x)
                cols.append(i * m + y)
                vals.append(b[x, y])
                if i + 1 < len(n):
                    rows += [i * m + x, (i + 1) * m + y]
                    cols += [(i + 1) * m + y, i * m + x]
                    vals += [a[x, y], np.conj(a[x, y])]
    h = coo_matrix((vals, (rows, cols)), shape=(m * len(n),) * 2).tocsr()
    f = np.zeros(m * len(n), complex)
    f[size * m:(size + 2) * m] = source(m).ravel()
    res, now = [], 0
    for t in times:
        f = expm_multiply(-1j * (t - now) * h, f)
        now = t
        rho = (abs(f.reshape(len(n), m)) ** 2).sum(1)
        assert rho[:20].sum() + rho[-20:].sum() < 1e-12
        res.append([rho @ n / t, rho @ n**2 / t**2])
    return np.array(res)


def case(args):
    side, th = args
    (one, v1, v2), single = predicted(34, 55, th, side)
    (_, w1, w2), _ = predicted(55, 89, th, side, 16)
    got = evolved(th, side, (200, 1600), 3900)
    early, late = abs(got - [w1, w2])
    text = (f"r={side} phase={th}: mass {one:.12f}, weight at one open channel {single:.2f}\n"
            f"   speeds from 34/55: {v1:.5f} {v2:.5f}, from 55/89: {w1:.5f} {w2:.5f}\n"
            f"   motion at t=200: {got[0].round(5)}, t=1600: {got[1].round(5)}")
    return text, abs(one - 1) < 1e-10 and late[0] < 2e-3 and late[1] < 4e-3 and late[1] < early[1] / 2


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as pool:
        results = list(pool.map(case, [(0, 0.0), (0, 0.37), (1, 0.0), (1, 0.37)]))
    for text, _ in results:
        print(text)
    ok = all(good for _, good in results)
    print("ALL PASS" if ok else "FAIL")
    assert ok

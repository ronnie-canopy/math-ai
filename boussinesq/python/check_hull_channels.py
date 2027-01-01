"""Part VII, `thm:hullchannels`: outgoing channels of the resolvent at every phase, also along moving phases.

Quasi-periodic block Jacobi matrices with d = 2 (the blocks of check_strip_aperiodic.py, golden mean). At E = 0.1 all
four solutions are bounded, at E = 2.2 and E = -2.3 one decays, one grows and two are bounded. The resolvent at
E + i sigma delta with a source at site 0 comes from a sparse solver on a long interval,
at the phase th + 0.3 delta^(1/2). The prediction uses the flux, the mean and the numbers b_j of the limit phase th.
Printed: the relative L^2 error of the theorem on each side.
The test asks for a decrease at every step and for less than 0.05 at the last one.
"""

from concurrent.futures import ProcessPoolExecutor

import numpy as np
from check_strip_aperiodic import GOLDEN, blocks
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

TH = 0.37
J = 1j * np.block([[np.zeros((2, 2)), -np.eye(2)], [np.eye(2), np.zeros((2, 2))]])


def site_blocks(th, lo, hi):
    pairs = [blocks(GOLDEN * n + th, 0) for n in range(lo, hi)]
    return np.array([p[0] for p in pairs]), np.array([p[1] for p in pairs])


def transfers(a, b, e):
    """y_n = (u_n, -A_{n-1}^* u_{n-1}) to y_{n+1}: the shear, then the jump."""
    t = np.zeros((len(a), 4, 4), complex)
    inv = np.linalg.inv(a)
    t[:, :2, :2] = inv @ (e * np.eye(2) - b)
    t[:, :2, 2:] = inv
    t[:, 2:, :2] = -a.conj().transpose(0, 2, 1)
    return t


def positive_exponents(t):
    q, total = np.eye(4, dtype=complex), np.zeros(4)
    for x in t:
        q, r = np.linalg.qr(x @ q)
        total += np.log(np.abs(np.diag(r)))
    return int(np.sum(total / len(t) > 0.1))


def center(t):
    """Number of positive exponents (0 or 1) and the projections onto the bounded solutions at all sites."""
    r = positive_exponents(t[:2000])
    n = len(t)
    if r == 0:
        return r, np.broadcast_to(np.eye(4), (n + 1, 4, 4))
    rng = np.random.default_rng(3)
    grow, decay = np.zeros((n + 1, 4), complex), np.zeros((n + 1, 4), complex)
    grow[0], decay[n] = rng.normal(size=(2, 4))
    for i in range(n):
        v = t[i] @ grow[i]
        grow[i + 1] = v / np.linalg.norm(v)
    for i in range(n - 1, -1, -1):
        v = np.linalg.solve(t[i], decay[i + 1])
        decay[i] = v / np.linalg.norm(v)
    # both are isotropic; the center is their J-orthogonal complement
    pair = np.einsum("ni,ij,nj->n", decay.conj(), J, grow)
    proj = np.eye(4) - np.einsum("ni,nj->nij", grow, decay.conj() @ J) / pair[:, None, None] \
        - np.einsum("ni,nj->nij", decay, grow.conj() @ J) / pair.conj()[:, None, None]
    return r, proj


def frame(t, proj, zero, x0):
    """Solutions at the sites, kept in the center by projecting at each step."""
    y = np.zeros((len(t) + 1, 4, x0.shape[1]), complex)
    y[zero] = x0
    for i in range(zero, len(t)):
        y[i + 1] = proj[i + 1] @ (t[i] @ y[i])
    for i in range(zero - 1, -1, -1):
        y[i] = proj[i] @ np.linalg.solve(t[i], y[i + 1])
    return y


def run(args):
    e, sigma = args
    size = 40000
    a, b = site_blocks(TH, -size, size)
    r, proj = center(transfers(a, b, e))
    basis = np.linalg.svd(proj[size])[0][:, :4 - 2 * r]
    y = frame(transfers(a, b, e), proj, size, basis)
    cut = 400
    means = [np.einsum("nki,nkj->ij", part[:, :2].conj(), part[:, :2]) / len(part)
             for part in (y[size:-cut], y[cut:size])]
    split = np.linalg.norm(means[0] - means[1])
    m = sum(means) / 2
    form = basis.conj().T @ J @ basis
    low = np.linalg.inv(np.linalg.cholesky(m))
    bj, c = np.linalg.eigh(low @ form @ low.conj().T)
    c = low.conj().T @ c
    g = np.array([0.6 + 0.1j, -0.4j])
    rows = []
    for delta in (0.02, 0.005, 0.00125, 0.0003125):
        far = min(size - cut, int(7 * abs(bj).max() / delta))
        th = TH + 0.3 * delta**0.5
        a, b = site_blocks(th, -size, size)
        t = transfers(a, b, e)
        _, pk = center(t)
        yk = frame(t, pk, size, pk[size] @ basis)
        # resolvent with a source at site 0
        lo = size - far
        n = 2 * far + 1
        base = 2 * np.arange(n)[:, None, None]
        i, j = np.arange(2)[None, :, None], np.arange(2)[None, None, :]
        shape = (n, 2, 2)
        aa, bb = a[lo:lo + n], b[lo:lo + n]
        diag = coo_matrix((bb.ravel(), (np.broadcast_to(base + i, shape).ravel(),
                                        np.broadcast_to(base + j, shape).ravel())), (2 * n, 2 * n))
        up = coo_matrix((aa[:-1].ravel(), (np.broadcast_to(base[:-1] + i, (n - 1, 2, 2)).ravel(),
                                           np.broadcast_to(base[1:] + j, (n - 1, 2, 2)).ravel())), (2 * n, 2 * n))
        h = (diag + up + up.conj().T).tocsc()
        z = e + 1j * sigma * delta
        h.setdiag(h.diagonal() - z)
        rhs = np.zeros(2 * n, complex)
        rhs[2 * far:2 * far + 2] = g
        u = splu(h).solve(rhs).reshape(n, 2)
        sites = np.arange(-far, far + 1)
        psi = np.einsum("nki,ij->nkj", yk[lo:lo + n, :2], c)
        gj = (basis[:2] @ c).conj().T @ g
        for side in (1, -1):
            on = side * sites > 0
            sel = sigma * side * bj < 0
            decay = np.exp(-delta * np.abs(sites[on])[:, None] / np.abs(bj[sel]))
            pred = np.einsum("nkj,nj,j->nk", psi[on][:, :, sel], decay, 1j * sigma * gj[sel] / np.abs(bj[sel]))
            rows.append((delta, side, np.linalg.norm(u[on] - pred) / np.linalg.norm(u[on])))
    return e, sigma, r, bj, split, rows


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as pool:
        out = list(pool.map(run, [(0.1, 1), (0.1, -1), (2.2, 1), (2.2, -1), (-2.3, 1), (-2.3, -1)]))
    ok = True
    for e, sigma, r, bj, split, rows in out:
        err = np.array([x[2] for x in rows]).reshape(4, 2)
        print(f"E={e} sigma={sigma:+d}: positive exponents {r}, b = {bj.round(5)}, difference of the two means {split:.1e}")
        print("   errors (right, left) at delta = 0.02 (a quarter each time):",
              *(f"({x:.4f}, {y:.4f})" for x, y in err))
        ok &= r == (0 if e == 0.1 else 1) and bool(np.all(err[1:] < 0.7 * err[:-1])) and err[3].max() < 0.05
    print("ALL PASS" if ok else "FAIL")
    assert ok

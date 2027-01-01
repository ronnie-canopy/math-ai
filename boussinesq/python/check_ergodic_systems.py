"""Theorem VII.4.10: ergodic first-order systems i J y' - R y of any signature (p, q).

A. Periodic systems (a periodic system with a uniform phase is ergodic). The rank of the spectral matrix K at E + i0,
   from the Weyl spaces, against the number of Floquet multipliers on the unit circle, n - 2r.
B. Independent random cells, energy E + i eps. T_p from the growth of a frame against eps E tr M, where M is the Gram
   matrix of a J-orthonormal frame of the left Weyl space. The bounds of the proof for the p - r smallest eigenvalues
   of M and the q - r smallest of the Gram matrix M_N of the right Weyl space, and the bound of the projection P.
C. The same cells as eps decreases: the p - r smallest eigenvalues keep a bounded mean, the largest ones do not, and
   the second eigenvalue of K becomes small against the first one for signature (2, 1).
"""

import sys

import numpy as np

FAILED = []


def report(name, ok, text):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {text}")
    if not ok:
        FAILED.append(name)


def signature(p, q):
    return np.diag([1.0] * p + [-1.0] * q).astype(complex)


def random_form(rng, p, q):
    """An invertible Hermitian J of signature (p, q), not a multiple of an involution."""
    n = p + q
    s = np.eye(n) + 0.3 * (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(n)
    return s.conj().T @ signature(p, q) @ s


def hermitian(rng, shape, n, size):
    a = rng.normal(size=(*shape, n, n)) + 1j * rng.normal(size=(*shape, n, n))
    return size * (a + np.swapaxes(a.conj(), -1, -2)) / 2


def flow(J, R, lam, t):
    """exp(t A), A = -i J^{-1}(R + lam), for a stack of constant matrices R."""
    n = J.shape[0]
    w, v = np.linalg.eig(-1j * np.linalg.solve(J, R + lam * np.eye(n)))
    return (v * np.exp(t * w)[..., None, :]) @ np.linalg.inv(v)


def adj(a):
    return np.swapaxes(a.conj(), -1, -2)


def frame(J, Y, sign):
    """W spanning the columns of Y with W* J W = sign."""
    g = sign * adj(Y) @ J @ Y
    c = np.linalg.cholesky((g + adj(g)) / 2)
    return Y @ np.linalg.inv(adj(c))


def spectral_matrix(J, V, N):
    n = J.shape[0]
    p = V.shape[-1]
    B = np.concatenate([V, N], axis=-1)
    d = np.diag([1.0] * p + [0.0] * (n - p))
    P = B @ d @ np.linalg.inv(B)
    Ji = np.linalg.inv(J)
    return P, (P @ Ji + adj(P @ Ji) - Ji) / 2


def part_a(rng):
    counts, bad, worst = {}, 0, 0.0
    total = 0
    for p, q in [(1, 1), (2, 1), (1, 2), (3, 1), (2, 2), (3, 2)]:
        n = p + q
        for _ in range(12):
            J = random_form(rng, p, q)
            R = hermitian(rng, (4,), n, 2.0)
            for E in rng.uniform(-3, 3, size=4):

                def monodromy(lam, R=R, J=J, n=n):
                    m = np.eye(n)
                    for f in flow(J, R, lam, 0.5):
                        m = f @ m
                    return m

                mods = np.abs(np.linalg.eigvals(monodromy(E)))
                logs = np.abs(np.log(mods))
                # skip energies close to a band edge
                if np.any((logs > 1e-7) & (logs < 2e-2)):
                    continue
                zero = int(np.sum(logs <= 1e-7))
                sv = []
                for eps in (1e-5, 1e-7):
                    w, v = np.linalg.eig(monodromy(E + 1j * eps))
                    grow = np.abs(w) > 1
                    if grow.sum() != p:
                        break
                    sv.append(np.linalg.svd(spectral_matrix(J, v[:, grow], v[:, ~grow])[1], compute_uv=False))
                if len(sv) < 2:
                    bad += 1
                    continue
                # a singular value of K(E + i0) is zero if it is proportional to eps, nonzero if it does not change
                change = sv[1] / sv[0]
                rank = int(np.sum(change > 0.5))
                worst = max(worst, np.max(np.minimum(change, np.abs(change - 1))))
                bad += rank != zero or zero < abs(p - q)
                total += 1
                counts[(p, q, zero)] = counts.get((p, q, zero), 0) + 1
    report("A", bad == 0 and total > 150 and worst < 0.1, f"{total} periodic cases, rank K = n - 2r in all but {bad}; "
           f"ratios of singular values at heights 1e-7 and 1e-5 within {worst:.1e} of 0 or 1; cases (p, q, n - 2r): {counts}")


GAUSS_X, GAUSS_W = np.polynomial.legendre.leggauss(6)


def cells(rng, J, p, eps, samples, length, burn, E=0.4, size=1.5):
    """Averages over samples and cells of length 1 of the quantities in the proof."""
    n = J.shape[0]
    q = n - p
    lam = E + 1j * eps
    R = hermitian(rng, (length, samples), n, size)
    F = flow(J, R, lam, 1.0)
    Fi = np.linalg.inv(F)
    start = rng.normal(size=(samples, n, n)) + 1j * rng.normal(size=(samples, n, n))
    # exponents from the full QR recursion
    Q = np.linalg.qr(start)[0]
    logs = np.zeros(n)
    # left Weyl space forward from a J-positive start, right Weyl space backward from a J-negative one
    d, u = np.linalg.eigh(J)
    V = np.broadcast_to(u[:, d > 0], (samples, n, p)).copy()
    N = np.broadcast_to(u[:, d < 0], (samples, n, q)).copy()
    right = [None] * (length + 1)
    for j in range(length - 1, -1, -1):
        N = np.linalg.qr(Fi[j] @ N)[0]
        right[j] = N
    m_low, m_all, n_low, proj, ratio = [], [], [], 0.0, []
    for j in range(length - burn):
        Q, r = np.linalg.qr(F[j] @ Q)
        if j >= burn:
            logs += np.log(np.abs(np.diagonal(r, axis1=-2, axis2=-1))).mean(0)
            em, en = 0.0, 0.0
            for x, w in zip(GAUSS_X, GAUSS_W, strict=True):
                f = flow(J, R[j], lam, (x + 1) / 2)
                WV, WN = frame(J, f @ V, 1), frame(J, f @ right[j], -1)
                em = em + w / 2 * np.linalg.eigvalsh(adj(WV) @ WV)
                en = en + w / 2 * np.linalg.eigvalsh(adj(WN) @ WN)
            m_all.append(em.mean(0))
            n_low.append(en.mean(0))
            WV = frame(J, V, 1)
            P, K = spectral_matrix(J, WV, right[j])
            top = np.linalg.eigvalsh(adj(WV) @ WV)[:, -1]
            proj = max(proj, np.max(np.linalg.norm(P, 2, axis=(-2, -1)) / (3 * np.linalg.norm(J, 2) * top)))
            k = np.linalg.eigvalsh(K)
            ratio.append(k[:, -2] / k[:, -1])
            m_low.append(k[:, 0].min())
        V = np.linalg.qr(F[j] @ V)[0]
    steps = length - 2 * burn
    return logs / steps, np.mean(m_all, 0), np.mean(n_low, 0), proj, min(m_low), np.median(ratio)


def part_b(rng):
    for p, q in [(2, 1), (1, 2), (3, 1), (2, 2)]:
        n, r, eps = p + q, min(p, q), 0.2
        J = random_form(rng, p, q)
        g, m, mn, proj, low, _ = cells(rng, J, p, eps, 300, 260, 50)
        Tp = g[:p].sum()
        err = abs(Tp - eps * m.sum()) / Tp
        errn = abs(-g[p:].sum() - eps * mn.sum()) / Tp
        # partial sums: the l smallest eigenvalues are bounded by the l smallest exponents
        slack = min([g[p - k:p].sum() - eps * m[:k].sum() for k in range(1, p + 1)]
                    + [-g[p:p + k].sum() - eps * mn[:k].sum() for k in range(1, q + 1)])
        tol = 0.02 * Tp
        floor = eps / np.linalg.norm(J, 2)
        ok = err < 0.02 and errn < 0.02 and slack > -tol and proj <= 1 and low > -1e-9
        ok = ok and g[p - 1] > floor - tol and g[p] < -floor + tol
        report(f"B ({p},{q})",
               ok, f"T_p = {Tp:.4f}, eps E tr M off by {err:.1e}, right side by {errn:.1e}; least slack "
               f"{slack:.1e}; |P|/(3|J| max M) <= {proj:.2f}; least eigenvalue of K {low:.1e}; r = {r} of n = {n}")


def part_c(rng):
    p, q = 2, 1
    J = random_form(rng, p, q)
    rows = []
    for eps in (0.1, 0.03, 0.01, 0.003):
        g, m, _, _, _, ratio = cells(rng, J, p, eps, 200, 500, 120)
        rows.append((eps, m[0], m[1], (g[:2].sum() - g[0]) / eps, eps * m.sum(), ratio))
        print("     eps = {:.3f}: E smallest eigenvalue of M {:.3f}, largest {:.1f}, (T_2 - T_1)/eps {:.3f}, eps E tr M {:.4f},"
              " median k2/k1 {:.2e}".format(*rows[-1]))
    a = np.array(rows)
    ok = a[:, 1].max() < 2 * a[:, 1].min() and a[-1, 2] > 10 * a[0, 2] and np.all(np.diff(a[:, 5])
                                                                                  < 0) and a[-1, 5] < 0.05
    report("C", ok, "one bounded and one unbounded eigenvalue, K close to rank one")


if __name__ == "__main__":
    gen = np.random.default_rng(20261226)
    part_a(gen)
    part_b(gen)
    part_c(gen)
    print("ALL PASS" if not FAILED else f"FAILED: {FAILED}")
    sys.exit(bool(FAILED))

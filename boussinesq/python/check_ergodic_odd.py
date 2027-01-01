"""Proposition VII.4.1: ergodic coefficients of odd order n = 2k + 1; Lyapunov exponents and a.c. multiplicity.

Claims tested, for n = 5 and quasi-periodic coefficients:
  * the Lyapunov exponents at real lam are symmetric, gamma_j = -gamma_{n+1-j}, with gamma_{k+1} = 0 and sum zero;
  * the Lagrange form of Lemma VII.2.1(ii), with the derivatives of the coefficients, is conserved: B(f, g) constant for
    H f = lam f, H g = conj(lam) g (a test of the variable-coefficient matrix B(x) used below);
  * with r = #{j <= k: gamma_j > 0}, the rank of K(lam + i0) (Theorem VII.2.4) satisfies 1 <= rank <= n - 2r;
    the rank is read off from the eigenvalues of K(lam + i eps), eps = 0.16, 0.04, 0.01: those that stay are counted,
    those that fall like eps (ratio 1/16) are not.

H = i d^5 + (i/2)(a d^3 + d^3 a) + (i/2)(b d + d b), so h_3 = i a, h_2 = (3i/2) a', h_1 = (3i/2) a'' + i b,
h_0 = (i/2) a''' + (i/2) b'. Two families: a weak quasi-periodic perturbation of a = 5,
b = 4 (whose constant operator has 5, 3, 1 real roots of the symbol at lam = 0.3, 2.5, 40) and a strong one around a =
0, b = 0. The Weyl spaces: V(lam + i eps) is the p_+ = 3 dimensional space of solutions decaying at -infinity,
obtained by integrating 3 vectors forward from -L to 0 with QR after every unit step (it is the dominant subspace
forward); U = N_+(lam - i eps) likewise backward from +L. L = 100 / eps, and convergence is checked by a second start at
3/4 of the length.
Trap: the gap gamma_3 - gamma_4 at lam + i eps is about eps / 4 where the middle exponents vanish at lam,
so the dominant subspace converges like exp(-eps L / 4);
the first version (L = 400, 700, 1200 at eps = 0.04, 0.02, 0.01) was not converged.
Trap: Lyapunov exponents near zero converge like 1/L; r counts only exponents above 0.03.
"""

import math

import julia_transfer as jt
import numpy as np
from scipy.integrate import solve_ivp

N = 5
S2 = math.sqrt(2)


def family(kind: str):
    if kind == "weak":
        a0, b0, ea, eb = 5.0, 4.0, 0.6, 0.5
    else:
        a0, b0, ea, eb = 0.0, 0.0, 6.0, 4.0
    tp = 2 * math.pi

    def coeffs(x: float):
        c1, s1 = math.cos(tp * x), math.sin(tp * x)
        c2, s2 = math.cos(tp * S2 * x + 0.3), math.sin(tp * S2 * x + 0.3)
        w1, w2 = tp, tp * S2
        a = [a0 + ea * (0.6 * c1 + 0.4 * c2),
             ea * (-0.6 * w1 * s1 - 0.4 * w2 * s2),
             ea * (-0.6 * w1**2 * c1 - 0.4 * w2**2 * c2),
             ea * (0.6 * w1**3 * s1 + 0.4 * w2**3 * s2)]
        b = [b0 + eb * (0.5 * s1 + 0.5 * c2), eb * (0.5 * w1 * c1 - 0.5 * w2 * s2)]
        h = [0.5j * a[3] + 0.5j * b[1], 1.5j * a[2] + 1j * b[0], 1.5j * a[1], 1j * a[0], 0.0, 1j]
        # derivatives of h_j needed by B: h_3', h_3'', h_2'
        dh = {(3, 1): 1j * a[1], (3, 2): 1j * a[2], (2, 1): 1.5j * a[2]}
        return h, dh

    coeffs.transfer_kind = kind
    return coeffs


def Bmat(coeffs, x: float) -> np.ndarray:
    """Lemma VII.2.1(ii): B(f, g) = -i sum_j sum_{m<j} (-1)^m f^{(j-1-m)} (h_j conj g)^{(m)}; entry (b, a) multiplies
    f^{(a)} conj(g^{(b)})."""
    h, dh = coeffs(x)
    Bm = np.zeros((N, N), complex)
    for j in range(1, N + 1):
        for m in range(j):
            for l in range(m + 1):
                der = m - l
                hv = h[j] if der == 0 else dh.get((j, der), 0.0)
                Bm[l, j - 1 - m] += -1j * (-1) ** m * math.comb(m, l) * hv
    return Bm


def rhs_factory(coeffs, lam: complex):
    def rhs(x, y):
        h, _ = coeffs(x)
        W = y.reshape(N, -1)
        top = -1j * (lam * W[0] - sum(h[j] * W[j] for j in range(N)))
        return np.vstack([W[1:], top[None, :]]).ravel()

    return rhs


def step(coeffs, lam, W, x0, x1, rtol=1e-10):
    if jt.ENABLED and hasattr(coeffs, "transfer_kind"):
        return jt.step(coeffs.transfer_kind, lam, W, x0, x1, rtol)
    sol = solve_ivp(rhs_factory(coeffs, lam), (x0, x1), W.ravel(), method="DOP853", rtol=rtol, atol=rtol * 1e-2)
    return sol.y[:, -1].reshape(N, -1)


def sample_jets(coeffs, lam, W, grid, rtol=1e-11):
    """Frame at every grid point. The first point is the initial time."""
    if jt.ENABLED and hasattr(coeffs, "transfer_kind"):
        return jt.samples(coeffs.transfer_kind, lam, W, grid, rtol)
    sol = solve_ivp(rhs_factory(coeffs, lam), (grid[0], grid[-1]), W.ravel(), method="DOP853",
                    rtol=rtol, atol=rtol*1e-2, t_eval=grid)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.y.T.reshape(len(grid), N, -1)


def lyapunov(coeffs, lam: float, L: int, x0: float = 0.0) -> np.ndarray:
    Q = np.eye(N, dtype=complex)
    if jt.ENABLED and hasattr(coeffs, "transfer_kind"):
        rates = jt.flow(coeffs.transfer_kind, lam, Q, x0 + np.arange(L+1))[1]
        return np.sort(rates)[::-1]
    acc = np.zeros(N)
    for i in range(L):
        Y = step(coeffs, lam, Q, x0 + i, x0 + i + 1)
        Q, R = np.linalg.qr(Y)
        acc += np.log(np.abs(np.diag(R)))
    return np.sort(acc / L)[::-1]


def dominant(coeffs, lam: complex, x_start: float, x_end: float, dim: int) -> np.ndarray:
    rng = np.random.default_rng(1)
    Q, _ = np.linalg.qr(rng.standard_normal((N, dim)) + 1j * rng.standard_normal((N, dim)))
    sgn = 1 if x_end > x_start else -1
    nsteps = int(abs(x_end - x_start))
    if jt.ENABLED and nsteps and hasattr(coeffs, "transfer_kind"):
        return jt.flow(coeffs.transfer_kind, lam, Q, x_start + sgn*np.arange(nsteps+1))[0]
    for i in range(nsteps):
        a = x_start + sgn * i
        Q, _ = np.linalg.qr(step(coeffs, lam, Q, a, a + sgn))
    return Q


def K_matrix(V, U, Bm):
    S = U.conj().T @ Bm @ V
    P = V @ np.linalg.solve(S, U.conj().T @ Bm)
    Bi = np.linalg.inv(Bm)
    K = 0.5 * (P @ Bi + Bi @ P.conj().T - Bi)
    return 0.5 * (K + K.conj().T)


def check_B_conserved() -> None:
    coeffs = family("strong")
    lam = 1.7 + 0.4j
    rng = np.random.default_rng(3)
    f0 = rng.standard_normal(N) + 1j * rng.standard_normal(N)
    g0 = rng.standard_normal(N) + 1j * rng.standard_normal(N)
    vals = []
    for x1 in (0.0, 0.37, 1.1, 2.5):
        f = step(coeffs, lam, f0[:, None], 0.0, x1, 1e-13)[:, 0] if x1 else f0
        g = step(coeffs, np.conj(lam), g0[:, None], 0.0, x1, 1e-13)[:, 0] if x1 else g0
        vals.append(g.conj() @ Bmat(coeffs, x1) @ f)
    spread = max(abs(v - vals[0]) for v in vals) / abs(vals[0])
    ev = np.linalg.eigvalsh(0.5 * (Bmat(coeffs, 0.37) + Bmat(coeffs, 0.37).conj().T))
    assert spread < 1e-8 and (np.sum(ev > 0), np.sum(ev < 0)) == (3, 2), (spread, ev)
    print(f"(0) B(f, g) conserved along x to {spread:.1e} (relative), signature (3, 2)")


EPS = (0.16, 0.04, 0.01)


def job(item):
    """One unit of work for parallel.pmap: ("lyap", kind, lam, 0) or ("K", kind, lam, eps);
    returns 5 values and conv."""
    what, kind, lam, eps = item
    coeffs = family(kind)
    if what == "lyap":
        return np.r_[lyapunov(coeffs, lam, 1500), 0.0]
    L = int(100 / eps)
    V = dominant(coeffs, lam + 1j * eps, -L, 0, 3)
    U = dominant(coeffs, lam - 1j * eps, L, 0, 3)
    V2 = dominant(coeffs, lam + 1j * eps, -int(0.75 * L), 0, 3)
    U2 = dominant(coeffs, lam - 1j * eps, int(0.75 * L), 0, 3)
    conv = max(np.linalg.norm(V @ V.conj().T - V2 @ V2.conj().T, 2),
               np.linalg.norm(U @ U.conj().T - U2 @ U2.conj().T, 2))
    return np.r_[np.sort(np.linalg.eigvalsh(K_matrix(V, U, Bmat(coeffs, 0.0))))[::-1], conv]


def main() -> None:
    from parallel import pmap

    check_B_conserved()
    cases = [("weak", 0.3), ("weak", 2.5), ("weak", 40.0), ("strong", 0.5), ("strong", 6.0), ("strong", -25.0)]
    items = [("lyap", kind, lam, 0.0) for kind, lam in cases] + [("K", kind, lam, e) for kind, lam in cases
                                                                 for e in EPS]
    out = dict(zip(items, pmap(job, items), strict=True))
    print("(A, B) exponents (L = 1500) and the rank of K(lam + i0)")
    for kind, lam in cases:
        g = out[("lyap", kind, lam, 0.0)][:N]
        assert abs(g.sum()) < 1e-6
        assert np.allclose(g, -g[::-1], atol=0.02), g
        assert abs(g[2]) < 0.02
        r = int(np.sum(g[:2] > 0.03))
        eig = {e: out[("K", kind, lam, e)][:N].real for e in EPS}
        conv = max(out[("K", kind, lam, e)][N].real for e in EPS)
        assert conv < 1e-4, conv
        ratio = eig[0.01] / eig[0.16]
        stay = int(np.sum(ratio > 0.3))
        assert np.all(eig[0.01] > -1e-6)
        assert 1 <= stay <= N - 2 * r, (kind, lam, g, eig)
        if r == 2:
            assert stay == 1
        print(f"  {kind:6s} lam = {lam:6.1f}: gamma = {np.array2string(g, precision=3)}, r = {r}, "
              f"eigenvalues of K at eps = 0.01: {np.array2string(eig[0.01], precision=4)}, "
              f"ratios to eps = 0.16: {np.array2string(ratio, precision=2)}, rank {stay} <= {N - 2 * r} (converged to {conv:.0e})")
    print("ALL PASS")


if __name__ == "__main__":
    main()

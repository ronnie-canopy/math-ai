"""Lemma III.4.5: the Weyl spaces split the cocycle, Re w = T, and the Gramian over epsilon is monotone in a graph normalization.

Setting: H = i d^n + sum_{j <= n-2} h_j d^j of odd order n, lam = E + i eps, V = jets at 0 of N_-(lam) (dimension p_+),
N_+ = jets of N_+(lam) (dimension p_-), B the form of Lemma III.3.1(ii) (entry (b, a) multiplies f^(a) conj(g^(b))).

Claims tested:
 (i)  B >= c on V and B <= -c on N_+ (unit vectors), so the angle between them is bounded below, the spectrum of the cocycle
      splits, the exponents on V are >= 0 and those on N_+ are <= 0: kappa_i = gamma_i(lam) for i <= p_+, Re w = T(lam).
 (ii) If p_+ = p_- + 1, write B = [[0, I, 0], [I, 0, 0], [0, 0, 1]] in a basis (n_i, n'_i, c) and V as the graph
      a = M (b, c) over the last p_+ coordinates; then Gamma = W^* B W = P_b^* M + M^* P_b + P_c^* P_c is the imaginary part of
      the analytic matrix function 2 i P_b^* M + i P_c^* P_c, and Gamma(E + i eps)/eps is nonincreasing in eps (Loewner order).
      If p_+ = p_- - 1, the same for the complement V^perp = N_-(conj lam) with -B (anti-analytic in lam; same monotonicity).

A. Constant coefficients (closed form: V is spanned by the exponentials e^{zeta x} with Re zeta > 0), n = 3 (symbol k^3 - 12 k,
   bad case), n = 5 (a = 5, b = 4 as in check_acmult_odd.py; good case), n = 7 (symbol k(k^2 - 1)(k^2 - 4)(k^2 - 9); bad case):
   the conservation of B at real lam (orientation of the form), the canonical form, the identity for Gamma, the Cauchy-Riemann
   equations for M (finite differences), and monotonicity over eps = 0.4, 0.2, ..., 0.0125 at several E (including energies
   where all roots of the symbol are real, where Gamma/eps blows up as eps -> 0).
B. n = 5, the quasi-periodic weak coefficients of check_ergodic_odd.py (no closed form), E = 2.5 (r = 1) and E = 0.3
   (all exponents zero): V and N_+ as dominant subspaces of orbits of length 120/eps; (i) the smallest eigenvalue of B on V and
   the largest on N_+ for orthonormal bases, and the angle; the exponents of the cocycle on V against the top three of the full
   cocycle over [0, 1500]; (ii) monotonicity of Gamma/eps at x = 0 for eps = 0.2, 0.1, 0.05, 0.025.

Run from spectral/checks: python check_weyl_split.py   (about 2 minutes on 7 cores)
"""

import math

import numpy as np
from check_ergodic_odd import Bmat, dominant, family, step
from parallel import pmap
from scipy.linalg import expm


def herm(M):
    return 0.5 * (M + M.conj().T)


# ---------- constant coefficients, any odd order ----------


def h_from_symbol(c):
    """Symbol sigma(k) = sum c_j k^j (real c_j, c_n = 1): H e^{ikx} = sigma(k) e^{ikx}, so h_j = c_j / i^j."""
    return {j: cj / (1j) ** j for j, cj in enumerate(c) if cj != 0}


def b_const(h, n):
    Bm = np.zeros((n, n), complex)
    for j, hj in h.items():
        if j == 0:
            continue
        for m in range(j):
            Bm[m, j - 1 - m] += -1j * (-1) ** m * hj
    return Bm


def companion(h, n, lam):
    A = np.zeros((n, n), complex)
    A[:-1, 1:] = np.eye(n - 1)
    # i u^(n) + sum_{j<n} h_j u^(j) = lam u, h_n = i
    for j in range(n):
        A[-1, j] = (lam * (j == 0) - h.get(j, 0)) / 1j
    return A


def weyl_const(h, n, lam):
    """Jets at 0 of N_-(lam): eigenvectors of the companion matrix with Re zeta > 0."""
    vals, vecs = np.linalg.eig(companion(h, n, lam))
    idx = np.argsort(-vals.real)
    vals, vecs = vals[idx], vecs[:, idx]
    p = int((vals.real > 0).sum())
    return vecs[:, :p], vals


def canonical(Bm):
    """T with T^* B T = [[0, I, 0], [I, 0, 0], [0, 0, s]] (s = +1 or -1 or absent); returns T, sizes."""
    d, U = np.linalg.eigh(herm(Bm))
    pos = [U[:, i] / math.sqrt(d[i]) for i in range(len(d)) if d[i] > 0]
    neg = [U[:, i] / math.sqrt(-d[i]) for i in range(len(d)) if d[i] < 0]
    q = min(len(pos), len(neg))
    ns = [pos[i] + neg[i] for i in range(q)]
    nps = [(pos[i] - neg[i]) / 2 for i in range(q)]
    rest = pos[q:] + neg[q:]
    T = np.column_stack(ns + nps + rest)
    return T, q


def graph_gamma(W, Bm):
    """Gamma in the graph normalization of the B-positive space ran W, dim W = q + 1 where T^* B T has a +1 block."""
    T, q = canonical(Bm)
    C = np.linalg.solve(T, W)
    assert C.shape[1] == q + 1
    Wg = C @ np.linalg.inv(C[q:, :])  # graph over the last q + 1 coordinates
    M = Wg[:q, :]
    Bc = herm(T.conj().T @ Bm @ T)
    G = herm(Wg.conj().T @ Bc @ Wg)
    Pb = np.hstack([np.eye(q), np.zeros((q, 1))])
    Pc = np.zeros((1, q + 1))
    Pc[0, -1] = 1
    G2 = Pb.T @ M + M.conj().T @ Pb + Pc.T @ Pc
    return G, M, np.abs(G - G2).max() / max(1.0, np.abs(G).max())


def positive_space(W, Bm, lam_dim_plus):
    """The space to normalize: V itself (with B) if dim V = p_- + 1, else V^perp (with -B)."""
    n = Bm.shape[0]
    p = W.shape[1]
    if p == n - p + 1:
        return W, Bm
    # V^perp = null space of W^* B
    _, _, vh = np.linalg.svd(W.conj().T @ Bm)
    Wp = vh[p:].conj().T
    return Wp, -Bm


def monotone_ok(gammas, epss):
    """Gamma(eps)/eps nonincreasing in eps: Gamma(delta)/delta - Gamma(eps)/eps >= 0 for delta < eps (epss decreasing)."""
    worst = np.inf
    for a in range(len(epss) - 1):
        D = herm(gammas[a + 1] / epss[a + 1] - gammas[a] / epss[a])
        scale = np.abs(gammas[a + 1] / epss[a + 1]).max()
        worst = min(worst, np.linalg.eigvalsh(D).min() / scale)
    return worst


def part_a() -> None:
    symbols = {
        3: [0, -12, 0, 1],
        5: None,
        7: list(np.polynomial.polynomial.polyfromroots([0, 1, -1, 2, -2, 3, -3]).real),
    }
    epss = [0.4, 0.2, 0.1, 0.05, 0.025, 0.0125]
    for n, c in symbols.items():
        if n == 5:
            # H = i d^5 + (i/2)(a d^3 + d^3 a) + (i/2)(b d + d b), a = 5, b = 4: h_3 = 5i, h_1 = 4i
            h = {5: 1j, 3: 5j, 1: 4j}
        else:
            h = h_from_symbol(c)
        Bm = b_const(h, n)
        assert np.abs(Bm - Bm.conj().T).max() < 1e-12
        # orientation: B conserved along pairs of solutions at real lam
        A = companion(h, n, 0.7)
        X = np.random.default_rng(n).standard_normal((n, 2))
        Wx = expm(1.3 * A) @ X
        assert np.abs(Wx.conj().T @ Bm @ Wx - X.conj().T @ Bm @ X).max() < 1e-8
        d = np.linalg.eigvalsh(Bm)
        pplus = int((d > 0).sum())
        worst_all, cr_all, id_all = np.inf, 0.0, 0.0
        for E in (-3.0, 0.3, 2.5, 20.0):
            gam = []
            for eps in epss:
                W, vals = weyl_const(h, n, E + 1j * eps)
                assert W.shape[1] == pplus  # dim N_-(lam) = p_+
                assert vals[:pplus].real.min() > 0 > vals[pplus:].real.max()  # exponents on V >= 0 >= on N_+
                # (i) B positive on V, exponents on V = top p_+ real parts (>= 0 > the others)
                Q, _ = np.linalg.qr(W)
                assert np.linalg.eigvalsh(herm(Q.conj().T @ Bm @ Q)).min() > 0
                Wp, Bp = positive_space(W, Bm, pplus)
                G, M, idg = graph_gamma(Wp, Bp)
                id_all = max(id_all, idg)
                gam.append(G)
                # Cauchy-Riemann for M (analytic in lam for V, in conj lam for V^perp)
                hstep = 1e-6
                M_E = graph_gamma(positive_space(weyl_const(h, n, E + hstep + 1j * eps)[0], Bm, pplus)[0], Bp)[1]
                M_e = graph_gamma(positive_space(weyl_const(h, n, E + 1j * (eps + hstep))[0], Bm, pplus)[0], Bp)[1]
                dE, de = (M_E - M) / hstep, (M_e - M) / hstep
                sgn = 1 if Wp is W else -1
                cr_all = max(cr_all, np.abs(de - sgn * 1j * dE).max() / max(1.0, np.abs(dE).max()))
            worst_all = min(worst_all, monotone_ok(gam, epss))
        assert id_all < 1e-10 and cr_all < 1e-4 and worst_all > -1e-9, (n, id_all, cr_all, worst_all)
        case = "V with B" if 2 * pplus == n + 1 else "V^perp with -B"
        print(f"A. n = {n}, signature ({pplus}, {n - pplus}), normalized {case}: Gamma identity {id_all:.1e}, Cauchy-Riemann "
              f"{cr_all:.1e}, smallest eigenvalue of Gamma(delta)/delta - Gamma(eps)/eps (relative) {worst_all:.1e} >= 0")


def weyl_job(item):
    E, eps = item
    coeffs = family("weak")
    lam = E + 1j * eps
    length = int(120 / eps)
    V = dominant(coeffs, lam, -length, 0, 3)
    Np = dominant(coeffs, lam, length, 0, 2)
    V2 = dominant(coeffs, lam, -int(0.75 * length), 0, 3)
    conv = np.linalg.norm(V @ V.conj().T - V2 @ V2.conj().T, 2)
    return np.concatenate([V.ravel(), Np.ravel(), [conv]])  # pmap needs arrays of one shape


def expo_job(item):
    E, eps, L = item
    coeffs = family("weak")
    lam = E + 1j * eps
    V = dominant(coeffs, lam, -int(120 / eps), 0, 3)
    Qv, Qf = V, np.eye(5, dtype=complex)
    av, af = np.zeros(3), np.zeros(5)
    for i in range(L):
        Qv, Rv = np.linalg.qr(step(coeffs, lam, Qv, i, i + 1))
        Qf, Rf = np.linalg.qr(step(coeffs, lam, Qf, i, i + 1))
        av += np.log(np.abs(np.diag(Rv)))
        af += np.log(np.abs(np.diag(Rf)))
    return np.concatenate([np.sort(av / L)[::-1], np.sort(af / L)[::-1]])


def part_b() -> None:
    coeffs = family("weak")
    Bm = herm(Bmat(coeffs, 0.0))
    epss = [0.2, 0.1, 0.05, 0.025]
    items = [(E, e) for E in (2.5, 0.3) for e in epss]
    res = dict(zip(items, pmap(weyl_job, items), strict=True))
    for E in (2.5, 0.3):
        gam, cmin, angle, convmax = [], np.inf, np.inf, 0.0
        for e in epss:
            r = res[(E, e)]
            V, Np, conv = r[:15].reshape(5, 3), r[15:25].reshape(5, 2), r[25].real
            convmax = max(convmax, conv)
            bv = np.linalg.eigvalsh(herm(V.conj().T @ Bm @ V)).min()
            bn = np.linalg.eigvalsh(herm(Np.conj().T @ Bm @ Np)).max()
            assert bv > 0 > bn, (E, e, bv, bn)
            cmin = min(cmin, bv, -bn)
            angle = min(angle, np.linalg.svd(np.hstack([V, Np]), compute_uv=False).min())
            G, _, idg = graph_gamma(V, Bm)
            assert idg < 1e-8
            gam.append(G)
        worst = monotone_ok(gam, epss)
        assert convmax < 1e-6 and worst > -1e-6, (E, convmax, worst)
        print(f"B. E = {E}: Weyl spaces converged to {convmax:.0e}; B >= {cmin:.1e} on V and <= -{cmin:.1e} on N_+ (unit "
              f"vectors), smallest singular value of (V, N_+) {angle:.3f}; Gamma/eps monotone (worst {worst:.1e})")
    L = 1500
    items = [(2.5, 0.1, L), (0.3, 0.1, L)]
    for (E, e, _), r in zip(items, pmap(expo_job, items), strict=True):
        kv, kf = r[:3], r[3:]
        diff = np.abs(np.cumsum(kv) - np.cumsum(kf[:3])).max()
        assert kv.min() > -2e-3 and kf[3] < 2e-3 and diff < 5e-3, (E, kv, kf)
        print(f"   lam = {E} + {e}i: exponents on V " + ", ".join(f"{v:.4f}" for v in kv) + "; full cocycle "
              + ", ".join(f"{v:.4f}" for v in kf) + f"; partial sums agree to {diff:.1e}")


def main() -> None:
    part_a()
    part_b()
    print("ALL PASS")


if __name__ == "__main__":
    main()

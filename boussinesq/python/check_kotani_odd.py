"""Theorem VII.4.2: Kotani theory for every odd order n = 2k + 1 where all Lyapunov exponents vanish.

Claims tested:
  (A) exactly, over Q(i): for a form B of signature (p_+, p_-) and maximal B-positive subspaces V, U of dimension p_+,
      with Gram matrices G_V = V^* B V, G_U = U^* B U and pairing S = U^* B V,
        S^* G_U^-1 S - G_V >= 0 (reverse Cauchy-Schwarz), with equality iff V = U, and
        D' = (Q_V + Q_U)/2 - (P + P^dagger) B^-1 / 2 >= 0, Q_V = V G_V^-1 V^*, P the projection onto V along U^perp,
      with D' = 0 iff V = U; and e_1^T D' e_1 = (a + b)/2 - Re(e_1^T P B^-1 e_1). Positivity is decided exactly from the
      characteristic polynomial of the real symmetric matrix of double size (real roots; all >= 0 iff the coefficients
      alternate in sign). n = 3, 5, 7, both signatures, random rational congruences and contractions.
  (B) constant coefficients, n = 3 (q_1 = 12), n = 5 (a = 5, b = 4), n = 7 (symbol xi (xi^2-1)(xi^2-4)(xi^2-9)),
      roots in closed form up to the polynomial solver: w = sum of the p_+ roots zeta with Re zeta > 0 equals m = f'/f,
      a = b = Re w / eps, w' = sum 1/p'(zeta) = -G(0, 0, lam);
      the deficit (a + b)/2 - Im G tends to 0 with eps where all roots of the symbol are real (all exponents zero) and
      grows like 1/eps elsewhere; V(lam + i0) = U(lam + i0) exactly there.
  (C) n = 5, the weak quasi-periodic coefficients of check_ergodic_odd.py (no closed form): along an orbit,
      R = det G_V det G_U / |det S|^2 lies in (0, 1] and (log R)' = 2 eps (a - b) (finite differences); orbit averages:
      Re(avg m) = eps avg a and avg a = avg b up to the boundary terms / L; w' (difference quotient of avg m) = -avg G;
      at lam = 0.3 (exponents all zero, rank 5 in check_ergodic_odd.py) the averaged deficit falls with eps and the
      distance between V and U at x = 0 falls, at lam = 2.5 (r = 1) the deficit grows like 1/eps.
Trap: where the exponents vanish at lam, those at lam + i eps are of order eps (here gamma_3 - gamma_4 is about eps /
4), so the Weyl spaces, found as dominant subspaces of long orbits, need orbits of length about 100 / eps; convergence
is checked.
"""

import math

import julia_transfer as jt
import numpy as np
from check_ergodic_odd import Bmat, dominant, family, step
from flint import fmpq, fmpq_mat

N5 = 5

# ---------------------------------------------------------------- (A) exact algebra over Q(i)


class Gm:
    """Gaussian rational matrix as a pair (Re, Im) of fmpq_mat."""

    def __init__(self, re, im):
        self.re, self.im = re, im

    def __matmul__(self, o):
        return Gm(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def __add__(self, o):
        return Gm(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        return Gm(self.re - o.re, self.im - o.im)

    def scale(self, c):
        return Gm(self.re * c, self.im * c)

    def H(self):
        return Gm(self.re.transpose(), -self.im.transpose())

    def inv(self):
        # (A + iB)^-1 from the real form [[A, -B], [B, A]]
        n = self.re.nrows()
        R = real_form(self).inv()
        re = fmpq_mat(n, n, [R[i, j] for i in range(n) for j in range(n)])
        im = fmpq_mat(n, n, [R[n + i, j] for i in range(n) for j in range(n)])
        return Gm(re, im)

    def is_zero(self):
        return all(self.re[i, j] == 0 and self.im[i, j] == 0 for i in range(self.re.nrows())
                   for j in range(self.re.ncols()))


def real_form(M: Gm) -> fmpq_mat:
    r, c = M.re.nrows(), M.re.ncols()
    out = fmpq_mat(2 * r, 2 * c)
    for i in range(r):
        for j in range(c):
            out[i, j] = M.re[i, j]
            out[i, c + j] = -M.im[i, j]
            out[r + i, j] = M.im[i, j]
            out[r + i, c + j] = M.re[i, j]
    return out


def psd_exact(M: Gm) -> tuple[bool, int]:
    """A Hermitian matrix is PSD iff its real form (real symmetric) is; real-rooted charpoly: all roots >= 0 iff the
    coefficients alternate. Returns (psd, number of zero roots of the real form)."""
    cp = real_form(M).charpoly().coeffs()  # constant term first
    m = len(cp) - 1
    zeros = next(i for i, c in enumerate(cp) if c != 0)
    ok = all(c == 0 or (c > 0) == ((m - i) % 2 == 0) for i, c in enumerate(cp))
    return ok, zeros


def gz(rng, r, c, lo=-3, hi=3):
    return Gm(fmpq_mat(r, c, [fmpq(int(v)) for v in rng.integers(lo, hi + 1, r * c)]),
              fmpq_mat(r, c, [fmpq(int(v)) for v in rng.integers(lo, hi + 1, r * c)]))


def contraction(rng, q, p):
    Z = gz(rng, q, p)
    bound = sum(abs(Z.re[i, j]) + abs(Z.im[i, j]) for i in range(q) for j in range(p)) + 1
    return Z.scale(fmpq(1) / bound)


def eye(n):
    return Gm(fmpq_mat(n, n, [fmpq(int(i == j)) for i in range(n) for j in range(n)]), fmpq_mat(n, n))


def stack(top: Gm, bottom: Gm) -> Gm:
    r1, r2, c = top.re.nrows(), bottom.re.nrows(), top.re.ncols()
    re = fmpq_mat(r1 + r2, c,
                  [top.re[i, j] if i < r1 else bottom.re[i - r1, j] for i in range(r1 + r2) for j in range(c)])
    im = fmpq_mat(r1 + r2, c,
                  [top.im[i, j] if i < r1 else bottom.im[i - r1, j] for i in range(r1 + r2) for j in range(c)])
    return Gm(re, im)


def part_A() -> None:
    rng = np.random.default_rng(7)
    count = 0
    for n in (3, 5, 7):
        k = (n - 1) // 2
        for pp in (k, k + 1):
            pm = n - pp
            J = Gm(fmpq_mat(n, n, [fmpq(1 if i == j < pp else -1 if i == j else 0) for i in range(n)
                                   for j in range(n)]),
                   fmpq_mat(n, n))
            for trial in range(4):
                T = gz(rng, n, n) + eye(n).scale(fmpq(7))
                Ti = T.inv()
                B = T.H() @ J @ T
                Bi = B.inv()
                V = Ti @ stack(eye(pp), contraction(rng, pm, pp))
                Uc = contraction(rng, pm, pp)
                for same in (False, True):
                    U = V if same else Ti @ stack(eye(pp), Uc)
                    GV, GU, S = V.H() @ B @ V, U.H() @ B @ U, U.H() @ B @ V
                    rcs = S.H() @ GU.inv() @ S - GV
                    ok, _ = psd_exact(rcs)
                    assert ok and (rcs.is_zero() == same), (n, pp, trial, same)
                    QV, QU = V @ GV.inv() @ V.H(), U @ GU.inv() @ U.H()
                    P = V @ S.inv() @ U.H() @ B
                    Pd = Bi @ P.H() @ B
                    D = (QV + QU - (P + Pd) @ Bi).scale(fmpq(1, 2))
                    ok, _ = psd_exact(D)
                    assert ok and (D.is_zero() == same), (n, pp, trial, same)
                    # e_1 entry: (a + b)/2 - Re(e_1^T P B^-1 e_1)
                    a, b = QV.re[0, 0], QU.re[0, 0]
                    assert D.re[0, 0] == (a + b) / 2 - (P @ Bi).re[0, 0]
                    count += 1
    print(f"(A) exact over Q(i): reverse Cauchy-Schwarz and D' >= 0, both zero iff V = U, in {count} configurations")


# ---------------------------------------------------------------- (B) constant coefficients


def const_case(n, hcoef, lam):
    """H = i d^n + sum h_j d^j (constant). Returns the data at lam (Im lam > 0)."""
    k = (n - 1) // 2
    pp = k + 1 if k % 2 == 0 else k
    poly = np.zeros(n + 1, complex)  # p(zeta) = i zeta^n + sum h_j zeta^j, highest first
    poly[0] = 1j
    for j, hj in hcoef.items():
        poly[n - j] += hj
    roots = np.roots(poly - np.r_[np.zeros(n), lam])
    rootsb = np.roots(poly - np.r_[np.zeros(n), np.conj(lam)])
    zV = roots[roots.real > 0]
    zU = rootsb[rootsb.real < 0]
    assert len(zV) == pp and len(zU) == pp

    def jet(z):
        return np.array([z**j for j in range(n)])
    W, WU = np.column_stack([jet(z) for z in zV]), np.column_stack([jet(z) for z in zU])

    def coeffs(x):
        h = [hcoef.get(j, 0.0) for j in range(n - 1)] + [0.0, 1j]
        return h, {}

    Bm = Bmat_n(coeffs, 0.0, n)
    GV, GU, S = W.conj().T @ Bm @ W, WU.conj().T @ Bm @ WU, WU.conj().T @ Bm @ W
    a = (W @ np.linalg.solve(GV, W.conj().T))[0, 0].real
    b = (WU @ np.linalg.solve(GU, WU.conj().T))[0, 0].real
    G = 1j * (W @ np.linalg.solve(S, WU.conj().T))[0, 0]
    f = np.linalg.det(W[:pp])
    fp = np.linalg.det(W[list(range(pp - 1)) + [pp]])
    dpoly = np.polyder(poly)
    wprime = sum(1 / np.polyval(dpoly, z) for z in zV)
    return {"w": zV.sum(), "m": fp / f, "a": a, "b": b, "G": G, "wprime": wprime, "W": W, "WU": WU}


def Bmat_n(coeffs, x, n):
    h, dh = coeffs(x)
    Bm = np.zeros((n, n), complex)
    for j in range(1, n + 1):
        for m in range(j):
            for l in range(m + 1):
                der = m - l
                hv = h[j] if der == 0 else dh.get((j, der), 0.0)
                Bm[l, j - 1 - m] += -1j * (-1) ** m * math.comb(m, l) * hv
    return Bm


def proj(W):
    Q, _ = np.linalg.qr(W)
    return Q @ Q.conj().T


def part_B() -> None:
    print("(B) constant coefficients")
    cases = [
        (3, {1: 12j}, [(5.0, True), (20.0, False)]),
        (5, {3: 5j, 1: 4j}, [(0.3, True), (2.5, False), (40.0, False)]),
        (7, {5: 14j, 3: 49j, 1: 36j}, [(0.3, True), (60.0, False)]),
    ]
    for n, hc, lams in cases:
        for E, all_real in lams:
            defs, dists = [], []
            for eps in (1e-2, 1e-3, 1e-4):
                d = const_case(n, hc, E + 1j * eps)
                rw = d["w"].real / eps
                assert abs(d["m"] - d["w"]) < 1e-9 * max(1, abs(d["w"]))
                assert abs(d["a"] - rw) < 1e-7 * max(1, rw) and abs(d["b"] - rw) < 1e-7 * max(1, rw), (
                    d["a"], d["b"], rw)
                assert abs(d["wprime"] + d["G"]) < 1e-8 * max(1, abs(d["G"])), (d["wprime"], d["G"])
                defs.append(0.5 * (d["a"] + d["b"]) - d["G"].imag)
                dists.append(np.linalg.norm(proj(d["W"]) - proj(d["WU"]), 2))
            assert min(defs) >= -1e-9
            if all_real:
                assert defs[2] < 1e-3 * defs[0] + 1e-12 and dists[2] < 1e-3, (defs, dists)
            else:
                assert defs[2] > 50 * defs[0] and dists[2] > 0.1, (defs, dists)
            print(f"  n = {n}, lam = {E:5.1f}: m = w, a = b = Re w/eps, w' = -G; deficit at eps = 1e-2, 1e-3, 1e-4: "
                  f"{defs[0]:.2e}, {defs[1]:.2e}, {defs[2]:.2e}; |P_V - P_U| = {dists[2]:.1e}")


# ---------------------------------------------------------------- (C) quasi-periodic, n = 5


def orbit(coeffs, lam, L0, L, h):
    """V (jets of N_-(lam)) and U (jets of N_+(conj lam)) on the grid 0, h, ..., L: QR-normalized bases."""
    rng = np.random.default_rng(1)
    Q, _ = np.linalg.qr(rng.standard_normal((N5, 3)) + 1j * rng.standard_normal((N5, 3)))
    grid = np.arange(0, L + h / 2, h)
    if jt.ENABLED:
        kind = coeffs.transfer_kind
        U, _ = np.linalg.qr(rng.standard_normal((N5, 3)) + 1j * rng.standard_normal((N5, 3)))
        left = np.r_[np.arange(-L0, 0), grid]
        right = np.r_[np.arange(L + L0, L, -1), grid[::-1]]
        Vs = jt.flow(kind, lam, Q, left, save=True)[2][L0:]
        Us = jt.flow(kind, np.conj(lam), U, right, save=True)[2][L0:]
        return grid, Vs, Us[::-1]
    for i in range(L0):
        Q, _ = np.linalg.qr(step(coeffs, lam, Q, -L0 + i, -L0 + i + 1))
    Vs = [Q]
    for x0 in grid[:-1]:
        Q, _ = np.linalg.qr(step(coeffs, lam, Q, x0, x0 + h))
        Vs.append(Q)
    Q, _ = np.linalg.qr(rng.standard_normal((N5, 3)) + 1j * rng.standard_normal((N5, 3)))
    for i in range(L0):
        Q, _ = np.linalg.qr(step(coeffs, np.conj(lam), Q, L + L0 - i, L + L0 - i - 1))
    Us = [Q]
    for x0 in grid[::-1][:-1]:
        Q, _ = np.linalg.qr(step(coeffs, np.conj(lam), Q, x0, x0 - h))
        Us.append(Q)
    return grid, Vs, Us[::-1]


def pointwise(coeffs, x, W, WU):
    Bm = Bmat(coeffs, x)
    Bm = 0.5 * (Bm + Bm.conj().T)
    GV, GU, S = W.conj().T @ Bm @ W, WU.conj().T @ Bm @ WU, WU.conj().T @ Bm @ W
    a = (W @ np.linalg.solve(GV, W.conj().T))[0, 0].real
    b = (WU @ np.linalg.solve(GU, WU.conj().T))[0, 0].real
    G = 1j * (W @ np.linalg.solve(S, WU.conj().T))[0, 0]
    f = np.linalg.det(W[:3])
    m = np.linalg.det(W[[0, 1, 3]]) / f
    logR = math.log(np.linalg.det(GV).real * np.linalg.det(GU).real / abs(np.linalg.det(S)) ** 2)
    q = math.log(abs(f)) - 0.5 * math.log(np.linalg.det(GV).real)
    return a, b, G, m, logR, q


def trap(vals, h):
    v = np.asarray(vals)
    return h * (v.sum() - 0.5 * (v[0] + v[-1]))


def part_C() -> None:
    print("(C) n = 5, weak quasi-periodic coefficients")
    coeffs = family("weak")
    Bm0 = Bmat(coeffs, 0.0)
    assert np.abs(Bm0 - Bm0.conj().T).max() < 1e-12
    # (C1) R in (0, 1], (log R)' = 2 eps (a - b), averages, w' = -E G, at eps = 0.5
    h, L = 0.05, 300
    for E in (0.3, 2.5):
        eps = 0.5
        res = {}
        for dl in (0.0, 1e-4, -1e-4):
            grid, Vs, Us = orbit(coeffs, E + 1j * eps + dl, 200, L, h)
            res[dl] = [pointwise(coeffs, x, W, WU) for x, W, WU in zip(grid, Vs, Us, strict=True)]
        a, b, G, m, logR, q = (np.array(c) for c in zip(*res[0.0], strict=True))
        assert np.all(logR <= 1e-10) and logR.min() > -50, (logR.max(), logR.min())
        dlogR = np.gradient(logR, h, edge_order=2)
        ident = np.abs(dlogR - 2 * eps * (a - b))[2:-2].max() / np.abs(2 * eps * a).max()
        assert ident < 2e-3, ident
        dq = np.gradient(q, h, edge_order=2)
        ident_q = np.abs(dq - (m.real - eps * a))[2:-2].max() / np.abs(eps * a).max()
        assert ident_q < 2e-3, ident_q

        def avg(v):
            return trap(v, h) / L
        Rew = avg(m).real
        # both differences are boundary terms of the bounded functions q and log R, divided by L
        assert abs(Rew - eps * avg(a)) <= np.ptp(q) / L + 1e-6
        assert abs(avg(a) - avg(b)) * 2 * eps <= np.ptp(logR) / L + 1e-6
        mp = np.array([r[3] for r in res[1e-4]])
        mm = np.array([r[3] for r in res[-1e-4]])
        wprime = (avg(mp) - avg(mm)) / 2e-4
        err = abs(wprime + avg(G))
        assert err < 2e-3 * abs(avg(G)), (wprime, avg(G))
        print(f"  lam = {E} + {eps}i: R in [{math.exp(logR.min()):.3f}, {math.exp(logR.max()):.3f}], (log R)' = 2 eps (a - b) "
              f"to {ident:.1e}, q' = Re m - eps a to {ident_q:.1e} (relative, finite differences; ranges of log R, q: {np.ptp(logR):.1e}, "
              f"{np.ptp(q):.1e}; max |a - b| / max a = {np.abs(a - b).max() / a.max():.1e}), avg a = {avg(a):.5f}, avg b = {avg(b):.5f}, Re w / eps = "
              f"{Rew / eps:.5f}; w' = {wprime:.5f}, -avg G = {-avg(G):.5f} (difference {err:.1e}, orbit of length {L})")
    # (C2) the deficit as eps -> 0. The gap gamma_3 - gamma_4 at lam + i eps is about eps / 4 here,
    # so the Weyl spaces need orbits of length about 100 / eps (trap: 400 at eps = 0.04 leaves an error of 1e-2);
    # convergence is checked by a second start at 3/4 of the length.
    for E, fall in ((0.3, True), (2.5, False)):
        defs, dists, conv = [], [], []
        for eps in (0.16, 0.08, 0.04):
            L0 = int(100 / eps)
            grid, Vs, Us = orbit(coeffs, E + 1j * eps, L0, 100, 0.1)
            V2 = dominant(coeffs, E + 1j * eps, -int(0.75 * L0), 0, 3)
            U2 = dominant(coeffs, E - 1j * eps, int(0.75 * L0) + 100, 0, 3)
            conv.append(max(np.linalg.norm(proj(Vs[0]) - proj(V2), 2), np.linalg.norm(proj(Us[0]) - proj(U2), 2)))
            vals = [pointwise(coeffs, x, W, WU) for x, W, WU in zip(grid, Vs, Us, strict=True)]
            a, b, G = (np.array(c) for c in list(zip(*vals, strict=True))[:3])
            defs.append(trap(0.5 * (a + b) - G.imag, 0.1) / 100)
            dists.append(np.linalg.norm(proj(Vs[0]) - proj(Us[0]), 2))
        assert max(conv) < 1e-4, conv
        if fall:
            assert defs[2] < 0.6 * defs[0] and dists[2] < dists[0], (defs, dists)
        else:
            assert defs[2] > 3 * defs[0] and dists[2] > 0.8 * dists[0] > 0.1, (defs, dists)
        print(f"  lam = {E}: averaged deficit over [0, 100] at eps = 0.16, 0.08, 0.04: {defs[0]:.4f}, {defs[1]:.4f}, "
              f"{defs[2]:.4f}; |P_V - P_U| at x = 0: {dists[0]:.3f}, {dists[1]:.3f}, {dists[2]:.3f} (converged to {max(conv):.0e})")


def main() -> None:
    part_A()
    part_B()
    part_C()
    print("ALL PASS")


if __name__ == "__main__":
    main()

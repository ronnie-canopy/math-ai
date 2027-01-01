"""Theorem VII.4.8 for n = 7: the central exponents vanish at rate O(eps), at r = 1 and at r = 2.

check_strip_odd.py tests the proof of Theorem VII.4.8 for n = 5, where only r = 1 is an intermediate case.
For n = 7 (k = 3) both r = 1 and r = 2 are intermediate (1 <= r <= k - 1),
and r = 2 is the first case with two positive exponents on each
side. Tested here:

H = i d^7 + (i/2)(a d^5 + d^5 a) + (i/2)(b d^3 + d^3 b) + (i/2)(c d + d c), formally self-adjoint, with quasi-periodic
a, b, c (frequencies 1 and sqrt 2, amplitudes 0.15, 0.15, 0.05; no closed form) around a = 7/2, b = 49/16, c = 9/16. The
constant operator has the symbol k^7 - a k^5 + b k^3 - c k = k (k^2 - 1/4)(k^2 - 1)(k^2 - 9/4):
seven real roots at lam = 0, five for lam in (0.0966, 0.1809) (r = 1) and three for lam in (0.1809, 0.7488) (r = 2).
Expanding
(i/2)(f d^m + d^m f) = i f d^m + (i/2) sum_{j >= 1} C(m, j) f^{(j)} d^{m-j} gives the coefficients h_j of H = sum h_j
d^j.
(A first version around k (k^2 - 1)(k^2 - 4)(k^2 - 9), at E = 18 and 60, also passed, but there all increments were
about 0.001: the symbol is so steep that the test could not tell O(eps) from smaller rates.)

A. Real energy E = 0.14 and E = 0.45 (QR over [L, 2L] on one orbit, L = 2000): the exponents are symmetric,
   gamma_j = -gamma_{8-j} (a test that the coefficients above are self-adjoint), and r = 1, resp. r = 2:
   gamma_1 .. gamma_r > 0.05 and the central ones |gamma_j| < 3e-3 for r < j < 8 - r.
B. At E + i eps on the same orbit, eps = 0.02 ... 0.0025, with T_j = gamma_1 + ... + gamma_j:
       c(eps) = (T_4 - T_r)(E + i eps)/eps = (kappa_{r+1} + ... + kappa_4)/eps,
   the sum of the central exponents on the decaying side over eps (T_4 = Re w). The proof of Theorem VII.4.8 shows it is
   bounded as eps -> 0 (then Proposition VII.2.4(ii) gives multiplicity 7 - 2r). Checked: c(eps) > 0 and its spread over
   eps is below 35% of its size (no 1/sqrt(eps) growth, which would double it from eps = 0.02 to 0.005). Also reported:
       d_r(eps) = (T_r(E + i eps) - T_r(E))/eps > -2, also at -eps (Lemma VII.4.7: bounded below),
       d_4(eps) = (T_4(E + i eps) - T_4(E))/eps > 0 (Herglotz: dT_4/d eps = Im E[G] > 0).
C. Duality (the U side): the exponents forward at E + 0.02 i equal those backward at E - 0.02 i, at E = 0.45.

Run from python: python check_strip_odd7.py
"""

import math

import numpy as np
from parallel import pmap
from scipy.integrate import solve_ivp

N = 7
S2 = math.sqrt(2)
BASE = (3.5, 3.0625, 0.5625)  # symbol k (k^2 - 1/4)(k^2 - 1)(k^2 - 9/4)
AMP = (0.15, 0.15, 0.05)


def coeff_derivs(x: float):
    """Values and derivatives of a (to order 5), b (to 3), c (to 1)."""
    out = []
    for base, amp, ph, nd in zip(BASE, AMP, (0.0, 0.7, 1.9), (5, 3, 1), strict=True):
        ders = []
        for j in range(nd + 1):
            # d^j/dx^j of cos(w x + p) = w^j cos(w x + p + j pi/2)
            v = 0.6 * math.cos(x + ph + j * math.pi / 2) + 0.4 * S2**j * math.cos(S2 * x + ph + 0.3 + j * math.pi / 2)
            ders.append(amp * v)
        ders[0] += base
        out.append(ders)
    return out


def hcoef(x: float) -> list:
    h = [0j] * (N + 1)
    h[N] = 1j
    for F, m in zip(coeff_derivs(x), (5, 3, 1), strict=True):
        h[m] += 1j * F[0]
        for j in range(1, m + 1):
            h[m - j] += 0.5j * math.comb(m, j) * F[j]
    return h


def rhs_factory(lam: complex):
    def rhs(x, y):
        h = hcoef(x)
        W = y.reshape(N, -1)
        top = -1j * (lam * W[0] - sum(h[j] * W[j] for j in range(N)))
        return np.vstack([W[1:], top[None, :]]).ravel()

    return rhs


def step(lam, W, x0, x1):
    sol = solve_ivp(rhs_factory(lam), (x0, x1), W.ravel(), method="DOP853", rtol=1e-10, atol=1e-12)
    return sol.y[:, -1].reshape(N, -1)


def job(item):
    E, eps, L, backward = item
    Q = np.eye(N, dtype=complex)
    acc = np.zeros(N)
    lam = E + 1j * eps
    for i in range(2 * L):
        a, b = (-i, -i - 1) if backward else (i, i + 1)
        Q, R = np.linalg.qr(step(lam, Q, a, b))
        if i >= L:
            acc += np.log(np.abs(np.diag(R)))
    return np.sort(acc / L)[::-1]


def main() -> None:
    L = 2000
    es = (0.02, 0.01, 0.005, 0.0025)
    cases = ((0.14, 1), (0.45, 2))
    items = [(E, e, L, False) for E, _ in cases for e in (0.0, *es, -0.01)]
    items += [(0.45, -0.02, L, True)]
    res = dict(zip(items, pmap(job, items), strict=True))
    for E, r in cases:
        g0 = res[(E, 0.0, L, False)]
        sym = np.abs(g0 + g0[::-1]).max()
        print(f"A. E = {E}: exponents " + ", ".join(f"{v:.4f}" for v in g0)
              + f"   (|gamma_j + gamma_(8-j)| <= {sym:.1e})")
        assert sym < 3e-3, g0
        assert np.all(g0[:r] > 0.05) and np.all(np.abs(g0[r:N - r]) < 3e-3), g0
        cc = [res[(E, e, L, False)][r:4].sum() / e for e in es]
        dr = [(res[(E, e, L, False)][:r].sum() - g0[:r].sum()) / abs(e) for e in (*es, -0.01)]
        d4 = [(res[(E, e, L, False)][:4].sum() - g0[:4].sum()) / e for e in es]
        assert min(cc) > 0 and max(cc) - min(cc) < 0.35 * max(cc), cc
        assert min(dr) > -2.0 and min(d4) > 0, (dr, d4)
        print(f"B. E = {E} (r = {r}), eps = {es}:\n   c(eps) = (kappa_{r + 1} + ... + kappa_4)/eps = "
              + ", ".join(f"{v:.3f}" for v in cc) + "\n   d_r = " + ", ".join(f"{v:.3f}" for v in dr[:-1])
              + f"   (at -0.01: {dr[-1]:.3f})\n   d_4 = " + ", ".join(f"{v:.3f}" for v in d4))
    fwd = res[(0.45, 0.02, L, False)]
    bwd = res[(0.45, -0.02, L, True)]
    diff = np.abs(fwd - bwd).max()
    print("C. forward at 0.45 + 0.02i:  " + ", ".join(f"{v:.4f}" for v in fwd)
          + "\n   backward at 0.45 - 0.02i: " + ", ".join(f"{v:.4f}" for v in bwd) + f"   (max difference {diff:.1e})")
    assert diff < 3e-3, (fwd, bwd)
    print("ALL PASS")


if __name__ == "__main__":
    main()

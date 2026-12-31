"""Independent end-to-end check of notes/weyl-measures.md (#135), Sections 1-3.

Claude, 24 December 2026, written without check_weyl_measures.py. Construction (5) of #135 on the
background q = 3, p = 0 with constant density rho on J = [-1, 1] (Gauss nodes), in closed form:
  T(x) = I + int_x^0 F*F (closed-form oscillatory integrals), K = T^-1,
  A = F K F*, B = F' K F*, and (derived here from K' = K F*F K)
  A' = 2 Re B + A^2,  q = 3 - 3A',  p = -3 Im B' = -3 (Im F''KF* + A Im B),
  q' = -3 (2 Re F''KF* + 2 A Re B + 2 F'KF'* + 2 A A').
The diagonal Green function g = G(0,0,z) and its first three x-derivatives are then computed on the
whole line from Weyl solutions (Lemma I.2.3(iii)), integrated from |x| = X with background exponentials.
Tests: (a) the constructed q, p match the jets claimed (q(0) = 3, A = O(x^4));
(b) g, g', g'' agree with the constant background (invisibility through order two, #135 (1)-(2));
(c) g''' differs by -3 g (m_L + m_R) Delta n_L with Delta n_L = i int rho dE/(z - E) (#135 (3), (6)).
"""

import numpy as np
from scipy.integrate import solve_ivp

RHO, NODES = 0.04, 20
Z = 0.4 + 1.3j
X = 60.0

e_nodes, e_wts = np.polynomial.legendre.leggauss(NODES)
K3 = np.array([np.sort(np.roots([1, 0, -3, -E]).real) for E in e_nodes])  # real roots of k^3-3k=E
DP = 3 * K3**2 - 3
SQ = np.sqrt(e_wts * RHO)  # orthonormal coordinates of L^2(mu)


def rows(x):
    """F, F', F'' rows (weighted) at x; f_E = -sum_j exp(i k_j x)/P'(k_j)."""
    ph = np.exp(1j * K3 * x) / DP
    return [-(ph * (1j * K3) ** n).sum(1) * SQ for n in range(3)]


def gram(x):
    """T(x) = I + int_x^0 F*(y) F(y) dy in closed form."""
    ka = K3[:, :, None, None]
    kb = K3[None, None, :, :]
    kap = kb - ka  # exponent of conj(f_a) f_b
    with np.errstate(divide="ignore", invalid="ignore"):
        integ = np.where(np.abs(kap) < 1e-14, -x, (1 - np.exp(1j * kap * x)) / (1j * kap))
    c = integ / (DP[:, :, None, None] * DP[None, None, :, :])
    G = c.sum((1, 3)) * SQ[:, None] * SQ[None, :]
    return np.eye(NODES) + G


def coeffs(x):
    F, F1, F2 = rows(x)
    K = np.linalg.inv(gram(x))
    A = (F @ K @ F.conj()).real
    B = F1 @ K @ F.conj()
    C2 = F2 @ K @ F.conj()
    D11 = (F1 @ K @ F1.conj()).real
    A1 = 2 * B.real + A * A
    q = 3 - 3 * A1
    p = -3 * (C2.imag + A * B.imag)
    q1 = -3 * (2 * C2.real + 2 * A * B.real + 2 * D11 + 2 * A * A1)
    return q, q1, p, A


def rhs(z, background):
    def f(x, y):
        q, q1, p = (3.0, 0.0, 0.0) if background else coeffs(x)[:3]
        return [y[1], y[2], -q * y[1] - 0.5 * q1 * y[0] - 1j * (z + p) * y[0]]

    return f


def weyl_jets(z, background):
    opts = {"rtol": 1e-11, "atol": 1e-13, "method": "DOP853"}
    r = np.roots([1, 0, 3, 1j * z])  # r^3 + 3 r + i z = 0, background exponents
    rl = r[np.argmax(r.real)]
    psi = solve_ivp(rhs(z, background), (-X, 0), [1, rl, rl * rl], **opts).y[:, -1]
    rb = np.roots([1, 0, 3, 1j * np.conj(z)])
    rr = rb[np.argmin(rb.real)]
    chi = solve_ivp(rhs(np.conj(z), background), (X, 0), [1, rr, rr * rr], **opts).y[:, -1]
    return psi / psi[0], chi / chi[0]


def green_jets(z, background):
    psi, chi = weyl_jets(z, background)
    q, q1, p = (3.0, 0.0, 0.0) if background else coeffs(0.0)[:3]
    c = chi.conj()
    b = psi[2] * c[0] - psi[1] * c[1] + psi[0] * c[2] + q * psi[0] * c[0]
    psi3 = -q * psi[1] - 0.5 * q1 * psi[0] - 1j * (z + p) * psi[0]
    chi3c = -q * c[1] - 0.5 * q1 * c[0] + 1j * (z + p) * c[0]  # conj of chi''' at conj(z)
    P = [psi[0], psi[1], psi[2], psi3]
    Cc = [c[0], c[1], c[2], chi3c]
    binom = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]
    g = [1j * sum(binom[n][k] * P[n - k] * Cc[k] for k in range(n + 1)) / b for n in range(4)]
    mL, mR = psi[1], -c[1]
    return np.array(g), mL, mR


def main():
    ok = True
    beta = 2 * np.pi * RHO * max((1 / np.abs(d)).sum() for d in DP)
    q0, _q10, p0, A0 = coeffs(0.0)
    qs = [coeffs(x) for x in (-0.05, 0.05)]
    print(f"beta = {beta:.3f} (< 1); q(0) = {q0:.12f}, p(0) = {p0:.2e}, A(0) = {A0:.1e}, A(+-0.05) = {qs[0][3]:.2e}, {qs[1][3]:.2e}")
    ok &= beta < 1 and abs(q0 - 3) < 1e-12 and abs(A0) < 1e-14 and max(abs(qs[0][3]), abs(qs[1][3])) < 1e-5
    g0, mL0, mR0 = green_jets(Z, True)
    g1, mL1, mR1 = green_jets(Z, False)
    d = np.abs(g1 - g0)
    print("|g_rho - g_0| for derivative orders 0..3:", " ".join(f"{v:.2e}" for v in d))
    dn = 1j * RHO * (e_wts / (Z - e_nodes)).sum()
    pred = -3 * g0[0] * (mL0 + mR0) * dn
    print(f"Delta g''' = {g1[3] - g0[3]:.6f}, predicted -3 g (m_L+m_R) Delta n_L = {pred:.6f}")
    print(f"m_L, m_R change: {abs(mL1 - mL0):.1e}, {abs(mR1 - mR0):.1e}")
    ok &= d[:3].max() < 1e-7 and abs(g1[3] - g0[3] - pred) < 1e-6 * abs(pred) + 1e-8 and abs(pred) > 1e-3
    print("ALL PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)

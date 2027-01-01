"""Independent check of notes/weyl-admissible.md (#136), (1) and (2), on the free background.

Claude, 24 December 2026, written without check_weyl_admissible.py. Density rho = 1 on J = [1, 2],
discretized by Gauss nodes; Gram matrices in closed form at 60 digits (the growing seed reaches
exp(v |x|), v ~ 1, so double precision cannot invert S on long tails).
Coefficients from the general identities (K = S^-1, S = I + int_x^0 F*F):
  A = F K F*, B = F' K F*, A' = 2 Re B + A^2, q = -3A', p = -3(Im F''KF* + A Im B),
  q' = -3(2 Re F''KF* + 2A Re B + 2 F'KF'* + 2A A').
Tests:
 (a) #136 (2) for the growing mode alone (T = I + int_x^inf g*g): q_g = 6 a v a*, p_g = 6 a (u v) a*,
     int |a_E|^2 v^-1 rho dE <= 2/3, at several x.
 (b) continuum boundedness: q_F at x = -12, -28, -36 with 16 and 24 energy nodes agrees to 1e-3 and
     stays O(1) (with 4 nodes the measure is a finite soliton train and q_F decays; that is not a test).
 (c) [for the 4-node quadrature measure, i.e. a finite atomic measure; the continuum enters only via (b)]
     the left Weyl solution of the constructed half, found by integrating from x = -L toward 0
     (stable in L), has m1 = zeta and m2 = zeta^2 + i int rho/(z - E) dE, #136 (1).
"""

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp

mp.mp.dps = 60
NODES = 4
Z = 1.5 + 1.0j
nodes, wts = np.polynomial.legendre.leggauss(NODES)
EN = [mp.mpf(1.5) + mp.mpf(e) / 2 for e in nodes]
SQ = [mp.sqrt(mp.mpf(w) / 2) for w in wts]  # rho = 1, dE = dt/2
OMEGA = mp.exp(2j * mp.pi / 3)
ROOTS = [[mp.cbrt(E) * OMEGA**j for j in range(3)] for E in EN]  # k^3 = E; j = 1 is the growing g


def rowvec(x, n, modes=(0, 1, 2)):
    return mp.matrix(
        [[-SQ[a] * sum((1j * k) ** n * mp.exp(1j * k * x) / (3 * k * k) for j, k in enumerate(ROOTS[a]) if j in modes)
          for a in range(NODES)]]
    )


def gram(x, modes=(0, 1, 2), to_inf=False):
    """I + int_x^0 F*F (or I + int_x^inf g*g for the growing mode)."""
    S = mp.eye(NODES)
    for a in range(NODES):
        for b in range(NODES):
            tot = 0
            for j in modes:
                for ll in modes:
                    ka, kb = ROOTS[a][j], ROOTS[b][ll]
                    kap = kb - mp.conj(ka)
                    c = 1 / (9 * mp.conj(ka * ka) * kb * kb)
                    if to_inf:  # int_x^inf exp(i kap y) dy, Im kap > 0
                        integ = -mp.exp(1j * kap * x) / (1j * kap)
                    else:
                        integ = (1 - mp.exp(1j * kap * x)) / (1j * kap) if abs(kap) > 1e-40 else -x
                    tot += c * integ
            S[a, b] += SQ[a] * SQ[b] * tot
    return S


def herm(r1, K, r2):
    return (r1 * K * r2.H)[0, 0]


def coeffs(x, modes=(0, 1, 2), to_inf=False):
    x = mp.mpf(x)
    F, F1, F2 = (rowvec(x, n, modes) for n in range(3))
    S = gram(x, modes, to_inf)
    K = S**-1
    if to_inf:  # T' = -g*g as well, so the same derivative identities hold
        pass
    A = mp.re(herm(F, K, F))
    B = herm(F1, K, F)
    C2 = herm(F2, K, F)
    D11 = mp.re(herm(F1, K, F1))
    A1 = 2 * mp.re(B) + A * A
    q = -3 * A1
    p = -3 * (mp.im(C2) + A * mp.im(B))
    q1 = -3 * (2 * mp.re(C2) + 2 * A * mp.re(B) + 2 * D11 + 2 * A * A1)
    return q, q1, p, F, K


def test_growing_mode():
    ok = True
    for x in (-8, -2, 0, 3):
        q, _, p, g, K = coeffs(x, modes=(1,), to_inf=True)
        a = g * K
        uv = [(mp.re(R[1]), mp.im(R[1])) for R in ROOTS]
        qa = 6 * sum(abs(a[0, i]) ** 2 * uv[i][1] for i in range(NODES))
        pa = 6 * sum(abs(a[0, i]) ** 2 * uv[i][0] * uv[i][1] for i in range(NODES))
        bound = sum(abs(a[0, i]) ** 2 / uv[i][1] for i in range(NODES))
        print(f"  x = {x:+d}: q_g = {float(q):+.10f} vs 6ava* = {float(qa):+.10f}; p_g = {float(p):+.10f} vs 6a(uv)a* = {float(pa):+.10f}; int|a|^2/v = {float(bound):.4f}")
        ok &= abs(q - qa) < 1e-30 and abs(p - pa) < 1e-30 and bound <= mp.mpf(2) / 3 + 1e-30
    return ok


def weyl_ratios(L):
    def rhs(x, y):
        q, q1, p = (float(v) for v in coeffs(x)[:3])
        return [y[1], y[2], -q * y[1] - 0.5 * q1 * y[0] - 1j * (Z + p) * y[0]]

    zeta = complex(mp.cbrt(-1j * Z))  # principal root, |arg| < pi/6 here
    sol = solve_ivp(rhs, (-L, 0), [1, zeta, zeta**2], rtol=1e-11, atol=1e-13, method="DOP853")
    y = sol.y[:, -1]
    return y[1] / y[0], y[2] / y[0], zeta


def main():
    print("(a) growing-mode identities #136 (2):")
    ok = test_growing_mode()
    dn = 1j * sum(mp.mpf(w) / 2 / (Z - E) for w, E in zip(wts, EN, strict=True))
    res = [weyl_ratios(L) for L in (18.0, 22.0)]
    for L, (m1, m2, zeta) in zip((18, 22), res, strict=True):
        print(f"(c) L = {L}: m1 - zeta = {abs(m1 - zeta):.2e}, m2 - (zeta^2 + i int rho/(z-E)) = {abs(m2 - zeta**2 - complex(dn)):.2e}  (|change| = {abs(complex(dn)):.3f})")
    ok &= all(abs(m1 - z_) < 1e-7 and abs(m2 - z_**2 - complex(dn)) < 1e-7 for m1, m2, z_ in res)
    ok &= probe()
    print("ALL PASS" if ok else "FAIL")
    return ok


def probe():
    global NODES, EN, SQ, ROOTS
    mp.mp.dps = 90
    xs = (-12, -28, -36)
    out = {}
    for n in (16, 24):
        nd, wt = np.polynomial.legendre.leggauss(n)
        NODES = n
        EN = [mp.mpf(1.5) + mp.mpf(e) / 2 for e in nd]
        SQ = [mp.sqrt(mp.mpf(w) / 2) for w in wt]
        ROOTS = [[mp.cbrt(E) * OMEGA**j for j in range(3)] for E in EN]
        out[n] = [float(coeffs(x)[0]) for x in xs]
    print("(b) q_F at x = -12, -28, -36: 16 nodes", [f"{v:+.4f}" for v in out[16]], "24 nodes",
          [f"{v:+.4f}" for v in out[24]])
    diff = max(abs(a - b) for a, b in zip(out[16], out[24], strict=True))
    return diff < 1e-3 and max(abs(v) for v in out[24]) < 20 and abs(out[24][-1]) > 0.1


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)

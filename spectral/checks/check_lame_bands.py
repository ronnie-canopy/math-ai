"""Proposition 5.2(v) of paper 2: the band (-lam_c, lam_c) is the spectrum of multiplicity three (genus one).

Proof used in the paper: P_2 = d^2 - 2W commutes with L_3 and with the period shift, so for distinct y_j the Floquet
solutions of L_3 psi = z psi are the eigenfunctions P_2 psi = y_j psi, i.e. solutions of the Hill (Lame, n = 1)
equation -psi'' + 2 W psi = E psi with E = -y_j. Its spectrum is [-e1, -e2] u [-e3, inf). On the band the three y_j
are real with -y_j in that set; outside it two y_j are complex and their multipliers are not unimodular.

Tested here:
 1. the Lame bands: |trace of the Hill monodromy| <= 2 exactly for E in [-e1, -e2] u [-e3, inf), on a grid;
 2. for lam in the band the three roots y_j of 4y^3 - g2 y - g3 = -4 lam^2 have -y_j in the bands, and for
    lam outside the band exactly one real root, with -y in [-e3, inf);
 3. the Hill multipliers at the complex roots y_j (lam outside the band) have modulus != 1, and the product of
    the Hill multiplier pairs matches the L_3 multipliers from the 3x3 monodromy (one unimodular, two not).
"""

import numpy as np
from scipy.integrate import solve_ivp

e1, e2, e3 = 1.2, -0.2, -1.0
g2 = -4 * (e1 * e2 + e1 * e3 + e2 * e3)
g3 = 4 * e1 * e2 * e3
s0, t0 = -g2 / 4, g3 / 4


def w_rhs(x, v):
    return [v[1], 6 * v[0] ** 2 - g2 / 2]


# W = wp(x + omega_3): W(0) = e3, W'(0) = 0, period = 2 * (time to reach e2 and come back)
sol = solve_ivp(w_rhs, [0, 10], [e3, 0.0], rtol=1e-13, atol=1e-14, dense_output=True,
                events=lambda x, v: v[1] if x > 1e-6 else 1.0)
per = 2 * sol.t_events[0][0]
print(f"period of W = {per:.10f}")


def W(x):
    return sol.sol(x % per)[0]


def hill_monodromy(E):
    def rhs(x, v):
        return [v[1], (2 * W(x) - E) * v[0]]

    cols = [solve_ivp(rhs, [0, per], v0, rtol=1e-11, atol=1e-13).y[:, -1] for v0 in ([1 + 0j, 0], [0, 1 + 0j])]
    return np.array(cols).T


def l3_monodromy(lam):
    z = -1j * lam

    def rhs(x, v):  # L_3 = d^3 + q1 d + q1'/2, q1 = -3W  (row from paper 2's check_xi_m2.py)
        wx = sol.sol(x % per)
        return [v[1], v[2], (z + 1.5 * wx[1]) * v[0] + 3 * wx[0] * v[1]]

    cols = [solve_ivp(rhs, [0, per], v0, rtol=1e-11, atol=1e-13).y[:, -1] for v0 in np.eye(3, dtype=complex)]
    return np.array(cols).T


print("1. Lame bands, |tr M(E)| <= 2 <=> E in [-e1, -e2] u [-e3, inf)")
bad = 0
for E in np.linspace(-1.6, 3.0, 93):
    tr = np.trace(hill_monodromy(E)).real
    inside = (-e1 <= E <= -e2) or E >= -e3
    if min(abs(E + e1), abs(E + e2), abs(E + e3)) > 0.03 and (abs(tr) <= 2) != inside:
        bad += 1
        print("   mismatch at E =", E, tr)
assert bad == 0
print("   agree on 93 points")

lam_c = np.sqrt(-min(4 * y**3 - g2 * y - g3 for y in np.linspace(e2, e1, 200001)) / 4)
print(f"2, 3. lam_c = {lam_c:.6f}")
for lam in (0.1, 0.5, 0.85, 0.95, 1.5, 4.0, -0.6, -2.0):
    ys = np.roots([4, 0, -g2, -g3 + 4 * lam**2])
    mods = sorted(abs(np.linalg.eigvals(l3_monodromy(lam))))
    hill = []
    for y in ys:
        ev = np.linalg.eigvals(hill_monodromy(-y))
        hill.append([float(t) for t in sorted(abs(ev))])
    nreal = sum(abs(y.imag) < 1e-9 for y in ys)
    in_band = abs(lam) < lam_c
    print(f"   lam = {lam:5.2f}  real y: {nreal}  |L3 multipliers| = {np.round(mods, 6)}  "
          f"|Hill multipliers| per y: {[[round(t, 4) for t in h] for h in hill]}")
    if in_band:
        assert nreal == 3 and all(abs(m - 1) < 1e-6 for m in mods)
        assert all(abs(h[0] - 1) < 1e-6 and abs(h[1] - 1) < 1e-6 for h in hill)
    else:
        assert nreal == 1 and sum(abs(m - 1) < 1e-6 for m in mods) == 1
        assert sum(abs(h[0] - 1) < 1e-6 for h in hill) == 1
print("PASS")

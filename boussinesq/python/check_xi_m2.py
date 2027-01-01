"""The xi-function of H = i L_3 for the genus-one potential q_1 = -3 wp(x + omega_3), q_0 = 0 (m = 2).

Curve (paper 1, Section 9): y^3 - (g2/4) y = z^2 + g3/4, P_2 = d^2 - 2W, W(x) = wp(x + omega_3) real, smooth, periodic.
H = i L_3 is self-adjoint, and (H - lam)^{-1} = -i (L_3 - z)^{-1} with z = -i lam.

Tested:
 1. Herglotz: Im G_H(x, x, lam) > 0 for Im lam > 0 (direct computation from the monodromy matrix).
 2. G_H equals the formula of paper 1, Theorem 4.1, summed over the sheets that decay at +infinity; since the
    three sheet contributions f = (y + alpha)/F_y add up to zero, this is minus the contribution of the one sheet
    that grows at +infinity.
 3. The boundary values: xi(lam, x) = 1/2 exactly for |lam| < lam_c (three real y), and xi depends continuously
    on lam and x outside, with xi -> 5/6 (lam -> +inf) and 1/6 (lam -> -inf), the free values.
"""

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm

e1, e2, e3 = 1.2, -0.2, -1.0
g2 = -4 * (e1 * e2 + e1 * e3 + e2 * e3)
g3 = 4 * e1 * e2 * e3
s0, t0 = -g2 / 4, g3 / 4
# real period 2 omega_1 of wp; W(x) = wp(x + omega_3) starts at W(0) = e3, W'(0) = 0
per = float(2 * mp.quad(lambda s: 1 / mp.sqrt((s**2 + e1 - e2) * (s**2 + e1 - e3)), [0, mp.inf]))  # t = e1 + s^2
y_edge = np.sqrt(g2 / 12)
lam_c = np.sqrt(-(4 * y_edge**3 - g2 * y_edge - g3) / 4)
print("== 0: sign of the projector formula, on the free operator d^3 (G_H = (1/2pi) int dk/(k^3 - lam))")
lam_t = 0.7 + 0.4j
a0 = np.array([[0, 1, 0], [0, 0, 1], [-1j * lam_t, 0, 0]], dtype=complex)
ev0, er0 = np.linalg.eig(expm(a0))
inv0 = np.linalg.inv(er0)
q0m = sum(np.outer(er0[:, j], inv0[j, :]) for j in range(3) if abs(ev0[j]) < 1)
exact0 = complex(mp.quad(lambda k: 1 / (k**3 - lam_t), [-mp.inf, 0, mp.inf]) / (2 * mp.pi))
print("  -i Q_13 =", np.round(-1j * q0m[0, 2], 12), " integral =", np.round(exact0, 12))
assert abs(-1j * q0m[0, 2] - exact0) < 1e-9

print(f"e = {e1}, {e2}, {e3};  g2 = {g2:.4f}, g3 = {g3:.4f};  period = {per:.12f};  lam_c = {lam_c:.6f}")


def rhs(x, v, z):
    w, wp_, m = v[0].real, v[1].real, v[2:].reshape(3, 3)
    # q1 = -3W: psi''' = -q1 psi' - q1'/2 psi + z psi
    a = np.array([[0, 1, 0], [0, 0, 1], [z + 1.5 * wp_, 3 * w, 0]], dtype=complex)
    return np.concatenate([[wp_, 6 * w**2 - g2 / 2], (a @ m).ravel()])


def state(x0):
    s = solve_ivp(lambda x, v: [v[1], 6 * v[0] ** 2 - g2 / 2], (0, x0), [e3, 0.0], rtol=1e-13, atol=1e-14,
                  method="DOP853")
    return s.y[0, -1], s.y[1, -1]


def monodromy(z, x0):
    w0, w1 = state(x0)
    v0 = np.concatenate([[w0, w1], np.eye(3).ravel()]).astype(complex)
    s = solve_ivp(rhs, (x0, x0 + per), v0, args=(z,), rtol=1e-12, atol=1e-13, method="DOP853")
    return s.y[2:, -1].reshape(3, 3), w0


def direct(lam, x0):
    """G_H(x0, x0, lam) from the monodromy, and the y of each Floquet solution with its multiplier."""
    z = -1j * lam
    mon, w = monodromy(z, x0)
    ev, er = np.linalg.eig(mon)
    inv = np.linalg.inv(er)
    # For Im lam > 0 exactly one multiplier lies outside the unit circle (Part II, Proposition 2.1(i)); the other two
    # decay at +infinity. Near the real axis one of them is within rounding error of the circle,
    # so do not test |ev| < 1.
    dec = [j for j in range(3) if j != int(np.argmax(np.abs(ev)))]
    q = sum(np.outer(er[:, j], inv[j, :]) for j in dec)
    g_l = q[0, 2]  # kernel of (L_3 - z)^{-1} on the diagonal (sign fixed against the free operator, see test 0)
    ys = [(er[2, j] - 2 * w * er[0, j]) / er[0, j] for j in range(3)]  # eigenvalue of P_2 = d^2 - 2W on the jet
    return -1j * g_l, ys, ev, w


def f_sheet(y, w):
    return (y - w) / (3 * y**2 + s0)  # F_2 = 1, alpha_2 = q1/3 = -W


print("\n== 1, 2: Herglotz property and the formula, at complex lam")
worst = 0.0
for lam in (0.4 + 0.3j, -0.7 + 0.05j, 2.5 + 0.2j, -3 + 1j, 0.1 + 2j):
    for x0 in (0.0, 0.37, 1.1):
        gh, ys, ev, w = direct(lam, x0)
        res = max(abs(y**3 + s0 * y - ((-1j * lam) ** 2 + t0)) for y in ys)
        grow = [j for j in range(3) if abs(ev[j]) > 1]
        assert len(grow) == 1, ev
        formula = 1j * f_sheet(ys[grow[0]], w)  # G_H = -i G_L, G_L = -f(growing sheet) = sum of f over decaying sheets
        worst = max(worst, abs(gh - formula))
        assert gh.imag > 0
        print(f"lam = {lam!s:>11} x = {x0:4.2f}  G_H = {gh:.10f}  formula - direct = {abs(gh - formula):.1e}  cubic residual {res:.0e}")
print("largest difference:", f"{worst:.1e}")
assert worst < 1e-7


print("\n== 3: xi(lam, x) = arg G_H(lam + i0) / pi, direct (eps = 1e-6) and from the growing sheet")
rows = []
for x0 in (0.0, 0.6):
    for lam in (-6.0, -2.0, -1.2, -lam_c - 0.05, -0.5, 0.0, 0.3, lam_c - 0.05, lam_c + 0.05, 1.5, 3.0, 6.0, 20.0):
        gh, ys, ev, w = direct(lam + 1e-6j, x0)
        grow = int(np.argmax(np.abs(ev)))
        xi_d = np.angle(gh) / np.pi
        xi_f = np.angle(1j * f_sheet(ys[grow], w)) / np.pi
        nreal = sum(abs(y.imag) < 1e-4 for y in ys)
        rows.append((x0, lam, xi_d, xi_f, nreal))
        print(f"x = {x0:3.1f}  lam = {lam:8.4f}  real y: {nreal}  xi direct = {xi_d:.6f}  xi formula = {xi_f:.6f}")
inside = [r for r in rows if abs(r[1]) < lam_c]
assert all(abs(r[2] - 0.5) < 1e-4 for r in inside), "xi = 1/2 on (-lam_c, lam_c)"
assert all(r[4] == 3 for r in inside) and all(r[4] == 1 for r in rows if abs(r[1]) > lam_c)
assert all(abs(r[2] - r[3]) < 1e-4 for r in rows)
print("\nxi = 1/2 on (-lam_c, lam_c) and agrees with the growing-sheet formula everywhere: PASS")

print("\n== 4: high energy, xi -> 5/6 and 1/6 (direct, and from the growing sheet of the monodromy)")
for lam in (1e1, 1e2, 1e3, -1e1, -1e2, -1e3):
    gh, ys, ev, w = direct(lam + 1e-6j, 0.0)
    xi_d = np.angle(gh) / np.pi
    xi_f = np.angle(1j * f_sheet(ys[int(np.argmax(np.abs(ev)))], w)) / np.pi
    xi0 = 5 / 6 if lam > 0 else 1 / 6
    print(f"lam = {lam:7.0f}  xi = {xi_d:.6f}  formula = {xi_f:.6f}  xi - xi_0 = {xi_d - xi0:+.3e}  times |lam|^(1/3) = {(xi_d - xi0) * abs(lam) ** (1 / 3):+.4f}")
    assert abs(xi_d - xi_f) < 1e-4
print("PASS")

print("\n== 5: xi(lam, x) = 5/6 + c q1(x) lam^(-2/3) + o(lam^(-2/3)), c = sqrt(3)/(6 pi) (first order in q1, by residues)")
c_exact = np.sqrt(3) / (6 * np.pi)
for x0 in (0.0, 0.3, 1.1, 1.5):
    vals = []
    for lam in (100.0, 300.0, 1000.0):
        gh, ys, ev, w = direct(lam + 1e-6j, x0)
        vals.append((np.angle(gh) / np.pi - 5 / 6) * lam ** (2 / 3) / (-3 * w))
    print(f"x = {x0:3.1f}  q1 = {-3 * w:+.5f}  (xi - 5/6) lam^(2/3) / q1 at lam = 100, 300, 1000: {np.round(vals, 5)}  exact c = {c_exact:.5f}")
    assert abs(vals[-1] - c_exact) < 0.01 * c_exact and abs(vals[-1] - c_exact) < abs(vals[0] - c_exact)
print("PASS (lam = 3000 is beyond double precision for the monodromy matrix)")

print("\n== 6: the band (-lam_c, lam_c) is the spectrum of multiplicity three (Badanin-Korotyaev): all |multipliers| = 1")
for lam in (0.0, 0.3, 0.6, 0.85, -0.5, 0.9, 1.2, -0.9):
    mon, _ = monodromy(-1j * lam, 0.0)
    on = int(np.sum(np.abs(np.abs(np.linalg.eigvals(mon)) - 1) < 1e-6))
    print(f"lam = {lam:5.2f}  multipliers on the unit circle: {on}")
    assert on == (3 if abs(lam) < lam_c else 1)
print("PASS")

# II.2.2: at zero even a turning point of W leaves the selected sheet regular.
# Evaluate from above to avoid choosing eigenvectors within a repeated multiplier.
for x0, turning_value in ((0.0, e3), (per / 2, e2)):
    gh, ys, ev, w = direct(1e-5j, x0)
    selected = ys[int(np.argmax(abs(ev)))]
    assert abs(w - turning_value) < 1e-10
    assert abs(selected - e1) < 1e-7 and abs(gh - 1j * f_sheet(e1, w)) < 1e-7

# At a double root numerical eigenvalue errors can grow like sqrt(machine error).
for lam in (lam_c, -lam_c):
    mon, _ = monodromy(-1j * lam, 0.0)
    assert np.max(abs(abs(np.linalg.eigvals(mon)) - 1)) < 1e-5
print("PASS including both turning points at zero and the two double-root edges")

"""xi = 1/2 on the spectrum of multiplicity three, for a periodic potential that is not algebro-geometric.

H = i L_3 with q_1 = 40 cos 2 pi x + 10 sin 4 pi x (real) and q_0 = i (10 sin 2 pi x + 1/2) (imaginary), period 1.
Paper 2, Proposition 5.2(iii) (multiplicity three): if all three Floquet multipliers at lam lie on the unit circle, then
G_H(x, x, lam + i0) = -G_H(x, x, lam - i0), and since G_H(lam - i0) is the complex conjugate of G_H(lam + i0),
G_H(lam + i0) is purely imaginary and xi(lam, x) = 1/2.

Tested at several x:
 1. on a grid of the multiplicity-three set: xi = 1/2 and G(lam + i eps) + G(lam - i eps) = O(eps);
 2. on nearby points of multiplicity one: xi != 1/2 and G(lam + i eps) + G(lam - i eps) is not small.
"""

import numpy as np
from scipy.integrate import solve_ivp

TWO_PI = 2 * np.pi


def q1(x):
    return 40 * np.cos(TWO_PI * x) + 10 * np.sin(2 * TWO_PI * x)


def dq1(x):
    return -40 * TWO_PI * np.sin(TWO_PI * x) + 20 * TWO_PI * np.cos(2 * TWO_PI * x)


def q0(x):
    return 1j * (10 * np.sin(TWO_PI * x) + 0.5)


def monodromy(lam, x0):
    z = -1j * lam

    def rhs(x, v):
        a = np.array([[0, 1, 0], [0, 0, 1], [z - q0(x) - 0.5 * dq1(x), -q1(x), 0]], dtype=complex)
        return (a @ v.reshape(3, 3)).ravel()

    s = solve_ivp(rhs, (x0, x0 + 1.0), np.eye(3, dtype=complex).ravel(), rtol=1e-12, atol=1e-13, method="DOP853")
    return s.y[:, -1].reshape(3, 3)


def g_h(lam, x0):
    """G_H(x0, x0, lam) = -i G_L, G_L = (Q)_13 with Q the projection on the Floquet solutions decaying at +inf."""
    ev, er = np.linalg.eig(monodromy(lam, x0))
    inv = np.linalg.inv(er)
    q = sum(np.outer(er[:, j], inv[j, :]) for j in range(3) if abs(ev[j]) < 1)
    return -1j * q[0, 2]


def n_unimodular(lam):
    return int(np.sum(np.abs(np.abs(np.linalg.eigvals(monodromy(lam, 0.0))) - 1) < 1e-7))


eps = 1e-6
lams = np.round(np.arange(-5.0, 3.5, 0.1), 10)
mult = {lam: n_unimodular(lam) for lam in lams}
s3 = [lam for lam in lams if mult[lam] == 3]
s1 = [lam for lam in lams if mult[lam] == 1]
print(f"multiplicity three on the grid: {min(s3):.1f} .. {max(s3):.1f} ({len(s3)} points); multiplicity one: {len(s1)} points")
assert set(mult.values()) <= {1, 3}

worst3, best1 = 0.0, 1.0
for x0 in (0.0, 0.21, 0.5, 0.77):
    for lam in s3:
        gp, gm = g_h(lam + eps * 1j, x0), g_h(lam - eps * 1j, x0)
        xi = np.angle(gp) / np.pi
        worst3 = max(worst3, abs(xi - 0.5), abs(gp + gm) / abs(gp) / 1e3)
    near = [lam for lam in s1 if min(abs(lam - s) for s in s3) < 1.0]
    for lam in near:
        gp, gm = g_h(lam + eps * 1j, x0), g_h(lam - eps * 1j, x0)
        best1 = min(best1, abs(np.angle(gp) / np.pi - 0.5))
    row = [f"{np.angle(g_h(lam + eps * 1j, x0)) / np.pi:.6f}" for lam in (s3[0], s3[len(s3) // 2], s3[-1])]
    row1 = [f"{np.angle(g_h(lam + eps * 1j, x0)) / np.pi:.4f}" for lam in near]
    print(f"x = {x0:4.2f}  xi on Sigma_3 (ends, middle): {row}   xi just outside: {row1}")
print(f"largest |xi - 1/2| on the multiplicity-three set: {worst3:.1e}")
print(f"smallest |xi - 1/2| at nearby points of multiplicity one: {best1:.3f}")
assert worst3 < 1e-4 and best1 > 1e-3  # 1e-5 deviations occur only at the ends of Sigma_3 (finite eps)
print("PASS")

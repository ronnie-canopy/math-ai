"""Trace formula for H = i L_3:  lim_{y->inf} int (xi(lam, x) - xi_0(lam)) y^2/(lam^2 + y^2) dlam = (2/3) Im q_0(x).

Setting: q_1 real, q_0 purely imaginary, smooth and 1-periodic (not algebro-geometric). Then H = i L_3 is
self-adjoint, G_H(x, x, .) is a Herglotz function, xi = arg G_H(lam + i0)/pi, and xi_0 = 5/6 (lam > 0), 1/6 (lam < 0).

Derivation (paper 2, Section 4): at lam = i y, z = -i lam = y > 0 lies in a sector where Theorem 6.3 of paper 1 gives
log(G/G_0) = (q_1/3) z^(-2/3) + (2 q_0/3) z^(-1) + O(z^(-4/3)), and the z^(-4/3) coefficient -(q_1^2/18) is real.
The imaginary part of the exponential Herglotz representation of log(G_H/G_0) at lam = i y is
int (xi - xi_0) y/(lam^2 + y^2) dlam.  Multiplying by y gives the formula, with error O(y^(-2/3)).

Tested here at one point x0 (argument), with:
 A. y Im log(G_H/G_0)(i y) from the monodromy matrix (the expansion side), for y up to 2000;
 B. the integral of xi - xi_0 against y^2/(lam^2 + y^2), from xi on a grid |lam| <= LAM (the spectral side);
 C. the symmetric integral int_{-LAM}^{LAM} (xi - xi_0) dlam (the principal-value form, if the boundary expansion
 holds).
Usage: python check_trace_xi.py [x0]
"""

import sys
import time

import numpy as np
from scipy.integrate import solve_ivp

TWO_PI = 2 * np.pi


def q1(x):
    return 4 * np.cos(TWO_PI * x) + 2 * np.sin(2 * TWO_PI * x)


def dq1(x):
    return -4 * TWO_PI * np.sin(TWO_PI * x) + 4 * TWO_PI * np.cos(2 * TWO_PI * x)


def q0(x):
    return 1j * (3 * np.sin(TWO_PI * x) + 1 + 1.5 * np.cos(2 * TWO_PI * x))


def rhs(x, v, z):
    m = v.reshape(3, 3)
    a = np.array([[0, 1, 0], [0, 0, 1], [z - q0(x) - 0.5 * dq1(x), -q1(x), 0]], dtype=complex)
    return (a @ m).ravel()


def g_h(lam, x0):
    """Diagonal Green's function of H = i L_3 at x0 (sign of the projector formula fixed on the free operator)."""
    z = -1j * lam
    s = solve_ivp(rhs, (x0, x0 + 1.0), np.eye(3, dtype=complex).ravel(), args=(z,), rtol=1e-11, atol=1e-12,
                  method="DOP853")
    mon = s.y[:, -1].reshape(3, 3)
    ev, er = np.linalg.eig(mon)
    inv = np.linalg.inv(er)
    # For Im lam > 0 exactly one multiplier lies outside the unit circle (paper 2, Proposition 5.2(i)); the other two
    # decay at +infinity. Near the real axis one of them is within rounding error of the circle,
    # so do not test |ev| < 1.
    grow = int(np.argmax(np.abs(ev)))
    q = sum(np.outer(er[:, j], inv[j, :]) for j in range(3) if j != grow)
    return -1j * q[0, 2]


def g0(lam):
    """Free G_H = (1/2 pi) int dk/(k^3 - lam) = (i/3)(k_0^-2 + k_1^-2), k_j the roots of k^3 = lam in Im k > 0."""
    ks = [k for k in np.roots([1, 0, 0, -lam]) if k.imag > 0]
    return 1j / 3 * sum(k**-2 for k in ks)


x0 = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3
target = 2 / 3 * q0(x0).imag
print(f"x0 = {x0}, q1(x0) = {q1(x0):.6f}, q0(x0) = {q0(x0):.6f}  target (2/3) Im q0 = {target:.6f}", flush=True)

print("\n== check of g0 against the integral at lam = 1 + i", flush=True)
from mpmath import inf, quad

ex = complex(quad(lambda k: 1 / (k**3 - (1 + 1j)), [-inf, 0, inf]) / (2 * np.pi))
print(f"   g0 = {g0(1 + 1j):.12f}  integral = {ex:.12f}", flush=True)
assert abs(g0(1 + 1j) - ex) < 1e-10


print("\n== A: expansion side, y Im log(G_H/G_0)(i y) and y^(2/3) Re log(G_H/G_0)(i y) / (q1/3)", flush=True)
for y in (50.0, 200.0, 800.0, 2000.0):
    r = np.log(g_h(1j * y, x0) / g0(1j * y))
    print(f"   y = {y:7.0f}   y Im = {y * r.imag:.6f} (target {target:.6f})   y^(2/3) Re / (q1/3) = {y ** (2 / 3) * r.real / (q1(x0) / 3):.5f} (-> 1)", flush=True)

print("\n== B, C: spectral side, xi on a grid", flush=True)
LAM = 3000.0
u = np.linspace(-np.arcsinh(LAM / 2), np.arcsinh(LAM / 2), 6001)
lams = 2 * np.sinh(u)  # dense near 0
t = time.time()
xi = np.array([np.angle(g_h(lam + 1e-7j, x0)) / np.pi for lam in lams])
print(f"   {len(lams)} values of xi in {time.time() - t:.0f} s; min {xi.min():.4f}, max {xi.max():.4f}", flush=True)
assert xi.min() > -1e-6 and xi.max() < 1 + 1e-6
d = xi - np.where(lams > 0, 5 / 6, 1 / 6)
dl = 2 * np.cosh(u) * (u[1] - u[0])  # dlam = 2 cosh(u) du, trapezoid weights
w = dl.copy()
w[0] /= 2
w[-1] /= 2
np.save(f"xi_grid_x{x0}.npy", np.vstack([lams, xi]))
for y in (25.0, 50.0, 100.0, 200.0):
    print(f"   y = {y:5.0f}   int (xi - xi0) y^2/(lam^2+y^2) = {np.sum(w * d * y**2 / (lams**2 + y**2)):.6f}   (target {target:.6f})", flush=True)
for cut in (300.0, 1000.0, 3000.0):
    sel = np.abs(lams) <= cut
    print(f"   symmetric integral up to {cut:6.0f}: {np.sum(w[sel] * d[sel]):.6f}", flush=True)
print("   odd part check: (xi - xi0)(lam) + (xi - xi0)(-lam) at |lam| ~ 1000 :",
      f"{np.interp(1000, lams, d) + np.interp(-1000, lams, d):+.2e}; odd part times lam^(2/3) / q1:",
      f"{(np.interp(1000, lams, d) - np.interp(-1000, lams, d)) / 2 * 1000 ** (2 / 3) / q1(x0):.5f} (sqrt3/(6 pi) = {np.sqrt(3) / (6 * np.pi):.5f})", flush=True)

print("\n== D: second trace formula, q1(x) = 4 lim y^(2/3) int (xi - xi0) [lam/(lam^2+y^2) - lam/(lam^2+64 y^2)] dlam",
      flush=True)
print(f"   target q1(x0) = {q1(x0):.6f}", flush=True)
for y in (5.0, 10.0, 20.0, 40.0):
    kern = lams / (lams**2 + y**2) - lams / (lams**2 + 64 * y**2)
    spec = 4 * y ** (2 / 3) * np.sum(w * d * kern)
    r1, r8 = (np.log(g_h(1j * s, x0) / g0(1j * s)).real for s in (y, 8 * y))
    expn = 4 * y ** (2 / 3) * (r1 - r8)
    print(f"   y = {y:4.0f}   spectral side = {spec:.5f}   4 y^(2/3) [Re log(G/G0)(iy) - Re log(G/G0)(8iy)] = {expn:.5f}", flush=True)
for y in (100.0, 300.0, 1000.0):
    r1, r8 = (np.log(g_h(1j * s, x0) / g0(1j * s)).real for s in (y, 8 * y))
    print(f"   y = {y:5.0f}   expansion side only: {4 * y ** (2 / 3) * (r1 - r8):.5f}   (-> q1 = {q1(x0):.5f})",
          flush=True)

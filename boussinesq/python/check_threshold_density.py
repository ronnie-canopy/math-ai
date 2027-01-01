"""Independent check of notes/threshold-inverse.md (#133), Section 1, in the physical variable.

Claude, 24 December 2026. Written without check_threshold_inverse.py (which works in the
variable T with Q = w^6): here the third-order equation
    i u''' + i q1 u' + (i/2) q1' u = e u,   q1 = -4 w''/w,   p = 0,
is integrated in x for a smooth positive w with unequal power tails |x|^-2.5 and |x|^-3,
and the diagonal Green function at e + i0 is formed from the Weyl solutions
(Lemma I.2.3(iii)): G = i psi(x) conj(chi(x)) / B(psi, chi), with psi ~ exp(zeta x) at -inf
and chi ~ exp(-conj(zeta) x) at +inf (Part IV, Proposition 3.1).

Tests:
 (a) Im G(x, x, e + i0) -> f(x)^2 / 2, f = w^2 (T - C), T' = w^-2, C = int T w^4 / int w^4,
     for e = 1e-2, 1e-3 and both signs of e (#133 (1) on the diagonal).
 (b) the density D = Im G / pi, fitted around its own grid minimum (not around the predicted point),
     has its minimum at T^-1(C), value 0 and curvature 1/pi there.
 (c) the inverse formula (2), q1 = 3D'^2/(4D^2) - D''/D - 1/(2 pi D), applied to D from G, agrees
     pointwise with the same stencil applied to the exact density, away from x* (revised after Codex's
     audit, notes/review-claude-threshold.md, which also gives a division-free formula at x*).
Known slow regime (not tested here): tails |x|^-1.4 converge much more slowly (error 2e-3 at e = 1e-4).
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

AL, AR = sp.Rational(5, 2), sp.Integer(3)  # w ~ B |x|^-alpha at -inf, +inf
BL, BR = sp.Rational(7, 10), sp.Rational(13, 10)

x_ = sp.symbols("x", real=True)
s_ = (1 + sp.tanh(x_)) / 2
logw_ = (1 - s_) * (sp.log(BL) - AL / 2 * sp.log(1 + x_**2)) + s_ * (
    sp.log(BR) - AR / 2 * sp.log(1 + x_**2)
)
q1_ = -4 * (sp.diff(logw_, x_, 2) + sp.diff(logw_, x_) ** 2)
w = sp.lambdify(x_, sp.exp(logw_), "numpy")
q1 = sp.lambdify(x_, q1_, "math")
q1x = sp.lambdify(x_, sp.diff(q1_, x_), "math")


def rhs(e):
    def f(x, y):
        return [y[1], y[2], -q1(x) * y[1] - 0.5 * q1x(x) * y[0] - 1j * e * y[0]]

    return f


def B(a, b, x):
    return (
        a[2] * np.conj(b[0])
        - a[1] * np.conj(b[1])
        + a[0] * np.conj(b[2])
        + q1(x) * a[0] * np.conj(b[0])
    )


def green_diag(e, xs, K=28.0):
    zeta = abs(e) ** (1 / 3) * np.exp(-1j * np.pi / 6 * np.sign(e))
    X = K / zeta.real  # contamination from the start point ~ exp(-K)
    opts = {"rtol": 1e-13, "atol": 1e-16, "method": "DOP853"}

    def jet(t):
        return np.array([1, t, t * t], dtype=complex)
    P = solve_ivp(rhs(e), (-X, xs[-1]), jet(zeta), t_eval=xs, **opts).y
    th = -np.conj(zeta)
    Q = solve_ivp(rhs(e), (X, xs[0]), jet(th), t_eval=xs[::-1], **opts).y[:, ::-1]
    return np.array(
        [1j * P[0, k] * np.conj(Q[0, k]) / B(P[:, k], Q[:, k], x) for k, x in enumerate(xs)]
    )


def T(x):
    if x == 0:
        return 0.0
    return solve_ivp(lambda t, y: [w(t) ** -2], (0, x), [0.0], rtol=1e-12, atol=1e-14).y[0, -1]


def constants():
    # M = int w^4, C = int T w^4 / M, along x = sinh(s); tails beyond |x| = sinh(12) are < 1e-9
    def sys(s, y):
        x, dx = np.sinh(s), np.cosh(s)
        return [dx * w(x) ** -2, dx * w(x) ** 4, dx * y[0] * w(x) ** 4]

    M = TC = 0.0
    for S in (12.0, -12.0):
        r = solve_ivp(sys, (0, S), [0, 0, 0], rtol=1e-12, atol=1e-14, method="DOP853")
        M += np.sign(S) * r.y[1, -1]
        TC += np.sign(S) * r.y[2, -1]
    return M, TC / M


def main():
    ok = True
    M, C = constants()
    xs = np.linspace(-2, 2, 9)
    f = np.array([w(x) ** 2 * (T(x) - C) for x in xs])
    print(f"M = {M:.10f}, C = {C:.10f}")
    print("(a) max |Im G - f^2/2| on [-2, 2]:")
    errs = {}
    for e in (1e-2, 1e-3, -1e-3):
        errs[e] = np.max(np.abs(green_diag(e, xs).imag - f * f / 2))
        print(f"    e = {e:+.0e}: {errs[e]:.2e}")
    ok &= errs[1e-3] < 1e-6 and errs[-1e-3] < 1e-6 and errs[1e-3] < errs[1e-2]

    h = 0.02
    xg = np.arange(-2, 2 + h / 2, h)
    D = green_diag(1e-3, xg).imag / np.pi
    xstar = brentq(lambda x: T(x) - C, -2, 2)
    # locate the minimum from the data alone: window centred on the grid argmin, not on x*
    m = int(np.argmin(D))
    sl = slice(m - 4, m + 5)
    c = np.polyfit(xg[sl] - xg[m], D[sl], 4)
    crit = np.roots(np.polyder(c))
    off = min(crit[np.isreal(crit)].real, key=abs)
    xmin = xg[m] + off
    curv = np.polyval(np.polyder(c, 2), off)
    print(
        f"(b) data minimum {xmin:.6f} vs T^-1(C) = {xstar:.6f}; D(min) = {np.polyval(c, off):.1e}; "
        f"D''(min) = {curv:.6f}, 1/pi = {1 / np.pi:.6f}"
    )
    ok &= abs(xmin - xstar) < 1e-4 and abs(curv - 1 / np.pi) < 1e-4

    def recover(Dv):
        D1 = np.gradient(Dv, h, edge_order=2)
        D2 = np.gradient(D1, h, edge_order=2)
        return 3 * D1**2 / (4 * Dv**2) - D2 / Dv - 1 / (2 * np.pi * Dv)

    fg = np.array([w(x) ** 2 * (T(x) - C) for x in xg])
    qt = np.array([q1(x) for x in xg])
    mask = (np.abs(xg - xstar) > 0.3) & (np.abs(xg) < 1.8)
    q_exact_input = recover(fg * fg / (2 * np.pi))
    e_stencil = np.max(np.abs(q_exact_input - qt)[mask])
    e_point = np.max(np.abs(recover(D) - q_exact_input)[mask])  # pointwise on the same grid (Codex audit)
    print(
        f"(c) inverse formula away from x*: stencil error on exact D {e_stencil:.4f}; "
        f"pointwise |q(D from G) - q(exact D)| {e_point:.1e}"
    )
    ok &= e_point < 2e-3
    print("ALL PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)

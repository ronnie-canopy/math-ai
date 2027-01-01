"""Figures for the paper, from the genus-3 solution in genus3.py.

Figure 1: the real curve with its three finite ovals and the divisor; the potential q1(x,t).
Figure 2: the diagonal Green's function from the curve against a direct computation;
convergence of the z^(-1/3) expansion.
"""

import sys
from itertools import pairwise
from pathlib import Path

import genus3 as g3
import matplotlib as mpl
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from scipy.integrate import solve_ivp
from scipy.interpolate import make_interp_spline

TEX = Path(__file__).resolve().parent.parent / "tex"
INK, MUTED, GRID = "#191919", "#666666", "#e4e4e4"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
SEQ = LinearSegmentedColormap.from_list("blue", ["#cce3fd", "#84b9f3", "#338ced", "#2370cd", "#0f4a96", "#0e3d7e"])
mpl.rcParams.update({
    "font.family": "serif", "font.size": 9, "mathtext.fontset": "cm", "axes.edgecolor": MUTED, "axes.labelcolor": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK, "axes.linewidth": 0.6, "axes.spines.top": False,
    "axes.spines.right": False, "svg.fonttype": "path",
})


def figure_curve(state: np.ndarray) -> None:
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(6.9, 3.0), width_ratios=[1, 1.35], layout="constrained")
    zz, yy = np.meshgrid(np.linspace(-4.6, 4.6, 900), np.linspace(-6, 11, 900))
    ax.contour(zz, yy, g3.curve(zz, yy), levels=[0], colors=[BLUE], linewidths=1.6)
    ax.plot(state[:3], state[3:], "o", ms=7, color=ORANGE, mec="white", mew=1.5)
    for i, (dx, dy) in enumerate(((-0.1, 1.0), (0.0, 1.0), (0.1, 1.0)), start=1):
        ax.annotate(f"$P_{i}$", (state[i - 1] + dx, state[i + 2] + dy), ha="center", fontsize=9)
    ax.text(-0.2, 8.0, "branch through $P_\\infty$", ha="center", fontsize=8, color=MUTED)
    ax.set(xlabel="$z$", ylabel="$y$", xlim=(-4.6, 4.6), ylim=(-6, 11))
    ax.set_title("(a) Real curve and divisor", fontsize=9, loc="left")

    ts = np.linspace(0, 8, 241)
    xs = np.linspace(0, 24, 721)
    along = g3.move(state=state, k=2, s=ts, tol=1e-10)
    q1 = np.array([g3.potentials(g3.move(state=s, k=1, s=xs, tol=1e-9))[0] for s in along])
    im = bx.pcolormesh(xs, ts, q1, cmap=SEQ, shading="gouraud", rasterized=True)
    cb = fig.colorbar(im, ax=bx, pad=0.02)
    cb.outline.set_visible(False)
    cb.set_label("$q_1(x,t)$")
    bx.set(xlabel="$x$", ylabel="$t$")
    bx.set_title("(b) $q_1(x,t)$, real and bounded", fontsize=9, loc="left")
    print(f"q1 on the plotted window: min {q1.min():.3f}, max {q1.max():.3f}")
    fig.savefig(TEX / "fig_curve.png", dpi=220)
    plt.close(fig)


def green_direct(state: np.ndarray, z: complex, xs: np.ndarray, pad: float = 14.0) -> np.ndarray:
    """Diagonal of the resolvent kernel of L_3 on the line,
    from the decaying solutions at +inf and -inf (no curve used)."""
    grid = np.linspace(xs[0] - pad, xs[-1] + pad, int((xs[-1] - xs[0] + 2 * pad) * 200) + 1)
    first = g3.move(state=state, k=1, s=np.array([0.0, grid[0]]))[-1]
    st = g3.move(state=first, k=1, s=grid)
    q1v, q0v = g3.potentials(st)
    q1, q0 = make_interp_spline(grid, q1v, k=5), make_interp_spline(grid, q0v, k=5)
    dq1 = q1.derivative()

    def rhs(x: float, w: np.ndarray) -> np.ndarray:
        u = np.array([[0, 1, 0], [0, 0, 1], [z - q0(x) - dq1(x) / 2, -q1(x), 0]], dtype=complex)
        return (u @ w.reshape(3, -1)).ravel()

    def subspace(x0: float, x1: float, dim: int, out: np.ndarray) -> list[np.ndarray]:
        """Propagate a generic dim-dimensional subspace, re-orthonormalized; it converges to the fastest-growing one."""
        rng = np.random.default_rng(1)
        q, _ = np.linalg.qr(rng.normal(size=(3, dim)) + 1j * rng.normal(size=(3, dim)))
        steps = np.unique(np.concatenate([np.linspace(x0, x1, 400), out]))
        steps = steps if x1 > x0 else steps[::-1]
        res = {}
        for a, b in pairwise(steps):
            sol = solve_ivp(rhs, (a, b), q.ravel(), method="DOP853", rtol=1e-11, atol=1e-12)
            q, _ = np.linalg.qr(sol.y[:, -1].reshape(3, dim))
            res[b] = q
        return [res[x] for x in out]

    n_plus = int(sum(np.real(np.exp(2j * np.pi * k / 3) * z ** (1 / 3)) < 0 for k in range(3)))
    plus = subspace(grid[-1], grid[0] + 1.0, n_plus, xs)  # decays at +inf = grows backwards
    minus = subspace(grid[0], grid[-1] - 1.0, 3 - n_plus, xs)
    vals = []
    for a, b in zip(plus, minus, strict=True):
        m = np.hstack([a, b])
        proj = m @ np.diag([1.0] * n_plus + [0.0] * (3 - n_plus)) @ np.linalg.inv(m)
        vals.append(proj[0, 2])
    return np.array(vals)


def green_curve(state: np.ndarray, z: complex, xs: np.ndarray) -> np.ndarray:
    """The same from the curve: sum over the sheets whose eigenfunctions decay at +infinity."""
    st = g3.move(state=state, k=1, s=xs)
    long = g3.move(state=state, k=1, s=np.linspace(0, 60, 6001))
    tot = np.zeros(len(xs), dtype=complex)
    for y in g3.sheets(z):
        if growth_rate(st=long, z=z, y=y) < 0:
            tot += g3.green(st, z, y)
    return tot


def growth_rate(st: np.ndarray, z: complex, y: complex, length: float = 60.0) -> float:
    """Mean of Re(psi'/psi) on one sheet. The last column of adj(y - J) is an eigenvector, so psi'/psi = a_23 / a_13."""
    h = length / (len(st) - 1)
    p = g3.wp(st)
    q1, q0 = g3.potentials(st)

    def d(v: np.ndarray) -> np.ndarray:
        return np.gradient(v, h, edge_order=2)

    f, g = -p[:, 0], z - p[:, 1] / 2
    hh = d(d(f)) / 6 + 2 * q1 * f / 3 - d(g.real)
    j21 = d(hh) + (z - q0 - d(q1) / 2) * f
    a13 = z**2 - p[:, 0] * y - p[:, 1] * z - p[:, 2]
    a23 = (y - hh) * (g + d(f) / 2) + j21 * f
    return float(np.mean(np.real(a23 / a13)[50:-50]))


def expansion_errors(state: np.ndarray, zs: list[complex], kmax: int) -> tuple[dict[complex, list[float]], float]:
    """|f - partial sum| / |f| at x = 0, with the coefficients from the recursion that uses no integration."""
    mp.mp.dps = 50
    n = kmax + 10  # Taylor order
    S = [mp.mpf(c) for c in g3.S_COEF]
    T = [mp.mpf(c) for c in g3.T_COEF]
    z = [[mp.mpf(float(v))] for v in state[:3]]
    y = []
    for i in range(3):  # put the starting points exactly on the curve
        y.append([mp.findroot(lambda t, i=i: t**3 + mp.polyval(S, z[i][0]) * t - mp.polyval(T, z[i][0]),
                              float(state[3 + i]))])

    Ser = list

    def mul(a: Ser, b: Ser) -> Ser:
        m = min(len(a), len(b))
        return [mp.fsum(a[i] * b[k - i] for i in range(k + 1)) for k in range(m)]

    def ad(a: Ser, b: Ser, s: float = 1) -> Ser:
        return [p + s * q for p, q in zip(a, b, strict=False)]

    def sc(c: mp.mpf, a: Ser) -> Ser:
        return [c * v for v in a]

    def der(a: Ser, k: int = 1) -> Ser:
        for _ in range(k):
            a = [i * a[i] for i in range(1, len(a))]
        return a

    def inv(a: Ser) -> Ser:
        o = [1 / a[0]]
        for k in range(1, len(a)):
            o.append(-mp.fsum(a[i] * o[k - i] for i in range(1, k + 1)) / a[0])
        return o

    def const(c: float, m: int) -> Ser:
        return [mp.mpf(c)] + [mp.mpf(0)] * (m - 1)

    def solve(rhs: list[Ser]) -> list[Ser]:
        """Cramer's rule for a y_i + b z_i + c = rhs_i."""
        d = det([y[i] for i in range(3)], [z[i] for i in range(3)])
        iv = inv(d)
        a = mul(det(rhs, z), iv)
        b = mul(det(y, rhs), iv)
        c = ad(ad(rhs[0], mul(a, y[0]), -1), mul(b, z[0]), -1)
        return [a, b, c]

    def det(u: list[Ser], v: list[Ser]) -> Ser:
        return ad(mul(ad(u[1], u[0], -1), ad(v[2], v[0], -1)), mul(ad(u[2], u[0], -1), ad(v[1], v[0], -1)), -1)

    for k in range(n):
        m = k + 1
        iv = inv(det(y, z))
        # solve sum_i (y_i, z_i, 1) v_i = (-1, 0, 0)
        v = [sc(mp.mpf(-1), mul(ad(z[(i + 1) % 3], z[(i + 2) % 3], -1), iv)) for i in range(3)]
        for i in range(3):
            fy = ad(ad(sc(mp.mpf(3), mul(y[i], y[i])), sc(S[0], mul(z[i], z[i]))), ad(sc(S[1], z[i]), const(S[2], m)))
            z2 = mul(z[i], z[i])
            fz = ad(mul(ad(sc(2 * S[0], z[i]), const(S[1], m)), y[i]),
                    ad(sc(4 * T[0], mul(z2, z[i])), ad(sc(3 * T[1], z2), ad(sc(2 * T[2], z[i]), const(T[3], m)))), -1)
            dz, dy = mul(fy, v[i]), sc(mp.mpf(-1), mul(fz, v[i]))
            z[i] = z[i] + [dz[k] / (k + 1)]
            y[i] = y[i] + [dy[k] / (k + 1)]
    p = solve([mul(z[i], z[i]) for i in range(3)])
    q1 = ad(sc(mp.mpf(-3), p[0]), const(S[0], n + 1))
    q0 = sc(mp.mpf(-1.5), p[1])
    a1, a2 = der(q1), der(q1, 2)

    zero, one = const(0, n + 1), const(1, n + 1)

    def al(u: Ser, r: Ser, v: Ser, t: Ser) -> Ser:
        if u is zero or v is zero:  # skipped products would only shorten the Taylor series
            return mul(r, t)
        e = ad(mul(r, t), sc(mp.mpf(1) / 3, mul(q1, mul(u, v))))
        e = ad(e, sc(mp.mpf(1) / 6, ad(mul(u, der(v, 2)), mul(v, der(u, 2)))))
        return ad(e, mul(der(u), der(v)), mp.mpf(-1) / 4)

    def rs(u: Ser, r: Ser, v: Ser, t: Ser) -> Ser:
        def R(a_, b_):
            return mp.mpf(a_) / b_
        e = zero
        if u is not zero and v is not zero:
            e = sc(R(-1, 12), ad(mul(der(u, 4), v), mul(u, der(v, 4))))
            e = ad(e, ad(mul(der(u, 3), der(v)), mul(der(u), der(v, 3))), R(1, 12))
            e = ad(e, mul(der(u, 2), der(v, 2)), R(-1, 12))
            e = ad(e, mul(q1, ad(mul(der(u, 2), v), mul(u, der(v, 2)))), R(-5, 12))
            e = ad(e, mul(a1, ad(mul(der(u), v), mul(u, der(v)))), R(-5, 24))
            e = ad(e, mul(q1, mul(der(u), der(v))), R(5, 12))
            e = ad(e, mul(ad(sc(R(1, 2), a2), mul(q1, q1)), mul(u, v)), R(-1, 3))
        e = ad(e, ad(mul(der(r, 2), t), mul(r, der(t, 2))))
        e = ad(e, mul(der(r), der(t)), -1)
        e = ad(e, mul(q1, mul(r, t)))
        return ad(e, mul(q0, ad(mul(u, t), mul(v, r))), R(3, 2))

    fc, gc = {1: zero, 2: one}, {1: one}
    for k in range(2, kmax):
        s1 = zero
        for i in range(2, k):
            s1 = ad(s1, al(fc[i], gc[i], fc[k + 1 - i], gc[k + 1 - i]))
        s2 = zero
        for i in range(1, k - 1):
            s2 = ad(s2, rs(fc[i], gc[i], fc[k - 1 - i], gc[k - 1 - i]))
        for i in range(3, k + 1):
            s2 = ad(s2, mul(fc[i], gc[k + 2 - i]), -3)
        # 2Y - X + s1 = 0, -3(X + Y) + s2 = 0
        gc[k] = sc(mp.mpf(1) / 3, ad(sc(mp.mpf(1) / 3, s2), s1, -1))
        fc[k + 1] = ad(sc(mp.mpf(2), gc[k]), s1)
    out: dict[complex, list[float]] = {}
    for zz in zs:
        zeta = mp.mpc(zz) ** (mp.mpf(1) / 3)
        ys = mp.polyroots([1, 0, mp.polyval(S, zz), -mp.polyval(T, zz)], maxsteps=300, extraprec=200)
        # sheet with y ~ zeta^4: follow from the exact ratio
        yy = min(ys, key=lambda r: abs(r - zeta**4 * (1 - S[0] * zeta**-2 / 3)))
        f = (mp.mpc(zz) ** 2 - p[0][0] * yy - p[1][0] * zz - p[2][0]) / (3 * yy**2 + mp.polyval(S, zz))
        part, errs = mp.mpc(0), []
        for k in range(1, kmax + 1):
            part += fc[k][0] * zeta ** (-k) / 3
            if k >= 2:
                errs.append(float(abs(f - part) / abs(f)))
        out[zz] = errs
    disc = np.polysub(-4 * np.polymul(np.polymul(g3.S_COEF, g3.S_COEF), g3.S_COEF),
                      27 * np.polymul(g3.T_COEF, g3.T_COEF))
    return out, float(np.abs(np.roots(disc)).max())


def figure_green(state: np.ndarray) -> None:
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(6.9, 2.9), width_ratios=[1.2, 1], layout="constrained")
    z = 1.0 + 2.0j
    xs = np.linspace(0, 12, 601)
    gc = green_curve(state, z, xs)
    xd = np.linspace(0, 12, 25)
    gd = green_direct(state, z, xd)
    err = np.abs(gd - gc[:: 25]).max()
    print(f"Green's function, z = {z}: max difference between the two computations {err:.2e}; size {np.abs(gc).max():.3f}")
    for part, c, nm in ((np.real, BLUE, "Re"), (np.imag, ORANGE, "Im")):
        ax.plot(xs, part(gc), color=c, lw=1.6)
        ax.plot(xd, part(gd), "o", ms=4, color="white", mec=c, mew=1.2)
        ax.text(12.15, part(gc)[-1], nm, va="center", fontsize=9)
    ax.plot([], [], color=MUTED, lw=1.6, label="from the curve")
    ax.plot([], [], "o", ms=4, color="white", mec=MUTED, mew=1.2, label="direct computation")
    ax.legend(frameon=False, fontsize=8, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.02))
    lo, hi = ax.get_ylim()
    ax.set_ylim(lo, hi + 0.18 * (hi - lo))
    ax.grid(axis="y", color=GRID, lw=0.5)
    ax.set(xlabel="$x$", xlim=(0, 12))
    ax.set_title("(a) $G(z,x,x)$ at $z=1+2i$", fontsize=9, loc="left")

    zs = [8.0 + 0j, 30.0 + 0j, 300.0 + 0j]
    kmax = 42
    errs, rad = expansion_errors(state, zs, kmax)
    print(f"largest branch point modulus {rad:.4f}")
    for zz, c in zip(zs, (BLUE, ORANGE, AQUA), strict=True):
        e = np.array(errs[zz])
        k = np.arange(2, kmax + 1)
        bx.semilogy(k, e, color=c, lw=1.6)
        bx.text(kmax + 0.8, e[-1], f"$z={zz.real:.0f}$", va="center", fontsize=8)
        rate = (e[-1] / e[-19]) ** (1 / 18)
        print(f"z = {zz.real}: error {e[0]:.1e} -> {e[-1]:.1e}; observed ratio per term {rate:.3f}, (R/|z|)^(1/3) = {(rad / abs(zz)) ** (1 / 3):.3f}")
    bx.grid(axis="y", color=GRID, lw=0.5)
    bx.set(xlabel="last power $k$ of $z^{-1/3}$ kept", ylabel="relative error", xlim=(2, kmax + 7))
    bx.set_title("(b) Convergence of the expansion", fontsize=9, loc="left")
    fig.savefig(TEX / "fig_green.png", dpi=220)
    plt.close(fig)


if __name__ == "__main__":
    s0 = g3.start()
    if "--green" not in sys.argv:
        figure_curve(s0)
    figure_green(s0)

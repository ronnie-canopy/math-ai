"""Trace formulas for odd order n = 7 (Part I, Theorem 8.3), the first test beyond n = 3 and 5.

    H = i d^7 + (i/2)(a d^5 + d^5 a) + d^2 b d^2 + (i/2)(c d^3 + d^3 c) + d g d + (i/2)(h d + d h) + e,
with real a, b, c, g, h, e (the operator of check_odd_order.example7). The c_m of log(G_H / G_0) ~ sum c_m zeta^-m come
from the formal diagonalization of odd_resolvent.py (50 digits); zeta = z^(1/7) principal, z = -i lam.

A. The series. The coefficients h_j built here agree with check_odd_order.symmetric_operator at a point. c_1 = 0;
   at random values of the coefficients and their derivatives, c_m is real for even m and purely imaginary for odd m
   (as for n = 3 and 5), so the even m drop out of D_0(R). The coefficient of e in c_7 is -(6/7) i: in the zeroth trace
   formula -Re(i c_7) the constant e enters as -(6/7) e, the shift of xi_0, which jumps by 1 - 1/7 at 0. The script
   prints -Re(i c_7), the right side of the zeroth trace formula for n = 7.
B. Constant coefficients, symbol sigma(k) = k^7 + sum_j h_j (ik)^j: G_H(lam + i0) = i sum 1/sigma'(k) over the roots of
   sigma = lam with Im k > 0 or real with sigma' > 0 (exact). (i) The expansion to m = 16 on |lam| = 1e4, 3e4, 1e5, seven
   arguments in [0, pi] (both ends real): |G_H - series| / |G_H| <= C |zeta|^-17 with C about 0.1. (Not at larger |lam|:
   at 3e6, |zeta|^17 = 5e15 multiplies the rounding error 1e-14 of np.roots.) (iii) int_{-R}^{R} lam^j (xi - xi_0)
   by quadrature against D_j(R) plus the limit -Re(i^(j+1) c_{7(j+1)}), for j = 0, 1 and R = 1e4, 1e5.
C. Variable coefficients (the derivative terms): a, ..., e = const + amp cos or sin(0.3 pi x), not periodic with period 1
   (the projector needs no periodicity; with period 1 every derivative brings 2 pi and c_7 = -420 i is dominated by
   b_xxxx, so the series converges too slowly at |zeta| <= 20). G_H(x_0, x_0, lam) at lam = i y and y e^{i pi/4},
   y = 1e5 ... 1e9, from the projector onto the 4 solutions decaying at +infinity along the 3 decaying at -infinity
   (subspaces integrated with orthonormalization), against the series: (log(G_H/G_0) - sum_{m<=6} c_m zeta^-m) zeta^7
   - c_7 - c_8/zeta - c_9/zeta^2 = O(|zeta|^-3), so c_7, the coefficient of the zeroth trace formula, is tested with
   its derivative terms. Observed: the remainder times |zeta|^3 is 0.06 to 0.10 on both rays, |lam| = 1e5 ... 1e9.
   Trap: integrate scaled jets diag(|zeta|^-j) w; unscaled jets differ in size by |zeta|^6 and lost G_H (the small (1, 7)
   entry) to 1e-9 at |lam| = 1e8.
Run from inside spectral/checks.
"""

import math
import sys
from itertools import pairwise

import mpmath as mp
import numpy as np
import odd_resolvent as orv
from check_odd_order import symmetric_operator, trig
from check_trace_odd import evaluate, k_terms, xi0
from scipy.integrate import quad, solve_ivp

N = 7
ODD = {5: "a", 3: "c", 1: "h"}
EVEN = {2: "b", 1: "g", 0: "e"}
NAMES = "abcghe"
ORDER = 16  # constant coefficients (part B)
ORDER_SYM = 10  # differential polynomials (parts A and C)


def h_symmetric7() -> dict[int, dict]:
    """h_j as differential polynomials, by the Leibniz rule (as in check_odd_order.symmetric_operator)."""
    h: dict[int, dict] = {j: {} for j in range(N)}
    for r, name in ODD.items():
        h[r] = orv.p_add(h[r], orv.p_scale(orv.p_var(name, 0), 1j))
        for j in range(r):
            h[j] = orv.p_add(h[j], orv.p_scale(orv.p_var(name, r - j), 0.5j * math.comb(r, j)))
    for s, name in EVEN.items():
        for t in range(s + 1):
            h[s + t] = orv.p_add(h[s + t], orv.p_scale(orv.p_var(name, s - t), math.comb(s, t)))
    return h


def periodic_parts(freq: float = 1.0):
    """Coefficients cos/sin(2 pi freq x); freq = 1 gives period 1 (part A), part C uses slow ones (freq = 0.15)."""
    return {"a": trig(0.5, [(0.6, freq, "cos")]), "c": trig(-0.8, [(0.7, freq, "sin")]),
            "h": trig(0.4, [(0.5, freq, "cos")]), "b": trig(0.3, [(0.5, freq, "sin")]),
            "g": trig(-0.4, [(0.6, freq, "cos")]), "e": trig(0.3, [(0.8, freq, "sin")])}


def values_at(parts, x0: float) -> dict:
    return {(s, k): float(parts[s](k)(x0)) for s in NAMES for k in range(ORDER + 8)}


def part_a(h: dict, cs_sym: list) -> None:
    parts = periodic_parts()
    op = symmetric_operator(N, {r: parts[s] for r, s in ODD.items()}, {s_: parts[s] for s_, s in EVEN.items()})
    vals = values_at(parts, 0.37)
    worst = max(abs(evaluate(h[j], vals) - complex(op.coeff(j, 0)(0.37))) for j in range(N))
    print(f"A. h_j against symmetric_operator at x = 0.37: largest difference {worst:.1e}")
    assert worst < 1e-12
    assert not cs_sym[1], "c_1 should vanish"
    rng = np.random.default_rng(3)
    worst_re = 0.0
    for _ in range(5):
        rv = {(s, k): float(rng.normal()) for s in NAMES for k in range(ORDER + 8)}
        for m in range(2, len(cs_sym)):
            v = evaluate(cs_sym[m], rv)
            bad = abs(v.imag) if m % 2 == 0 else abs(v.real)
            worst_re = max(worst_re, bad / max(1.0, abs(v)))
    print(f"   c_m real for even m, imaginary for odd m (m <= {len(cs_sym) - 1}, 5 random points): largest violation {worst_re:.1e}")
    assert worst_re < 1e-25
    ce = cs_sym[7].get(((("e", 0), 1),), 0)
    print(f"   coefficient of e in c_7: {complex(ce):.15f}  (-(6/7) i = {-6 / 7:.15f} i)")
    assert abs(ce + mp.mpc(0, 6) / 7) < mp.mpf(10) ** -30
    # the zeroth trace formula, -Re(i c_7), as a differential polynomial (numerical coefficients)
    terms = []
    for mono, coef in sorted(cs_sym[7].items(), key=lambda t: str(t[0])):
        val = -(1j * complex(coef)).real
        name = "*".join(f"{v[0]}{'_' + 'x' * v[1] if v[1] else ''}{'^' + str(e) if e > 1 else ''}" for v, e in mono)
        terms.append(f"{val:+.10f} {name}")
    print("   zeroth trace formula, -Re(i c_7) =", " ".join(terms))


def symbol_coeffs(hc: dict[int, complex]) -> np.ndarray:
    """sigma(k) = k^7 + sum_j h_j (ik)^j, highest power first (real)."""
    co = np.zeros(N + 1, dtype=complex)
    co[0] = 1.0
    for j, v in hc.items():
        co[N - j] += v * 1j**j
    assert np.max(np.abs(co.imag)) < 1e-12
    return co.real


def green_const(lam: complex, co: np.ndarray) -> complex:
    roots = np.roots(co - np.r_[np.zeros(N), lam])
    dco = np.polyder(co)
    total = 0j
    for k in roots:
        dk = np.polyval(dco, k)
        if abs(k.imag) > 1e-9 * max(1, abs(k)):
            if k.imag > 0:
                total += 1 / dk
        elif dk.real > 0:
            total += 1 / dk
    return 1j * total


def part_b(h: dict) -> None:
    const = {"a": 0.9, "b": -0.6, "c": 0.5, "g": 0.7, "h": -0.3, "e": 0.8}
    vals = {(s, k): (const[s] if k == 0 else 0.0) for s in NAMES for k in range(ORDER + 8)}
    hc = {j: evaluate(h[j], vals) for j in range(N)}
    co = symbol_coeffs(hc)
    hconst = {j: orv.p_const(mp.mpc(hc[j])) for j in range(N) if abs(hc[j]) > 0}
    rho_c = orv.series_r(N, hconst, ORDER)
    rho = [complex(r.get((), 0)) for r in rho_c]
    cs = [complex(c.get((), 0)) for c in orv.log_coefficients(N, rho_c)]
    s_idx = orv.stable_indices(N)
    worst = 0.0
    for rad in (1e4, 3e4, 1e5):
        for t in np.linspace(0, np.pi, 7):
            lam = rad * np.exp(1j * t)
            if abs(lam.imag) < 1e-9 * rad:
                lam = complex(lam.real, 0)
            exact = green_const(lam, co)
            zeta = (-1j * lam) ** (1 / N)
            series = -1j * sum((zeta * np.exp(2j * np.pi * s / N)) ** (-(N - 1))
                               * sum(rho[m] * (zeta * np.exp(2j * np.pi * s / N)) ** (-m) for m in range(ORDER + 1))
                               for s in s_idx)
            worst = max(worst, abs(exact - series) / abs(exact) * abs(zeta) ** (ORDER + 1))
    print(f"B. n = 7, constant coefficients: |G_H - series| / |G_H| times |zeta|^{ORDER + 1} at most {worst:.2f} on"
          f" |lam| = 1e4, 3e4, 1e5, arg lam in [0, pi]")
    assert worst < 1
    # free operator: G_0 and xi_0
    g0 = green_const(complex(5.0, 0), np.r_[1.0, np.zeros(N)])
    assert abs(np.angle(g0) / np.pi - xi0(5.0, N)) < 1e-12 and abs(xi0(5.0, N) - (1 - 1 / 14)) < 1e-12
    assert abs(xi0(-5.0, N) - 1 / 14) < 1e-12
    crit = np.roots(np.polyder(co))
    cvals = sorted(float(np.polyval(co, k.real)) for k in crit if abs(k.imag) < 1e-12)

    def integrand(lam: float, j: int) -> float:
        g = green_const(complex(lam, 0), co)
        return lam**j * (np.angle(g) / np.pi - xi0(lam, N))

    for j in (0, 1):
        for rad in (1e4, 1e5):
            pts = sorted({-rad, 0.0, rad, *[v for v in cvals if -rad < v < rad]})
            total = sum(quad(lambda u, j=j: integrand(u, j), lo, hi, limit=600, epsabs=1e-12, epsrel=1e-12)[0]
                        for lo, hi in pairwise(pts))
            pred, lim = k_terms(cs, N, j, rad)
            print(f"   j = {j}, R = {rad:.0e}: integral {total:.10f}, D_j(R) + limit {pred + lim:.10f}"
                  f" (limit -Re(i^{j + 1} c_{N * (j + 1)}) = {lim:.10f}), difference {total - pred - lim:+.1e}")
            tol = 1e-6 if j == 0 else 1e-3
            assert abs(total - pred - lim) < tol * max(1, abs(lim))


def subspace(op, lam: complex, start: float, end: float, dim: int, smallest: bool) -> np.ndarray:
    """Orthonormal basis at `end` of the solutions that dominate when integrating from `start` to `end`, in the scaled
    jets v = diag(s^-j) w, s = |zeta| (unscaled jets differ in size by s^6 and lose the small entry G_H = P_{1n})."""
    sc = abs(lam) ** (1 / N)
    dsc = sc ** np.arange(N)

    def mat(x):
        return op.companion(x, lam) * dsc[None, :] / dsc[:, None]

    ev, evec = np.linalg.eig(mat(start))
    order = np.argsort(ev.real)
    cols = evec[:, order[:dim]] if smallest else evec[:, order[N - dim:]]
    y = np.linalg.qr(cols)[0]
    nseg = max(4, int(abs(end - start) * sc / 3) + 1)
    for lo, hi in pairwise(np.linspace(start, end, nseg + 1)):
        def rhs(x, v):
            return (mat(x) @ v.reshape(N, dim)).ravel()
        sol = solve_ivp(rhs, (lo, hi), y.ravel(), rtol=1e-13, atol=1e-15, method="DOP853")
        y = np.linalg.qr(sol.y[:, -1].reshape(N, dim))[0]
    return y


def green_periodic(op, lam: complex, x0: float) -> complex:
    p_minus = len(orv.stable_indices(N))
    length = 120 / abs(lam) ** (1 / N)
    ws = subspace(op, lam, x0 + length, x0, p_minus, smallest=True)
    wu = subspace(op, lam, x0 - length, x0, N - p_minus, smallest=False)
    pmat = ws @ np.linalg.inv(np.hstack([ws, wu]))[:p_minus, :]
    return -1j * pmat[0, N - 1] * abs(lam) ** (-(N - 1) / N)  # back to unscaled jets: P_w = D P_v D^-1


def part_c(cs_sym: list) -> None:
    parts = periodic_parts(freq=0.15)
    op = symmetric_operator(N, {r: parts[s] for r, s in ODD.items()}, {s_: parts[s] for s_, s in EVEN.items()})
    x0 = 0.3
    vals = values_at(parts, x0)
    cs = [evaluate(c, vals) for c in cs_sym]
    s0 = sum(np.exp(2j * np.pi * b / N) for b in orv.stable_indices(N))
    print(f"C. n = 7, coefficients cos/sin(0.3 pi x) at x = {x0}: c_7 = {cs[7]:.6f}, c_8 = {cs[8]:.4f}, c_9 = {cs[9]:.4f};"
          f" zeroth trace formula -Re(i c_7) = {-(1j * cs[7]).real:.6f}")
    no_deriv = evaluate(cs_sym[7], {k: (v if k[1] == 0 else 0.0) for k, v in vals.items()})
    print(f"   c_7 with all derivatives of the coefficients set to zero would be {no_deriv:.6f}: the derivative terms"
          f" contribute {abs(cs[7] - no_deriv):.4f}")
    assert abs(cs[7] - no_deriv) > 1e-2
    for arg in (np.pi / 2, np.pi / 4):
        errs = []
        for y in (1e5, 1e6, 1e7, 1e8, 1e9):
            lam = y * np.exp(1j * arg)
            zeta = (-1j * lam) ** (1 / N)
            g = green_periodic(op, lam, x0)
            g0 = -1j / N * s0 * zeta ** (-(N - 1))
            f = np.log(g / g0)
            est = (f - sum(cs[m] * zeta ** (-m) for m in range(1, 7))) * zeta**7
            err = abs(est - cs[7] - cs[8] / zeta - cs[9] / zeta**2)
            errs.append(err * abs(zeta) ** 3)
            print(f"   arg lam = {arg:.3f}, |lam| = {y:.0e}, |zeta| = {abs(zeta):5.2f}: (log(G/G_0) - sum_(m<=6)) zeta^7"
                  f" = {est:.6f}; minus c_7 + c_8/zeta + c_9/zeta^2: {err:.2e} (times |zeta|^3: {err * abs(zeta) ** 3:.2f})")
        assert max(errs) < 0.2, errs
        assert abs(est - cs[7]) < 0.01 * max(1.0, abs(cs[7])) + 2 * abs(cs[8] / zeta)


def main() -> None:
    h = h_symmetric7()
    rho = orv.series_r(N, h, ORDER_SYM)
    cs_sym = orv.log_coefficients(N, rho)
    part_a(h, cs_sym)
    part_b(h)
    part_c(cs_sym)
    print("ALL PASS")


if __name__ == "__main__":
    sys.exit(main())

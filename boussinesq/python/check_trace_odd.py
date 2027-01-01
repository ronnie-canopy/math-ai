"""Trace formulas for odd order n (Theorem VII.2.3), tested for n = 3 and n = 5.

The theorem: log(G_H / G_0)(x, x, lam) ~ sum_m c_m(x) zeta^-m uniformly on Im lam >= 0 (zeta = z^(1/n), z = -i lam),
with c_m from the formal diagonalization (odd_resolvent.py), and for every R >= R_0
    pi int_{-R}^{R} lam^j (xi - xi_0) dlam = -Im int_0^pi (R e^(it))^j F(R e^(it)) i R e^(it) dt,   F = log(G_H / G_0),
so that int_{-R}^{R} lam^j (xi - xi_0) dlam = sum_m K_m(R) + O(R^(j + 1 - (M + 1)/n)), where
    K_m(R) = -(1/pi) Im[ c_m i e^(i pi m / 2n) R^alpha int_0^pi e^(i alpha t) dt ],   alpha = j + 1 - m/n,
and the term m = n(j + 1) is the constant -Re(i^(j+1) c_(n(j+1))): the trace formula.

A. n = 3: c_6 = -d_6 and c_9 = i d_9 with d_6, d_9 of Part I (Lemma I.4.6, Theorem I.4.7), exactly.
B. n = 5, constant coefficients a, b, c, e (symbol s(k) = -k^5 + a k^3 - b k^2 - c k + e):
   G_H(lam + i0) = i sum 1/s'(k) over the roots of s(k) = lam with Im k > 0 or real with s'(k) > 0 (exact).
   The expansion of G_H at complex and real lam, and int_{-R}^{R} lam^j (xi - xi_0) against sum_m K_m(R) for j = 0, 1.
C. n = 5, periodic coefficients (the operator of check_odd_order.py, scaled), at x_0 = 0.3:
   xi from the monodromy matrix at lam + i eps, and int_{-R}^{R} (xi - xi_0) against sum_m K_m(R), j = 0;
   this tests the derivative terms (b_xx in the limit).
"""

import math
from fractions import Fraction
from itertools import pairwise

import julia_transfer as jt
import numpy as np
import odd_resolvent as orv
from parallel import pmap
from scipy.integrate import quad, solve_ivp

N5 = 5


# ------------------------------------------------------------------ helpers
def evaluate(poly: dict, values: dict[tuple[str, int], float]) -> complex:
    out = 0j
    for m, c in poly.items():
        term = complex(c)
        for (name, order), e in m:
            term *= values[(name, order)] ** e
        out += term
    return out


def k_terms(cs: list[complex], n: int, j: int, r: float) -> tuple[float, float]:
    """(sum over m != n(j+1) of K_m(R), the constant K_(n(j+1)))."""
    total, const = 0.0, 0.0
    for m in range(1, len(cs)):
        alpha = j + 1 - m / n
        if abs(alpha) < 1e-12:
            const = -(1j ** (j + 1) * cs[m]).real
            continue
        integral = (np.exp(1j * np.pi * alpha) - 1) / (1j * alpha)
        total += -(cs[m] * 1j * np.exp(1j * np.pi * m / (2 * n)) * r**alpha * integral).imag / np.pi
    return total, const


def xi0(lam: float, n: int) -> float:
    """xi of the free operator i d^n: (1/pi) arg of -(i/n) sum_{b in S} (zeta omega^b)^-(n-1) at lam + i0."""
    zeta = complex(np.exp(-1j * np.pi / (2 * n) * np.sign(lam)))
    g = -1j / n * sum((zeta * np.exp(2j * np.pi * b / n)) ** (-(n - 1)) for b in orv.stable_indices(n))
    return float(np.angle(g) / np.pi)


# ------------------------------------------------------------------ A
def part_a() -> None:
    rho = orv.series_r(3, orv.h_three(), 9)
    c = orv.log_coefficients(3, rho)
    c6 = orv.rationalize(c[6])
    c9 = orv.rationalize(c[9])
    # -d_6 = -(108 p^2 + 16 q^3 + 60 q q_xx + 45 q_x^2 + 12 q_xxxx)/324  (Theorem I.4.7, j = 1)
    want6 = {(("p", 0), 2): -108, (("q", 0), 3): -16, (("q", 0), 1, ("q", 2), 1): -60, (("q", 1), 2): -45,
             (("q", 4), 1): -12}

    def key(m):
        return tuple(x for v, e in m for x in (v, e))
    got6 = {key(m): v for m, v in c6.items()}
    want6n = {(("p", 0), 2): Fraction(-108, 324), (("q", 0), 3): Fraction(-16, 324),
              (("q", 0), 1, ("q", 2), 1): Fraction(-60, 324),
              (("q", 1), 2): Fraction(-45, 324), (("q", 4), 1): Fraction(-12, 324)}
    del want6
    ok6 = len(got6) == len(want6n) and all(got6[k][0] == (want6n[k], 0) and got6[k][1] == (0, 0) for k in want6n)
    # -d_9 = (36p^3 + 16 p q^3 + 60 p q q_xx + 45 p q_x^2 + 12 p q_xxxx + 80 p_x q q_x + 28 p_x q_xxx + 36 p_xx q^2
    #         + 52 p_xx q_xx + 48 p_xxx q_x + 24 p_xxxx q + 4 p_xxxxxx)/162, and c_9 = i^9 d_9 = i d_9
    want9 = {(("p", 0), 3): 36, (("p", 0), 1, ("q", 0), 3): 16, (("p", 0), 1, ("q", 0), 1, ("q", 2), 1): 60,
             (("p", 0), 1, ("q", 1), 2): 45, (("p", 0), 1, ("q", 4), 1): 12,
             (("p", 1), 1, ("q", 0), 1, ("q", 1), 1): 80,
             (("p", 1), 1, ("q", 3), 1): 28, (("p", 2), 1, ("q", 0), 2): 36, (("p", 2), 1, ("q", 2), 1): 52,
             (("p", 3), 1, ("q", 1), 1): 48, (("p", 4), 1, ("q", 0), 1): 24, (("p", 6), 1): 4}
    got9 = {key(m): v for m, v in c9.items()}
    ok9 = len(got9) == len(want9) and all(got9[k] == ((0, 0), (Fraction(-want9[k], 162), 0)) for k in want9)
    print(f"A. n = 3: c_6 = -d_6 exactly: {ok6};  c_9 = i d_9 exactly: {ok9}")
    assert ok6 and ok9


# ------------------------------------------------------------------ B
def green_const(lam: complex, a: float, b: float, c: float, e: float) -> complex:
    poly = [-1, 0, a, -b, -c, e - lam]
    roots = np.roots(poly)
    dpoly = np.polyder(np.array([-1, 0, a, -b, -c, e], dtype=complex))
    total = 0j
    for k in roots:
        dk = np.polyval(dpoly, k)
        if abs(k.imag) > 1e-9 * max(1, abs(k)):
            if k.imag > 0:
                total += 1 / dk
        elif dk.real > 0:
            total += 1 / dk
    return 1j * total


def part_b(rho_cache: dict) -> None:
    a, b, c, e = 1.3, 0.7, -0.4, 0.9
    vals = {("a", 0): a, ("b", 0): b, ("c", 0): c, ("e", 0): e}
    vals.update({(s, k): 0.0 for s in "abce" for k in range(1, 20)})
    cs = [evaluate(cm, vals) for cm in rho_cache["c"]]
    rhos = [evaluate(r, vals) for r in rho_cache["rho"]]
    m_max = len(cs) - 1
    # the expansion of G_H on the closed upper half plane
    worst = 0.0
    for rad in (3e3, 3e4):
        for t in np.linspace(0, np.pi, 7):
            lam = rad * np.exp(1j * t)
            if abs(lam.imag) < 1e-9 * rad:
                lam = complex(lam.real, 0)
            exact = green_const(lam, a, b, c, e)
            z = -1j * lam
            zeta = z ** (1 / N5)
            series = -1j * sum((zeta * np.exp(2j * np.pi * s / N5)) ** (-(N5 - 1))
                               * sum(rhos[m] * (zeta * np.exp(2j * np.pi * s / N5)) ** (-m) for m in range(m_max + 1))
                               for s in orv.stable_indices(N5))
            worst = max(worst, abs(exact - series) / abs(exact) * abs(zeta) ** (m_max + 1))
    print(f"B. n = 5, constant coefficients: |G_H - series| / |G_H| times |zeta|^{m_max + 1} at most {worst:.2f}"
          f" on |lam| = 3e3, 3e4, arg lam in [0, pi] (both ends real)")
    assert worst < 50
    # the integrals
    crit = np.roots(np.polyder(np.array([-1, 0, a, -b, -c, e])))
    cvals = sorted(float(np.polyval([-1, 0, a, -b, -c, e], k.real)) for k in crit if abs(k.imag) < 1e-12)

    def integrand(lam: float, j: int) -> float:
        g = green_const(complex(lam, 0), a, b, c, e)
        return lam**j * (np.angle(g) / np.pi - xi0(lam, N5))

    for j, rads in ((0, (1e3, 1e4)), (1, (1e3, 1e4))):
        for rad in rads:
            pts = [-rad] + [v for v in cvals if -rad < v < rad] + [0.0] + [rad]
            pts = sorted(set(pts))
            total = 0.0
            for lo, hi in pairwise(pts):
                # integrate in s = sign(lam) |lam|^(1/5) to resolve the tails
                total += quad(lambda u, j=j: integrand(u, j), lo, hi, limit=400, epsabs=1e-12, epsrel=1e-12)[0]
            pred, const = k_terms(cs, N5, j, rad)
            print(f"   j = {j}, R = {rad:.0e}: integral {total:.10f}, prediction {pred + const:.10f}"
                  f" (limit -Re(i^(j+1) c_{N5 * (j + 1)}) = {const:.10f}), difference {total - pred - const:+.1e}")
            tol = 1e-6 if j == 0 else 1e-3
            assert abs(total - pred - const) < tol * max(1, abs(const))
    # the first formula in closed form: -(4/5) e + (2/5) b_xx + ((1 + sqrt5)/25) a b
    closed = -0.8 * e + (1 + math.sqrt(5)) / 25 * a * b
    _, const0 = k_terms(cs, N5, 0, 1.0)
    print(f"   j = 0 limit {const0:.12f} = -(4/5) e + ((1 + sqrt5)/25) a b = {closed:.12f}")
    assert abs(const0 - closed) < 1e-12


# ------------------------------------------------------------------ C
_C: dict = {}  # the periodic operator of part C, built once in each process
C_X0 = 0.3


def _c_setup() -> None:
    from check_odd_order import Operator, trig

    a = trig(0.4, [(0.6, 1, "cos")])
    b = trig(0.5, [(0.8, 1, "sin"), (0.3, 2, "cos")])
    cc = trig(-0.3, [(0.5, 1, "sin")])
    e = trig(0.2, [(0.7, 1, "cos")])

    def coeff(j: int, r: int):
        if j == 3:
            return lambda x: 1j * a(r)(x)
        if j == 2:
            return lambda x: 1.5j * a(r + 1)(x) + b(r)(x)
        if j == 1:
            return lambda x: 1.5j * a(r + 2)(x) + b(r + 1)(x) + 1j * cc(r)(x)
        if j == 0:
            return lambda x: 0.5j * a(r + 3)(x) + 0.5j * cc(r + 1)(x) + e(r)(x)
        return lambda x: 0j

    _C["op"] = Operator(5, coeff)
    _C["fns"] = {"a": a, "b": b, "c": cc, "e": e}


def _c_xi_low(lam: float) -> float:
    """xi from the monodromy matrix at lam + i eps."""
    lamc = complex(lam, 1e-9 * max(1.0, abs(lam)))
    ev, er, _ = _C["op"].floquet(lamc, C_X0)
    inside = np.abs(ev) < 1
    assert inside.sum() == 2, np.abs(ev)
    pmat = er[:, inside] @ np.linalg.inv(er)[inside, :]
    return float(np.angle(-1j * pmat[0, N5 - 1]) / np.pi)


def _c_subspace(lam: float, start: float, end: float, take: str) -> np.ndarray:
    """Orthonormal basis at `end` of the 2 most decaying (take = "stable", integrated backwards) or the 3 other
    directions."""
    op = _C["op"]
    ev, evec = np.linalg.eig(op.companion(start, lam + 0j))
    order = np.argsort(ev.real)
    cols = evec[:, order[:2]] if take == "stable" else evec[:, order[2:]]
    zeta = abs(lam) ** 0.2
    nseg = max(4, int(abs(end - start) * zeta / 4) + 1)
    y = np.linalg.qr(cols)[0]
    if op.equation is not None:
        return jt.flow(op.equation, lam, y, np.linspace(start, end, nseg + 1), rtol=1e-13)[0]
    for lo, hi in pairwise(np.linspace(start, end, nseg + 1)):
        kk = y.shape[1]

        def rhs(x, v, kk=kk):
            return (op.companion(x, lam + 0j) @ v.reshape(N5, kk)).ravel()

        sol = solve_ivp(rhs, (lo, hi), y.ravel(), rtol=1e-13, atol=1e-15, method="DOP853")
        y = np.linalg.qr(sol.y[:, -1].reshape(N5, kk))[0]
    return y


def _c_xi_high(lam: float) -> float:
    """xi from the projector onto K^ss along K^u + K^c (Theorem VII.2.2(iv), k = 2 even)."""
    length = 110 / abs(lam) ** 0.2
    ws = _c_subspace(lam, C_X0 + length, C_X0, "stable")
    wu = _c_subspace(lam, C_X0 - length, C_X0, "rest")
    pmat = ws @ np.linalg.inv(np.hstack([ws, wu]))[:2, :]
    return float(np.angle(-1j * pmat[0, N5 - 1]) / np.pi)


def part_c(rho_cache: dict) -> None:
    _c_setup()
    x0 = C_X0
    vals = {(s, k): float(f(k)(x0)) for s, f in _C["fns"].items() for k in range(20)}
    cs = [evaluate(cm, vals) for cm in rho_cache["c"]]

    # |lam| <= r0: monodromy matrix
    r0, r1 = 3000.0, 1e7
    u = np.linspace(-np.arcsinh(r0 / 2), np.arcsinh(r0 / 2), 12001)
    lams = 2 * np.sinh(u)
    vals_xi = pmap(_c_xi_low, lams, initializer=_c_setup) - np.array([xi0(v, N5) for v in lams])
    w = 2 * np.cosh(u) * (u[1] - u[0])
    w[0] /= 2
    w[-1] /= 2
    low = float(np.sum(w * vals_xi))

    # r0 < |lam| < r1: the projector
    sgrid = np.linspace(np.log(r0), np.log(r1), 601)
    lam_hi = np.exp(sgrid)
    both = pmap(_c_xi_high, np.concatenate([lam_hi, -lam_hi]), initializer=_c_setup)
    xs = {1: both[: len(lam_hi)] - np.array([xi0(v, N5) for v in lam_hi]),
          -1: both[len(lam_hi):] - np.array([xi0(-v, N5) for v in lam_hi])}
    # the two methods for xi agree where both are used
    for v in (r0, -r0):
        print(f"   xi at {v:+.0f}: monodromy {_c_xi_low(v):.10f}, projector {_c_xi_high(v):.10f}")
    pred, const = k_terms(cs, N5, 0, r1)

    def total_with(m_max: int) -> tuple[float, float]:
        """Integral over |lam| < r1, subtracting the expansion to order m_max on r0 < |lam| < r1."""
        remainder, exact = 0.0, 0.0
        for sign in (1, -1):
            zeta = lam_hi**0.2 * np.exp(-1j * sign * np.pi / 10)
            tau = sum((cs[m] * zeta ** (-m)).imag for m in range(1, m_max + 1)) / np.pi
            remainder += float(np.trapezoid((xs[sign] - tau) * lam_hi, sgrid))
            for m in range(1, m_max + 1):
                beta = 1 - m / 5
                coef = (cs[m] * np.exp(1j * sign * np.pi * m / 10)).imag / np.pi
                exact += coef * ((r1**beta - r0**beta) / beta if abs(beta) > 1e-12 else np.log(r1 / r0))
        return low + remainder + exact, remainder

    bxx = vals[("b", 2)]
    print(f"C. n = 5, periodic coefficients at x = {x0}, R = {r1:.0e}: prediction {pred + const:.6f}, limit {const:.6f}"
          f" (of which (2/5) b_xx = {0.4 * bxx:.4f}); |lam| < {r0:.0f} gives {low:.6f}")
    results = {}
    for m_max in (5, 6, 7, 8, 10, 14):
        total, remainder = total_with(m_max)
        results[m_max] = total
        print(f"   expansion subtracted to m = {m_max:2d}: integral {total:.6f} (remainder {remainder:+.3e}),"
              f" difference {total - pred - const:+.1e}")
    # at |lam| = r0 the series is far outside its useful range (each derivative brings 2 pi or 4 pi),
    # so subtract few terms
    assert abs(results[5] - pred - const) < 1e-4


def main() -> None:
    part_a()
    rho = orv.series_r(5, orv.h_symmetric5(), 14)
    cache = {"rho": rho, "c": orv.log_coefficients(5, rho)}
    part_b(cache)
    part_c(cache)
    print("ALL PASS")


if __name__ == "__main__":
    main()

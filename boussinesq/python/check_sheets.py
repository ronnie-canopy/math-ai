"""The diagonal Green's function on the three sheets of the curve,
and xi at the ends of the bands of multiplicity three.

Paper 2, Proposition 5.9. Setting of Propositions 5.4 and 5.6: Q is formally symmetric, [Q, H] = 0, and on ker(H - lam)
it acts on the jets (u, u', u'') at x by the matrix J(x, lam). For a point P = (lam, eta) of the curve
F(lam, eta) = det(eta - J) = 0 let Pi_P be the eigenprojection of J and
    GG(P, x) = i [Pi_P(x)]_13 = i N / F_eta,      N = [adj(eta - J)]_13 = J_13 eta + J_12 J_23 - J_13 J_22.
Statements tested here:
 (i)   G_H(x, x, lam) = GG(P_-(lam), x) for Im lam > 0, where P_- is the sheet of the Weyl solution psi_-;
       the three values over one lam add up to zero; GG(tau P) = -conj(GG(P)) for tau(lam, eta) = (conj lam, conj eta);
       GG(P) = i psi_P(x) conj(psi_tauP(x)) / B(psi_P, psi_tauP).
 (ii)  GG^3 + e_2 GG - e_3 = 0 with e_2, e_3 rational in lam, and e_3 = (i/27) M(lam, x) / E(lam): E is the monic
       discriminant of the curve, M is monic of degree deg E - 2 with real coefficients, and
           sum_l beta_l^n - sum_j mu_j(x)^n = 3 n d_{3n}(x),   n = 1, 2, 3,
       for the roots beta_l of E and mu_j of M (d_3 = -(2/3) p, d_6 and d_9 as in Theorem 4.6). M(mu) = 0 if and only if
       an eigenfunction of Q in ker(H - mu) or in ker(H - conj mu) vanishes at x.
 (iii) for real lam: on S_3 the three values are i (positive), -i (positive), -i (positive); on S_1 they are
       G, -conj(G), -2 i Im G with G = G_H(x, x, lam + i0),
       and s = sin^2(pi xi) solves 4 s e_2^3 + (4 s - 1)^3 e_3^2 = 0.
 (iv)  at an end point e of an interval of S_3: xi -> 1 as lam decreases to e from an interval of S_1 on the right,
       xi -> 0 as lam increases to e from an interval of S_1 on the left, with a difference of order |lam - e|^(1/2).
       The same for periodic coefficients with no commuting operator (monodromy matrix in place of J).

Part A is exact (sympy). Parts B and C are numerical, on the two examples of check_commuting.py (genus 4 and genus 1)
and, for (iv), on the periodic potential of check_periodic_resolution.py, which has no curve (part D).

Part E tests Proposition 5.10 on that periodic potential: the same statements with the monodromy matrix M_x(lam) on the
jets at x in place of J, the multiplier rho in place of eta, and tau(lam, rho) = (conj lam, 1 / conj rho):
 - the three values i [Pi_k]_13 add up to zero, GG(tau P) = -conj GG(P),
   GG(P) = i psi_P conj(psi_tauP) / B(psi_P, psi_tauP),
   and G_H(x, x, lam) is the value on the sheet of the multiplier outside the unit circle (G_H computed without
   Floquet theory, from the dominant solutions);
 - e_3 = i NN / DD with DD the discriminant of det(rho - M) and NN = prod_k N(rho_k) = det(M_13 M + M_12 M_23 - M_13
   M_22); DD and NN are real on the real axis; DD < 0 exactly where three multipliers have modulus one;
 - for real lam the values of part (iii) above, with "multiplier outside, inside, on the unit circle" for S_1;
 - at a zero mu of NN (found by the secant method) a Floquet solution at mu or at conj(mu) vanishes at x.

Run from inside python: python check_sheets.py
"""

import itertools
import time
from dataclasses import dataclass

import numpy as np
import sympy as sp
from check_boundary_xi import (
    Potential,
    green_dominant,
    green_monodromy,
    lagrange_form,
    rhs,
)
from check_center import monodromy
from check_commuting import (
    EX1,
    EX2,
    G2,
    G3,
    Example,
    d,
    eta,
    exact_part,
    g2,
    g3,
    lam,
    red,
    w,
    wp,
)
from check_periodic_resolution import bounded_floquet, potential
from check_spectral_resolution import EPS, Numerics
from scipy.integrate import solve_ivp

X0: float = 0.37
gs = sp.Symbol("gs")


@dataclass(frozen=True)
class Exact:
    disc: sp.Poly  # discriminant of the curve in eta, a polynomial in lam
    big_e: list[sp.Expr]  # coefficients of the monic E, highest first
    big_m: list[sp.Expr]  # coefficients of the monic M, highest first; they depend on w, wp
    e2: sp.Expr
    e3: sp.Expr


def derivatives(f: sp.Expr, n: int) -> list[sp.Expr]:
    out = [f]
    for _ in range(n):
        out.append(d(out[-1]))
    return out


def trace_coefficients(q1: sp.Expr, p: sp.Expr) -> dict[int, sp.Expr]:
    """d_3, d_6, d_9 of Corollary 4.3(iv), Theorem 4.6 and Lemma 6.1."""
    q = derivatives(f=q1, n=4)
    pp = derivatives(f=p, n=6)
    d6 = (108 * pp[0] ** 2 + 16 * q[0] ** 3 + 60 * q[0] * q[2] + 45 * q[1] ** 2 + 12 * q[4]) / 324
    d9 = -(36 * pp[0] ** 3 + 16 * pp[0] * q[0] ** 3 + 60 * pp[0] * q[0] * q[2] + 45 * pp[0] * q[1] ** 2
           + 12 * pp[0] * q[4] + 80 * pp[1] * q[0] * q[1] + 28 * pp[1] * q[3] + 36 * pp[2] * q[0] ** 2
           + 52 * pp[2] * q[2] + 48 * pp[3] * q[1] + 24 * pp[4] * q[0] + 4 * pp[6]) / 162
    return {1: -sp.Rational(2, 3) * pp[0], 2: d6, 3: d9}


def power_sums(coeffs: list[sp.Expr]) -> dict[int, sp.Expr]:
    """Sums of the first three powers of the roots of a monic polynomial (Newton's identities)."""
    a1, a2, a3 = (list(coeffs[1:4]) + [sp.Integer(0)] * 3)[:3]
    return {1: -a1, 2: a1**2 - 2 * a2, 3: -(a1**3) + 3 * a1 * a2 - 3 * a3}


def part_a(ex: Example, jm: sp.Matrix, char: sp.Expr) -> Exact:
    start = time.time()
    factors = sp.factor_list(char)[1]
    assert len(factors) == 1 and factors[0][1] == 1, "the curve is irreducible"
    num = red(jm[0, 2] * eta + jm[0, 1] * jm[1, 2] - jm[0, 2] * jm[1, 1])
    assert red(num - (eta * sp.eye(3) - jm).adjugate()[0, 2]) == 0, "N is the (1,3) entry of adj(eta - J)"
    # the three values of g = N / F_eta are the roots of the resultant in gs; GG = i g
    res = sp.Poly(red(sp.resultant(char, gs * sp.diff(char, eta) - num, eta)), gs)
    c3, c2, c1, c0 = (red(c) for c in res.all_coeffs())
    disc_expr = sp.expand(sp.discriminant(char, eta))
    assert red(c3 + disc_expr) == 0, "leading coefficient = -discriminant"
    assert c2 == 0, "the three values add up to zero"
    disc = sp.Poly(disc_expr, lam)
    norm = sp.Poly(-c0, lam)  # the product of N over the three sheets
    lead = disc.LC()
    big_e = [sp.cancel(c / lead) for c in disc.all_coeffs()]
    big_m = [red(sp.cancel(27 * c / lead)) for c in norm.all_coeffs()]
    assert big_m[0] == 1 and len(big_m) == len(big_e) - 2, "M is monic of degree deg E - 2"
    assert all(sp.im(c) == 0 for c in big_m) and all(sp.im(c) == 0 for c in big_e), "real coefficients"
    target = trace_coefficients(q1=ex.q1, p=ex.p)
    sums_e, sums_m = power_sums(coeffs=big_e), power_sums(coeffs=big_m)
    for n in (1, 2, 3):
        assert red(sums_e[n] - sums_m[n] - 3 * n * target[n]) == 0, f"power sums, n = {n}"
    print(f"   A. exact: irreducible; no term in GG^2; deg E = {len(big_e) - 1}, deg M = {len(big_m) - 1}, M monic and real;")
    print(f"      sum beta_l^n - sum mu_j^n = 3 n d_3n for n = 1, 2, 3: identities in W, W'   ({time.time() - start:.0f} s)")
    print(f"      sum of the mu_j = {sp.factor(sums_m[1])}")
    return Exact(disc=disc, big_e=big_e, big_m=big_m, e2=-c1 / c3, e3=sp.I * c0 / c3)


def sheets(num: Numerics, lam0: complex, x0: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """The eigenvalues eta_k of J(x0, lam0), the jets of the eigenfunctions, and the three values i [Pi_k]_13."""
    etas, vecs = np.linalg.eig(num.jet_fn(*num.state(x0=x0), lam0))
    inv = np.linalg.inv(vecs)
    return etas, vecs, 1j * vecs[0, :] * inv[:, 2]


def match(v: np.ndarray, vecs: np.ndarray) -> int:
    """The column of vecs closest in direction to v."""
    cos = [abs(np.vdot(v, vecs[:, k])) / (np.linalg.norm(v) * np.linalg.norm(vecs[:, k])) for k in range(3)]
    assert max(cos) > 1 - 1e-6, cos
    return int(np.argmax(cos))


def weyl_sheet(num: Numerics, lam0: complex, x0: float, vecs: np.ndarray) -> int:
    """The sheet of psi_-: the Floquet solution with the largest multiplier."""
    ev, er = num.floquet(lam0=lam0, x0=x0)
    return match(v=er[:, int(np.argmax(np.abs(ev)))], vecs=vecs)


def part_b(num: Numerics, ex: Example, exact: Exact) -> None:
    subs = {g2: G2, g3: G3, **ex.params}
    w0, w1 = num.state(x0=X0)
    e2_fn = sp.lambdify((w, wp, lam), exact.e2.subs(subs), "numpy")
    e3_fn = sp.lambdify((w, wp, lam), exact.e3.subs(subs), "numpy")
    bm = num.bmat(x0=X0)

    worst = {"green": 0.0, "tau": 0.0, "form": 0.0, "cubic": 0.0}
    for lam0 in (0.4 + 0.3j, -2.5 + 0.2j, 7 + 1j, -30 + 2j):
        etas, vecs, vals = sheets(num=num, lam0=lam0, x0=X0)
        etas_c, vecs_c, vals_c = sheets(num=num, lam0=np.conj(lam0), x0=X0)
        green = num.kernel(lam0=lam0, x=X0, xp=X0)
        k_minus = weyl_sheet(num=num, lam0=lam0, x0=X0, vecs=vecs)
        worst["green"] = max(worst["green"], abs(vals[k_minus] - green) / abs(green))
        for k in range(3):
            j = int(np.argmin(np.abs(etas_c - np.conj(etas[k]))))
            worst["tau"] = max(worst["tau"], abs(vals_c[j] + np.conj(vals[k])) / abs(vals[k]))
            b = np.conj(vecs_c[:, j]) @ bm @ vecs[:, k]
            formula = 1j * vecs[0, k] * np.conj(vecs_c[0, j]) / b
            worst["form"] = max(worst["form"], abs(formula - vals[k]) / abs(vals[k]))
        e2 = vals[0] * vals[1] + vals[0] * vals[2] + vals[1] * vals[2]
        e3 = vals[0] * vals[1] * vals[2]
        worst["cubic"] = max(worst["cubic"], abs(e2 - e2_fn(w0, w1, lam0)) / abs(e2),
                             abs(e3 - e3_fn(w0, w1, lam0)) / abs(e3),
                             abs(vals.sum()) / np.abs(vals).max())
    print(f"   B1. four lam with Im lam > 0: G_H against the value on the sheet of psi_-: {worst['green']:.1e};"
          f" GG(tau P) = -conj GG(P): {worst['tau']:.1e};")
    print(f"       the formula with B: {worst['form']:.1e}; e_2, e_3 and the sum against part A: {worst['cubic']:.1e}")
    assert worst["green"] < 1e-7 and max(worst["tau"], worst["form"], worst["cubic"]) < 1e-9, worst

    edges = num.edges
    inner = [a + t * (b - a) for a, b in itertools.pairwise(edges) for t in (0.3, 0.7)]
    outer = [edges[0] - 3.0, edges[-1] + 3.0, 3 * edges[0] - 10, 3 * edges[-1] + 10]
    worst3, worst1, worst_s, n1, n3 = 0.0, 0.0, 0.0, 0, 0
    for lam0 in sorted(inner + outer):
        etas, _, vals = sheets(num=num, lam0=lam0, x0=X0)
        green = num.kernel(lam0=complex(lam0, EPS), x=X0, xp=X0)
        if bool(np.all(np.abs(etas.imag) < 1e-9)):
            n3 += 1
            assert int(np.sum(vals.imag > 0)) == 1 and int(np.sum(vals.imag < 0)) == 2, (lam0, vals)
            pos = int(np.argmax(vals.imag))
            worst3 = max(worst3, float(np.abs(vals.real).max() / np.abs(vals).min()),
                         abs(vals[pos] - green) / abs(green))
            continue
        n1 += 1
        expected = [green, -np.conj(green), -2j * green.imag]
        best = min(max(abs(vals[perm[k]] - expected[k]) for k in range(3)) for perm in itertools.permutations(range(3)))
        worst1 = max(worst1, best / abs(green))
        s = float(np.sin(np.angle(green)) ** 2)
        t1, t2 = 4 * s * e2_fn(w0, w1, lam0) ** 3, (4 * s - 1) ** 3 * e3_fn(w0, w1, lam0) ** 2
        worst_s = max(worst_s, abs(t1 + t2) / (abs(t1) + abs(t2)))
    print(f"   B2. real lam: {n3} points of S_3, the values are i (+), -i (+), -i (+), and G_H is the first: {worst3:.1e};")
    print(f"       {n1} points of S_1, the values are G, -conj G, -2 i Im G: {worst1:.1e}; the equation for sin^2(pi xi): {worst_s:.1e}")
    assert n1 >= 4 and n3 >= 2 and max(worst3, worst1, worst_s) < 1e-5

    coeffs = np.array(sp.lambdify((w, wp), [c.subs(subs) for c in exact.big_m], "numpy")(w0, w1), dtype=complex)
    roots = np.roots(coeffs)
    worst_zero, n_real = 0.0, 0
    for mu in roots:
        n_real += int(abs(mu.imag) < 1e-8 * (1 + abs(mu)))
        first = []
        for point in (mu, np.conj(mu)):
            _, vecs, _ = sheets(num=num, lam0=point, x0=X0)
            first += [abs(vecs[0, k]) / np.linalg.norm(vecs[:, k]) for k in range(3)]
        worst_zero = max(worst_zero, min(first))
        assert min(np.abs(roots - np.conj(mu))) < 1e-6 * (1 + abs(mu)), "the roots are real or in conjugate pairs"
    shown = ", ".join(f"{r:.4f}" for r in sorted(roots, key=lambda r: (r.real, r.imag)))
    print(f"   B3. the {len(roots)} roots of M at x = {X0} ({n_real} real): {shown}")
    print(f"       at each, an eigenfunction of Q at mu or at conj(mu) vanishes at x: first component / norm <= {worst_zero:.1e}")
    assert worst_zero < 1e-6


def report_edge(label: str, dev: list[float], deltas: tuple[float, ...]) -> None:
    ratios = [dev[i + 1] / dev[i] for i in range(len(dev) - 1)]
    expected = [float(np.sqrt(deltas[i + 1] / deltas[i])) for i in range(len(dev) - 1)]
    print(f"      {label}: " + ", ".join(f"{v:.2e}" for v in dev) + "   ratios "
          + ", ".join(f"{r:.3f}" for r in ratios))
    assert dev[-1] < 0.05 and all(abs(r / e - 1) < 0.25 for r, e in zip(ratios, expected, strict=True)), (label, dev)


def part_c(num: Numerics) -> None:
    deltas = (1e-2, 1e-4, 1e-6)
    print(f"   C. xi near the ends of S_3, at distances {deltas} on the side of S_1 (ratios near 0.1 = square root law)")
    cubic = num.cubic
    for e in num.edges:
        h = 1e-3 * (1 + abs(e))
        left3 = bool(np.all(np.abs(np.roots(cubic(e - h)).imag) < 1e-9))
        right3 = bool(np.all(np.abs(np.roots(cubic(e + h)).imag) < 1e-9))
        assert left3 != right3, f"the real root {e} of the discriminant is not an end point of S_3"
        dev = []
        for delta in deltas:
            lam0 = e + delta if left3 else e - delta
            _, vecs, vals = sheets(num=num, lam0=lam0, x0=X0)
            green = vals[weyl_sheet(num=num, lam0=lam0, x0=X0, vecs=vecs)]
            xi = float(np.angle(green) / np.pi)
            assert 0 < xi < 1, (lam0, xi)
            dev.append(1 - xi if left3 else xi)
        report_edge(label=f"e = {e:9.5f}, S_3 on the {'left: 1 - xi' if left3 else 'right:    xi'}", dev=dev,
                    deltas=deltas)


def count_three(lam0: float, pot: Potential) -> bool:
    return len(bounded_floquet(lam=lam0, x0=0.0, pot=pot)) == 3


def bisect_edge(inside: float, outside: float, pot: Potential) -> float:
    """The end point of the spectrum of multiplicity three between a point inside it and a point outside."""
    assert count_three(lam0=inside, pot=pot) and not count_three(lam0=outside, pot=pot)
    while abs(inside - outside) > 1e-11:
        mid = 0.5 * (inside + outside)
        if count_three(lam0=mid, pot=pot):
            inside = mid
        else:
            outside = mid
    return 0.5 * (inside + outside)


def part_d() -> None:
    pot = potential()
    deltas = (1e-2, 1e-4, 1e-6)
    low = bisect_edge(inside=-3.5, outside=-4.5, pot=pot)
    high = bisect_edge(inside=2.0, outside=3.0, pot=pot)
    print("\n== periodic coefficients with no curve: q_1 = 40 cos 2 pi x + 10 sin 4 pi x, p = 10 sin 2 pi x + 1/2, x = 0.3")
    print(f"   spectrum of multiplicity three: [{low:.8f}, {high:.8f}]")
    for e, left3 in ((low, False), (high, True)):
        dev = []
        for delta in deltas:
            lam0 = e + delta if left3 else e - delta
            xi = float(np.angle(green_monodromy(lam=complex(lam0, 0.0), x0=0.3, pot=pot)) / np.pi)
            assert 0 < xi < 1, (lam0, xi)
            dev.append(1 - xi if left3 else xi)
        report_edge(label=f"e = {e:9.5f}, S_3 on the {'left: 1 - xi' if left3 else 'right:    xi'}", dev=dev,
                    deltas=deltas)


def periodic_sheets(lam0: complex, x0: float, pot: Potential) -> tuple[np.ndarray, np.ndarray, np.ndarray, complex,
                                                                       complex]:
    """For the monodromy matrix M_x0(lam0): the multipliers rho_k (decreasing modulus), the Floquet jets at x0, the
    three values i [Pi_k]_13, the discriminant of det(rho - M), and the product of N(rho_k) = [adj(rho_k - M)]_13."""
    ev, er = monodromy(lam=lam0, x0=x0, pot=pot)
    inv = np.linalg.inv(er)
    m = er @ np.diag(ev) @ inv
    vals = 1j * er[0, :] * inv[:, 2]
    disc = complex(np.prod([(ev[j] - ev[k]) ** 2 for j, k in itertools.combinations(range(3), 2)]))
    n_k = m[0, 2] * ev + m[0, 1] * m[1, 2] - m[0, 2] * m[1, 1]
    for k in range(3):
        slope = np.prod([ev[k] - ev[j] for j in range(3) if j != k])
        assert abs(vals[k] - 1j * n_k[k] / slope) < 1e-7 * abs(vals[k]), "i [Pi]_13 = i N / (d/d rho) det(rho - M)"
    return ev, er, vals, disc, complex(np.prod(n_k))


def norm_product(lam0: complex, x0: float, pot: Potential) -> complex:
    """NN(lam0, x0) = prod_k N(x0; lam0, rho_k) = det(M_13 M + M_12 M_23 - M_13 M_22), without the multipliers."""
    s = solve_ivp(rhs, (x0, x0 + 1.0), np.eye(3, dtype=complex).ravel(), args=(-1j * lam0, pot), rtol=1e-12, atol=1e-13,
                  method="DOP853")
    m = s.y[:, -1].reshape(3, 3)
    return complex(np.linalg.det(m[0, 2] * m + (m[0, 1] * m[1, 2] - m[0, 2] * m[1, 1]) * np.eye(3)))


def secant_root(start: complex, x0: float, pot: Potential) -> complex | None:
    """A zero of the entire function lam -> NN(lam, x0) near start, by the secant method."""
    a, b = start, start + 0.05
    fa = norm_product(lam0=a, x0=x0, pot=pot)
    fb = norm_product(lam0=b, x0=x0, pot=pot)
    for _ in range(60):
        if fb == fa:
            return None
        a, fa, b = b, fb, b - fb * (b - a) / (fb - fa)
        if abs(b) > 200:
            return None
        fb = norm_product(lam0=b, x0=x0, pot=pot)
        if abs(b - a) < 1e-10 * (1 + abs(b)):
            return b
    return None


def part_e() -> None:
    pot = potential()
    x0 = 0.3
    print("\n== the same periodic coefficients, Proposition 5.10: the three sheets of the curve of multipliers, x = 0.3")
    worst = {"green": 0.0, "tau": 0.0, "form": 0.0, "sum": 0.0, "e3": 0.0}
    # green_dominant integrates over a fixed length, so Im lam must not be small where |lam| is small
    for lam0 in (20 + 5j, -15 + 4j, 2 + 3j, 60 + 1j, -1 + 2j):
        ev, er, vals, disc, norm = periodic_sheets(lam0=lam0, x0=x0, pot=pot)
        ev_c, er_c, vals_c, disc_c, norm_c = periodic_sheets(lam0=np.conj(lam0), x0=x0, pot=pot)
        assert abs(ev[0]) > 1 > abs(ev[1]), "exactly one multiplier outside the unit circle"
        green = green_dominant(lam=lam0, x0=x0, pot=pot)
        worst["green"] = max(worst["green"], abs(vals[0] - green) / abs(green))
        for k in range(3):
            j = int(np.argmin(np.abs(ev_c - 1 / np.conj(ev[k]))))
            assert abs(ev_c[j] - 1 / np.conj(ev[k])) < 1e-7 * abs(ev_c[j]), "1 / conj(rho) is a multiplier at conj(lam)"
            worst["tau"] = max(worst["tau"], abs(vals_c[j] + np.conj(vals[k])) / abs(vals[k]))
            b = lagrange_form(u=er[:, k], v=er_c[:, j], x0=x0, pot=pot)
            worst["form"] = max(worst["form"], abs(1j * er[0, k] * np.conj(er_c[0, j]) / b - vals[k]) / abs(vals[k]))
        worst["sum"] = max(worst["sum"], abs(vals.sum()) / np.abs(vals).max())
        e3 = vals[0] * vals[1] * vals[2]
        worst["e3"] = max(worst["e3"], abs(e3 - 1j * norm / disc) / abs(e3), abs(disc_c - np.conj(disc)) / abs(disc),
                          abs(norm_c - np.conj(norm)) / abs(norm))
    print(f"   E1. five lam with Im lam > 0: G_H from the dominant solutions against the sheet of the largest multiplier:"
          f" {worst['green']:.1e};")
    print(f"       GG(tau P) = -conj GG(P): {worst['tau']:.1e}; the formula with B: {worst['form']:.1e}; the sum: {worst['sum']:.1e};")
    print(f"       e_3 = i NN / DD, DD(conj lam) = conj DD(lam), NN(conj lam) = conj NN(lam): {worst['e3']:.1e}")
    assert worst["green"] < 1e-6 and max(worst["tau"], worst["form"], worst["sum"], worst["e3"]) < 1e-7, worst

    worst3, worst1, worst_d, n3, n1 = 0.0, 0.0, 0.0, 0, 0
    for lam0 in (-38.0, -20.0, -9.0, -5.0, -3.0, -1.5, 0.0, 1.0, 2.0, 3.5, 8.0, 20.0, 38.0):
        ev, er, vals, disc, _ = periodic_sheets(lam0=lam0, x0=x0, pot=pot)
        green = green_monodromy(lam=complex(lam0, EPS), x0=x0, pot=pot)
        unit = np.abs(np.abs(ev) - 1) < 1e-7
        worst_d = max(worst_d, abs(disc.imag) / abs(disc))
        if bool(np.all(unit)):
            n3 += 1
            assert disc.real < 0, "the discriminant is negative on the spectrum of multiplicity three"
            assert int(np.sum(vals.imag > 0)) == 1 and int(np.sum(vals.imag < 0)) == 2, (lam0, vals)
            pos = int(np.argmax(vals.imag))
            direct = [1j * abs(er[0, k]) ** 2 / lagrange_form(u=er[:, k], v=er[:, k], x0=x0, pot=pot) for k in range(3)]
            worst3 = max(worst3, float(np.abs(vals.real).max() / np.abs(vals).min()),
                         abs(vals[pos] - green) / abs(green),
                         max(abs(direct[k] - vals[k]) / abs(vals[k]) for k in range(3)))
            continue
        n1 += 1
        assert int(np.sum(
            unit)) == 1 and disc.real > 0, "one multiplier of modulus one where the discriminant is positive"
        k_phi = int(np.argmax(unit))
        assert k_phi == 1, "the multipliers are sorted by modulus"
        direct_phi = 1j * abs(er[0, 1]) ** 2 / lagrange_form(u=er[:, 1], v=er[:, 1], x0=x0, pot=pot)
        expected = [green, -2j * green.imag, -np.conj(green)]  # sheets of psi (outside), phi, chi (inside)
        worst1 = max(worst1, max(abs(vals[k] - expected[k]) for k in range(3)) / abs(green),
                     abs(direct_phi - vals[1]) / abs(vals[1]))
    print(f"   E2. real lam: the discriminant is real ({worst_d:.1e}), negative at the {n3} points with three multipliers of modulus")
    print(f"       one, positive at the {n1} points with one; values i |psi_k|^2 / B(psi_k, psi_k), one in i (0, inf) = G_H: {worst3:.1e};")
    print(f"       with one: G on the sheet of the multiplier outside the circle, -conj G inside, -2 i Im G on it: {worst1:.1e}")
    assert n3 >= 4 and n1 >= 6 and max(worst3, worst1) < 1e-5 and worst_d < 1e-6

    roots: list[complex] = []
    for start in (5 + 5j, -5 + 10j, 20j, 10 + 30j, -20 + 20j, 3j, 40 + 10j, -40 + 10j):
        mu = secant_root(start=start, x0=x0, pot=pot)
        if mu is not None and all(abs(mu - r) > 1e-6 and abs(mu - np.conj(r)) > 1e-6 for r in roots):
            roots.append(mu)
    assert roots, "no zero of NN found"
    worst_zero = 0.0
    for mu in roots:
        ev, er = monodromy(lam=mu, x0=x0, pot=pot)
        er_c = monodromy(lam=np.conj(mu), x0=x0, pot=pot)[1]
        gap = min(abs(ev[j] - ev[k]) for j, k in itertools.combinations(range(3), 2))
        first = [abs(e[0, k]) / np.linalg.norm(e[:, k]) for e in (er, er_c) for k in range(3)]
        print(f"   E3. zero of NN at {mu:.5f} (smallest distance of two multipliers {gap:.2e}):"
              f" a Floquet solution at mu or conj(mu) vanishes at x: {min(first):.1e}")
        if gap > 1e-3:
            worst_zero = max(worst_zero, min(first))
    assert worst_zero < 1e-6


def main() -> None:
    for ex in (EX1, EX2):
        print(f"\n== {ex.name}")
        jm, char = exact_part(ex=ex)
        exact = part_a(ex=ex, jm=jm, char=char)
        num = Numerics(ex=ex)
        part_b(num=num, ex=ex, exact=exact)
        part_c(num=num)
    part_d()
    part_e()
    print("\nALL PASS")


if __name__ == "__main__":
    main()

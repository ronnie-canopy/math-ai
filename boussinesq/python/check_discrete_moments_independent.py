"""Claude's independent check of discrete_2_return_moments.tex (Codex, review #89).

The note works with the monic period-three operator (L psi)_i = psi_{i+1} + b_i psi_i + c_i psi_{i-1} + d_i psi_{i-2}
and with continuous-time walks with jumps +1, -1, -2. This script does not use the elimination formulas of the note
(the J series, its quadratic (quad) or the closed forms for u, v, l, d, e, k). It works from first principles:

 A. Bloch identities. For a symbolic cell, det(I - t L(w)) = T - t^3 w - t^2 D / w - t^3 W / w^2 with T cubic,
    D linear in t, W = d0 d1 d2, and the cofactor at site zero is A - k t^2 / w with k = d1 c2.
 B. Proposition 3.1. The return moments (L^r)_{00} of b = (0,1,1), c = (6,6,5), d = (6,3,3) are computed by integer
    matrix powers. The coefficients of t^r in [w^0] (A - k t^2/w) / det(I - t L(w)) are expanded as series, the nine
    equations m_1..m_9 are solved by a lex Groebner basis in the nine invariants, and the solutions are compared with
    the table of the note. Also tested: the two predictions of m_10 differ by 5885/1152 + delta/4; at
    delta = -5885/288 they agree and m_11 differs by 118169/3456.
 C. Proposition 3.1, counts. For each of the four candidate invariant tuples (two rows, two values of delta), the
    nine equations "invariants of (b, c, d) = target" are solved by Newton from 20000 random complex starts and
    polished at 50 digits. Each has 20 distinct nonsingular solutions, all real, 12 with positive off-diagonal
    entries: 40 real operators per moment list. For each positive one, F(12, w) has exactly two positive roots and
    12 is the Perron eigenvalue of L(w) there: 48 walks for each delta. An exact grevlex Groebner
    basis for each tuple gives 20 solutions with multiplicity, so there are no others.
    Trap: b1 and c0 are not separating coordinates for a lex eliminant here, and closed monodromy loops in data
    space found only 12 of the 20.
 D. Theorem 1.1. For random positive rational rates, the nine derivatives of the table are computed from Q^r. The
    unknowns (invariants and B) are found by solving the series equations, not by the note's formulas. The solution is
    unique, and the visible powers (Q^r)_{0,3j} = B^j [t^r] C_j for r <= 9, abs(j) <= 2 agree exactly with Q^r.
    The Jacobian of the nine data in the nine rates has rank 9, and that of the seven observations through order
    three has rank 7.
 E. Proposition 4.1, branches. Numerically, at large z, f = (w a - k)/F_w takes the values -G_0 ~ 1/z on the large
    root and ~ -1/(2z) on the two small roots, where G_0 is computed independently as a Fourier integral.

Run from python. About a minute.
"""

from __future__ import annotations

import random
from fractions import Fraction

import numpy as np
import sympy as sp
from check_discrete_inverse_independent import count_solutions

t, w = sp.symbols("t w")
INV = sp.symbols("u v l alpha beta dd e k W")
u, v, l, alpha, beta, dd, e, k, W = INV


def cell(b, c, d):
    return sp.Matrix([[b[0], 1 + d[0] / w, c[0] / w],
                      [c[1], b[1], 1 + d[1] / w],
                      [w + d[2], c[2], b[2]]])


def part_A() -> dict:
    B, C, D = sp.symbols("b0:3"), sp.symbols("c0:3"), sp.symbols("d0:3")
    M = sp.eye(3) - t * cell(B, C, D)
    det = sp.expand(M.det())
    cof = sp.expand(M[1:, 1:].det())
    # read the invariants off
    Tpart = sum(det.coeff(t, r).coeff(w, 0) * t ** r for r in range(4))
    rest = sp.expand(det - Tpart)
    Dpoly = sp.expand(-sp.expand(rest * w).coeff(w, 0) / t ** 2)
    assert sp.expand(rest + t ** 3 * w + t ** 2 * Dpoly / w + t ** 3 * B[0] ** 0 * D[0] * D[1] * D[2] / w ** 2) == 0
    assert sp.Poly(Dpoly, t).degree() == 1
    Apart = cof.coeff(w, 0)
    assert sp.expand(cof - Apart + t ** 2 * D[1] * C[2] / w) == 0 and sp.Poly(Apart, t).degree() == 2
    inv = {u: Tpart.coeff(t, 1), v: Tpart.coeff(t, 2), l: Tpart.coeff(t, 3), alpha: Apart.coeff(t, 1),
           beta: Apart.coeff(t, 2), dd: Dpoly.coeff(t, 0), e: Dpoly.coeff(t, 1), k: D[1] * C[2],
           W: D[0] * D[1] * D[2]}
    print("A  det(I - tL(w)) = T - t^3 w - t^2 D/w - t^3 W/w^2 and cofactor A - k t^2/w, symbolically")
    return {"syms": (B, C, D), "inv": inv}


def series_C(j: int, order: int) -> list:
    """[t^r] of the w^j Laurent coefficient of (A - k t^2/w)/(T - X), r <= order, generic invariants."""
    T = 1 + u * t + v * t ** 2 + l * t ** 3
    A = 1 + alpha * t + beta * t ** 2
    X = t ** 3 * w + t ** 2 * (dd + e * t) / w + t ** 3 * W / w ** 2
    # 1/T as a truncated series
    invT = sp.series(1 / T, t, 0, order + 1).removeO()

    def trunc(ex):
        return sum(sp.expand(ex).coeff(t, r) * t ** r for r in range(order + 1))
    total, Xn, invTn = 0, 1, invT
    for _ in range(order // 2 + 1):
        total += trunc(Xn * invTn)
        Xn = trunc(Xn * X)
        invTn = trunc(invTn * invT)
    full = sp.expand(trunc((A - k * t ** 2 / w) * total))
    K = 3 * order
    poly = sp.expand(full * w ** K)
    coeffw = poly.coeff(w, K + j)
    return [sp.expand(coeffw).coeff(t, r) for r in range(order + 1)]


def int_moments(b, c, d, n: int, targets=(0,)) -> dict:
    size = 3 * (n + 12)
    o = 3 * (2 * n // 3 + 4)
    L = sp.zeros(size, size)
    for i in range(size):
        r = (i - o) % 3
        if i + 1 < size:
            L[i, i + 1] = 1
        L[i, i] = b[r]
        if i >= 1:
            L[i, i - 1] = c[r]
        if i >= 2:
            L[i, i - 2] = d[r]
    out, P = {j: [] for j in targets}, sp.eye(size)
    for _ in range(n):
        P = P * L
        for j in targets:
            out[j].append(P[o, o + 3 * j])
    return out


def part_B():
    data = [0, 12, 24, 240, 987, 6402, 33396, 195648, 1096770]
    m = int_moments([0, 1, 1], [6, 6, 5], [6, 3, 3], 11)[0]
    assert m[:9] == data, m
    M = series_C(0, 11)
    assert M[0] == 1
    results = {}
    for delta in (sp.Integer(0), sp.Rational(-5885, 288)):
        target = data[:8] + [data[8] + delta]
        eqs = [sp.numer(sp.together(M[r + 1] - target[r])) for r in range(9)]
        G = sp.groebner(eqs, *INV, order="lex")
        sols = sp.solve(G.exprs, INV, dict=True)
        assert len(sols) == 2, sols
        sols.sort(key=lambda s: -s[u])
        rows = [(s[u], s[v], s[l], s[dd], s[e], s[k], s[W] - delta / 3) for s in sols]
        assert rows[0] == (-2, -16, 0, 69, 171, 15, 54)
        assert rows[1] == (sp.Rational(-25, 12), sp.Rational(-95, 6), 1, sp.Rational(76793, 1152),
                           sp.Rational(1931, 12), sp.Rational(8249, 576), sp.Rational(1943, 36))
        assert all(s[alpha] == s[u] and s[beta] == s[v] + 12 for s in sols)
        m10 = [M[10].subs(s) for s in sols]
        m11 = [M[11].subs(s) for s in sols]
        assert m10[1] - m10[0] == sp.Rational(5885, 1152) + delta / 4
        if delta == 0:
            assert m10[0] == m[9]  # the starting example lies in row 1
            assert m11[0] == m[10]
        else:
            assert m11[1] - m11[0] == sp.Rational(118169, 3456)
        results[delta] = sols
    print("B  moments of the example match; nine moments give exactly two invariant tuples equal to the table; "
          "m10 gap 5885/1152 + delta/4; at delta = -5885/288 the m11 gap is 118169/3456")
    return results


def part_C(A: dict, results: dict) -> None:
    """Newton from 20000 random complex starts per target, then polishing at 50 digits.

    A lex Groebner basis over Q was too slow for these data, and closed monodromy loops found only 12 of the 20
    (not pursued). A grevlex basis takes about a second and gives 20 with multiplicity for each target. Newton finds
    20 distinct ones, so the list is complete.
    """
    import mpmath as mp
    Bs, Cs, Ds = A["syms"]
    syms = [*Bs, *Cs, *Ds]
    polys = [A["inv"][x] for x in INV]
    Ef = sp.lambdify([syms], polys, "numpy")
    Jf = sp.lambdify([syms], sp.Matrix(polys).jacobian(syms), "numpy")
    mpsyms = sp.lambdify([syms], polys, "mpmath")
    mpjac = sp.lambdify([syms], sp.Matrix(polys).jacobian(syms), "mpmath")
    rng = np.random.default_rng(0)
    for sols in results.values():
        walks = 0
        for sol in sols:
            assert count_solutions([sp.expand(q - sol[x]) for q, x in zip(polys, INV, strict=True)], syms) == 20
            p0 = np.array([complex(sol[x]) for x in INV])
            pool = []
            for _ in range(20000):
                x = (rng.normal(size=9) + 1j * rng.normal(size=9)) * rng.choice([1, 3, 10])
                ok = False
                for _ in range(80):
                    F_ = np.array(Ef(x), dtype=complex) - p0
                    if np.linalg.norm(F_) < 1e-10 * (1 + np.linalg.norm(p0)):
                        ok = True
                        break
                    try:
                        x = x - np.linalg.solve(np.array(Jf(x), dtype=complex), F_)
                    except np.linalg.LinAlgError:
                        break
                    if not np.all(np.isfinite(x)) or np.abs(x).max() > 1e8:
                        break
                if ok and not any(np.abs(x - q).max() < 1e-6 * (1 + np.abs(q).max()) for q in pool):
                    pool.append(x)
            assert len(pool) == 20, len(pool)
            mp.mp.dps = 50
            target = [mp.mpf(sp.Rational(sol[x]).p) / sp.Rational(sol[x]).q for x in INV]
            npos, polished = 0, []
            for y in pool:
                X = mp.matrix([mp.mpc(c.real, c.imag) for c in y])
                for _ in range(8):
                    F_ = mp.matrix([a - b for a, b in zip(mpsyms(list(X)), target)])
                    X = X - mp.lu_solve(mp.matrix(mpjac(list(X))), F_)
                res = mp.norm(mp.matrix([a - b for a, b in zip(mpsyms(list(X)), target)]))
                assert res < mp.mpf(10) ** -40
                assert max(abs(mp.im(c)) for c in X) < mp.mpf(10) ** -35
                pos = all(mp.re(c) > 0 for c in list(X)[3:])
                npos += pos
                polished.append([float(mp.re(c)) for c in X])
                if pos:
                    # walks: exactly two w > 0 with Perron eigenvalue of L(w) equal to 12
                    b, c, d = polished[-1][:3], polished[-1][3:6], polished[-1][6:]

                    def Lw(wv, b=b, c=c, d=d):
                        return np.array([[b[0], 1 + d[0] / wv, c[0] / wv],
                                                                                [c[1], b[1], 1 + d[1] / wv],
                                         [wv + d[2], c[2], b[2]]])
                    cubic = np.polyfit(np.arange(1, 9.0), [-wv ** 2 * np.linalg.det(12 * np.eye(3) - Lw(wv))
                                                          for wv in np.arange(1, 9.0)], 3)
                    wr = [r.real for r in np.roots(cubic) if abs(r.imag) < 1e-9 and r.real > 0]
                    assert len(wr) == 2
                    assert all(abs(max(np.linalg.eigvals(Lw(wv)).real) - 12) < 1e-8 for wv in wr)
                    walks += 2
            assert npos == 12, npos
            P = np.array(polished)
            assert min(np.abs(P[a] - P[b]).max() for a in range(20) for b in range(a)) > 1e-3
        assert walks == 48, walks
    print("C  each of the 4 candidate tuples: exactly 20 solutions (Groebner), 20 distinct preimages (random Newton), polished to 1e-40 at 50 "
          "digits, all real, 12 positive: 40 real operators per moment list; for each delta 48 walks (two Perron multipliers w > 0 "
          "with rho(w) = 12 per positive operator)")


def part_D() -> None:
    rnd = random.Random(7)
    C1 = series_C(1, 9)
    Cm1 = series_C(-1, 9)
    C2 = series_C(2, 9)
    Cm2 = series_C(-2, 9)
    M = series_C(0, 9)
    for trial in range(3):
        rp = [Fraction(rnd.randint(1, 9), rnd.randint(1, 4)) for _ in range(3)]
        rm = [Fraction(rnd.randint(1, 9), rnd.randint(1, 4)) for _ in range(3)]
        r2 = [Fraction(rnd.randint(1, 9), rnd.randint(1, 4)) for _ in range(3)]
        if trial == 0:
            rp = rm = r2 = [Fraction(1)] * 3  # homogeneous rates
        n = 9
        size = 3 * (n + 12)
        o = 3 * (2 * n // 3 + 4)
        Q = sp.zeros(size, size)
        for i in range(size):
            r = (i - o) % 3
            if i + 1 < size:
                Q[i, i + 1] = sp.Rational(rp[r])
            if i >= 1:
                Q[i, i - 1] = sp.Rational(rm[r])
            if i >= 2:
                Q[i, i - 2] = sp.Rational(r2[r])
            Q[i, i] = -sp.Rational(rp[r] + rm[r] + r2[r])
        pw, P = {}, sp.eye(size)
        for r in range(1, n + 1):
            P = P * Q
            pw[r] = {j: P[o, o + 3 * j] for j in (-2, -1, 0, 1, 2)}
        Bv = sp.Symbol("Bv")
        # the nine measurements: 0->0 orders 1..4; 0->3 orders 3,4; 3->0 (= 0->-3) orders 2,3,4
        eqs = [M[r] - pw[r][0] for r in (1, 2, 3, 4)]
        eqs += [Bv * C1[r] - pw[r][1] for r in (3, 4)]
        eqs += [Cm1[r] - Bv * pw[r][-1] for r in (2, 3, 4)]
        # W from det L(B) = 0, i.e. l - B - e/B - W/B^2 = 0
        eqs.append(l * Bv ** 2 - Bv ** 3 - e * Bv - W)
        sols = sp.solve(eqs, [*INV, Bv], dict=True)
        assert len(sols) == 1, sols
        s = sols[0]
        for r in range(1, n + 1):
            pred = {0: M[r], 1: s[Bv] * C1[r], -1: Cm1[r] / s[Bv], 2: s[Bv] ** 2 * C2[r], -2: Cm2[r] / s[Bv] ** 2}
            for j, val in pred.items():
                assert sp.simplify(val.subs(s) - pw[r][j]) == 0, (r, j)
    # ranks of the measurement maps at a random point
    rates = sp.symbols("p0:3 q0:3 s0:3")
    n = 4
    size = 3 * (n + 12)
    o = 3 * (2 * n // 3 + 4)
    Q = sp.zeros(size, size)
    for i in range(size):
        r = (i - o) % 3
        if i + 1 < size:
            Q[i, i + 1] = rates[r]
        if i >= 1:
            Q[i, i - 1] = rates[3 + r]
        if i >= 2:
            Q[i, i - 2] = rates[6 + r]
        Q[i, i] = -(rates[r] + rates[3 + r] + rates[6 + r])
    row = sp.zeros(1, size)
    row[0, o] = 1
    pw = {}
    for r in range(1, n + 1):
        row = row * Q
        pw[r] = {j: sp.expand(row[0, o + 3 * j]) for j in (-2, -1, 0, 1)}
    nine = [pw[1][0], pw[2][0], pw[3][0], pw[4][0], pw[3][1], pw[4][1], pw[2][-1], pw[3][-1], pw[4][-1]]
    seven = [pw[1][0], pw[2][0], pw[3][0], pw[2][-1], pw[3][-1], pw[3][1], pw[3][-2]]
    pt = {x: sp.Rational(random.Random(3).randint(2, 40) + i, 7) for i, x in enumerate(rates)}
    J9 = sp.Matrix(nine).jacobian(rates).subs(pt)
    J7 = sp.Matrix(seven).jacobian(rates).subs(pt)
    assert J9.rank() == 9 and J7.rank() == 7
    print("D  Theorem 1.1: unique solution of the series equations for 3 walks (one homogeneous); visible powers "
          "r <= 9, abs(j) <= 2 agree exactly; Jacobian ranks 9 and 7")


def part_E() -> None:
    rng = np.random.default_rng(1)
    b, c, d = rng.normal(size=3), rng.normal(size=3), 1 + rng.random(3)
    for zv in (40.0 + 3j, -60.0 + 10j):
        # G_0 by Fourier integral of the cell resolvent
        th = 2 * np.pi * (np.arange(4096) + 0.5) / 4096
        acc = 0
        for tt in th:
            wv = np.exp(1j * tt)
            Lw = np.array([[b[0], 1 + d[0] / wv, c[0] / wv], [c[1], b[1], 1 + d[1] / wv],
                           [wv + d[2], c[2], b[2]]])
            acc += np.linalg.inv(Lw - zv * np.eye(3))[0, 0]
        G0 = acc / len(th)
        # F(z, w) = -w^2 det(z - L(w)), numerically through polynomial fit in w
        ws = np.exp(2j * np.pi * np.arange(8) / 8) * 1.3
        vals = []
        for wv in ws:
            Lw = np.array([[b[0], 1 + d[0] / wv, c[0] / wv], [c[1], b[1], 1 + d[1] / wv],
                           [wv + d[2], c[2], b[2]]])
            vals.append(-wv ** 2 * np.linalg.det(zv * np.eye(3) - Lw))
        Fc = np.polyfit(ws, vals, 3)
        av = (zv - b[1]) * (zv - b[2]) - c[2]
        kv = d[1] * c[2]
        roots = np.roots(Fc)
        f = [(r * av - kv) / np.polyval(np.polyder(Fc), r) for r in roots]
        big = int(np.argmax(np.abs(roots)))
        assert abs(f[big] + G0) < 1e-10 * abs(G0) + 1e-12, (f[big], G0)
        small = [f[i] for i in range(3) if i != big]
        assert all(abs(x * zv + 0.5) < 3 / abs(zv) ** 0.5 for x in small)
        assert abs(sum(f)) < 1e-12
    print("E  f = (wa - k)/F_w: -G_0 on the large root (Fourier integral), about -1/(2z) on the small roots, sum 0")


def main() -> None:
    A = part_A()
    res = part_B()
    part_C(A, res)
    part_D()
    part_E()
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""Independent checks (Claude, 2026-12-19, review #85) of recovery_2_finite_gap.tex, without reusing
check_recovery_extension.py.

A. The coefficient formula T_n = [X^n] X^5 Q(1/X) (1 - A X^2) (1 - 3A X^2 + B0 X^3)^((n-8)/3) against direct reversion
   of U^3 = w^3 - 3 A w + B0 and expansion of Q(w(U)) in powers of U, for random rational data; T_8 = T_11 = 0.
B. The elimination of Theorem 1.1, by solving the whole system T_{n,+} = T_{n,-}, n = 6, 7, 9, 10, 12,
   directly (after the note's normalization A = 1 +- v, B0 = +- 3b, b = q v), not through the note's four combinations:
   every solution with v real and 0 < v^2 < 1 is excluded, and v = 0 forces b = 0.
C. The sharp pair, without primitives: R(y) = Q(y - C/5), N(y) = (y - C/5)^2 - A, then 5 N/R' = r^2 sum H_n r^n with
   R(y) = r^-5 by series reversion. Agreement through H_11, difference at H_12 (r^14 = t^28), five real edges, both
   gap coordinates strictly inside their gaps, centering.
D. Theorem 3.1, finite algebra: 1 + X + ... + X^(g-1) is invertible modulo X^p - 1 (p = 2g + 1, g <= 8),
   gcd(g+1, p) = 1, the exponent p^2 + 2p - 1 equals 2g + 2(g+1)p,
   and the slope map from N_x to (H_{1,x}, ..., H_{g,x}) is unitriangular
   (symbolic, g = 1, 2, 3).

Run from the repository root (about 1 minute).
"""

import random

import sympy as sp

X, U, r = sp.symbols("X U r")


def coeff_formula(qc, A, B0, n):
    Qrev = sum(c * X**k for k, c in enumerate(qc))  # X^5 Q(1/X) = sum qc[k] X^k, qc[k] = coefficient of w^(5-k)
    e = sp.Rational(n - 8, 3)
    base = sp.series((1 - 3 * A * X**2 + B0 * X**3) ** e, X, 0, n + 1).removeO()
    return sp.expand(Qrev * (1 - A * X**2) * base).coeff(X, n)


def direct_T(qc, A, B0, N=12):
    # w(U) = U (1 + ...) from w^3 - 3 A w + B0 = U^3; write w = U*s(1/U)
    eps = sp.Symbol("eps")  # eps = 1/U
    s = sp.Integer(1)
    for _ in range(N + 2):
        # s^3 - 3 A eps^2 s + B0 eps^3 = 1  ->  fixed point s = (1 + 3 A eps^2 s - B0 eps^3)^(1/3)
        s = sp.series((1 + 3 * A * eps**2 * s - B0 * eps**3) ** sp.Rational(1, 3), eps, 0, N + 2).removeO()
    # Q(w) = sum qc[k] w^(5-k); Q(w(U)) U^-5 = sum qc[k] s^(5-k) eps^k
    tot = sp.expand(sp.series(sum(c * s ** (5 - k) * eps**k for k, c in enumerate(qc)), eps, 0, N + 1).removeO())
    return [tot.coeff(eps, n) for n in range(N + 1)]


def section_a():
    random.seed(7)
    for _ in range(2):
        qc = [sp.Integer(1)] + [sp.Rational(random.randint(-9, 9), random.randint(1, 5)) for _ in range(5)]
        A = sp.Rational(random.randint(1, 9), random.randint(1, 4))
        B0 = sp.Rational(random.randint(-9, 9), random.randint(1, 4))
        d = direct_T(qc, A, B0)
        for n in range(13):
            assert sp.simplify(d[n] - coeff_formula(qc, A, B0, n)) == 0, n
        assert d[8] == 0 and d[11] == 0


def q_from_T(T, A, B0):
    """The note's displayed Q in terms of (1, C, L0, M, K, J), A, B0, as reversed coefficients qc[k] of w^(5-k)."""
    one, C, L0, M, K, J = T
    return [one, C, L0 - 5 * A, M - 4 * A * C + 5 * B0 / 3, K + 5 * A**2 - 3 * A * L0 + 4 * B0 * C / 3,
            J + 2 * A**2 * C - 10 * A * B0 / 3 - 2 * A * M + B0 * L0]


def section_b():
    C, L0, M, K, J, v, q = sp.symbols("C L0 M K J v q")
    T = [1, C, L0, M, K, J]
    E = {}
    for n in (6, 7, 8, 9, 10, 11, 12):
        tp = coeff_formula(q_from_T(T, 1 + v, 3 * q * v), 1 + v, 3 * q * v, n)
        tm = coeff_formula(q_from_T(T, 1 - v, -3 * q * v), 1 - v, -3 * q * v, n)
        E[n] = sp.factor(sp.expand(tp - tm))
    assert E[8] == 0 and E[11] == 0
    # the triangular formula reproduces T_0..T_5
    for n in range(6):
        assert sp.expand(coeff_formula(q_from_T(T, 1 + v, 3 * q * v), 1 + v, 3 * q * v, n) - T[n]) == 0
    eqs = [sp.cancel(E[n] / v) for n in (6, 7, 9, 10, 12)]
    free = set().union(*(e.free_symbols for e in eqs))
    assert L0 not in free and J not in free, free
    # v != 0: solve for K from E6 (linear), then eliminate
    Ksol = sp.solve(eqs[0], K)
    assert len(Ksol) == 1
    rest = [sp.numer(sp.together(e.subs(K, Ksol[0]))) for e in eqs[1:]]
    G = sp.groebner(rest, C, M, q, v, order="lex")
    sols = sp.solve(list(G), [C, M, q, v], dict=True)
    real_bad = []
    for s in sols:
        vv = s.get(v)
        if vv is None:
            real_bad.append(s)
            continue
        vn = complex(sp.N(vv))
        if abs(vn.imag) < 1e-12 and 1e-12 < vn.real**2 < 1:
            qn = complex(sp.N(s.get(q, 0)))
            if abs(qn.imag) < 1e-12:
                real_bad.append(s)
    assert not real_bad, real_bad
    # v = 0: B0 = +-3b, A = 1; then differences must force b = 0
    b = sp.Symbol("b")
    Ev0 = []
    for n in (6, 7, 9, 10, 12):
        tp = coeff_formula(q_from_T(T, 1, 3 * b), 1, 3 * b, n)
        tm = coeff_formula(q_from_T(T, 1, -3 * b), 1, -3 * b, n)
        Ev0.append(sp.factor(sp.expand(tp - tm)))
    # from the note: half differences at 7 and 9 are b(5-K) and b(3K-15-10b^2)/3; K = 5 then gives b = 0
    assert sp.expand(Ev0[1] / 2 - b * (5 - K)) == 0, Ev0[1]
    assert sp.expand(Ev0[2] / 2 - b * (3 * K - 15 - 10 * b**2) / 3) == 0, Ev0[2]
    return len(sols)


def h_series(Rpoly, Npoly, y, order):
    """5 N/R' = r^2 sum H_n r^n with R(y) = r^-5, y ~ 1/r; Newton iteration on X = 1/y as a series in r."""
    W = sp.Symbol("W")
    # X = r w, R(1/X) X^5 = 1 + ...; R(y) = r^-5  <=>  X^5 R(1/X) = (X/r)^5  <=>  w^5 = X^5 R(1/X)
    P = sp.Poly(Rpoly, y)
    rev = sum(c * (r * W) ** k for k, c in enumerate(P.all_coeffs()))  # X^5 R(1/X) at X = rW
    g = W**5 - rev
    gW = sp.diff(g, W)
    w = sp.Integer(1)
    for _ in range(6):
        w = sp.expand(sp.series(w - (g / gW).subs(W, w), r, 0, order + 2).removeO())
    Xs = r * w
    Nrev = sp.Poly(Npoly, y)
    num = sum(c * Xs**k for k, c in enumerate(Nrev.all_coeffs()))  # X^2 N(1/X)
    Rp = sp.Poly(sp.diff(Rpoly, y), y)
    den = sum(c * Xs**k for k, c in enumerate(Rp.all_coeffs()))  # X^4 R'(1/X)
    f5 = sp.series(5 * num * Xs**2 / den, r, 0, order + 3).removeO()
    f5 = sp.expand(f5)
    return [sp.nsimplify(f5.coeff(r, n + 2)) for n in range(order + 1)]


def section_c():
    y = sp.Symbol("y")
    C, L0, M, K, J = sp.Rational(-53, 22), 3, sp.Rational(-33027, 7381), sp.Rational(1942581, 450241), -5
    Hs = []
    for sgn in (1, -1):
        A = sp.Rational(623 + sgn * 24, 671)
        B0 = -sgn * sp.Rational(72, 671)
        qc = q_from_T([1, C, L0, M, K, J], A, B0)
        w = sp.Symbol("w")
        Q = sum(c * w ** (5 - k) for k, c in enumerate(qc))
        R = sp.expand(Q.subs(w, y - C / 5))
        N = sp.expand((y - C / 5) ** 2 - A)
        assert sp.Poly(R, y).coeff_monomial(y**4) == 0
        roots = sorted(float(t) for t in sp.Poly(R, y).nroots() if abs(sp.im(t)) < 1e-12)
        assert len(roots) == 5
        g1, g2 = sorted(float(t) for t in sp.Poly(N, y).nroots())
        assert roots[0] < g1 < roots[1] and roots[2] < g2 < roots[3]
        Hs.append(h_series(R, N, y, 12))
    assert all(sp.simplify(Hs[0][n] - Hs[1][n]) == 0 for n in range(12))
    d12 = sp.simplify(Hs[0][12] - Hs[1][12])
    assert d12 != 0
    return d12


def section_d():
    for g in range(1, 9):
        p = 2 * g + 1
        assert sp.gcd(g + 1, p) == 1 and p * p + 2 * p - 1 == 2 * g + 2 * (g + 1) * p
        a = sp.Poly(sum(X**i for i in range(g)), X)
        assert sp.gcd(a, sp.Poly(X**p - 1, X)) == 1
    y, rr = sp.symbols("y rr")
    for g in (1, 2, 3):
        p = 2 * g + 1
        es = [sp.Rational(k * k - 3, 1) + k for k in range(p)]
        es = [e - sum(es) / p for e in es]
        R = sp.expand(sp.prod([y - e for e in es]))
        n = sp.symbols(f"n0:{g}")
        Nx = sum(n[i] * y**i for i in range(g))
        # p N_x / R' = r^g sum Hx_n r^n; check the coefficients of r^g ...
        # r^(2g-1) are unitriangular in (n_{g-1}, ..., n_0)
        yr = 1 / rr  # leading order suffices for the triangular structure up to corrections of higher r-order
        ser = sp.series(p * Nx.subs(y, yr) / sp.diff(R, y).subs(y, yr), rr, 0, 2 * g + 1).removeO()
        ser = sp.expand(ser)
        Mtx = sp.Matrix([[ser.coeff(rr, g + j).coeff(n[g - 1 - i]) for i in range(g)] for j in range(1, g + 1)])
        assert Mtx.is_lower and all(Mtx[i, i] == 1 for i in range(g)), Mtx


def main():
    section_a()
    print("A. T_n coefficient formula agrees with direct reversion for n <= 12; T_8 = T_11 = 0")
    ns = section_b()
    print(f"B. system T_6,7,9,10,12 solved directly ({ns} complex solution families): none real with 0 < v^2 < 1; v = 0 forces b = 0")
    d12 = section_c()
    print(f"C. sharp pair: H_0..H_11 agree, H_12 differs by {d12} (r^14 = t^28); five real edges, gap coordinates interior")
    section_d()
    print("D. Theorem 3.1 algebra: block inverse g <= 8, coprimality, exponent identity, unitriangular slope map g = 1, 2, 3")
    print("ALL PASS")


if __name__ == "__main__":
    main()

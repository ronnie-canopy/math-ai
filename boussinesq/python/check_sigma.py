"""Exact rational test of the sigma-function theorem on (3,m) curves, m = 4, 5.

Take g rational points, put a curve y^3 + S(z) y - T(z) = 0 through them, and move the divisor by the linear flow
sum_i phi_k(P_i) dz_i / F_y(P_i) = -delta_{k,1} dt_1 - delta_{k,2} dt_2 (k runs over the gaps 1, 2, ...).
Everything is a truncated power series in t_1 (and first order in t_2) over Q.

R1 = lead_{2g} - sum_k P1k phi_k is defined by vanishing on the divisor.  Claim: R1 = F y + alpha, with q1, q0 read off
from F and G, and then S_m, T_m of DGU computed from those q1, q0 are the coefficients of the curve.
"""

import random
from fractions import Fraction as Fr

import sympy as sp
from check1 import s_dgu, t_dgu
from check2 import recursion
from jetlib import z

random.seed(7)
ORD = 12  # Taylor order in t_1

Ser = list[Fr]


def mul(a: Ser, b: Ser) -> Ser:
    n = min(len(a), len(b))
    return [sum((a[i] * b[k - i] for i in range(k + 1)), Fr(0)) for k in range(n)]


def add(a: Ser, b: Ser, s: Fr = Fr(1)) -> Ser:
    return [x + s * y_ for x, y_ in zip(a, b, strict=False)]


def inv(a: Ser) -> Ser:
    out = [1 / a[0]]
    for k in range(1, len(a)):
        out.append(-sum((a[i] * out[k - i] for i in range(1, k + 1)), Fr(0)) / a[0])
    return out


def const(c: Fr, n: int) -> Ser:
    return [Fr(c)] + [Fr(0)] * (n - 1)


def pw(a: Ser, k: int) -> Ser:
    out = const(Fr(1), len(a))
    for _ in range(k):
        out = mul(out, a)
    return out


def der(a: Ser, k: int = 1) -> Ser:
    for _ in range(k):
        a = [i * a[i] for i in range(1, len(a))]
    return a


def solve(mat: list[list[Ser]], rhs: list[Ser]) -> list[Ser]:
    n = len(rhs)
    m = [row[:] + [r] for row, r in zip(mat, rhs, strict=True)]
    for c in range(n):
        p = next(i for i in range(c, n) if m[i][c][0] != 0)
        m[c], m[p] = m[p], m[c]
        iv = inv(m[c][c])
        m[c] = [mul(iv, e) for e in m[c]]
        for i in range(n):
            if i != c:
                f = m[i][c]
                m[i] = [add(e, mul(f, g), Fr(-1)) for e, g in zip(m[i], m[c], strict=True)]
    return [m[i][n] for i in range(n)]


def run(m: int, homogeneous: bool) -> None:
    g = m - 1
    n, eps = divmod(m, 3)
    # monomials z^a y^b, b <= 1, by weight
    mons = sorted((3 * a + m * b, a, b) for a in range(2 * m) for b in (0, 1))
    low = [t for t in mons if t[0] <= 2 * g - 2]
    assert len(low) == g
    gaps = [2 * g - 1 - t[0] for t in low][::-1]
    phi = {w: next((a, b) for q, a, b in low if q == 2 * g - 1 - w) for w in gaps}
    lead = {w: next((a, b) for q, a, b in mons if q == w) for w in (2 * g, 2 * g + 1)}
    ds, dt = (2 * m) // 3, m - 1
    print(f"\nm={m} genus {g} gaps {gaps} phi {phi} lead {lead}")
    # unknown curve coefficients: s_0..s_ds, t_0..t_dt ; fix points and some coefficients at random
    pts = [(Fr(random.randint(-9, 9), random.randint(1, 5)), Fr(random.randint(-9, 9), random.randint(1, 5)))
           for _ in range(g)]
    free = [("s", k) for k in range(ds + 1)] + [("t", k) for k in range(dt + 1)]
    fixed: dict[tuple[str, int], Fr] = {}
    if homogeneous:  # kill coefficients that the zero-constant flow cannot have is not possible for random divisors
        pass
    solve_for = [("t", k) for k in range(min(g, dt + 1))]
    for key in free:
        if key not in solve_for:
            fixed[key] = Fr(random.randint(-5, 5), random.randint(1, 3))
    if m == 5 and homogeneous:
        fixed[("s", 3)] = Fr(0)
    if m == 4 and homogeneous:
        fixed[("s", 2)] = Fr(0)
        solve_for = [("t", 0), ("t", 1), ("t", 2)]
        fixed[("t", 3)] = Fr(0)
    mat = [[const(-(p[0] ** k), 1) for _, k in solve_for] for p in pts]
    rhs = []
    for zz, yy in pts:
        v = yy**3 - zz**m
        for (nm, k), c in fixed.items():
            v += c * zz**k * yy if nm == "s" else -c * zz**k
        rhs.append([-v])
    sol = solve(mat, rhs)
    cv = {**fixed, **{key: s[0] for key, s in zip(solve_for, sol, strict=True)}}
    sc = [cv.get(("s", k), Fr(0)) for k in range(ds + 1)]
    tc = [cv.get(("t", k), Fr(0)) for k in range(dt + 1)] + [Fr(1)]

    def poly(c: list[Fr], x: Ser) -> Ser:
        out = const(Fr(0), len(x))
        for k in reversed(range(len(c))):
            out = add(mul(out, x), const(c[k], len(x)))
        return out

    def dpoly(c: list[Fr]) -> list[Fr]:
        return [k * c[k] for k in range(1, len(c))]

    def flow(zs: list[Ser], ys: list[Ser], w: int) -> tuple[list[Ser], list[Ser]]:
        """z-dot and y-dot for the flow with right side -delta_{k,w}."""
        fy = [add([3 * e for e in mul(y_, y_)], poly(sc, x)) for x, y_ in zip(zs, ys, strict=True)]
        ln = len(zs[0])
        mt = []
        for k in gaps:
            a, b = phi[k]
            mt.append([mul(mul(pw(x, a), pw(y_, b)), inv(f)) for x, y_, f in zip(zs, ys, fy, strict=True)])
        zd = solve(mt, [const(Fr(-1 if k == w else 0), ln) for k in gaps])
        yd = []
        for x, y_, f, d in zip(zs, ys, fy, zd, strict=True):
            fz = add(mul(poly(dpoly(sc), x), y_), poly(dpoly(tc), x), Fr(-1))
            yd.append([-e for e in mul(mul(fz, d), inv(f))])
        return zd, yd

    zs, ys = [[p[0]] for p in pts], [[p[1]] for p in pts]
    for k in range(ORD):
        zd, yd = flow(zs, ys, 1)
        zs = [s + [d[k] / (k + 1)] for s, d in zip(zs, zd, strict=True)]
        ys = [s + [d[k] / (k + 1)] for s, d in zip(ys, yd, strict=True)]

    def coeffs(zs_: list[Ser], ys_: list[Ser]) -> list[Ser]:
        a, b = lead[2 * g]
        mt = [[mul(pw(x, phi[k][0]), pw(y_, phi[k][1])) for k in gaps] for x, y_ in zip(zs_, ys_, strict=True)]
        return solve(mt, [mul(pw(x, a), pw(y_, b)) for x, y_ in zip(zs_, ys_, strict=True)])

    P1 = dict(zip(gaps, coeffs(zs, ys), strict=True))  # P1[k] = wp_{1,k}
    # F y + alpha = lead - sum P1k phi_k  -> F
    Fz: dict[int, Ser] = {}
    al: dict[int, Ser] = {}
    for k in gaps:
        a, b = phi[k]
        (Fz if b else al)[a] = [-e for e in P1[k]]
    a, b = lead[2 * g]
    (Fz if b else al)[a] = const(Fr(1), ORD + 1)

    # constants of integration: c_j, d_j free; compare with F = sum f_{n-j} z^j
    cs = sp.symbols("c0:4")
    dsy = sp.symbols("d0:4")
    f1, g1 = recursion(1, n)
    f2, g2 = recursion(2, n)
    f_h, g_h = (f1, g1) if eps == 1 else (f2, g2)
    f_o, g_o = (f2, g2) if eps == 1 else (f1, g1)
    # general F_m = homogeneous F_m + sum_j a_j z^j (multiples of lower flows); same parity class and the other one
    Ftot = sum(f_h[n - k] * z**k for k in range(n + 1))
    Gtot = sum(g_h[n - k] * z**k for k in range(n + 1))
    consts: list[sp.Symbol] = []
    for low_n in range(n):
        s = sp.Symbol(f"A{low_n}")
        consts.append(s)
        Ftot += s * sum(f_h[low_n - k] * z**k for k in range(low_n + 1))
        Gtot += s * sum(g_h[low_n - k] * z**k for k in range(low_n + 1))
    top_other = n if eps == 2 else n - 1  # flows of the other class with smaller m
    for low_n in range(top_other + 1):
        s = sp.Symbol(f"B{low_n}")
        consts.append(s)
        Ftot += s * sum(f_o[low_n - k] * z**k for k in range(low_n + 1))
        Gtot += s * sum(g_o[low_n - k] * z**k for k in range(low_n + 1))
    Ftot, Gtot = sp.expand(Ftot), sp.expand(Gtot)
    Spoly, Tpoly = sp.Poly(s_dgu(Ftot, Gtot), z), sp.Poly(t_dgu(Ftot, Gtot), z)
    print("top coefficients of S, T:", [Spoly.coeff_monomial(z**k) for k in range(ds, ds - 2, -1)],
          Tpoly.coeff_monomial(z ** (m - 1)))

    # read off constants and q1, q0
    def rat(e):
        return sp.Rational(e.numerator, e.denominator)
    sub: dict[sp.Symbol, sp.Expr] = {}
    from jetlib import dx, jet

    alpha_tot = sp.Poly(sp.expand(Gtot**2 + jet("q1", 0) * Ftot**2 / 3 + Ftot * dx(Ftot, 2) / 3 - dx(Ftot) ** 2 / 4), z)
    q1s: Ser
    q0s: Ser
    # constants from S, T coefficients that do not involve q
    eqs = [sp.expand(Spoly.coeff_monomial(z**k) - rat(sc[k])) for k in range(ds + 1)] + [
        sp.expand(Tpoly.coeff_monomial(z**k) - rat(tc[k])) for k in range(m)]
    pure = [e for e in eqs if not any("_" in s.name for s in e.free_symbols) and e.free_symbols]
    print("equations for the constants:", pure)
    changed = True
    while changed:
        changed = False
        for e in pure:
            e2 = sp.expand(e.subs(sub))
            fs = list(e2.free_symbols)
            if len(fs) == 1 and sp.degree(e2, fs[0]) == 1:
                sub[fs[0]] = sp.solve(e2, fs[0])[0]
                changed = True
    print("constants:", sub)

    def jets(series: Ser, name: str) -> dict[sp.Symbol, sp.Rational]:
        out = {}
        for k in range(len(series)):
            out[jet(name, k)] = rat(der(series, k)[0]) if k else rat(series[0])
        return out

    # q1 and q0 from the next-to-leading coefficients
    if eps == 1:
        # F: coefficient of z^(n-1) is q1/3 + const ; alpha: coefficient of z^(2n-1) is 2(q0/3 + const)
        cF = sp.expand(sp.Poly(Ftot, z).coeff_monomial(z ** (n - 1)) - jet("q1", 0) / 3).subs(sub)
        q1s = add([3 * e for e in Fz[n - 1]], const(Fr(3) * Fr(int(sp.numer(cF)), int(sp.denom(cF))), ORD + 1), Fr(-1))
        cA = sp.expand((alpha_tot.coeff_monomial(z ** (2 * n - 1)) - sp.Rational(2, 3) * jet("q0", 0)).subs(sub))
        q0s = [Fr(3, 2) * e for e in al[2 * n - 1]]
        q0s[0] -= Fr(3, 2) * Fr(int(sp.numer(cA)), int(sp.denom(cA)))
    else:
        # F: coefficient of z^(n-1) is 2 q0/3 + B q1/3 + const ; alpha: z^(2n) is q1/3 + B^2
        cA = sp.expand((alpha_tot.coeff_monomial(z ** (2 * n)) - jet("q1", 0) / 3).subs(sub))
        q1s = [3 * e for e in al[2 * n]]
        q1s[0] -= 3 * Fr(int(sp.numer(cA)), int(sp.denom(cA)))
        ef = sp.expand(sp.Poly(Ftot, z).coeff_monomial(z ** (n - 1)).subs(sub))
        b1 = ef.coeff(jet("q1", 0))
        c0 = ef.subs({jet("q1", 0): 0, jet("q0", 0): 0})

        def tof(r):
            return Fr(int(sp.numer(r)), int(sp.denom(r)))
        q0s = add(Fz[n - 1], q1s, -tof(b1))
        q0s[0] -= tof(c0)
        q0s = [Fr(3, 2) * e for e in q0s]
    rep = {**sub, **jets(q1s, "q1"), **jets(q0s, "q0")}
    okF = all(sp.expand(sp.Poly(Ftot, z).coeff_monomial(z**k).subs(rep) - rat(Fz.get(k, [Fr(0)])[0])) == 0
              for k in range(n + 1))
    okA = all(sp.expand(alpha_tot.coeff_monomial(z**k).subs(rep) - rat(al.get(k, [Fr(0)])[0])) == 0
              for k in range(2 * n + 1))
    okS = all(sp.expand(Spoly.coeff_monomial(z**k).subs(rep) - rat(sc[k])) == 0 for k in range(ds + 1))
    okT = all(sp.expand(Tpoly.coeff_monomial(z**k).subs(rep) - rat(tc[k])) == 0 for k in range(m + 1))
    print("F matches:", okF, "| alpha matches:", okA, "| S_m = curve:", okS, "| T_m = curve:", okT)
    assert okF and okA and okS and okT
    _ = (cs, dsy)

    if m == 4:
        p11 = P1[1]
        p1111 = der(P1[1], 2)
        R0 = (6 * p11[0] ** 2 - 4 * sc[2] * p11[0] - p1111[0]) / 3
        BETA0 = R0
    # second flow: t_2 derivative of wp_{11}, wp_{12}; compare with q1_{t2} = 2 q0', q0_{t2} = 3 g'
    zd2, yd2 = flow(zs, ys, 2)
    M = ORD + 1
    # derivative of coefficients along t_2 by exact first-order perturbation (dual numbers)
    mt = [[mul(pw(x, phi[k][0]), pw(y_, phi[k][1])) for k in gaps] for x, y_ in zip(zs, ys, strict=True)]

    def dmono(x: Ser, y_: Ser, xd: Ser, yd_: Ser, a_: int, b_: int) -> Ser:
        out = const(Fr(0), M)
        if a_:
            out = add(out, [a_ * e for e in mul(mul(pw(x, a_ - 1), pw(y_, b_)), xd)])
        if b_:
            out = add(out, [b_ * e for e in mul(mul(pw(x, a_), pw(y_, b_ - 1)), yd_)])
        return out

    rh = []
    for x, y_, xd, yd_ in zip(zs, ys, zd2, yd2, strict=True):
        v = dmono(x, y_, xd, yd_, *lead[2 * g])
        for k in gaps:
            v = add(v, mul(P1[k], dmono(x, y_, xd, yd_, *phi[k])), Fr(-1))
        rh.append(v)
    P12 = dict(zip(gaps, solve(mt, rh), strict=True))  # d/dt2 of wp_{1k}
    q1_t2 = [-3 * e for e in P12[1]]
    flow_ok = q1_t2[:ORD] == [2 * e for e in der(q0s)][:ORD]
    mixed_ok = P12[1][:ORD] == der(P1[2])[:ORD]
    print("q1_t2 = 2 q0':", flow_ok)
    print("d_t2 wp11 = d_t1 wp12:", mixed_ok)
    assert flow_ok and mixed_ok
    # G y - beta = lead_{2g+1} - (1/2) sum wp_{2k} phi_k (+ const * lead_2g): x-derivative version
    beta = sp.expand(sp.Rational(2, 3) * jet("q1", 0) * Ftot * Gtot - (z - jet("q0", 0)) * Ftot**2 + Ftot * dx(Gtot, 2)
                     - dx(Ftot) * dx(Gtot) / 2 + dx(Ftot, 2) * Gtot / 6)
    ok2 = True
    dG, dB = sp.Poly(dx(Gtot), z), sp.Poly(dx(beta), z)
    P12p = {k: P12[k] for k in gaps}
    cst = sub.get(sp.Symbol(f"B{n}"), sp.Integer(0)) if eps == 2 else sp.Integer(0)
    for k in gaps:
        a_, b_ = phi[k]
        lhs = (dG.coeff_monomial(z**a_) if b_ else -dB.coeff_monomial(z**a_)).subs(rep)
        ok2 &= sp.expand(lhs + rat(P12p[k][0]) / 2) == 0
    print("x-derivative of G y - beta = -(1/2) sum wp_{12k} phi_k:", ok2, cst)
    assert ok2

    if m == 4:
        cz = -sp.Poly(beta, z).coeff_monomial(z).subs(rep)
        residual = sp.expand(cz + rat(BETA0) / 2)
        print("coefficient of z in G y - beta equals -wp22/2 (no constant):", residual == 0, residual)
        assert residual == 0
    # sign test for the second inversion formula: 2(G y - beta) on the divisor equals d/dx (F y + alpha)
    val = []
    for i in range(g):
        zz, yy = rat(zs[i][0]), rat(ys[i][0])
        l2 = 2 * (Gtot * yy - beta).subs(rep).subs(z, zz)
        r2 = sum(-rat(der(P1[k])[0]) * zz ** phi[k][0] * yy ** phi[k][1] for k in gaps)
        val.append(sp.expand(l2 - r2) == 0)
    print("2(G y - beta) = d_x(F y + alpha) on the divisor of psi:", val)
    assert all(val)


run(4, True)
run(4, False)
run(5, True)

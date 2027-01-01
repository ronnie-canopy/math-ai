"""Theorem 4.4 on singular curves (Proposition 4.5 of paper 1): solitons (nodes) and rational solutions (cusps).

The operators are made by dressing: L_3 = W d^3 W^{-1}, P_m = W R(d) W^{-1},
where W is the monic operator of order N with kernel V, d^3 V in V and R(d) V in V.
Then psi = W e^{kx} = e^{kx} w(k, x), with w monic of degree N in k, z = k^3,
y = R(k), and the normalization of the curve is the k-line (genus 0, so delta = g). The three solutions with the same z
are psi(omega^j k), and P_m psi(omega^j k) = R(omega^j k) psi(omega^j k).

Everything is exact, over Q(sqrt(-3)). The functions of x are expanded in Taylor series in t = x - x_0 at a point x_0,
with the exponentials e^{lam x_0} replaced by random rationals (independent of each other and of x_0; this is a generic
point, since every identity used is polynomial in these values). For each example the script checks:
  * L_3 psi = k^3 psi, with q_1 = -3 b_1' (b_1 the coefficient of k^{N-1} in w), to order t^2;
  * Omega/dk = 3 k^2 psi_0 psi_0^*, with psi_0^* the row of the inverse Wronskian matrix of the three solutions
    (Theorem 4.1), is a rational function of k;
  * the curve F(z, y) = Res_k(k^3 - z, y - R(k)), and F_y on the k-line equals prod_{j=1,2} (R(k) - R(omega^j k));
  * phi = [adj(y - J)]_{13} = (Omega/dk) F_y / (3 k^2) is a polynomial in z = k^3 and y = R(k) of weight 2g,
    whose top part is that of the free operator (Theorem 4.4(i) on a singular curve);
    for m = 2 it is y + q_1/3 (F_2 = 1, alpha_2 = q_1/3, Section 8 of paper 1);
  * dz/F_y has order 2g - 2 at P_inf and poles c_Q >= 1 exactly at the preimages Q of the singular points, sum 2 delta;
  * the divisor of Omega: D + D^* - 2 P_inf + sum_Q (ord_Q phi - c_Q) Q, where D is the set of roots of w(., x_0)
    (the dressing polynomial: a separate object), and D^* the remaining zeros;
  * Proposition 4.5(iii): when phi does not vanish at the singular points, D and D^* have g points each.

Examples: the cusp y^3 = z^2 (V = {x}; q_1 = -3/x^2, the rational degeneration of the Lame example of Section 8,
compared with the closed form Omega = (k^2 - 1/x^2) dk/k^2); V = {x} with m = 4 and m = 5; V = {x, x^4 + a x + b} with m
= 5 (a Boussinesq rational solution); the soliton V = {e^{kap x} + c e^{omega kap x}} with m = 2 (a node: the
trigonometric degeneration of Lame) and m = 4; two solitons with m = 4 and m = 5. In the examples with m > 2 phi
vanishes at singular points and deg D + deg D^* < 2g: there the divisors are partly absorbed by the singular points.
Separately, the nodal limit of the Lame example of Section 8 (wp(v) = a^2/sin^2(a v) - a^2/3) is checked symbolically on
its own parametrization w = e^{2 i a v} (see nodal_lame).
"""

import random
import time

import sympy as sp

x, k, z, y, t = sp.symbols("x k z y t")
OM = sp.Rational(-1, 2) + sp.sqrt(3) * sp.I / 2
DOM = sp.QQ.algebraic_field(sp.sqrt(-3))
ORDER = 12  # Taylor order in t


def kpoly(e) -> sp.Poly:
    return sp.Poly(e, k, domain=DOM)


class Ser:
    """Truncated Taylor series in t whose coefficients are polynomials in k over Q(sqrt(-3)); prec = number of terms."""

    def __init__(self, c: list[sp.Poly]):
        self.c = c

    @property
    def prec(self) -> int:
        return len(self.c)

    @staticmethod
    def const(p, prec: int) -> "Ser":
        return Ser([kpoly(p)] + [kpoly(0)] * (prec - 1))

    def __add__(self, o):
        if not isinstance(o, Ser):
            o = Ser.const(o, self.prec)
        n = min(self.prec, o.prec)
        return Ser([self.c[i] + o.c[i] for i in range(n)])

    __radd__ = __add__

    def __neg__(self):
        return Ser([-a for a in self.c])

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        if not isinstance(o, Ser):
            return Ser([a * kpoly(o) for a in self.c])
        n = min(self.prec, o.prec)
        return Ser([sum((self.c[i] * o.c[j - i] for i in range(j + 1)), kpoly(0)) for j in range(n)])

    __rmul__ = __mul__

    def inv(self) -> "Ser":
        """Inverse of a series whose constant term is a nonzero constant (no k)."""
        a0 = self.c[0]
        assert a0.degree() <= 0 and not a0.is_zero
        inv0 = kpoly(1).exquo(a0)
        out = [inv0]
        for j in range(1, self.prec):
            s = sum((self.c[i] * out[j - i] for i in range(1, j + 1)), kpoly(0))
            out.append(-(s * inv0))
        return Ser(out)

    def d(self) -> "Ser":
        """d/dx = d/dt; the precision drops by one."""
        return Ser([self.c[i] * (i) for i in range(1, self.prec)])

    def coeff_k(self, r: int) -> "Ser":
        return Ser([kpoly(a.as_expr().coeff(k, r) if r else a.as_expr().subs(k, 0)) for a in self.c])

    def at0(self) -> sp.Poly:
        return self.c[0]


def det(M: list[list]):
    """Determinant by expansion along the first row (sizes up to 3)."""
    if len(M) == 1:
        return M[0][0]
    out = None
    for j in range(len(M)):
        term = M[0][j] * det([row[:j] + row[j + 1:] for row in M[1:]])
        term = term if j % 2 == 0 else -term
        out = term if out is None else out + term
    return out


def taylor(expr: sp.Expr, x0, values: dict, rates: dict, prec: int) -> Ser:
    """Taylor series at x_0 of a polynomial in x and the exponential symbols E (E = values[E] * e^{rates[E] t})."""
    e = expr.subs(x, x0 + t)
    for E, lam in rates.items():
        e = e.subs(E, values[E] * sp.exp(lam * t))
    ser = sp.series(e, t, 0, prec).removeO()
    return Ser([kpoly(sp.expand(ser).coeff(t, i)) for i in range(prec)])


def ordf(p: sp.Poly, f: sp.Poly) -> int:
    o = 0
    while not p.is_zero and p.rem(f).is_zero:
        p, o = p.quo(f), o + 1
    return o


def analyse(name: str, basis: list[sp.Expr], rates: dict, R: sp.Expr, seed: int = 1, closed_form=None) -> None:
    t0 = time.perf_counter()
    N, Rk = len(basis), sp.expand(R)
    m = sp.degree(Rk, k)
    g = m - 1
    print(f"== {name}: N = {N}, m = {m}, g = {g}", flush=True)
    rnd = random.Random(seed)
    x0 = sp.Rational(rnd.randint(2, 9), rnd.randint(2, 7))
    values = {E: sp.Rational(rnd.randint(2, 9), rnd.randint(2, 7)) for E in rates}
    prec = ORDER + N
    phis = [taylor(f, x0, values, rates, prec) for f in basis]
    # derivatives of the basis and of e^{kx} (divided by e^{kx}: k^i)
    rows = []
    for i in range(N + 1):
        rows.append(phis)
        phis = [f.d() for f in phis]
    p = min(r.prec for r in rows[N])
    rows = [[Ser(f.c[:p]) for f in r] for r in rows]
    M = [rows[i] + [Ser.const(k**i, p)] for i in range(N + 1)]
    w = det(M) * det(rows[:N]).inv() if N else Ser.const(1, p)
    assert w.coeff_k(N).c[0] == kpoly(1)
    b1 = w.coeff_k(N - 1) if N >= 1 else Ser.const(0, p)
    b2 = w.coeff_k(N - 2) if N >= 2 else Ser.const(0, p)
    w1, w2, w3 = w.d(), w.d().d(), w.d().d().d()
    a1 = -3 * b1.d()
    a0 = -(3 * b2.d() + 3 * b1.d().d() + a1 * b1)
    K = kpoly(k)
    resid = w1 * (3 * K**2) + w2 * (3 * K) + w3 + a1 * (w1 + w * K) + a0 * w
    assert resid.prec >= 2 and all(c.is_zero for c in resid.c), "L psi != k^3 psi"
    q1x0 = a1.at0().as_expr()
    print(f"  L_3 psi = k^3 psi to order t^{resid.prec - 1}; q_1(x_0) = {q1x0}", flush=True)

    # jets of psi_j = psi(omega^j k) at x_0, divided by e^{kx}: (d + k)^i w at t = 0
    jets, cur = [], w
    for _ in range(3):
        jets.append(cur.at0())
        cur = cur.d() + cur * K
    cols = [[e.compose(kpoly(OM**j * k)) for e in jets] for j in range(3)]
    Mj = [[cols[j][i] for j in range(3)] for i in range(3)]
    cof02 = Mj[0][1] * Mj[1][2] - Mj[0][2] * Mj[1][1]  # adj(Mj)[0, 2]
    pnum, pden = kpoly(3 * k**2) * Mj[0][0] * cof02, det(Mj)
    gg = pnum.gcd(pden)
    pnum, pden = pnum.exquo(gg), pden.exquo(gg)
    lc = kpoly(pden.LC())
    pnum, pden = pnum.exquo(lc), pden.exquo(lc)
    assert pden.degree() - pnum.degree() - 2 == -2, "Omega does not have a double pole at P_inf"
    # leading behavior Omega = dk (1 + O(1/k)): leading coefficients agree
    assert pnum.LC() == pden.LC()

    # curve and F_y on the k-line
    # F(z, y) = prod_j (y - R(omega^j k)), a polynomial in y and k^3 = z
    Fyk = sp.Poly(sp.Integer(1), y, k, domain=DOM)
    for j in range(3):
        Fyk = Fyk * sp.Poly(y - Rk.subs(k, OM**j * k), y, k, domain=DOM)
    terms = Fyk.terms()
    assert all(c % 3 == 0 for (_, c), _ in terms)
    F = sp.expand(sum(v * y**b * z ** (c // 3) for (b, c), v in terms))
    assert sp.Poly(F, y).degree() == 3 and sp.Poly(F, y).coeff_monomial(y**2) == 0
    Fy_k = kpoly(sp.diff(F, y).subs({z: k**3, y: Rk}))
    PR = kpoly(Rk)
    assert Fy_k == (PR - PR.compose(kpoly(OM * k))) * (PR - PR.compose(kpoly(OM**2 * k)))
    # phi = (Omega/dk) F_y / (3 k^2): a polynomial
    qn, qr = (pnum * Fy_k).div(pden * kpoly(3 * k**2))
    assert qr.is_zero, "the numerator [adj(y-J)]_13 is not a polynomial on the k-line"
    phi_k = qn
    # phi in C[z, y] of weight <= 2g: solve over Q(sqrt(-3)) by row reduction
    mons = [(a, b) for b in range(3) for a in range(2 * g // 3 + 1) if 3 * a + m * b <= 2 * g]
    deg = max(phi_k.degree(), *(3 * a + m * b for a, b in mons))
    colv = [kpoly(k ** (3 * a)) * PR**b for a, b in mons]
    A = sp.Matrix([[c.as_expr().coeff(k, i) if i else c.as_expr().subs(k, 0) for c in colv]
                   + [phi_k.as_expr().coeff(k, i) if i else phi_k.as_expr().subs(k, 0)] for i in range(deg + 1)])
    from sympy.polys.matrices import DomainMatrix
    dm = DomainMatrix.from_Matrix(A).convert_to(DOM)
    rref, piv = dm.rref()
    assert len(mons) not in piv, "phi is not in C[z, y] with weight <= 2g"
    sol = {}
    for r, pc in enumerate(piv):
        sol[mons[pc]] = DOM.to_sympy(rref[r, len(mons)].element)
    phi = sp.expand(sum(c * z**a * y**b for (a, b), c in sol.items()))
    top = sp.expand(sum(c * z**a * y**b for (a, b), c in sol.items() if 3 * a + m * b == 2 * g))
    free_top = {2: y, 4: z**2, 5: z * y}[m]  # adj(y - J)_{13} of the free operator: zeta^{2g}
    assert sp.expand(top - free_top) == 0, top
    print(f"  [adj(y-J)]_13 = phi(z, y), weight 2g = {2 * g}, top part {top} as for zero coefficients", flush=True)
    # independent: P_m = sum p_j d^j from P psi = R(k) psi, then J from the jets, det(y - J) = F and adj(y - J)_13 = phi
    S = [w]
    for _ in range(m):
        S.append(S[-1].d() + S[-1] * K)
    pc = min(s.prec for s in S)
    S = [Ser(s.c[:pc]) for s in S]
    Rw = w * PR
    pj: dict[int, Ser] = {m: Ser.const(1, pc)}
    for r in range(m - 1, -1, -1):
        acc = Rw.coeff_k(N + r) * (-1)
        for j in range(r + 1, m + 1):
            acc = acc + pj[j] * S[j].coeff_k(N + r)
        pj[r] = acc * (-1)
    check = Rw * (-1)
    for j in range(m + 1):
        check = check + S[j] * pj[j]
    assert all(c.is_zero for c in check.c), "P psi != R(k) psi"
    assert min(p.prec for p in pj.values()) >= 3 and min(a0.prec, a1.prec) >= m + 2

    def tpoly(s: Ser) -> sp.Expr:
        return sum(s.c[i].as_expr() * t**i for i in range(s.prec))

    A1, A0 = tpoly(a1), tpoly(a0)

    def Dj(c: list) -> list:  # derivative of c0 psi + c1 psi' + c2 psi'', with psi''' = (z - a0) psi - a1 psi'
        return [sp.diff(c[0], t) + c[2] * (z - A0), sp.diff(c[1], t) + c[0] - c[2] * A1, sp.diff(c[2], t) + c[1]]

    vec, row1 = [sp.Integer(1), sp.Integer(0), sp.Integer(0)], [sp.Integer(0)] * 3
    for j in range(m + 1):
        row1 = [row1[i] + tpoly(pj[j]) * vec[i] for i in range(3)]
        vec = Dj(vec)
    row2 = Dj(row1)
    row3 = Dj(row2)
    J = sp.Matrix([[sp.expand(e).subs(t, 0) for e in r] for r in (row1, row2, row3)])
    YJ = y * sp.eye(3) - J
    assert sp.Poly(sp.expand(YJ.det() - F), z, y, domain=DOM).is_zero, "det(y - J) != F"
    assert sp.Poly(sp.expand(YJ.adjugate()[0, 2] - phi), z, y, domain=DOM).is_zero, "adj(y - J)_13 != phi"
    print(f"  P_m from P psi = R(k) psi: det(y - J) = F and adj(y - J)_13 = phi exactly (p_{m - 1} = {pj[m - 1].c[0].as_expr()})")
    if m == 2 and pj[1].c[0].is_zero:
        assert sp.Poly(sp.expand(phi - (y + q1x0 / 3)), z, y, domain=DOM).is_zero
        print("  m = 2: phi = y + q_1/3, as in Section 8 (F_2 = 1, alpha_2 = q_1/3)")

    # divisor of dz/F_y = 3 k^2 dk / F_y on the k-line
    assert Fy_k.degree() - 2 - 2 == 2 * g - 2
    gg = Fy_k.gcd(kpoly(3 * k**2))
    bd = Fy_k.exquo(gg)
    facs = bd.factor_list()[1]
    c_total = sum(f.degree() * e for f, e in facs)
    assert c_total == 2 * g  # delta = g
    cq = sorted(e for f, e in facs for _ in range(f.degree()))
    print(f"  dz/F_y: order 2g-2 = {2 * g - 2} at P_inf, poles c_Q = {cq} over the singular points, sum 2 delta = {c_total}")
    defect = sum(f.degree() * ordf(phi_k, f) for f, _ in facs)
    wspec = w.at0()
    degD = wspec.degree()
    assert degD == N
    assert all(ordf(wspec, f) == 0 for f, _ in facs), "D meets the singular preimages"
    assert pnum.rem(wspec).is_zero, "the roots of w(., x_0) are not zeros of Omega"
    degDs = pnum.degree() - degD - sum(f.degree() * ordf(pnum, f) for f, _ in facs)
    assert degD + degDs == 2 * g - defect
    print(f"  Omega: deg D = {degD}, deg D* = {degDs}, sum_Q ord_Q phi = {defect}: "
          f"{degD} + {degDs} - 2 + {defect} - {c_total} = -2 = deg of a differential on the k-line")
    if defect == 0:
        assert degD == g and degDs == g
        print(f"  phi != 0 at the singular points: D and D* have g = {g} points each (Proposition 4.5(iii))")
    else:
        print(f"  phi vanishes at singular points: deg D + deg D* = {degD + degDs} < 2g = {2 * g}")
    if closed_form is not None:
        cf = sp.cancel(closed_form(x0) - pnum.as_expr() / pden.as_expr())
        assert cf == 0
        print("  Omega/dk agrees with the closed form")
    print(f"  ({time.perf_counter() - t0:.1f} s)", flush=True)


def nodal_lame() -> None:
    """The nodal limit of the example m = 2 of Section 8: wp(v) = a^2/sin^2(a v) - a^2/3, w = e^{2 i a v}.

    The curve y^3 + s_0 y = z^2 + t_0 with g_2 = -4 s_0 = 4a^4/3,
    g_3 = 4 t_0 = 8a^6/27 has a node at (z, y) = (0, -a^2/3), the image of w = 0 and w = infinity; P_inf is w = 1.
    On the w-line dz/F_y = dv = dw/(2 i a w), so c_Q = 1 at w = 0 and w = infinity,
    and Omega = (wp(v) - wp(x + c)) dv = phi dz/F_y with phi = y - wp(x + c), which at the node equals
    -a^2/3 - wp(x + c). For a = i kappa and the half period c = pi/(2a) the coefficient
    q_1 = -3 wp(x + c) = 3 kappa^2 sech^2(kappa x) - kappa^2 is real and bounded,
    and phi(node) = kappa^2 sech^2(kappa x) is never zero: the case of Proposition 4.5(iii).
    """
    a = sp.symbols("a", nonzero=True)
    W, X = sp.symbols("w X")
    s0, t0 = -a**4 / 3, 2 * a**6 / 27
    yw = -4 * a**2 * W / (W - 1) ** 2 - a**2 / 3  # a^2/sin^2(a v) - a^2/3 with w = e^{2 i a v}
    zw = sp.cancel(sp.diff(yw, W) * 2 * sp.I * a * W / 2)  # z = wp'(v)/2, d/dv = 2 i a w d/dw
    assert sp.cancel(yw**3 + s0 * yw - zw**2 - t0) == 0
    dz_over_Fy = sp.cancel(sp.diff(zw, W) / (3 * yw**2 + s0))
    assert sp.cancel(dz_over_Fy - 1 / (2 * sp.I * a * W)) == 0
    node = (sp.limit(zw, W, 0), sp.limit(yw, W, 0))
    assert node == (sp.limit(zw, W, sp.oo), sp.limit(yw, W, sp.oo)) == (0, -a**2 / 3)
    Fz, Fy = sp.Integer(-2) * z, 3 * y**2 + s0
    assert [e.subs({z: node[0], y: node[1]}) for e in (Fz, Fy)] == [0, 0]
    # real bounded case: a = i kappa and the half period c = pi/(2a): wp(x + c) = a^2/cos^2(a x) - a^2/3
    kap = sp.symbols("kappa", positive=True)
    wpc = (a**2 / sp.cos(a * X) ** 2 - a**2 / 3).subs(a, sp.I * kap)
    assert sp.simplify(wpc - (-kap**2 / sp.cosh(kap * X) ** 2 + kap**2 / 3)) == 0
    phi_node = sp.simplify(node[1].subs(a, sp.I * kap) - wpc)
    assert sp.simplify(phi_node - kap**2 / sp.cosh(kap * X) ** 2) == 0
    print("== nodal Lame (m = 2): node at (0, -a^2/3) from w = 0, oo; dz/F_y = dw/(2 i a w): c_Q = 1, 1 (2 delta = 2);")
    print(f"   a = i kappa, c = pi/(2a): q_1 = -3 wp(x + c) = {sp.simplify(-3 * wpc)}, phi(node) = {phi_node} != 0")


def main() -> None:
    nodal_lame()
    E1, E2, E3, E4 = sp.symbols("E1 E2 E3 E4")
    kap1, kap2 = sp.Integer(1), sp.Rational(3, 2)

    # rational, cusp y^3 = z^2: Omega = (k^2 - 1/x^2) dk / k^2, the Lame formula (wp(v) - wp(x)) dv of Section 8 with
    # wp(v) = 1/v^2 and k = -1/v
    analyse("rational, V = {x}, R = k^2", [x], {}, k**2, closed_form=lambda x0: (k**2 - 1 / x0**2) / k**2)
    analyse("rational, V = {x}, R = k^4", [x], {}, k**4)
    analyse("rational, V = {x}, R = k^5", [x], {}, k**5)
    analyse("rational, V = {x, x^4 + a x + b}, R = k^5", [x, x**4 + sp.Rational(2, 3) * x - sp.Rational(5, 7)], {},
            k**5)

    # one soliton: V = {E1 + E2}, E1 = e^{kap x}, E2 = e^{omega kap x}; R(kap) = R(omega kap)
    rates1 = {E1: kap1, E2: OM * kap1}
    analyse("one soliton, R = k^2 + omega^2 kap k", [E1 + E2], rates1, k**2 + OM**2 * kap1 * k)
    analyse("one soliton, R = k^4 - kap^3 k", [E1 + E2], rates1, k**4 - kap1**3 * k)
    # two solitons: the second glues kap2 and omega^2 kap2
    rates2 = {E1: kap1, E2: OM * kap1, E3: kap2, E4: OM**2 * kap2}
    r1, r2 = sp.symbols("r1 r2")
    for R in (k**4 + r2 * k**2 + r1 * k, k**5 + sp.Rational(1, 3) * k**4 + r2 * k**2 + r1 * k):
        conds = [R.subs(k, kap1) - R.subs(k, OM * kap1), R.subs(k, kap2) - R.subs(k, OM**2 * kap2)]
        sol = sp.solve([sp.expand(c) for c in conds], [r1, r2], dict=True)[0]
        Rs = sp.expand(R.subs(sol))
        assert sp.expand(Rs.subs(k, kap1) - Rs.subs(k, OM * kap1)) == 0
        analyse(f"two solitons, R of degree {sp.degree(Rs, k)}", [E1 + E2, E3 + E4], rates2, Rs)
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""Test of Proposition 7.3 (operators of any order) for p = 4, m = 5, genus 6.

1. L = d^4 + u2 d^2 + u1 d + u0 and P = (L^{5/4})_+ + c3 (L^{3/4})_+ + c2 (L^{1/2})_+ + c1 (L^{1/4})_+, with the
   fractional powers computed as pseudo-differential operators in jet variables. The stationary equations [P, L] = 0
   are solved for the jets of u0, u1, u2 at x = 0, weight by weight, from random rational initial data. All of this is
   exact rational arithmetic.
2. J is the matrix of P on (psi, psi', psi'', psi''') for L psi = z psi, made traceless by subtracting a polynomial in
   z (that is, by adding a polynomial in L to P). The curve is F(z, y) = det(y - J); its coefficients do not depend
   on x (checked to second order in x).
3. Checked: the entry (1, 4) of adj(y - J) is z^3 plus a combination of the six monomials phi_k = z^a y^b, b <= 3, of
   weight 4a + 5b = 2g - 1 - k, k a gap of <4, 5>. Exact.
4. Checked: the first row of adj(y - J) has exactly g = 6 common zeros on the curve, D(x), and psi(x) = 0 at them
   (the eigenvector of J has first component 0). Numerical, 50 digits.
5. Checked: x moves D(x) on a straight line in the direction of u_1: with du_k = -phi_k dz / F_y,
   d/dx sum_i u_k(P_i) = delta_{k,1} up to sign. Numerical, 50 digits.

Points 3 to 5, with Theorem 2 of Bernatska and Leykin (arXiv:2212.14492), give Proposition 7.3 for these operators.
That theorem itself (the inversion formula with sigma-function coefficients) is not tested here.
"""

import random
from functools import cache

import mpmath as mp
import sympy as sp
from jetlib import dx, jet, jet_matrix, y, z

random.seed(11)
mp.mp.dps = 50
R = sp.Rational
P_ORD, M_ORD = 4, 5
GENUS = (P_ORD - 1) * (M_ORD - 1) // 2
U_NAMES = ("u0", "u1", "u2")
U_WEIGHT = {"u0": 4, "u1": 3, "u2": 2}

PsiDO = dict[int, sp.Expr]


def gbinom(m: int, k: int) -> sp.Rational:
    out = R(1)
    for i in range(k):
        out = out * (m - i) / (i + 1)
    return out


def mul(a: PsiDO, b: PsiDO, cutoff: int) -> PsiDO:
    """Product of pseudo-differential operators, terms d^j with j < cutoff dropped."""
    out: PsiDO = {}
    for m, ca in a.items():
        for n, cb in b.items():
            k = 0
            while m + n - k >= cutoff:
                if m >= 0 and k > m:
                    break
                term = gbinom(m, k) * ca * dx(cb, k)
                out[m + n - k] = sp.expand(out.get(m + n - k, 0) + term)
                k += 1
    return {k: v for k, v in out.items() if v != 0}


def plus(a: PsiDO) -> PsiDO:
    return {k: v for k, v in a.items() if k >= 0}


def add(*ops: tuple[sp.Expr, PsiDO]) -> PsiDO:
    out: PsiDO = {}
    for c, op in ops:
        for k, v in op.items():
            out[k] = sp.expand(out.get(k, 0) + c * v)
    return {k: v for k, v in out.items() if v != 0}


L_OP: PsiDO = {4: sp.Integer(1), 2: jet("u2", 0), 1: jet("u1", 0), 0: jet("u0", 0)}
CUT = -6


@cache
def fourth_root() -> PsiDO:
    """X = L^{1/4} = d + a_1 d^{-1} + a_2 d^{-2} + ..., from X^4 = L."""
    x_op: PsiDO = {1: sp.Integer(1)}
    for k in range(1, -CUT + 1):
        a = sp.Symbol("a")
        trial = {**x_op, -k: a}
        x4 = mul(mul(trial, trial, CUT), mul(trial, trial, CUT), CUT)
        eq = sp.expand(x4.get(3 - k, 0) - L_OP.get(3 - k, 0))
        x_op[-k] = sp.solve(eq, a)[0]
    return x_op


def operators(c: dict[int, sp.Rational]) -> PsiDO:
    x1 = fourth_root()
    x2 = mul(x1, x1, CUT)
    x3 = mul(x2, x1, CUT)
    x5 = mul(L_OP, x1, CUT)
    return add((1, plus(x5)), (c[3], plus(x3)), (c[2], plus(x2)), (c[1], plus(x1)))


def weight(sym: sp.Symbol) -> int:
    name, k = sym.name.rsplit("_", 1)
    return U_WEIGHT[name] + int(k)


def solve_jets(equations: dict[int, sp.Expr], max_weight: int) -> dict[sp.Symbol, sp.Rational]:
    """Jets of u0, u1, u2 at x = 0 up to the given weight, solving dx^r E = 0 weight by weight."""
    values: dict[sp.Symbol, sp.Rational] = {}
    for w in range(2, max_weight + 1):
        unknowns = [jet(nm, w - U_WEIGHT[nm]) for nm in U_NAMES if w - U_WEIGHT[nm] >= 0]
        eqs = []
        for top, e in equations.items():
            if w - top >= 0:
                eqs.append(sp.expand(dx(e, w - top).subs(values)))
        for e in eqs:
            assert e.free_symbols <= set(unknowns), (w, e.free_symbols - set(unknowns))
        sol = sp.linsolve(eqs, unknowns) if eqs else sp.FiniteSet(tuple(unknowns))
        assert sol != sp.EmptySet, f"inconsistent at weight {w}"
        (row,) = list(sol)
        free = sorted(set().union(*(sp.sympify(r).free_symbols for r in row)), key=str)
        pick = {s: R(random.randint(-6, 6), random.randint(1, 4)) for s in free}
        for u_, r in zip(unknowns, row, strict=True):
            values[u_] = sp.Rational(sp.sympify(r).subs(pick))
        print(f"weight {w}: {len(eqs)} equations, {len(free)} free jets")
    return values


def top_row(p_op: PsiDO) -> list[sp.Expr]:
    """P psi in terms of psi, ..., psi''' when psi'''' = z psi - u2 psi'' - u1 psi' - u0 psi."""
    u = [jet("u0", 0), jet("u1", 0), jet("u2", 0), sp.Integer(0)]
    rows = [[sp.Integer(int(i == j)) for j in range(4)] for i in range(4)]
    while len(rows) <= max(p_op):
        prev = rows[-1]
        rows.append([
            sp.expand(dx(prev[r]) + (prev[r - 1] if r else 0) + prev[3] * ((z if r == 0 else 0) - u[r]))
            for r in range(4)
        ])
    return [sp.expand(sum(c * rows[k][r] for k, c in p_op.items())) for r in range(4)]


def main() -> None:
    c = {3: R(random.randint(-5, 5), 3), 2: R(random.randint(-5, 5), 2), 1: R(random.randint(-5, 5), 4)}
    p_op = operators(c)
    comm = add((1, mul(p_op, L_OP, 0)), (-1, mul(L_OP, p_op, 0)))
    assert all(k <= 2 for k in comm), sorted(comm)
    equations = {9 - k: v for k, v in comm.items()}  # [P, L] coefficient of d^k has weight 9 - k
    print("[P, L] has order", max(comm), "; c =", c)

    j0 = jet_matrix(top_row=top_row(p_op), u=[jet("u0", 0), jet("u1", 0), jet("u2", 0), sp.Integer(0)])
    shift = sp.expand(j0.trace() / 4)
    j_sym = j0 - shift * sp.eye(4)
    derivs = [j_sym, j_sym.applyfunc(dx), j_sym.applyfunc(lambda e: dx(e, 2))]
    need = max(weight(s) for d in derivs for e in d for s in e.free_symbols if "_" in s.name)
    values = solve_jets(equations, need)
    j_num = [d.applyfunc(lambda e: sp.expand(e.subs(values))) for d in derivs]
    assert all(e.free_symbols <= {z} for d in j_num for e in d)
    print("trace of J before the shift:", sp.factor(shift.subs(values)))

    eps = sp.Symbol("eps")
    a_mat = y * sp.eye(4) - j_num[0] - eps * j_num[1] - eps**2 / 2 * j_num[2]
    curve = sp.Poly(sp.expand(a_mat.det(method="berkowitz")), eps)
    f_poly = sp.expand(curve.coeff_monomial(1))
    assert all(sp.expand(curve.coeff_monomial(eps**k)) == 0 for k in (1, 2)), "the curve depends on x"
    print("F(z, y) =", f_poly)
    print("det(y - J) does not depend on x (to second order): True")

    # The affine curve is nonsingular: F, F_z and F_y have no common zero. (At infinity the curve has one point,
    # which is nonsingular for every (4, 5) curve with leading terms y^4 - z^5.)
    disc = sp.Poly(sp.resultant(f_poly, sp.diff(f_poly, y), y), z)
    res_z = sp.Poly(sp.resultant(sp.diff(f_poly, y), sp.diff(f_poly, z), y), z)
    common = sp.gcd(disc, res_z)
    assert common.degree() == 0, "the curve is singular"
    print("the curve is nonsingular (exact resultant test); genus", GENUS)

    adj = a_mat.adjugate()
    first_row = [sp.Poly(sp.expand(e), eps) for e in adj.row(0)]
    row0 = [sp.expand(r.coeff_monomial(1)) for r in first_row]
    row1 = [sp.expand(r.coeff_monomial(eps)) for r in first_row]

    # 3. shape of the entry (1, p)
    mons = sorted((4 * a + 5 * b, a, b) for a in range(8) for b in range(4) if 4 * a + 5 * b <= 2 * GENUS - 2)
    assert len(mons) == GENUS
    gaps = [2 * GENUS - 1 - w for w, _, _ in mons]
    entry = sp.Poly(row0[3], z, y)
    allowed = {(a, b) for _, a, b in mons} | {(3, 0)}
    assert set(entry.monoms()) <= allowed, set(entry.monoms()) - allowed
    assert entry.coeff_monomial(z**3) == 1
    coef = {2 * GENUS - 1 - w: -entry.coeff_monomial(z**a * y**b) for w, a, b in mons}
    print(f"gaps {sorted(gaps)}; entry (1,4) = z^3 - sum_k c_k phi_k with c =", dict(sorted(coef.items())))

    # 4. common zeros of the first row on the curve
    res = sp.Poly(sp.resultant(f_poly, row0[3], y), z)
    zs = mp.polyroots([mp.mpf(sp.Rational(e).p) / sp.Rational(e).q for e in res.all_coeffs()], maxsteps=400, extraprec=400)
    fz, fy = sp.diff(f_poly, z), sp.diff(f_poly, y)
    lam = {name: sp.lambdify((z, y), e, "mpmath") for name, e in
           [("F", f_poly), ("Fz", fz), ("Fy", fy)] + [(f"r{i}", row0[i]) for i in range(4)] +
           [(f"d{i}", row1[i]) for i in range(4)] + [("az", sp.diff(row0[3], z)), ("ay", sp.diff(row0[3], y))]}
    points = []
    ycoef = [sp.lambdify(z, e, "mpmath") for e in sp.Poly(f_poly, y).all_coeffs()]
    for z0 in zs:
        ys = mp.polyroots([e(z0) for e in ycoef], maxsteps=400, extraprec=400)
        for y0 in ys:
            if all(abs(lam[f"r{i}"](z0, y0)) < mp.mpf(10) ** -30 for i in range(4)):
                points.append((z0, y0))
    print(f"common zeros of the first row on the curve: {len(points)} (genus {GENUS})")
    assert len(points) == GENUS

    # 5. velocity of the Abel map
    vel = [mp.mpf(0)] * GENUS
    for z0, y0 in points:
        slope = -lam["Fz"](z0, y0) / lam["Fy"](z0, y0)
        zdot = -lam["d3"](z0, y0) / (lam["az"](z0, y0) + lam["ay"](z0, y0) * slope)
        for i, (w, a, b) in enumerate(mons):
            vel[i] += -(z0**a) * y0**b / lam["Fy"](z0, y0) * zdot
    by_gap = {2 * GENUS - 1 - w: vel[i] for i, (w, _, _) in enumerate(mons)}
    for k in sorted(by_gap):
        print(f"  d/dx u_{k}(D(x)) = {mp.nstr(by_gap[k], 15)}")
    sign = mp.sign(mp.re(by_gap[1]))
    assert abs(by_gap[1] - sign) < mp.mpf(10) ** -30
    assert all(abs(by_gap[k]) < mp.mpf(10) ** -30 for k in by_gap if k != 1)
    print(f"x moves D(x) by {int(sign)} times the unit vector of u_1, to 30 digits")


if __name__ == "__main__":
    main()

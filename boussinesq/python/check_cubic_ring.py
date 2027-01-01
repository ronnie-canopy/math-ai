"""Paper 0, 12.6-12.7 (`prop:tracegreen`, `thm:cubicform`): Green's function without a plane curve.

12.6: for a commutative ring A of operators, free of rank p over C[L_p], the corner of J_r is
Tr(r f), and f = sum_i (J_{h_i})_{1p} h_i^v for a trace-dual basis. For the power basis of a
plane curve this is Euler's formula, i.e. Theorem 4.1. Off ramification, if r takes one value c
at the other points of a fibre, (J_r)_{1p} = (r(P) - c) f(P).
12.7: for p = 3 the ring is the Delone-Faddeev ring of a binary cubic form over C[z]; the index
form f(X,Y) gives disc_y F_P = f(X,Y)^2 Disc and vanishes exactly where J_P is derogatory.

Tested against: Schroedinger (p = 2, F/2y, Gesztesy-Holden), the Boussinesq plane curve
(X^3 + S X Y^2 - T Y^3), generic matrices for Euler's formula (p = 3, 4); with no closed form:
the smooth genus-two (3,4,5) frame of notes/paper0-frontiers.md at one x, and the cusp operators
of Rueda and Zurro (arXiv:2311.09988, (47)-(48)) for all x, where psi psi^* is explicit.
Arithmetic: exact (sympy).
Traps: the Delone-Faddeev sign convention (Bhargava-Shankar-Tsimerman (10)-(11)); the minors of
(I, J, K) are taken at one x, which is stronger than the x-free statement in the proof.
Run time: about 4 s on an M-series Mac.
"""

import itertools
import random

import sympy as sp

z, X, Y, yy = sp.symbols("z X Y y")


def delone_faddeev():
    a, b, c, d = sp.symbols("a b c d")
    W = sp.Matrix([[0, -a*c, -a*d], [1, -b, 0], [0, a, 0]])  # columns: w*1, w*w, w*t
    T = sp.Matrix([[0, -a*d, -b*d], [0, 0, -d], [1, 0, c]])
    assert (W*T - T*W).is_zero_matrix  # commutative, hence associative as matrices
    assert (W*T + a*d*sp.eye(3)).is_zero_matrix  # normal basis: w t = -ad
    mats = [sp.eye(3), W, T]
    tr = sp.Matrix(3, 3, lambda i, j: (mats[i]*mats[j]).trace())
    f = a*X**3 + b*X**2*Y + c*X*Y**2 + d*Y**3
    disc = sp.discriminant(f.subs(Y, 1), X)
    assert sp.expand(tr.det() - disc) == 0
    r = X*W + Y*T
    cols = sp.Matrix.hstack(sp.Matrix([1, 0, 0]), r[:, 0], (r*r)[:, 0])
    assert sp.expand(cols.det() - f) == 0  # index form: 1 ^ r ^ r^2 = f(X,Y) 1 ^ w ^ t
    charp = (yy*sp.eye(3) - r).det()
    assert sp.expand(sp.discriminant(charp, yy) - f**2*disc) == 0
    print("Delone-Faddeev table, trace discriminant, index form, disc = f^2 Disc: OK")


def euler(p):
    """sum_i (J^i)_{1p} b_i(y) = adj(y - J)_{1p}: the power-basis case of the dual formula."""
    random.seed(p)
    J = sp.Matrix(p, p, lambda i, j: sum(random.randint(-3, 3)*z**k for k in range(2)))
    F = (yy*sp.eye(p) - J).det()
    Yv = sp.Symbol("Yv")
    q = sp.Poly(sp.cancel((F.subs(yy, Yv) - F)/(Yv - yy)), Yv)
    lhs = sum(q.coeff_monomial(Yv**i)*(J**i)[0, p-1] for i in range(p))
    rhs = (yy*sp.eye(p) - J).adjugate()[0, p-1]
    assert sp.expand(lhs - rhs) == 0
    print(f"Euler dual basis gives adj(y-J)_(1,{p}): OK")


def schroedinger_and_boussinesq():
    S, Tm, R, F = sp.symbols("S T R F")
    # p = 2: basis 1, y with y^2 = R; trace-dual basis (1/2, y/(2R)); corner of J_y is F.
    tr = sp.Matrix([[2, 0], [0, 2*R]])
    dual_y = tr.inv()[1, :]  # coordinates of y^v in the basis (1, y)
    assert sp.simplify(F*(dual_y[0] + dual_y[1]*sp.sqrt(R)) - F/(2*sp.sqrt(R))) == 0
    # p = 3: basis 1, y, y^2 + S is normal and the form is the homogenized curve.
    Wm = sp.Matrix([[0, 0, Tm], [1, 0, 0], [0, 1, 0]])  # y on (1, y, y^2+S): y*y = (y^2+S) - S
    Wm[0, 1] = -S
    Tt = Wm*Wm + S*sp.eye(3)
    assert (Wm*Tt - Tm*sp.eye(3)).applyfunc(sp.expand).is_zero_matrix
    assert Wm[2, 1] == 1 and Wm[1, 1] == 0 and Wm[0, 1] == -S  # a = 1, b = 0, c = S
    assert Tt[1, 2] == Tm and Tt[2, 2] == S and Tt[0, 2] == 0  # d = -T
    print("p=2 gives F/2y; Boussinesq form X^3 + S X Y^2 - T Y^3: OK")


def ring_ops(mult):
    """Arithmetic in a rank-three ring given by multiplication matrices of the basis."""
    def mat(v):
        return sum((v[i]*mult[i] for i in range(3)), sp.zeros(3))

    def mul(u, v):
        return (mat(u)*v).applyfunc(sp.cancel)
    return mat, mul


def projector_test(mult, corners, label):
    """Pi = sum_i h_i^v J_{h_i}, a 3x3 matrix with entries in the ring, is the spectral projector."""
    _mat, mul = ring_ops(mult)
    tr = sp.Matrix(3, 3, lambda i, j: (mult[i]*mult[j]).trace()).applyfunc(sp.cancel)
    duals = [tr.inv()[:, i].applyfunc(sp.cancel) for i in range(3)]
    Js = corners  # J_1 = I, J_w, J_t as matrices (entries in z, maybe x)
    Pi = [[sum((duals[k]*Js[k][i, j] for k in range(3)), sp.zeros(3, 1)) for j in range(3)]
          for i in range(3)]

    def entry_prod(A, B, i, j):
        return sum((mul(A[i][k], B[k][j]) for k in range(3)), sp.zeros(3, 1))
    e1 = sp.Matrix([1, 0, 0])
    for i in range(3):
        for j in range(3):
            assert entry_prod(Pi, Pi, i, j).applyfunc(sp.cancel) == Pi[i][j].applyfunc(sp.cancel)
    trace = (Pi[0][0] + Pi[1][1] + Pi[2][2]).applyfunc(sp.cancel)
    assert trace == e1
    for h in (1, 2):  # J_h Pi = h Pi, with h the basis element as a ring element
        hv = sp.Matrix([0, 0, 0])
        hv[h] = 1
        for i in range(3):
            for j in range(3):
                left = sum((Js[h][i, k]*Pi[k][j] for k in range(3)), sp.zeros(3, 1))
                assert (left - mul(hv, Pi[i][j])).applyfunc(sp.cancel).is_zero_matrix
    print(f"{label}: dual-basis projector is idempotent, trace one, joint eigenprojector: OK")
    return Pi[0][2]


def smooth_345():
    """Codex's smooth (3,4,5) frame at one x: y^2 = z w, y w = z B, w^2 = B y."""
    points = [(1, 2, 4), (2, 6, 18)]
    B = sp.expand(z**2 + sp.interpolate([(i, sp.Rational(j**3, i**2)-i**2) for i, j, _ in points], z))
    Yb = sp.Matrix([[0, 0, z*B], [1, 0, 0], [0, z, 0]])  # columns: y*1, y*y, y*w (as in DF table)
    Wb = sp.Matrix([[0, z*B, 0], [0, 0, B], [1, 0, 0]])
    # Delone-Faddeev data: a = z, b = c = 0, d = -B.
    assert Yb[2, 1] == z and Yb[1, 1] == 0 and Wb[1, 2] == B and Wb[2, 2] == 0
    # Frame matrices at one x, as in check_space_345.py (rows: action on the jet column).
    Ym = Yb.T
    Wm = Wb.T
    rows = []
    for i, j, k in points:
        rows.append(sp.Matrix([[j*k, k, j]])/(z-i))
    C = sp.Matrix.vstack(sp.Matrix([[1, 0, 0]]), *rows)
    (a1, _, _), (b1, _, _) = points
    block = sp.diag(-a1, -b1)*C[1:, 1:].subs(z, 0)
    C = sp.diag(1, block.inv())*C
    J, K = [(C*Tm*C.inv()).applyfunc(sp.cancel) for Tm in (Ym, Wm)]
    assert all(e.is_polynomial(z) for e in [*J, *K])
    corner = projector_test([sp.eye(3), Yb, Wb], [sp.eye(3), J, K], "smooth (3,4,5)")
    # Compare with (z+d) y - c w over 3 y w, i.e. corners times 1/(3y), 1/(3w).
    _mat, mul = ring_ops([sp.eye(3), Yb, Wb])
    three_yw = sp.Matrix([3*z*B, 0, 0])  # y w = z B
    numer = sp.Matrix([0, K[0, 2], J[0, 2]])  # (J_w)_13 y + (J_y)_13 w
    assert mul(corner, three_yw).applyfunc(sp.cancel) == numer.applyfunc(sp.cancel)
    # Regular at the totally ramified point over z = 0: w = s, y = s^2/B, z = s^3/B^2.
    s = sp.Symbol("s")
    zs = s**3/B.subs(z, 0)**2
    for _ in range(6):
        zs = sp.series(s**3/B.subs(z, zs)**2, s, 0, 12).removeO()
    ys = sp.series(s**2/B.subs(z, zs), s, 0, 12).removeO()
    fs = corner[0] + corner[1]*ys + corner[2]*s
    expr = sp.series(fs.subs(z, zs)*sp.diff(zs, s), s, 0, 3).removeO()
    assert all(sp.Poly(sp.expand(expr*s**3), s).coeff_monomial(s**k) == 0 for k in range(3))
    print("smooth (3,4,5): corner formula matches, f dz regular at the ramified point over 0")
    form_tests(J, K, B, "smooth (3,4,5)")


def form_tests(J, K, B, label):
    """Index form zX^3 - BY^3: discriminant, derogatory locus, injectivity at every z."""
    f = z*X**3 - B*Y**3
    disc = sp.factor(-27*z**2*B**2)
    vec = sp.Matrix.hstack(*[M.reshape(9, 1) for M in (sp.eye(3), J, K)])
    g = sp.gcd_list([vec.extract(list(rr), [0, 1, 2]).det() for rr in
                     itertools.combinations(range(9), 3)])
    assert sp.Poly(sp.cancel(g), z).degree() == 0, g  # I, J, K independent at every z0
    random.seed(7)
    for _ in range(3):
        Xp = sum(random.randint(-2, 2)*z**k for k in range(2))
        Yp = sum(random.randint(-2, 2)*z**k for k in range(2)) or 1
        P = Xp*J + Yp*K
        charp = (yy*sp.eye(3) - P).det()
        val = sp.expand(f.subs({X: Xp, Y: Yp}))
        assert sp.expand(sp.discriminant(charp, yy) - val**2*disc) == 0
        vecp = sp.Matrix.hstack(*[M.reshape(9, 1).applyfunc(sp.expand) for M in (sp.eye(3), P, P*P)])
        gp = sp.gcd_list([vecp.extract(list(rr), [0, 1, 2]).det() for rr in
                          itertools.combinations(range(9), 3)])
        assert sp.degree(sp.cancel(gp/val), z) == 0 if val != 0 else gp == 0
    # The two generators: y^3 = z^2 B and w^3 = z B^2, singular exactly over z = 0 and B = 0.
    assert sp.expand((yy*sp.eye(3) - J).det() - (yy**3 - z**2*B)) == 0
    assert sp.expand((yy*sp.eye(3) - K).det() - (yy**3 - z*B**2)) == 0
    assert (J.subs(z, 0)**2).is_zero_matrix and J.subs(z, 0).rank() == 1
    print(f"{label}: disc_y F_P = f(X,Y)^2 Disc, derogatory locus = zeros of f(X,Y): OK")


def cusp():
    """Rueda-Zurro (47)-(48): L = d^3 - 6/x^2 d + 12/x^3, orders 4 and 5, for all x."""
    x, t = sp.symbols("x t", nonzero=True)
    u = sp.Matrix([[0, 1, 0], [0, 0, 1], [z-12/x**3, 6/x**2, 0]])
    rows = [sp.Matrix([[1, 0, 0]])]
    for _ in range(5):
        rows.append(rows[-1].diff(x)+rows[-1]*u)

    def matrix(row):
        nxt = row.diff(x)+row*u
        return sp.Matrix.vstack(row, nxt, nxt.diff(x)+nxt*u).applyfunc(sp.cancel)
    j = matrix(rows[4]-8*rows[2]/x**2+24*rows[1]/x**3-24*rows[0]/x**4)
    k = matrix(rows[5]-10*rows[3]/x**2+40*rows[2]/x**3-80*rows[1]/x**4+80*rows[0]/x**5)
    B = z**2
    assert (j*k - z*B*sp.eye(3)).applyfunc(sp.cancel).is_zero_matrix
    assert (j*j - z*k).applyfunc(sp.cancel).is_zero_matrix
    assert (k*k - B*j).applyfunc(sp.cancel).is_zero_matrix
    Yb = sp.Matrix([[0, 0, z*B], [1, 0, 0], [0, z, 0]])
    Wb = sp.Matrix([[0, z*B, 0], [0, 0, B], [1, 0, 0]])
    corner = projector_test([sp.eye(3), Yb, Wb], [sp.eye(3), j, k], "cusp, all x")
    # On the branch y = t^4, w = t^5, z = t^3 the corner must be psi psi^*.
    f_t = (corner[0] + corner[1]*t**4 + corner[2]*t**5).subs(z, t**3)
    target = (1 - 2/(x*t)**2 + 4/(x*t)**3)/(3*t**2)
    assert sp.cancel(f_t - target) == 0
    # One-point formula: r = w - t^5 (value 0 at P) ... use r with equal values at the other two.
    om = sp.exp(2*sp.pi*sp.I/3)
    vals = [(t*om**n) for n in range(3)]
    yv, wv = [v**4 for v in vals], [v**5 for v in vals]
    Xr, Yr = sp.simplify(wv[1]-wv[2]), sp.simplify(yv[2]-yv[1])  # r = Xr y + Yr w, r(P1)=r(P2)
    r_corner = Xr*j[0, 2] + Yr*k[0, 2]
    jump = sp.simplify(Xr*(yv[0]-yv[1]) + Yr*(wv[0]-wv[1]))
    assert sp.simplify((r_corner/jump).subs(z, t**3) - target) == 0
    print("cusp: dual-basis corner = psi psi^*, and the one-point formula: OK")
    vec = sp.Matrix.hstack(*[M.reshape(9, 1) for M in (sp.eye(3), j, k)])
    minors = [vec.extract(list(rr), [0, 1, 2]).det() for rr in
              itertools.combinations(range(9), 3)]
    assert any(sp.cancel(m.subs(z, 0)) != 0 for m in minors)
    print("cusp: I, J, K independent at z = 0 (the injectivity used in the proof)")


def main():
    delone_faddeev()
    euler(3)
    euler(4)
    schroedinger_and_boussinesq()
    smooth_345()
    cusp()
    print("ALL PASS")


if __name__ == "__main__":
    main()

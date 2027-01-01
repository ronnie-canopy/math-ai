"""Independent energies, and exactly prescribed eigenvalues for compact support (Proposition IV.2.5, Theorem IV.2.6).

For different real lam_1, ..., lam_N let V be the real span in su(B)^N of (Ad(Phi_j(x)^-1) X)_j and (Ad(Phi_j(x)^-1)
Y)_j, where Phi_j is the transfer matrix of v' = A v, A = E - lam_j Y - (q_1/2) X - p Y (see check_control.py). V is, up
to a translation, the range of the derivative of (q_1, p) -> (transfer matrices at lam_1, ..., lam_N). Proposition 5.15:
    dim V = 8 N - #{m <= 3 N - 4 : 3 does not divide m, and an operator of order m commutes with L_3}.

 A. Exact: for a matrix P = J(F, G) (first paper, Section 3) in the jets of Theorem 5.14, tr(P Y) = i F, tr(P X) = 2 G,
    and P' = [A, P] if and only if E_1 = E_2 = 0; and U(z) = sum_j prod_{l != j} (z - z_l) (F_j, G_j) satisfies E_1 =
    E_2 = 0 for all z if every (F_j, G_j) does at z_j and sum_j (F_j, G_j) = 0.
 B. Exact ranks over the rationals, N = 1, ..., 6: zero coefficients (operators of all orders commute),
    the genus-one and genus-four examples of check_commuting.py (orders 2, 4, 5, 7, ... and 5, 8, 10, 11, ...),
    and polynomial coefficients with which no operator commutes.
    For analytic coefficients V is spanned by the derivatives at one point, which are rational.
 C. Numerical: the rank 8 N for a pair of compact support, also at energies lam and -lam and at 0,
    and the rank 6 N + 2 for zero coefficients, from the differential equation.
 D. Numerical: the step of the proof of Theorem 5.16 that removes eigenvalues. A pair with the eigenvalues -8, 3,
    20 is changed a little, with -8 and 3 fixed, and 20 is no eigenvalue any more; the Levinson-type formula counts two.
"""

from collections.abc import Callable, Sequence
from math import comb

import numpy as np
import sympy as sp
from check_boundary_xi import Potential, zeta_plus
from check_commuting import d as d_elliptic
from check_commuting import g2, g3, gam, p0, w, wp
from check_control import FORM, FOUND, E, X, Y, family, solve
from check_scattering import (
    A_SUPPORT,
    POT,
    continuous_variation,
    right_coefficients,
    unused,
)
from flint import fmpq, fmpq_mat
from scipy.integrate import solve_ivp

I = sp.I
Jet = list[tuple[fmpq, fmpq]]  # values of the derivatives of (q_1, p) at one point


# ---------------------------------------------------------------- A
def linear_equations(f: sp.Expr, g: sp.Expr, q: sp.Expr, q0: sp.Expr, z: sp.Expr,
                     x: sp.Symbol) -> tuple[sp.Expr, sp.Expr]:
    """E_1 and E_2 of the first paper, Section 3."""
    def dx(e: sp.Expr, n: int = 1) -> sp.Expr:
        return sp.diff(e, x, n)

    e1 = 2 * dx(g, 3) + 2 * q * dx(g) + dx(q) * g - 3 * (z - q0) * dx(f) + 2 * dx(q0) * f
    e2 = (dx(f, 5) / 6 + sp.Rational(5, 6) * q * dx(f, 3) + sp.Rational(5, 4) * dx(q) * dx(f, 2)
          + (sp.Rational(3, 4) * dx(q, 2) + sp.Rational(2, 3) * q**2) * dx(f)
          + (dx(q, 3) / 6 + sp.Rational(2, 3) * q * dx(q)) * f + 3 * (z - q0) * dx(g) - dx(q0) * g)
    return e1, e2


def part_a() -> None:
    print("== A: the identities of the proof (exact)")
    x, lam = sp.symbols("x lambda", real=True)
    funcs = sp.symbols("q p F G", cls=sp.Function)
    q, p, f, g = (fn(x) for fn in funcs)
    z, q0 = -I * lam, I * p
    companion = sp.Matrix([[0, 1, 0], [0, 0, 1], [z - q0 - sp.diff(q, x) / 2, -q, 0]])
    rows = [sp.Matrix([[sp.diff(f, x, 2) / 6 + sp.Rational(2, 3) * q * f - sp.diff(g, x), g - sp.diff(f, x) / 2, f]])]
    for _ in range(2):
        rows.append(sp.diff(rows[-1], x) + rows[-1] * companion)
    # usual jets -> jets of 5.14
    change = sp.eye(3) + q / 2 * sp.Matrix(3, 3, lambda r, c: 1 if (r, c) == (2, 0) else 0)
    mat = (change * sp.Matrix.vstack(*rows) * change.inv()).applyfunc(sp.expand)
    assert sp.expand((mat * Y).trace() - I * f) == 0 and sp.expand((mat * X).trace()
                                                                   - 2 * g) == 0 and sp.expand(mat.trace()) == 0
    generator = E - lam * Y - q / 2 * X - p * Y
    defect = (sp.diff(mat, x) - generator * mat + mat * generator).applyfunc(sp.expand)
    e1, e2 = linear_equations(f=f, g=g, q=q, q0=q0, z=z, x=x)
    top = {sp.Derivative(g, (x, 3)): sp.solve(e1, sp.Derivative(g, (x, 3)))[0]}
    top[sp.Derivative(f, (x, 5))] = sp.solve(e2, sp.Derivative(f, (x, 5)))[0]

    def on_solutions(e: sp.Expr) -> sp.Expr:
        fourth = sp.diff(top[sp.Derivative(g, (x, 3))], x)
        return sp.expand(e.subs(sp.Derivative(g, (x, 4)), fourth).subs(top).doit())

    assert defect.applyfunc(on_solutions) == sp.zeros(3, 3)
    assert any(defect[r, c] != 0 for r in range(3) for c in range(3))
    print("   P = J(F, G): tr(P Y) = i F, tr(P X) = 2 G, tr P = 0, and P' = [A, P] if E_1 = E_2 = 0")
    # the polynomial U(z): with E_i(z; F, G) = E_i(z_j; F, G) + 3 (z_j - z) (F', -G')
    zz = sp.symbols("z")
    zs = sp.symbols("z1:4")
    functions = sp.symbols("f1 g1 f2 g2 f3 g3", cls=sp.Function)
    pairs = [(functions[2 * j](x), functions[2 * j + 1](x)) for j in range(3)]
    coeff = [sp.prod([zz - zs[k] for k in range(3) if k != j]) for j in range(3)]
    total = [sum(c * pr[i] for c, pr in zip(coeff, pairs, strict=True)) for i in range(2)]
    lhs = linear_equations(f=total[0], g=total[1], q=q, q0=q0, z=zz, x=x)
    rhs = [sum(c * linear_equations(f=pr[0], g=pr[1], q=q, q0=q0, z=zj, x=x)[i]
               for c, pr, zj in zip(coeff, pairs, zs, strict=True))
           for i in range(2)]
    full = sp.prod([zz - zj for zj in zs])
    sums = [sum(pr[i] for pr in pairs) for i in range(2)]
    assert sp.expand(lhs[0] - rhs[0] + 3 * full * sp.diff(sums[0], x)) == 0
    assert sp.expand(lhs[1] - rhs[1] - 3 * full * sp.diff(sums[1], x)) == 0
    print("   E_i(z; U) = sum_j prod (z - z_l) E_i(z_j; F_j, G_j) -/+ 3 prod_j (z - z_j) (sum F_j, sum G_j)'")


# ---------------------------------------------------------------- B
def derivatives(q: sp.Expr, p: sp.Expr, dx: Callable[[sp.Expr], sp.Expr], at: list[tuple[sp.Symbol, sp.Expr]],
                order: int) -> Jet:
    out: Jet = []
    for _ in range(order):
        values = [sp.Rational(sp.nsimplify(e.subs(at))) for e in (sp.sympify(q), sp.sympify(p))]
        out.append((fmpq(int(values[0].p), int(values[0].q)), fmpq(int(values[1].p), int(values[1].q))))
        q, p = dx(q), dx(p)
    return out


Gauss = tuple[fmpq, fmpq]
Mat = list[list[Gauss]]


def mul(a: Gauss, b: Gauss) -> Gauss:
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def add(a: Gauss, b: Gauss, s: fmpq | int = 1) -> Gauss:
    return a[0] + s * b[0], a[1] + s * b[1]


def bracket(a: Mat, b: Mat) -> Mat:
    zero: Gauss = (fmpq(0), fmpq(0))
    out = [[zero] * 3 for _ in range(3)]
    for r in range(3):
        for c in range(3):
            for k in range(3):
                out[r][c] = add(add(out[r][c], mul(a[r][k], b[k][c])), mul(b[r][k], a[k][c]), fmpq(-1))
    return out


def number(m: sp.Matrix) -> Mat:
    return [[(fmpq(int(sp.re(m[r, c]))), fmpq(int(sp.im(m[r, c])))) for c in range(3)] for r in range(3)]


def combine(terms: Sequence[tuple[fmpq, Mat]]) -> Mat:
    return [[(sum((s * m[r][c][0] for s, m in terms), fmpq(0)), sum((s * m[r][c][1] for s, m in terms), fmpq(0)))
             for c in range(3)] for r in range(3)]


NE, NX, NY = (number(m=m) for m in (E, X, Y))


def span_rows(jet: Jet, lam: fmpq, order: int) -> list[list[fmpq]]:
    """Rows: the derivatives of order 0, ..., order - 1 at the point of Ad(Phi^-1) X and Ad(Phi^-1) Y,
    18 real coordinates each.

    The derivative of Ad(Phi^-1) M is Ad(Phi^-1)(M' - [A, M]). M is kept as its own Taylor jet at the point."""
    binom = [[fmpq(comb(n, k)) for k in range(order)] for n in range(order)]
    gens = [combine(terms=[(fmpq(-1, 2) * q, NX), (-p, NY)] + ([(fmpq(1), NE), (-lam, NY)] if n == 0 else []))
            for n, (q, p) in enumerate(jet)]
    active = [i for i, m in enumerate(gens) if any(a or b for row in m for a, b in row)]
    rows: list[list[fmpq]] = []
    for start in (NX, NY):
        zero = combine(terms=[(fmpq(0), NX)])
        taylor = [start] + [zero] * (order - 1)
        for k in range(order):
            rows.append([part for line in taylor[0] for entry in line for part in entry])
            left = order - 1 - k
            taylor = [combine(terms=[(fmpq(1), taylor[n + 1])]
                              + [(-binom[n][i], bracket(a=gens[i], b=taylor[n - i])) for i in active if i <= n])
                      for n in range(left)]
    return rows


def exact_rank(blocks: Sequence[list[list[fmpq]]], order: int) -> int:
    # Each block stacks the X and Y derivatives. Take the same prefix of both.
    stride = len(blocks[0]) // 2
    rows = [[entry for block in blocks for entry in block[start + i]]
            for start in (0, stride) for i in range(order)]
    return fmpq_mat(rows).rank()


def part_b() -> None:
    print("\n== B: exact ranks, against 8 N - #{orders m <= 3 N - 4 of commuting operators, 3 not dividing m}")
    x = sp.symbols("x")
    energies = (2, -2, 0, 1, -5, 3)
    # a rational point of wp'^2 = 4 wp^3 - g2 wp - g3: w = 1, wp = 1, g2 = 2 gives g3 = 1
    point: list[tuple[sp.Symbol, sp.Expr]] = [(w, sp.Integer(1)), (wp, sp.Integer(1)), (g2, sp.Integer(2)),
                                              (g3, sp.Integer(1)),
                                              (gam, sp.Rational(2, 3)), (p0, sp.Rational(1, 5))]
    q_one = -3 * w + sp.Rational(3, 4) * gam**2
    cases: list[tuple[str, sp.Expr, sp.Expr, bool, Callable[[int], bool]]] = [
        ("zero coefficients", sp.Integer(0), sp.Integer(0), False, lambda m: True),
        ("constant coefficients", sp.Rational(7, 3), sp.Rational(1, 2), False, lambda m: True),
        ("genus one", q_one, -gam / 2 * q_one + p0, True, lambda m: m >= 2),
        ("genus four", -24 * w, sp.Integer(0), True, lambda m: m in (5, 8) or m >= 10),
        ("q_1 = x^2 + 1, p = x", x**2 + 1, x, False, lambda m: False),
        ("q_1 = 0, p = x^3 - x", sp.Integer(0), x**3 - x, False, lambda m: False),
    ]
    for name, q, p, elliptic, commutes in cases:
        dx = d_elliptic if elliptic else (lambda e: sp.diff(e, x))
        at = point if elliptic else [(x, sp.Rational(1, 3))]
        found, expected = [], []
        # Derivative k uses only jets through k, independent of later truncation.
        depth = 4 * len(energies) + 6
        jet = derivatives(q=q, p=p, dx=dx, at=at, order=depth)
        blocks = [span_rows(jet, fmpq(lam), depth) for lam in energies]
        for n in range(1, len(energies) + 1):
            order = 4 * n + 6
            found.append(exact_rank(blocks[:n], order))
            expected.append(8 * n - sum(1 for m in range(1, 3 * n - 3) if m % 3 and commutes(m)))
        print(f"   {name}: rank {found}, formula {expected}")
        assert found == expected


# ---------------------------------------------------------------- C
def numerical_rank(pot: Potential, lams: Sequence[float], points: int = 241) -> np.ndarray:
    """Singular values, divided by the largest, of the samples of (Ad(Phi_j(x)^-1) X)_j, (Ad(Phi_j(x)^-1) Y)_j."""
    e, xm, y, form = (np.array(m.tolist(), dtype=complex) for m in (E, X, Y, FORM))
    grid = np.linspace(-A_SUPPORT, A_SUPPORT, points)
    blocks = []
    for lam in lams:
        def rhs(x: float, v: np.ndarray, lam: float = lam) -> np.ndarray:
            return ((e - lam * y - pot[0](x) / 2 * xm - pot[2](x) * y) @ v.reshape(3, 3)).ravel()

        phi = solve_ivp(rhs, (-A_SUPPORT, A_SUPPORT), np.eye(3, dtype=complex).ravel(), t_eval=grid, rtol=1e-12,
                        atol=1e-13,
                        method="DOP853").y.T.reshape(-1, 3, 3)
        inverse = np.linalg.inv(form) @ phi.conj().transpose(0, 2, 1) @ form
        block = np.concatenate([inverse @ m @ phi for m in (xm, y)]).reshape(2 * points, 9)
        blocks.append(np.hstack([block.real, block.imag]))
    values = np.linalg.svd(np.hstack(blocks), compute_uv=False)
    return values / values[0]


def part_c() -> None:
    print("\n== C: the rank for compact support, from the differential equation")
    zero: Potential = (unused, unused, unused, unused)
    for lams in ((4.0, -4.0), (4.0, -4.0, 0.0)):
        n = len(lams)
        for name, pot, rank in (("bumps", POT, 8 * n), ("zero", zero, 6 * n + 2)):
            s = numerical_rank(pot=pot, lams=lams)
            print(f"   {name}, lam = {lams}: singular values number {rank} and {rank + 1}: {s[rank - 1]:.1e}, {s[rank]:.1e}")
            assert s[rank - 1] > 1e3 * s[rank]


# ---------------------------------------------------------------- D
def coordinate(lam: float, c: np.ndarray) -> np.ndarray:
    """The coordinate gamma = (Im(zeta^2 D conj(beta)) / |beta|^2, alpha / beta) in R^3 of the proof;
    gamma = 0 at eigenvalues."""
    d, alpha, beta = right_coefficients(lam=lam, pot=family(c=c))
    first = (zeta_plus(lam) ** 2 * d * np.conj(beta)).imag / abs(beta) ** 2
    return np.array([first, (alpha / beta).real, (alpha / beta).imag])


def part_d() -> None:
    print("\n== D: an eigenvalue is removed, the two others are kept")
    lams = (-8.0, 3.0, 20.0)
    start = solve(lams=lams, targets=(None, None, None), start=np.array(FOUND[lams]))
    step = 1e-4
    tangent = (coordinate(lam=20.0 + step, c=start) - coordinate(lam=20.0 - step, c=start)) / (2 * step)
    relation = [abs(np.cbrt(lam) ** 2 * abs(v[1]) ** 2
                    - 2 * (zeta_plus(lam) ** 2 * v[0] * np.conj(v[2])).real) / np.linalg.norm(v) ** 2
                for lam in (-5.0, 7.0) for v in [right_coefficients(lam=lam, pot=family(c=start))]]
    print(f"   relation of Proposition 5.12(i) at two energies: {max(relation):.1e}; d gamma / d lam at 20: {np.round(tangent, 5)}")
    assert max(relation) < 1e-8
    # a direction orthogonal to the tangent, so that the curve gamma(lam) misses the origin
    direction = np.linalg.svd(tangent[None, :])[2][1]
    changed = start.copy()
    eps = 0.03
    for _ in range(12):  # Newton steps of minimal norm for gamma(-8) = gamma(3) = 0, gamma(20) = eps * direction
        target = np.concatenate([np.zeros(6), eps * direction])
        value = np.concatenate([coordinate(lam=lam, c=changed) for lam in lams]) - target
        if np.max(np.abs(value)) < 1e-11:
            break
        h = 1e-5
        jac = np.column_stack([np.concatenate([(coordinate(lam=lam, c=changed + h * unit)
                                                - coordinate(lam=lam, c=changed - h * unit)) / (2 * h)
                                               for lam in lams]) for unit in np.eye(changed.size)])
        assert np.linalg.matrix_rank(jac, tol=1e-6) == 9, "the derivative is onto R^9"
        changed = changed - np.linalg.pinv(jac) @ value
    print(f"   residual {np.max(np.abs(value)):.1e}; largest change of one of the 18 coefficients: {np.max(np.abs(changed - start)):.4f}")
    assert np.max(np.abs(value)) < 1e-9
    window = np.linspace(18.0, 22.0, 161)
    before, after = (min(float(np.linalg.norm(coordinate(lam=float(lam), c=c))) for lam in window)
                     for c in (start, changed))
    print(f"   min |gamma| for 18 <= lam <= 22: {before:.1e} before, {after:.1e} after")
    assert before < 1e-9 and after > eps / 2
    ks = np.concatenate([np.linspace(-20.0, -0.01, 300), np.linspace(0.01, 20.0, 300)])
    for name, c, known in (("before", start, lams), ("after", changed, lams[:2])):
        count = continuous_variation(ks=ks, pot=family(c=c), eigenvalues=known) / np.pi + 2 / 3
        print(f"   number of eigenvalues {name}: {count:.9f}")
        assert abs(count - len(known)) < 1e-6


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
    print("\nALL PASS")

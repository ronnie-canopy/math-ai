"""Prescribed transfer matrices at several energies, and several eigenvalues for compact support (paper 2, Theorem 5.14).

In the jets v = (u, u', u'' + (1/2) q_1 u) the equation H u = lam u is
    v' = (E - lam Y - (q_1 / 2) X - p Y) v,   E = e_12 + e_23, X = e_21 + e_32, Y = i e_31,
and B(u, w) = v_3 conj(w_1) - v_2 conj(w_2) + v_1 conj(w_3) has constant coefficients. Theorem 5.14: for distinct real
lam_1, ..., lam_N, any a > 0 and any g_1, ..., g_N in SU(B) there are smooth real q_1, p with support in (-a, a) whose
transfer matrix from -a to a at lam_j is g_j for every j. So every finite set of real numbers other than 0 consists of
eigenvalues of H for suitable coefficients with support in [-a, a].

 A. Exact: the system in these jets and the invariance of B; the relations of the proof: Ad(e^(sX)) E = E - s H - (s^2/2) X,
    Ad(e^(sX)) Y = Y, Ad(e^(sH)) E = e^s E, Ad(e^(sH)) Y = e^(-2s) Y with H = e_11 - e_33; E - X generates a circle;
    Y = i e_3 B(., e_3); E, X, Y generate su(B), of dimension 8; the average of Ad(k) Y over the maximal compact subgroup.
 B. Exact (rational lam_j): the smallest subspace of su(B)^N that contains (X, ..., X), (Y, ..., Y) and is invariant
    under the adjoint action of these two and of (E - lam_1 Y, ..., E - lam_N Y) is everything, dimension 8 N, for N = 1, ..., 4;
    with two equal lam_j it is not.
 C. Numerical: smooth q_1, p with support in [-3/2, 3/2] and the two eigenvalues -8 and 3, and others with -8, 3 and 20,
    found by a Gauss-Newton iteration; D and the number of eigenvalues (Proposition 5.12(v)) from the differential equation.
 D. Numerical: prescribed values of D at two energies that are not eigenvalues.
"""

import itertools

import numpy as np
import sympy as sp
from check_boundary_xi import Potential, zeta_plus
from check_scattering import (
    A_SUPPORT,
    bump,
    continuous_variation,
    dbump,
    jost,
    right_coefficients,
    unused,
)
from scipy.optimize import least_squares

I = sp.I


def unit(i: int, j: int) -> sp.Matrix:
    return sp.Matrix(3, 3, lambda r, c: 1 if (r, c) == (i - 1, j - 1) else 0)


E = unit(i=1, j=2) + unit(i=2, j=3)
X = unit(i=2, j=1) + unit(i=3, j=2)
Y = I * unit(i=3, j=1)
H = unit(i=1, j=1) - unit(i=3, j=3)
FORM = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])  # B(v, w) = w^* FORM v


def bracket(a: sp.Matrix, b: sp.Matrix) -> sp.Matrix:
    return a * b - b * a


def in_algebra(a: sp.Matrix) -> bool:
    return sp.simplify(a.H * FORM + FORM * a) == sp.zeros(3, 3) and sp.simplify(a.trace()) == 0


def coordinates(a: sp.Matrix) -> list[sp.Expr]:
    """The 18 real coordinates of a complex 3 x 3 matrix."""
    return [part for entry in a for part in (sp.re(entry), sp.im(entry))]


def generated(controls: list[list[sp.Matrix]], acting: list[list[sp.Matrix]]) -> int:
    """Dimension of the smallest subspace that contains `controls` and is invariant under ad of `acting` (N-tuples)."""
    basis: list[list[sp.Matrix]] = []
    rows: list[list[sp.Expr]] = []
    queue = list(controls)
    while queue:
        item = queue.pop(0)
        row = [c for m in item for c in coordinates(a=m)]
        if sp.Matrix([*rows, row]).rank() > len(rows):
            rows.append(row)
            basis.append(item)
            queue += [[bracket(a=a, b=b) for a, b in zip(act, item, strict=True)] for act in acting]
    return len(basis)


def part_a() -> None:
    print("== A: the system and the relations of the proof (exact)")
    x, lam = sp.symbols("x lambda", real=True)
    q_fun, p_fun, u_fun = sp.symbols("q p u", cls=sp.Function)
    q, p, u = q_fun(x), p_fun(x), u_fun(x)
    v = sp.Matrix([u, sp.diff(u, x), sp.diff(u, x, 2) + q * u / 2])
    third = -I * (lam + p) * u - q * sp.diff(u, x) - sp.diff(q, x) * u / 2  # u''' from H u = lam u
    generator = E - lam * Y - q / 2 * X - p * Y
    assert (sp.diff(v, x) - generator * v).subs(sp.Derivative(u, (x, 3)), third).applyfunc(sp.expand) == sp.zeros(3, 1)
    for m in (E, X, Y, H):
        assert in_algebra(a=m)
    s = sp.symbols("s", real=True)
    for gen, target, expected in ((X, E, E - s * H - s**2 / 2 * X), (X, Y, Y), (H, E, sp.exp(s) * E), (H, Y, sp.exp(-2 * s) * Y)):
        g = (s * gen).exp()
        assert (g * target * (-s * gen).exp() - expected).applyfunc(sp.simplify) == sp.zeros(3, 3)
    assert bracket(a=X, b=Y) == sp.zeros(3, 3)
    mu = sp.symbols("mu")
    assert sp.expand((mu * sp.eye(3) - (E - X)).det() - mu * (mu**2 + 2)) == 0
    vec = sp.Matrix(sp.symbols("v1:4"))
    e3 = sp.Matrix([0, 0, 1])
    assert Y * vec == I * e3 * (e3.H * FORM * vec)[0]
    assert generated(controls=[[X], [Y]], acting=[[E], [X], [Y]]) == 8
    print("   v' = (E - lam Y - (q/2) X - p Y) v; E, X, Y, H in su(B); the adjoint actions; E - X has the eigenvalues 0, +-i sqrt 2;")
    print("   Y = i e_3 B(., e_3); E, X, Y generate an algebra of dimension 8 = dim su(1, 2)")
    # the average of Ad(k) Y over the stabilizer K of the positive vector u0 = (1, 0, 1)/sqrt 2: i v B(., v) for v = k e_3
    th, al, be = sp.symbols("theta alpha beta", real=True)
    u0, w1, w2 = sp.Matrix([1, 0, 1]) / sp.sqrt(2), sp.Matrix([1, 0, -1]) / sp.sqrt(2), sp.Matrix([0, 1, 0])
    null = (u0 + sp.exp(I * al) * sp.cos(th) * w1 + sp.exp(I * be) * sp.sin(th) * w2) / sp.sqrt(2)
    assert sp.simplify((null.H * FORM * null)[0]) == 0
    mat = (I * null * null.H * FORM).applyfunc(lambda e: sp.expand(e.rewrite(sp.cos)))
    weight = 2 * sp.sin(th) * sp.cos(th) / (2 * sp.pi) ** 2  # the invariant measure of the sphere in C^2

    def mean(e: sp.Expr) -> sp.Expr:
        inner = sp.integrate(sp.integrate(sp.expand(e * weight), (al, 0, 2 * sp.pi)), (be, 0, 2 * sp.pi))
        return sp.simplify(sp.integrate(inner, (th, 0, sp.pi / 2)))

    avg = mat.applyfunc(mean)
    frame = sp.Matrix.hstack(u0, w1, w2)
    diag = (frame.inv() * avg * frame).applyfunc(sp.simplify)
    print(f"   the average of Ad(k) Y over the maximal compact subgroup is diagonal in the basis u0, w1, w2: {list(diag.diagonal())}")
    assert diag == sp.diag(diag[0, 0], diag[1, 1], diag[1, 1]) and diag[0, 0] == I / 2 and sp.simplify(diag.trace()) == 0


def part_b() -> None:
    print("\n== B: the invariant subspace generated by the two controls in su(B)^N (exact rank)")
    for lams in ([2], [2, -1], [0, 1, -3], [1, 2, -2, 5], [2, 2]):
        n = len(lams)
        drift = [E - lam * Y for lam in lams]
        dim = generated(controls=[[X] * n, [Y] * n], acting=[drift, [X] * n, [Y] * n])
        print(f"   lam = {lams}: dimension {dim} of {8 * n}")
        assert (dim == 8 * n) == (len(set(lams)) == n)


# ---------------------------------------------------------------- numerical
CENTERS: np.ndarray = np.linspace(-1.0, 1.0, 9)
WIDTH: float = 0.5
# Solutions found by `solve` from the start 12 exp(-3 x_i^2) for q_1 and a linear function for p (60 and 53 steps), rounded;
# the script starts from these rounded values, at which D is not small, and solves again.
FOUND: dict[tuple[float, ...], list[float]] = {
    (-8.0, 3.0): [1.68, 7.57, 5.65, 3.88, 5.84, 6.29, 1.83, -0.14, 12.34, -0.76, -7.48, -0.2, 2.14, -2.3, -2.65, 0.92, 3.31, -5.17],
    (-8.0, 3.0, 20.0): [-0.34, 8.24, 4.84, 0.55, 5.21, 10.11, 5.17, 0.0, 15.2, 3.38, -3.7, 0.3, 1.76, -1.68, -3.0, -4.14, -3.64, -8.7],
}


def family(c: np.ndarray) -> Potential:
    """q_1 and p as sums of nine bumps each, with support in [-3/2, 3/2]."""
    cq, cp = c[: CENTERS.size], c[CENTERS.size:]
    return (lambda x: float(sum(w * bump((x - m) / WIDTH) for w, m in zip(cq, CENTERS, strict=True))),
            lambda x: float(sum(w / WIDTH * dbump((x - m) / WIDTH) for w, m in zip(cq, CENTERS, strict=True))),
            lambda x: float(sum(w * bump((x - m) / WIDTH) for w, m in zip(cp, CENTERS, strict=True))), unused)


def solve(lams: tuple[float, ...], targets: tuple[complex | None, ...], start: np.ndarray) -> np.ndarray:
    """Coefficients with D(lam_j) = 0 (target None) or D(lam_j) = target."""

    def residual(c: np.ndarray) -> np.ndarray:
        pot = family(c=c)
        out: list[float] = []
        for lam, target in zip(lams, targets, strict=True):
            d, alpha, beta = right_coefficients(lam=lam, pot=pot)
            if target is None:
                size = np.sqrt(abs(d) ** 2 + abs(alpha) ** 2 + abs(beta) ** 2)
                values = [d / size, alpha / size]
            else:
                values = [d * np.exp(-2 * A_SUPPORT * zeta_plus(lam)) - target]
            out += [part for z in values for part in (z.real, z.imag)]
        return np.array(out)

    sol = least_squares(residual, start, method="trf", x_scale=10.0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=200)
    print(f"   lam = {lams}: residual {np.max(np.abs(sol.fun)):.1e} after {sol.nfev} steps")
    return sol.x


def part_c() -> None:
    print("\n== C: several eigenvalues for coefficients with support in [-3/2, 3/2]")
    for lams, values in FOUND.items():
        c = solve(lams=lams, targets=(None,) * len(lams), start=np.array(values))
        pot = family(c=c)
        grid = np.linspace(-A_SUPPORT, A_SUPPORT, 1001)
        for lam in lams:
            d, alpha, beta = right_coefficients(lam=lam, pot=pot)
            near = abs(right_coefficients(lam=lam * 1.01, pot=pot)[0] / beta)
            print(f"      lam = {lam:+.0f}: |D/beta| = {abs(d / beta):.1e} (at 1.01 lam: {near:.1e}), |alpha/beta| = {abs(alpha / beta):.1e}")
            assert abs(d / beta) < 1e-9 and abs(alpha / beta) < 1e-9 and near > 1e-5
        ks = np.concatenate([np.linspace(-20.0, -0.01, 300), np.linspace(0.01, 20.0, 300)])
        count = continuous_variation(ks=ks, pot=pot, eigenvalues=lams) / np.pi + 2 / 3
        sizes = [max(abs(f(float(x))) for x in grid) for f in (pot[0], pot[2])]
        print(f"      max |q_1| = {sizes[0]:.2f}, max |p| = {sizes[1]:.2f}; number of eigenvalues (Levinson-type formula) {count:.9f}")
        print("      coefficients of q_1:", np.array2string(c[: CENTERS.size], precision=6, max_line_width=150))
        print("      coefficients of p:  ", np.array2string(c[CENTERS.size:], precision=6, max_line_width=150))
        assert abs(count - round(count)) < 1e-6 and round(count) >= len(lams), count
        # orthogonality of the eigenfunctions, computed from the differential equation
        psi = [jost(lam=lam, grid=grid, pot=pot)[1][0] for lam in lams]
        for (i, a), (j, b) in itertools.combinations(enumerate(psi), 2):
            h = grid[1] - grid[0]
            weights = np.full(grid.size, 2.0)
            weights[1::2] = 4.0
            weights[[0, -1]] = 1.0
            za, zb = zeta_plus(lams[i]), zeta_plus(lams[j])
            inner = h / 3 * np.sum(weights * a * np.conj(b)) + a[0] * np.conj(b[0]) / (za + np.conj(zb)) + a[-1] * np.conj(b[-1]) / (np.conj(za) + zb)
            norms = np.sqrt(h / 3 * np.sum(weights * abs(a) ** 2) * h / 3 * np.sum(weights * abs(b) ** 2))
            print(f"      (psi_{i + 1}, psi_{j + 1}) / (|psi_{i + 1}| |psi_{j + 1}|) = {abs(inner) / norms:.1e}")
            assert abs(inner) / norms < 1e-7


def part_d() -> None:
    print("\n== D: prescribed values of D at two energies")
    targets = (0.5 + 0.8j, -0.3 + 1.1j)
    start = np.concatenate([3 * np.exp(-(CENTERS**2)), np.linspace(1, -1, CENTERS.size)])
    c = solve(lams=(-8.0, 3.0), targets=targets, start=start)
    for lam, target in zip((-8.0, 3.0), targets, strict=True):
        d = jost(lam=lam, pot=family(c=c))[0]
        print(f"      D({lam:+.0f}) = {d:.9f}, prescribed {target}")
        assert abs(d - target) < 1e-9


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
    print("\nALL PASS")

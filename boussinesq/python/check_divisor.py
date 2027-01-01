"""The 2^g divisors with the same D + tau D, and the divisors of bounded real coefficients (Proposition V.2.3).

What xi at one point x_0 does not determine: which g of the 2g zeros of the Green's function on the curve form the
divisor D(x_0). Every choice gives real, smooth, bounded coefficients, because the differential N dlam / F_eta is
nonnegative on the real points of the curve, oriented as the boundary of one half of the curve.

Setting: the genus-4 example of Proposition 5.4, q_1 = -24 W(x), p = 0, with the symmetric commuting operator
Q = i P_5 and the curve F_Q(lam, eta) = det(eta - J) = 0, tau(lam, eta) = (conj lam, conj eta).
D(x) is the divisor of the four points (lam_i, eta_i) of the curve at which the eigenvector of J(x, lam) has first
component zero: the lam_i are the roots of Delta = det(e_1; e_1 J; e_1 J^2), and eta_i = J_22 - J_23 J_12 / J_13.
The numerator of the diagonal Green's function on the curve is N = F eta + alpha, F = J_13 = lam + f_0,
alpha = J_12 J_23 - J_13 J_22 = a_2 lam^2 + a_1 lam + a_0, with a_2 = q_1 / 3 and f_0 = -(2/3) p; it vanishes on
D(x) + tau D(x).

 A. D(x) from J; N vanishes on D(x) and on tau D(x); q_1 = 3 a_2 and p = -(3/2) f_0 from the four points alone; the
    curve has the normal form of the proposition and its discriminant has simple roots (so it is nonsingular).
 B. The flow of the points in x (Dubrovin equations): with v_i = lam_i' / F_eta(P_i),
        sum_i phi_k(P_i) v_i = -i delta_(k, lam^2),   phi = (lam^2, eta, lam, 1),   eta_i' = -F_lam(P_i) v_i.
    Checked against D(x) from J.
 C. Part (i): the sign of N / F_eta at the real points (which is the sign of B(psi, psi) there) is - where there is
    one real point over lam and (+, -, -) where there are three; and with the real points oriented by this sign the
    integral of every holomorphic differential lam^a eta^b dlam / F_eta over them is zero (Stokes), while with the
    orientation of increasing lam it is not. For the two differentials with eta and with lam in the numerator both
    integrals vanish by the symmetry (lam, eta) -> (-lam, -eta) of this curve, so only lam^2 and 1 are a test.
 D. Parts (iii) and (iv): for each of the 16 divisors D' obtained from D(x_0) by replacing some points P by tau P,
    the flow of D' over a period, and the coefficients q_1', p' rebuilt from the points. Where two points of the
    divisor collide the points are not smooth functions of x, but the coefficients are: the flow goes around the
    collision on a small half circle in the complex x-plane. Tested: no point of the divisor goes to infinity; q_1'
    and p' are real; the flow closes after one period; the operator H' has the same Floquet discriminant as H (same
    curve); its diagonal Green's function at x_0, computed from the monodromy matrix of H' alone, equals that of H;
    N'(x; R) / N(x_0; R) >= 0 at the real points R for all x; (q_1', p') is (q_1, p) or its reflection about x_0
    only if D' is D(x_0) or tau D(x_0); and any two of the 16 pairs differ.
 E. Part (vi): the smallest and largest q_1 and p over all numerators with the sign of N(x_0) at the real points, by
    a linear program (the positivity is imposed at finitely many real points, so these are outer bounds).
"""

import itertools
from dataclasses import dataclass

import numpy as np
import sympy as sp
from check_commuting import (
    EX1,
    G2,
    G3,
    PERIOD,
    eta,
    exact_part,
    g2,
    g3,
    lam,
    red,
    w,
    wp,
)
from check_spectral_resolution import Numerics
from scipy.integrate import quad, solve_ivp
from scipy.optimize import linprog

X0: float = 0.37
FLOW_CONSTANT: complex = -1j
GAP_MIN: float = 0.05  # two points of the divisor closer than this: go around the collision
RADIUS: float = 0.005  # of the half circle in the complex x-plane
BLOW_UP: float = 1e6  # a point of the divisor farther out than this: a pole of the coefficients


class Curve:
    """The curve of the genus-4 example and the divisor of zeros of its eigenfunctions."""

    def __init__(self) -> None:
        jm, char = exact_part(ex=EX1)
        subs = {g2: G2, g3: G3}
        f = char.subs(subs)
        self.jet_fn = sp.lambdify((w, wp, lam), jm.subs(subs), "numpy")
        self.f, self.f_eta, self.f_lam = (sp.lambdify((lam, eta), e, "numpy")
                                          for e in (f, sp.diff(f, eta), sp.diff(f, lam)))
        cubic = sp.Poly(f, eta).all_coeffs()
        top = sp.Poly(cubic[3], lam)
        assert float(cubic[0]) == 1 and float(cubic[1]) == 0, "no term eta^2"
        assert top.degree() == 5 and float(top.coeff_monomial(lam**5)) == 1 and float(
            top.coeff_monomial(lam**4)) == 0, "no term lam^4"
        self.cubic = sp.lambdify(lam, cubic, "numpy")
        disc = sp.Poly(sp.expand(-4 * cubic[2] ** 3 - 27 * cubic[3] ** 2), lam)  # of eta^3 + s eta + t
        self.branch = np.roots(np.array(disc.all_coeffs(), dtype=float))
        row1 = jm.row(0)
        row2 = (row1 * jm).applyfunc(red)
        delta = sp.Poly(red(sp.Matrix.vstack(sp.Matrix([[1, 0, 0]]), row1, row2).det()).subs(subs), lam)
        self.delta = sp.lambdify((w, wp), delta.all_coeffs(), "numpy")
        numerator_f = sp.Poly(red(jm[0, 2]), lam).all_coeffs()
        numerator_alpha = sp.Poly(red(jm[0, 1] * jm[1, 2] - jm[0, 2] * jm[1, 1]), lam).all_coeffs()
        assert numerator_f == [1, 0] and sp.expand(numerator_alpha[0] - EX1.q1 / 3) == 0, "F = lam, a_2 = q_1 / 3"
        print("   exact: N = F eta + alpha with F = lam and alpha = (q_1/3) lam^2 + a_1 lam + a_0 for this example")

    def divisor(self, w0: float, w1: float) -> np.ndarray:
        """The points (lam_i, eta_i) of D(x), as an array of shape (2, 4), from W(x) and W'(x)."""
        roots = np.roots(np.array(self.delta(w0, w1), dtype=complex))
        etas = []
        for root in roots:
            j = self.jet_fn(w0, w1, root)
            etas.append(j[1, 1] - j[1, 2] * j[0, 1] / j[0, 2])
        return np.array([roots, etas])

    def on_curve(self, points: np.ndarray) -> float:
        return float(np.max(np.abs(self.f(points[0], points[1])) / (1 + np.abs(points[0]) ** 5)))

    def real_points(self, lam0: float, three: bool) -> np.ndarray:
        """The real eta over a real lam: three of them on the spectrum of multiplicity three, one elsewhere."""
        roots = np.roots(np.array(self.cubic(lam0), dtype=float))
        if three:
            return np.sort(roots.real)
        return roots.real[[int(np.argmin(np.abs(roots.imag)))]]

    def real_branch_points(self) -> np.ndarray:
        return np.sort(self.branch[np.abs(self.branch.imag) < 1e-8].real)


def numerator(points: np.ndarray) -> np.ndarray:
    """(f_0, a_2, a_1, a_0) of the numerator lam eta + f_0 eta + a_2 lam^2 + a_1 lam + a_0 that vanishes at the
    points."""
    lams, etas = points
    matrix = np.array([etas, lams**2, lams, np.ones(4)]).T
    return np.linalg.solve(matrix, -lams * etas)


def coefficients(points: np.ndarray) -> tuple[complex, complex]:
    """q_1 = 3 a_2 and p = -(3/2) f_0 from the four points of the divisor."""
    f0, a2, _, _ = numerator(points=points)
    return complex(3 * a2), complex(-1.5 * f0)


def tau(points: np.ndarray, swap: tuple[int, ...]) -> np.ndarray:
    out = points.copy()
    for i in swap:
        out[:, i] = np.conj(points[:, i])
    return out


def gap(y: np.ndarray) -> float:
    """The smallest distance of two of the four points; eta is about 8 lam on this curve."""
    lams, etas = y[:4], y[4:8]
    return min(abs(lams[i] - lams[j]) + abs(etas[i] - etas[j]) / 8 for i, j in itertools.combinations(range(4), 2))


def rhs(s: float, y: np.ndarray, curve: Curve, zs: tuple[complex, ...], center: float, radius: float) -> np.ndarray:
    """dy/ds along the path x(s) in the complex x-plane: x = s on the real axis (radius 0), and
    x = center - radius exp(-i s), 0 <= s <= pi, on a half circle in the upper half plane.

    y holds the four points, moved by the Dubrovin equations, and for each z in zs a matrix of solutions of
    L_3 u = z u in the coordinates (u, u', v = u'' + (q_1/2) u): u' = u_1, u_1' = v - (q_1/2) u,
    v' = (z - i p) u - (q_1/2) u_1, with q_1 and p rebuilt from the points.
    """
    speed = 1.0 if radius == 0 else 1j * radius * np.exp(-1j * s)
    lams, etas = y[:4], y[4:8]
    phi = np.array([lams**2, etas, lams, np.ones(4)])
    v = np.linalg.solve(phi, np.array([FLOW_CONSTANT, 0, 0, 0]))
    out = [curve.f_eta(lams, etas) * v, -curve.f_lam(lams, etas) * v]
    if zs:
        q1, p = coefficients(points=np.array([lams, etas]))
        for k, z in enumerate(zs):
            a = np.array([[0, 1, 0], [-q1 / 2, 0, 1], [z - 1j * p, -q1 / 2, 0]])
            out.append((a @ y[8 + 9 * k: 17 + 9 * k].reshape(3, 3)).ravel())
    return speed * np.concatenate(out)


class NearCollision:
    """Event for solve_ivp: two points of the divisor come closer than GAP_MIN."""

    terminal: bool = True
    direction: float = -1.0

    def __call__(self, s: float, y: np.ndarray, *args: object) -> float:
        return gap(y) - GAP_MIN


class FarAway:
    """Event for solve_ivp: a point of the divisor leaves the disc of radius BLOW_UP."""

    terminal: bool = True
    direction: float = 0.0

    def __call__(self, s: float, y: np.ndarray, *args: object) -> float:
        return BLOW_UP - float(np.max(np.abs(y[:4])))


@dataclass(frozen=True)
class Track:
    index: np.ndarray  # the indices of the points of the grid that were reached on the real axis
    numerators: np.ndarray  # (f_0, a_2, a_1, a_0) there, as complex numbers; q_1' = 3 a_2 and p' = -(3/2) f_0
    q1: np.ndarray
    p: np.ndarray
    points: np.ndarray  # the divisor at the end
    transfers: list[np.ndarray]  # for each z the transfer matrix in the coordinates (u, u', v)
    pole: float | None  # where the flow stopped because a point of the divisor went to infinity
    detours: int


def follow(curve: Curve, points: np.ndarray, a: float, b: float, grid: np.ndarray,
           zs: tuple[complex, ...] = ()) -> Track:
    """Move the divisor from x = a to x = b > a along the real axis, going around collisions of its points."""
    y = np.concatenate([points.ravel()] + [np.eye(3, dtype=complex).ravel() for _ in zs])
    x, detours, pole = a, 0, None
    index: list[int] = []
    values: list[np.ndarray] = []
    options = {"rtol": 1e-11, "atol": 1e-13, "method": "DOP853"}
    while x < b:
        if gap(y) > GAP_MIN:
            seg = solve_ivp(rhs, (x, b), y, args=(curve, zs, 0.0, 0.0), events=(NearCollision(), FarAway()),
                            dense_output=True, **options)
            inside = np.flatnonzero((grid >= x) & (grid <= seg.t[-1]))
            inside = inside[~np.isin(inside, index)]
            if inside.size:
                dense = seg.sol(grid[inside])
                index.extend(int(j) for j in inside)
                values.extend(numerator(points=dense[:8, j].reshape(2, 4)) for j in range(inside.size))
            x, y = float(seg.t[-1]), seg.y[:, -1]
            if seg.status == 0:
                break
            if seg.status == -1 or seg.t_events[1].size:
                pole = x
                break
        radius = min(RADIUS, (b - x) / 2)
        arc = solve_ivp(rhs, (0.0, np.pi), y, args=(curve, zs, x + radius, radius), **options)
        if not arc.success:
            pole = x
            break
        x, y, detours = x + 2 * radius, arc.y[:, -1], detours + 1
    transfers = [y[8 + 9 * k: 17 + 9 * k].reshape(3, 3) for k in range(len(zs))]
    vals = np.array(values, dtype=complex).reshape(-1, 4)
    return Track(index=np.array(index, dtype=int), numerators=vals, q1=3 * vals[:, 1], p=-1.5 * vals[:, 0],
                 points=y[:8].reshape(2, 4), transfers=transfers, pole=pole, detours=detours)


def to_jets(transfer: np.ndarray, q1: complex) -> np.ndarray:
    """The transfer matrix in the coordinates (u, u', u''), when q_1 has the same value at both ends."""
    change = np.array([[1, 0, 0], [0, 1, 0], [q1 / 2, 0, 1]], dtype=complex)  # (u, u', u'') -> (u, u', u'' + q_1 u / 2)
    return np.linalg.solve(change, transfer @ change)


def green_from_monodromy(mono: np.ndarray, mono_conj: np.ndarray, q1: float) -> complex:
    """G_H(x_0, x_0, lam) from the monodromy matrices at lam and conj(lam) (Proposition 5.2(ii))."""
    ev, er = np.linalg.eig(mono)
    evc, erc = np.linalg.eig(mono_conj)
    psi, chi = er[:, int(np.argmax(np.abs(ev)))], erc[:, int(np.argmin(np.abs(evc)))]
    bm = np.array([[q1, 0, 1], [0, -1, 0], [1, 0, 0]], dtype=complex)
    return complex(1j * psi[0] * np.conj(chi[0]) / (np.conj(chi) @ bm @ psi))


def match(a: np.ndarray, b: np.ndarray) -> float:
    """The distance of two divisors, as sets of four points."""
    return min(float(np.max(np.abs(a - b[:, list(perm)]))) for perm in itertools.permutations(range(4)))


def n_value(coeffs: np.ndarray, lams: np.ndarray, etas: np.ndarray) -> np.ndarray:
    """The numerator lam eta + f_0 eta + a_2 lam^2 + a_1 lam + a_0; coeffs may hold one row for each x."""
    c = np.atleast_2d(coeffs)
    out = lams * etas + np.outer(c[:, 0], etas) + np.outer(c[:, 1], lams**2) + np.outer(c[:, 2], lams) + c[:, [3]]
    return out[0] if np.ndim(coeffs) == 1 else out


def real_sample(curve: Curve, edges: np.ndarray, count: int) -> np.ndarray:
    """Real points of the curve, as an array of shape (2, number): over the six intervals between the real branch
    points (three points over each interval of the spectrum of multiplicity three, one over the others) and over the
    two unbounded intervals, out to |lam| = 10^7."""
    lams: list[float] = []
    etas: list[float] = []
    inner = 0.5 - 0.5 * np.cos(np.pi * (np.arange(count) + 0.5) / count)
    pieces = [(a + (b - a) * inner, k % 2 == 0) for k, (a, b) in enumerate(itertools.pairwise(edges))]
    outer = np.linspace(1e-7 ** (1 / 3), 1.0, count + 1)[:-1]
    pieces += [(-(outer * abs(edges[0]) ** (-1 / 3)) ** -3.0, False),
               ((outer * abs(edges[-1]) ** (-1 / 3)) ** -3.0, False)]
    for values, three in pieces:
        for lam0 in values:
            for eta0 in curve.real_points(lam0=float(lam0), three=three):
                lams.append(float(lam0))
                etas.append(float(eta0))
    return np.array([lams, etas])


def boundary_integral(curve: Curve, n0: np.ndarray, power: tuple[int, int], edges: np.ndarray, oriented: bool) -> float:
    """The integral of lam^a eta^b dlam / F_eta over the real points of the curve. With oriented=True each real point
    is counted with the sign of N / F_eta there, which is the orientation of the real points as the boundary of the
    half K^+ of the curve; then the integral of a holomorphic differential is zero."""

    def integrand(lam0: float, three: bool) -> float:
        etas = curve.real_points(lam0=lam0, three=three)
        slope = curve.f_eta(lam0, etas)
        sign = np.sign(n_value(coeffs=n0, lams=np.full(etas.size, lam0), etas=etas) * slope) if oriented else 1.0
        return float(np.sum(sign * lam0 ** power[0] * etas ** power[1] / slope))

    options = {"epsabs": 1e-12, "epsrel": 1e-12, "limit": 400}
    total = 0.0
    for k, (a, b) in enumerate(itertools.pairwise(edges)):
        total += quad(lambda th, a=a, b=b, k=k: integrand(a + (b - a) * np.sin(th) ** 2,
                                                          k % 2 == 0) * (b - a) * np.sin(2 * th),
                      0.0, np.pi / 2, **options)[0]
    for sign, edge in ((-1.0, edges[0]), (1.0, edges[-1])):
        total += quad(lambda s, sign=sign: integrand(sign * s**-3.0, False) * 3 * s**-4.0, 0.0, abs(edge) ** (-1 / 3),
                      **options)[0]
    return total


def isospectral_bounds(sample: np.ndarray, n0: np.ndarray) -> tuple[float, float, float, float]:
    """The smallest and largest q_1 = 3 a_2 and p = -(3/2) f_0 over the numerators that have the sign of N(x_0) at
    every real point of the sample: a linear program in (f_0, a_2, a_1, a_0)."""
    lams, etas = sample
    sign = np.sign(n_value(coeffs=n0, lams=lams, etas=etas))
    weight = 1 / (1 + lams**2 + np.abs(etas) + np.abs(lams * etas))
    a_ub = -(sign * weight)[:, None] * np.array([etas, lams**2, lams, np.ones(lams.size)]).T
    b_ub = sign * weight * lams * etas
    out = []
    for column, factor in ((1, 3.0), (0, -1.5)):
        values = []
        for direction in (1.0, -1.0):
            cost = np.zeros(4)
            cost[column] = direction
            res = linprog(cost, A_ub=a_ub, b_ub=b_ub, bounds=[(None, None)] * 4, method="highs")
            assert res.status == 0, res.message
            values.append(factor * res.x[column])
        out += [min(values), max(values)]
    return out[0], out[1], out[2], out[3]


def main() -> None:
    print("== A: the divisor D(x) of the genus-4 example, and the coefficients from the four points")
    curve = Curve()
    num = Numerics(ex=EX1)
    w0, w1 = num.state(x0=X0)
    d0 = curve.divisor(w0=w0, w1=w1)
    print("   D(x_0), x_0 = 0.37: " + ", ".join(f"({p[0]:.4f}, {p[1]:.4f})" for p in d0.T))
    n0 = numerator(points=d0)
    both = np.hstack([d0, np.conj(d0)])
    residual = n_value(coeffs=n0, lams=both[0], etas=both[1])
    scale = float(np.max(np.abs(both[0] * both[1])))
    q1, p = coefficients(points=d0)
    print(f"   points on the curve to {curve.on_curve(points=d0):.1e}; N from D vanishes on tau D to {np.max(np.abs(residual)) / scale:.1e};"
          f" q_1 from the points {q1:.10f} against {-24 * w0:.10f}, p from the points {p:.1e}")
    assert curve.on_curve(points=d0) < 1e-9 and np.max(np.abs(residual)) < 1e-9 * scale
    assert abs(q1 + 24 * w0) < 1e-8 and abs(p) < 1e-8
    assert match(a=d0, b=np.conj(d0)) > 0.2, "D and tau D have no common point"
    assert np.max(np.abs(n0.imag)) < 1e-9, "N is a real polynomial"
    n0 = n0.real
    separation = min(abs(a - b) for a, b in itertools.combinations(curve.branch, 2))
    edges = curve.real_branch_points()
    print(f"   the discriminant has {curve.branch.size} roots, at distances at least {separation:.2f}: the affine curve is"
          f" nonsingular. Real roots: " + ", ".join(f"{e:.4f}" for e in edges))
    assert curve.branch.size == 10 and separation > 0.1 and edges.size == 6

    print("\n== B: the flow of the points against D(x) from J")
    none = np.array([])
    worst = 0.0
    for x1 in (X0 + 0.2, X0 + 1.0, X0 + PERIOD):
        moved = follow(curve=curve, points=d0, a=X0, b=x1, grid=none).points
        direct = curve.divisor(*num.state(x0=x1))
        worst = max(worst, match(a=moved, b=direct))
        print(f"   x = {x1:.4f}: distance of the flowed divisor from D(x) {match(a=moved, b=direct):.1e}")
    assert worst < 1e-7, worst

    print("\n== C: the real points are the boundary of a half of the curve, and N dlam / F_eta >= 0 on it")
    sample = real_sample(curve=curve, edges=edges, count=300)
    signs = np.sign(n_value(coeffs=n0, lams=sample[0], etas=sample[1]) * curve.f_eta(sample[0], sample[1]))
    in_three = np.zeros(sample.shape[1], dtype=bool)
    for a, b in list(itertools.pairwise(edges))[::2]:
        in_three |= (sample[0] > a) & (sample[0] < b)
    assert np.all(signs[~in_three] == -1), "one real point: N / F_eta < 0"
    assert np.all(signs[in_three].reshape(-1, 3).sum(axis=1) == -1), "three real points: signs (+, -, -) in some order"
    print(f"   sign of N / F_eta at {sample.shape[1]} real points: - where there is one real point over lam, and (+, -, -)"
          " in some order where there are three")
    for power, name in (((2, 0), "lam^2"), ((0, 1), "eta"), ((1, 0), "lam"), ((0, 0), "1")):
        with np.errstate(divide="ignore", invalid="ignore"):
            good = boundary_integral(curve=curve, n0=n0, power=power, edges=edges, oriented=True)
            plain = boundary_integral(curve=curve, n0=n0, power=power, edges=edges, oriented=False)
        print(f"   integral of {name:5} dlam / F_eta over the real points: {good:+.2e} with the boundary orientation,"
              f" {plain:+.6f} with the orientation of increasing lam")
        assert abs(good) < 1e-8, good

    print("\n== D: the 16 divisors D' with D' + tau D' = D(x_0) + tau D(x_0)")
    probes = (30 + 8j, -12 + 5j)
    zs = tuple(-1j * z for probe in probes for z in (probe, np.conj(probe)))
    grid = X0 + np.linspace(0.0, PERIOD, 1601)
    original_q1 = np.array([-24 * num.state(x0=float(x))[0] for x in grid])
    reflected_q1 = np.array([-24 * num.state(x0=float(2 * X0 - x))[0] for x in grid])
    reference = [num.kernel(lam0=z, x=X0, xp=X0) for z in probes]
    trace_ref = []
    for z in probes:
        multipliers, _ = num.floquet(lam0=z, x0=X0)
        trace_ref.append(complex(np.sum(multipliers)))
    base = n_value(coeffs=n0, lams=sample[0], etas=sample[1])
    tracks: dict[tuple[int, ...], Track] = {}
    with_p = 0
    for size in range(5):
        for swap in itertools.combinations(range(4), size):
            dprime = tau(points=d0, swap=swap)
            track = follow(curve=curve, points=dprime, a=X0, b=X0 + PERIOD, grid=grid, zs=zs)
            assert track.pole is None, f"a point of the divisor goes to infinity at x = {track.pole}"
            tracks[swap] = track
            kind = "D(x_0)" if size == 0 else "tau D(x_0)" if size == 4 else "other"
            reality = float(max(np.max(np.abs(track.q1.imag)), np.max(np.abs(track.p.imag))))
            closing = match(a=track.points, b=dprime)
            from_original = float(max(np.max(np.abs(track.q1 - original_q1[track.index])), np.max(np.abs(track.p))))
            from_reflected = float(max(np.max(np.abs(track.q1 - reflected_q1[track.index])), np.max(np.abs(track.p))))
            ratio = float(np.min(n_value(coeffs=track.numerators, lams=sample[0], etas=sample[1]).real / base))
            err_green, err_trace = 0.0, 0.0
            for k in range(len(probes)):
                m1, m2 = (to_jets(transfer=track.transfers[2 * k + j], q1=q1) for j in (0, 1))
                err_green = max(err_green, abs(green_from_monodromy(mono=m1, mono_conj=m2, q1=q1.real)
                                               - reference[k]) / abs(reference[k]))
                err_trace = max(err_trace, abs(np.trace(m1) - trace_ref[k]) / abs(trace_ref[k]))
            with_p += int(np.max(np.abs(track.p)) > 1.0)
            print(f"   swapped {swap!s:13} [{kind:10}]: {track.detours} detours; Im {reality:.1e};"
                  f" q_1' in [{track.q1.real.min():8.3f}, {track.q1.real.max():8.3f}], p' in [{track.p.real.min():8.3f}, {track.p.real.max():8.3f}];"
                  f" period {closing:.1e}; tr M' {err_trace:.1e}; G'(x_0, x_0) {err_green:.1e}; min N'/N {ratio:+.1e};"
                  f" from (q_1, p) {from_original:.2e}, from the reflection {from_reflected:.2e}")
            assert reality < 1e-4 and closing < 1e-4 and err_trace < 1e-6 and err_green < 1e-6 and ratio > -1e-4
            assert (from_original < 1e-6) == (size == 0) and (from_reflected < 1e-6) == (size == 4)
            assert size in (0, 4) or min(from_original, from_reflected) > 0.1
    closest = np.inf
    for (_, s), (_, t) in itertools.combinations(tracks.items(), 2):
        _, i, j = np.intersect1d(s.index, t.index, return_indices=True)
        closest = min(closest, float(max(np.max(np.abs(s.q1[i] - t.q1[j])), np.max(np.abs(s.p[i] - t.p[j])))))
    print(f"   16 pairs of real, bounded coefficients with the same curve and the same Green's function at x_0; any two"
          f" differ by at least {closest:.3f} in the maximum norm; {with_p} of them have p' not constant")
    assert closest > 0.1 and with_p == 8

    print("\n== E: the values of q_1 and p over all coefficients with this curve (a linear program)")
    low_q, high_q, low_p, high_p = isospectral_bounds(sample=sample, n0=n0)
    seen_q = (min(t.q1.real.min() for t in tracks.values()), max(t.q1.real.max() for t in tracks.values()))
    seen_p = (min(t.p.real.min() for t in tracks.values()), max(t.p.real.max() for t in tracks.values()))
    print(f"   {low_q:.3f} <= q_1 <= {high_q:.3f} and {low_p:.3f} <= p <= {high_p:.3f};"
          f" on the 16 pairs above q_1 is in [{seen_q[0]:.3f}, {seen_q[1]:.3f}] and p in [{seen_p[0]:.3f}, {seen_p[1]:.3f}]")
    assert low_q - 1e-3 < seen_q[0] and seen_q[1] < high_q + 1e-3 and low_p - 1e-3 < seen_p[0] and seen_p[
        1] < high_p + 1e-3
    print("\nALL PASS")


if __name__ == "__main__":
    main()

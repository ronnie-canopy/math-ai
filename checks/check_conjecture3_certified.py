"""Certified counterexample to Conjecture 3 of Bernatska and Skrypnyk (arXiv:2507.19179, v2, Section 6).

This is the version of check_conjecture3.py with rigorous error bounds. Every number that the conclusion depends on is
a ball (interval) in Arb ball arithmetic, through the library python-flint, so that rounding and truncation errors
are accounted for.

Curve (the first example in Section 7 of Bernatska and Skrypnyk):
    p(w; z) = w^3 - (8 z + 238) w - (z^4 - 192 z^2 - 836 z + 680) = 0.
Differentials: (w, z, 1) dz / (-3 w^2 + 8 z + 238), as in check_conjecture3.py.

Steps.
  1. Analytic continuation of the three roots w(z) along each path is certified with the Krawczyk operator: each path
     segment is covered by overlapping boxes, on each box the three roots lie in three disjoint certified boxes, and
     the root followed is identified from one box to the next by the unique overlap.
  2. The integrals along the segments are computed with Arb's rigorous integration (acb.integral), which evaluates
     the integrand on complex boxes; the integrand is enclosed with the Krawczyk operator on the certified root box.
  3. Closed loops round the branch points give cycles; as in check_conjecture3.py the five-digit periods printed by
     Bernatska and Skrypnyk are used only to name the homology class of each cycle. Six cycles with a unimodular
     class matrix give omega and tau = omega^{-1} omega' as balls.
  4. Up to a factor without zeros, sigma((x, t, 0) + u[K]) is theta(omega^{-1}(x, t, 0); tau). FLINT's certified
     Riemann theta function (acb_theta, by Elkies and Kieffer) is evaluated on boxes in the (x, t)-plane that cover a
     circle of radius 0.02 round each approximate zero. None of the enclosures contains 0, so the winding number of
     theta, as a map from R^2 to R^2, along the circle is determined exactly; it is -1. By the Brouwer degree theorem
     theta has a zero inside each circle.

Run from inside checks/. Takes a few minutes.
"""

import bisect
import sys
from itertools import pairwise, product

import numpy as np
from flint import acb, acb_mat, arb, ctx

ctx.prec = 128

Array = np.ndarray

I_COEF = (8, 238)
T_COEF = (1, 0, -192, -836, 680)
I_POLY = np.poly1d(I_COEF)
T_POLY = np.poly1d(T_COEF)
BRANCH: Array = np.sort(np.roots((4 * I_POLY**3 - 27 * T_POLY**2).coeffs).real)
BASE: complex = 0.5 + 3j
LOOP_RADIUS = 0.12

OMEGA_PRINTED: Array = 1j * np.array(
    [[-0.31602, -0.44719, 0.46239], [0.35885, -0.13376, 0.20678], [-0.04193, 0.05026, 0.0304]]
)
TAU_PRINTED: Array = np.array(
    [
        [1.99808j, -0.5 + 0.70936j, 0.5 - 0.10241j],
        [-0.5 + 0.70936j, -0.5 + 1.62454j, 0.5 - 0.46696j],
        [0.5 - 0.10241j, 0.5 - 0.46696j, 0.92063j],
    ]
)
APPROXIMATE_ZEROS = ((3.0684, -4.5794), (1.5298, -2.4783), (6.0087, 3.3065))
CIRCLE_RADIUS = 0.02


def ball(z: complex, radius: float = 0.0) -> acb:
    """The box with centre z and half-width radius in both coordinates."""
    return acb(arb(z.real, radius), arb(z.imag, radius))


def horner(coef: tuple[int, ...], z: acb) -> acb:
    value = acb(0)
    for c in coef:
        value = value * z + c
    return value


def p_and_dp(w: acb, z: acb) -> tuple[acb, acb]:
    i_z = horner(I_COEF, z)
    return w * w * w - i_z * w - horner(T_COEF, z), 3 * w * w - i_z


def approximate_roots(z: complex) -> Array:
    return np.roots([1, 0, -I_POLY(z), -T_POLY(z)])


def newton(w: complex, z: complex) -> complex:
    for _ in range(6):
        w -= (w**3 - I_POLY(z) * w - T_POLY(z)) / (3 * w * w - I_POLY(z))
    return w


def krawczyk(z_box: acb, w0: complex | acb, w_box: acb) -> acb | None:
    """K(W) for p(.; z) with z in z_box. If K(W) lies in W, every root in W for every such z lies in K(W), and there
    is exactly one. Returns K(W) then, otherwise None."""
    x0 = w0 if isinstance(w0, acb) else ball(w0)
    _, dp0 = p_and_dp(x0, z_box.mid())
    y = 1 / dp0.mid()
    p_x0, _ = p_and_dp(x0, z_box)
    _, dp_w = p_and_dp(w_box, z_box)
    k_box = x0 - y * p_x0 + (1 - y * dp_w) * (w_box - x0)
    return k_box if w_box.contains(k_box) else None


def newton_point(w: acb, z: acb) -> acb:
    """Newton's method at full working precision, for the exact point z; returns an exact midpoint."""
    for _ in range(8):
        p, dp = p_and_dp(w, z)
        w = (w - p / dp).mid()
    return w


def certify_root(z_box: acb, w_guess: complex) -> acb:
    """A box that contains exactly one root of p(.; z) for each z in z_box."""
    w0 = newton(w_guess, complex(z_box.mid()))
    for radius in (1e-3, 1e-2, 3e-2, 1e-1, 3e-1):
        k_box = krawczyk(z_box=z_box, w0=w0, w_box=ball(w0, radius * (1 + abs(w0))))
        if k_box is not None:
            return k_box
    raise RuntimeError(f"Krawczyk test failed near z = {complex(z_box.mid())}")


def disjoint(boxes: list[acb]) -> bool:
    return all(not boxes[i].overlaps(boxes[j]) for i in range(3) for j in range(i + 1, 3))


class Segment:
    """A straight segment p -> q with a certified continuation of one root w(z) along it."""

    def __init__(self, p: complex, q: complex, w_start: acb):
        self.p, self.q = p, q
        length = abs(q - p)
        # Boxes (discs) centred on the segment at parameters s_k; consecutive centres are at most half a radius apart,
        # so consecutive boxes overlap and every short piece of the segment lies inside one box.
        self.params: list[float] = []
        self.discs: list[acb] = []
        self.roots: list[acb] = []
        current = w_start
        s = 0.0
        rho = 0.05
        while True:
            z = p + (q - p) * s
            rho = min(2 * rho, 0.05, 0.25 * float(np.min(abs(BRANCH - z))))
            while True:
                disc = ball(z, rho)
                try:
                    boxes = [certify_root(disc, w) for w in approximate_roots(z)]
                    if disjoint(boxes):
                        break
                except RuntimeError:
                    pass
                rho /= 2
                assert rho > 1e-6, f"cannot certify the roots near z = {z}"
            hits = [b for b in boxes if b.overlaps(current)]
            assert len(hits) == 1, "continuation is ambiguous"
            current = hits[0]
            self.params.append(s)
            self.discs.append(disc)
            self.roots.append(current)
            if s >= 1:
                break
            s = min(1.0, s + 0.5 * rho / length)
        self.w_end: acb = current

    def root_on(self, z_box: acb) -> acb | None:
        """An enclosure of the continued root on z_box, or None if z_box is not inside one certified disc."""
        d = self.q - self.p
        s = ((complex(z_box.mid()) - self.p) * d.conjugate()).real / abs(d) ** 2
        k = bisect.bisect_left(self.params, s)
        for j in range(max(0, k - 2), min(len(self.discs), k + 2)):
            if self.discs[j].contains(z_box):
                outer = self.roots[j]
                x0 = newton_point(outer.mid(), z_box.mid())
                p_x0, dp_x0 = p_and_dp(x0, z_box)
                r = 4 * abs(complex((p_x0 / dp_x0.mid()).mid())) + 4 * float((p_x0 / dp_x0.mid()).rad()) + 2.0**-100
                inner = acb(arb(x0.real, r), arb(x0.imag, r))
                if outer.contains(inner):
                    k_box = krawczyk(z_box=z_box, w0=x0, w_box=inner)
                    if k_box is not None:
                        return k_box
                k_box = krawczyk(z_box=z_box, w0=x0, w_box=outer)
                return outer if k_box is None else k_box
        return None

    def integral(self, component: int) -> acb:
        def integrand(z: acb, analytic: bool) -> acb:
            w = self.root_on(z)
            if w is None:
                return acb(0, arb(0, float("inf")))  # non-finite: acb.integral subdivides
            numerator = (w, z, acb(1))[component]
            return numerator / (horner(I_COEF, z) - 3 * w * w)

        return acb.integral(integrand, ball(self.p), ball(self.q), rel_tol=arb(2) ** -80)


def loop_path(c: float) -> list[complex]:
    """Closed polygon from BASE, once round the branch point c (same as in check_conjecture3.py)."""
    circle = [c + LOOP_RADIUS * np.exp(1j * (np.pi / 2 + 2 * np.pi * k / 24)) for k in range(1, 25)]
    return [BASE, c + 2j, c + 1j * LOOP_RADIUS, *circle, c + 2j, BASE]


def certified_moves() -> tuple[dict[tuple[int, int], tuple[list[acb], int]], list[acb]]:
    """For each branch point c and starting sheet q: the three integrals along the loop, and the end sheet."""
    base_box = ball(BASE)
    start = [certify_root(base_box, w) for w in approximate_roots(BASE)]
    assert disjoint(start)
    moves: dict[tuple[int, int], tuple[list[acb], int]] = {}
    for c in range(8):
        path = loop_path(c=BRANCH[c])
        for q in range(3):
            w = start[q]
            totals = [acb(0), acb(0), acb(0)]
            for a, b in pairwise(path):
                segment = Segment(p=a, q=b, w_start=w)
                for i in range(3):
                    totals[i] += segment.integral(component=i)
                w = segment.w_end
            ends = [j for j in range(3) if start[j].overlaps(w)]
            assert len(ends) == 1
            moves[(c, q)] = (totals, ends[0])
        print(f"branch point {c}: z = {BRANCH[c]:.5f}, monodromy {[moves[(c, q)][1] for q in range(3)]}", flush=True)
    return moves, start


def classify(values: list[acb]) -> Array:
    """Integer coordinates of a period vector in the basis printed by Bernatska and Skrypnyk."""
    printed = np.hstack([OMEGA_PRINTED, OMEGA_PRINTED @ TAU_PRINTED])
    real_form = np.vstack([printed.real, printed.imag])
    total = np.array([complex(v.mid()) for v in values])
    coeff = np.linalg.solve(real_form, np.concatenate([total.real, total.imag]))
    assert abs(coeff - coeff.round()).max() < 0.05, coeff
    return coeff.round().astype(int)


def periods() -> tuple[acb_mat, acb_mat]:
    moves, _ = certified_moves()
    classes: list[Array] = []
    cycles: list[list[acb]] = []
    for word in product(range(8), repeat=4):
        for q in range(3):
            total, sheet = [acb(0), acb(0), acb(0)], q
            for c in word:
                integrals, sheet = moves[(c, sheet)][0], moves[(c, sheet)][1]
                total = [total[i] + integrals[i] for i in range(3)]
            if sheet != q or max(abs(complex(v.mid())) for v in total) < 1e-3:
                continue
            cls = classify(total)
            trial = np.array([*classes, cls])
            if np.linalg.matrix_rank(trial) == len(trial):
                classes.append(cls)
                cycles.append(total)
            if len(classes) == 6:
                break
        if len(classes) == 6:
            break
    c_mat = np.array(classes)
    det = round(np.linalg.det(c_mat))
    if abs(det) != 1:
        # Replace cycles until the class matrix is unimodular, keeping rank 6.
        raise RuntimeError(f"class matrix has determinant {det}; choose other cycles")
    c_inv = np.round(np.linalg.inv(c_mat)).astype(int)
    assert (c_mat @ c_inv == np.eye(6, dtype=int)).all()
    basis = [[sum((int(c_inv[j, i]) * cycles[i][k] for i in range(6)), acb(0)) for k in range(3)] for j in range(6)]
    omega = acb_mat([[basis[j][k] for j in range(3)] for k in range(3)])
    omega_b = acb_mat([[basis[j + 3][k] for j in range(3)] for k in range(3)])
    return omega, omega.solve(omega_b)


def show(label: str, m: acb_mat) -> None:
    worst = max(float(m[i, j].rad()) for i in range(m.nrows()) for j in range(m.ncols()))
    print(f"{label}: largest radius of an entry {worst:.1e}")


omega, tau = periods()
show("omega", omega)
show("tau", tau)
for i in range(3):
    for j in range(3):
        assert (tau[i, j] - tau[j, i]).contains(0), "tau is not symmetric"
        assert abs(complex(tau[i, j].mid()) - TAU_PRINTED[i, j]) < 1e-4, "tau differs from the printed matrix"
print("tau is symmetric within its error bounds and agrees with the printed matrix to its five digits")


def theta_on(x: arb, t: arb) -> acb:
    """An enclosure of theta(omega^{-1}(x, t, 0); tau) for all (x, t) in the box x times t."""
    v = omega.solve(acb_mat([[acb(x)], [acb(t)], [acb(0)]]))
    return tau.theta(v)[0, 0]


def winding(centre: tuple[float, float], arcs: int = 256) -> arb:
    """The winding number of theta along the circle, as a ball; each arc is split until its enclosure avoids 0."""
    x0, t0 = centre
    pending = [(2 * np.pi * k / arcs, 2 * np.pi * (k + 1) / arcs) for k in range(arcs)]
    total = arb(0)
    smallest = np.inf
    while pending:
        a, b = pending.pop()
        mid, half = (a + b) / 2, (b - a) / 2
        enclosure = theta_on(
            arb(x0 + CIRCLE_RADIUS * np.cos(mid), CIRCLE_RADIUS * half * 1.001),
            arb(t0 + CIRCLE_RADIUS * np.sin(mid), CIRCLE_RADIUS * half * 1.001),
        )
        if enclosure.contains(0):
            pending += [(a, mid), (mid, b)]
            continue
        re, im = enclosure.real, enclosure.imag
        gap = max(abs(float(re.mid())) - float(re.rad()), abs(float(im.mid())) - float(im.rad()))
        smallest = min(smallest, gap / abs(complex(enclosure.mid())))
        # The image of the arc lies in a box that avoids 0, hence in an open half-plane: the change of argument
        # along the arc is the principal argument of theta(end) / theta(start).
        ends = [
            theta_on(arb(x0 + CIRCLE_RADIUS * np.cos(s)), arb(t0 + CIRCLE_RADIUS * np.sin(s))) for s in (a, b)
        ]
        total += (ends[1] / ends[0]).arg()
    print(f"  smallest gap between an enclosure and 0, relative to |theta|: {smallest:.2e}")
    return total / (2 * arb.pi())


failures = 0
for sign in (1, -1):
    for z in APPROXIMATE_ZEROS:
        centre = (sign * z[0], sign * z[1])
        w = winding(centre)
        certified = w.contains(-1) and float(w.rad()) < 0.5
        failures += not certified
        print(f"circle of radius {CIRCLE_RADIUS} round {centre}: winding number {w}  certified: {certified}")

sys.exit(failures)

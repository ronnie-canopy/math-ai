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
  3. Six specified closed walks on the lifted bouquet give a symplectic
     basis after an integral change of generators, checked by their signed
     intersection matrix. Conjugation on periods is certified by integrality.
     Printed periods are used only for a final comparison.
  4. Up to a factor without zeros, sigma((x, t, 0) + u[K]) is theta(omega^{-1}(x, t, 0); tau). FLINT's certified
     Riemann theta function (acb_theta, by Elkies and Kieffer) is evaluated on boxes in the (x, t)-plane that cover a
     circle of radius 0.02 round each approximate zero. None of the enclosures contains 0, so the winding number of
     theta, as a map from R^2 to R^2, along the circle is determined exactly; it is -1. By the Brouwer degree theorem
     theta has a zero inside each circle. The final eight circles certify
     all shifts diag(N)/2 from changes of imaginary a-period basis.

Run from inside python/. Takes a few minutes.
"""

import bisect
import sys
from itertools import pairwise, product

import numpy as np
import sympy as sp
from flint import acb, acb_mat, arb, arb_mat, ctx

ctx.prec = 128

Array = np.ndarray

I_COEF = (8, 238)
T_COEF = (1, 0, -192, -836, 680)
I_POLY = np.poly1d(I_COEF)
T_POLY = np.poly1d(T_COEF)
# Exact dyadic centers, in increasing order. No approximate branch roots needed.
BRANCH = np.array([-342, -281, -266, -134, -33, 60, 488, 509])/32
BASE: complex = 0.5 + 3j
LOOP_RADIUS = 0.125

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
APPROXIMATE_ZEROS = ((30684, -45794), (15298, -24783), (60087, 33065))
CIRCLE_RADIUS = arb(1)/50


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
    is exactly one under the strict inclusion and contraction tests below."""
    x0 = w0 if isinstance(w0, acb) else ball(w0)
    _, dp0 = p_and_dp(x0, z_box.mid())
    y = 1 / dp0.mid()
    p_x0, _ = p_and_dp(x0, z_box)
    _, dp_w = p_and_dp(w_box, z_box)
    k_box = x0 - y * p_x0 + (1 - y * dp_w) * (w_box - x0)
    if not w_box.contains(x0) or not w_box.contains_interior(k_box):
        return None
    return k_box if abs(1-y*dp_w) < 1 else None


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
            # Test the actual endpoints and coverage with Arb. The binary
            # parameters are exact. Convexity covers the intervening piece.
            here = ball(p)+(ball(q)-ball(p))*arb(s)
            assert disc.contains(here)
            if self.discs:
                assert self.discs[-1].contains(here)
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
    circle = [c + LOOP_RADIUS*d for d in (-1, -1j, 1, 1j)]
    return [BASE, c + 2j, c + 1j * LOOP_RADIUS, *circle, c + 2j, BASE]


def certified_moves() -> tuple[dict[tuple[int, int], tuple[list[acb], int]], list[acb]]:
    """For each branch point c and starting sheet q: the three integrals along the loop, and the end sheet."""
    # The eight disjoint diamonds contain one simple real branch value
    # each by exact signs and degree. The fan above y=2 and the vertical
    # stems below it do not meet except at the base.
    x = sp.Symbol("x")
    disc = 4*(8*x+238)**3-27*(x**4-192*x**2-836*x+680)**2
    assert sp.degree(disc) == len(BRANCH) == 8
    assert np.all(np.diff(BRANCH) > 2*LOOP_RADIUS)
    for center in BRANCH:
        lo, hi = (sp.Rational(float(center+sign*LOOP_RADIUS)) for sign in (-1, 1))
        assert disc.subs(x, lo)*disc.subs(x, hi) < 0
    base_box = ball(BASE)
    start = [certify_root(base_box, w) for w in approximate_roots(BASE)]
    start.sort(key=lambda w: float(w.real.mid()))
    start = [start[2], start[0], start[1]]
    assert disjoint(start) and start[1].real < start[2].real < start[0].real
    moves = {}
    # Only the lifts used in the six words need integration.
    for q, word in WORDS:
        sheet = q
        for c in word:
            if (c, sheet) not in moves:
                w = start[sheet]
                totals = [acb(0), acb(0), acb(0)]
                for a, b in pairwise(loop_path(c=BRANCH[c])):
                    segment = Segment(p=a, q=b, w_start=w)
                    for i in range(3):
                        totals[i] += segment.integral(component=i)
                    w = segment.w_end
                ends = [j for j in range(3) if start[j].overlaps(w)]
                assert len(ends) == 1
                moves[c, sheet] = (totals, ends[0])
                print(f"loop {c}: sheet {sheet} to {ends[0]}", flush=True)
            sheet = moves[c, sheet][1]
        assert sheet == q
    return moves, start


WORDS = [(0, (0, 5)), (0, (0, 6)), (0, (1, 2)), (0, (1, 7)), (1, (3, 4)), (1, (0, 1, 0, 3))]


def periods() -> tuple[acb_mat, acb_mat]:
    moves, _ = certified_moves()
    flows = []
    cycles = []
    for q, word in WORDS:
        total, sheet = [acb(0), acb(0), acb(0)], q
        flow = np.zeros((3, 16), dtype=int)
        for c in word:
            flow[sheet, 2*c] += 1
            integrals, sheet = moves[c, sheet]
            flow[sheet, 2*c+1] -= 1
            total = [total[i]+integrals[i] for i in range(3)]
        assert sheet == q and np.all(flow.sum(axis=1) == 0)
        cycles.append(total)
        flows.append(flow)
    # At each lift of BASE the counterclockwise order is outgoing then
    # returning for each loop, ordered by increasing branch center.
    change = sp.Matrix([[0, 0, 1, 0, 0, 0], [0, 0, 0, 0, -1, 0], [-1, 1, 0, 0, 0, 0],
                        [0, 0, -1, 1, 1, 0], [0, 0, -1, 1, 1, 1], [-1, 0, 1, 0, 0, 0]])
    upper = sp.Matrix(16, 16, lambda i, j: 1 if i < j else 0)
    crossing = upper-upper.T
    pairing2 = sp.zeros(6)
    for sheet in range(3):
        ends = change*sp.Matrix([flow[sheet].tolist() for flow in flows])
        pairing2 += ends*crossing*ends.T
    print("Selected (sheet, word):", WORDS, flush=True)
    print("Integer change of cycles:", change, flush=True)
    print("Twice the intersection matrix:", pairing2, flush=True)
    standard = sp.zeros(6)
    standard[:3, 3:] = sp.eye(3)
    standard[3:, :3] = -sp.eye(3)
    assert pairing2 == 2*standard
    basis = [[sum((int(change[j, i]) * cycles[i][k] for i in range(6)), acb(0)) for k in range(3)] for j in range(6)]
    omega = acb_mat([[basis[j][k] for j in range(3)] for k in range(3)])
    omega_b = acb_mat([[basis[j + 3][k] for j in range(3)] for k in range(3)])
    # Conjugation preserves the period lattice. Its coordinates are integers,
    # so an enclosure isolating a single integer in each entry is conclusive.
    cols = omega.tolist(), omega_b.tolist()
    rows = [l+r for l, r in zip(*cols, strict=True)]
    re = [[z.real for z in row] for row in rows]
    im = [[z.imag for z in row] for row in rows]
    conj = arb_mat(re+im).solve(arb_mat(re+[[-v for v in row] for row in im]))
    assert all(conj[i, j].unique_fmpz() is not None for i in range(6) for j in range(6))
    action = sp.Matrix(6, 6, lambda i, j: int(conj[int(i), int(j)].unique_fmpz()))
    print("Conjugation on integral cycles:", action)
    assert action[:3, :3] == -sp.eye(3) and action[3:, :3] == sp.zeros(3)
    assert action[3:, 3:] == sp.eye(3)
    return omega, omega.solve(omega_b)


def show(label: str, m: acb_mat) -> None:
    worst = max(float(m[i, j].rad()) for i in range(m.nrows()) for j in range(m.ncols()))
    assert all(m[i, j].rad() < arb(10)**-22 for i in range(m.nrows()) for j in range(m.ncols()))
    print(f"{label}: largest radius of an entry {worst:.1e}")


omega, tau = periods()
show("omega", omega)
show("tau", tau)
for i in range(3):
    for j in range(3):
        assert (tau[i, j] - tau[j, i]).contains(0), "tau is not symmetric"
        assert abs(tau[i, j]-acb(TAU_PRINTED[i, j])) < arb('0.0001')
        assert abs(omega[i, j]-acb(OMEGA_PRINTED[i, j])) < arb("0.0001")
print("omega and tau agree with the printed entries to within 0.0001")


def theta_on(x: arb, t: arb, shift: tuple[int, int, int]) -> acb:
    """An enclosure of theta(omega^{-1}(x, t, 0) + shift/2; tau) for all (x, t) in the box x times t."""
    v = omega.solve(acb_mat([[acb(x)], [acb(t)], [acb(0)]]))
    v = v+acb_mat([[arb(h)/2] for h in shift])
    return tau.theta(v)[0, 0]


def winding(centre: tuple[int, int], shift: tuple[int, int, int] = (0, 0, 0), arcs: int = 256) -> arb:
    """The winding number of theta along the circle, as a ball; each arc is split until its enclosure avoids 0."""
    x0, t0 = (arb(c)/10000 for c in centre)
    assert arcs > 0 and arcs & (arcs-1) == 0
    pending = [(arb(k)/arcs, arb(k+1)/arcs) for k in range(arcs)]

    def circle(s: arb) -> acb:
        angle = 2*arb.pi()*s
        return theta_on(x0+CIRCLE_RADIUS*angle.cos(), t0+CIRCLE_RADIUS*angle.sin(), shift)

    total = arb(0)
    smallest = np.inf
    while pending:
        a, b = pending.pop()
        mid, half = (a + b) / 2, (b - a) / 2
        arc = arb(mid, half)
        assert arc.contains(a) and arc.contains(b)
        enclosure = circle(arc)
        if enclosure.contains(0):
            pending += [(a, mid), (mid, b)]
            continue
        re, im = enclosure.real, enclosure.imag
        gap = max(abs(float(re.mid())) - float(re.rad()), abs(float(im.mid())) - float(im.rad()))
        smallest = min(smallest, gap / abs(complex(enclosure.mid())))
        # The image of the arc lies in a box that avoids 0, hence in an open half-plane: the change of argument
        # along the arc is the principal argument of theta(end) / theta(start).
        ends = [circle(s) for s in (a, b)]
        total += (ends[1] / ends[0]).arg()
    print(f"  smallest gap between an enclosure and 0, relative to |theta|: {smallest:.2e}")
    return total / (2 * arb.pi())


failures = 0
for sign in (1, -1):
    for z in APPROXIMATE_ZEROS:
        centre = (sign * z[0], sign * z[1])
        w = winding(centre)
        certified = w.contains(-1) and w.rad() < arb(1)/2
        failures += not certified
        print(f"circle of radius {CIRCLE_RADIUS} round {tuple(c/10000 for c in centre)}: winding number {w}  certified: {certified}")

# Integer centers in units of 1/10000 for the eight adapted-basis shifts.
SHIFT_TESTS = (
    ((0, 0, 0), (329, 4980), -1),
    ((0, 0, 1), (15581, 19196), 1),
    ((0, 1, 0), (329, 4980), 1),
    ((0, 1, 1), (15581, 19196), -1),
    ((1, 0, 0), (7153, -2572), 1),
    ((1, 0, 1), (23046, 21590), -1),
    ((1, 1, 0), (7153, -2572), -1),
    ((1, 1, 1), (23046, 21590), 1),
)
assert {shift for shift, _, _ in SHIFT_TESTS} == set(product((0, 1), repeat=3))
for shift, centre, expected in SHIFT_TESTS:
    w = winding(centre, shift)
    assert w.contains(expected) and w.rad() < arb(1)/2
    print(f"shift {shift}/2: winding {w}", flush=True)

sys.exit(failures)

"""Solitons on a background of positive genus, and what xi at one point leaves open (Theorem V.3.4).

Background: a pair (q, p) with a symmetric commuting operator Q and a nonsingular curve F(lam, eta) = 0 of genus g, with
tau(lam, eta) = (conj lam, conj eta). N real energies lam_j of the spectrum of multiplicity one, constants c_j > 0.
Over lam_j there are two points P_j, tau P_j that are not real;
    P_j is the one whose eigenfunction f_j = psi_(P_j) decays at +infinity. With
    M_jl = delta_jl / c_j + int_x^inf f_j conj(f_l),   M h = f,   X_l(P) = -i B(psi_P, f_l) / (lam(P) - lam_l),
    q# = q + 3 (log det M)'',   p# = p - 3 Im (sum_j f_j' conj(h_j))',   psi#_P = psi_P - sum_l h_l X_l(P).
The zeros of psi#_P(x0) on the curve are a divisor D' of degree g + N, and
    theta# = psi#_P conj(psi#_(tau P)) dlam / B(psi_P, psi_(tau P))
has the zeros D' + tau D', simple poles at P_j and tau P_j, the residue i |h_j|^2 / c_j at tau P_j,
and is nonnegative on the real points. The theorem: every other splitting of these 2(g + N) zeros belongs to exactly one
pair of the same kind, whose background has the divisor D_0 ~ D' - sum_j tau P_j, with constants c_j > 0,
and it has the same xi(., x0).

 A. Genus one, N = 2, closed formulas with Weierstrass functions. The formulas for q#, p#, psi#;
    the eigenfunctions h_j and
    (h_j, h_l) = c_j delta_jl; G_H# from the Weyl solutions of H# alone.
 B. The same example: the six zeros at x0, the sign of theta# and its residues; for each of the 2^3 choices of D' the
    translation of the background and the constants c_j,
    and G(x0, x0, lam) from the Weyl solutions of the new operator alone. Two observations:
    compare the first derivatives and short-distance separation of the eight q values.
 C. Genus four, N = 1 (the background of check_divisor.py):
    for each of the 2^5 choices the background divisor D_0 by linear algebra on the curve;
    its numerator is real and nonnegative on the real points, and c > 0.
 D. Those of the 32 choices for which it is easy: the new coefficients from the flow of D_0 and the equation for f,
    and their Green's function at x0 from the differential equation.
"""

import itertools
from dataclasses import dataclass

import numpy as np
from check_boundary_xi import Potential, green_dominant
from check_commuting import EX1, PERIOD
from check_divisor import (
    X0,
    Curve,
    NearCollision,
    coefficients,
    follow,
    n_value,
    numerator,
    real_sample,
    rhs,
)
from check_spectral_resolution import Numerics
from check_transform import free_green
from scipy.integrate import solve_ivp
from scipy.special import ellipk

Points = np.ndarray  # shape (2, n): lam and eta


# ---------------------------------------------------------------- genus one, closed formulas
E1, E2, E3 = 1.2, -0.2, -1.0
GAMMA: float = 0.8
PIECES: int = 4
DEGREE: int = 27
REACH: float = 4.8
SEGMENTS: int = 6
P0: float = 0.3
MOD: float = (E2 - E3) / (E1 - E3)
OM1: float = float(ellipk(MOD) / np.sqrt(E1 - E3))
OM3: complex = complex(1j * ellipk(1 - MOD) / np.sqrt(E1 - E3))
NOME: float = float(np.exp(1j * np.pi * OM3 / OM1).real)
GI2: float = 2 * (E1**2 + E2**2 + E3**2)
GI3: float = 4 * E1 * E2 * E3
CA: float = -GI2 / 4 + 3 * GAMMA**4 / 16 - 3 * GAMMA * P0
CB: float = GAMMA**3 + 2 * P0
CC: float = 3 * GI2 * GAMMA**2 / 16 - GI3 / 4 - 11 * GAMMA**6 / 64 + GAMMA**3 * P0 + P0**2


def theta(v: complex, order: int) -> complex:
    """The derivative of the given order of theta_1(v) with the nome NOME."""
    n = np.arange(12)
    k = 2 * n + 1
    return complex(np.sum(2 * (-1.0) ** n * NOME ** ((n + 0.5) ** 2) * k**order * np.sin(k * v + order * np.pi / 2)))


ETA1: float = -(np.pi**2) / (12 * OM1) * (theta(v=0, order=3) / theta(v=0, order=1)).real
SCALE: float = np.pi / (2 * OM1)


def zeta_w(z: complex) -> complex:
    return ETA1 * z / OM1 + SCALE * theta(v=SCALE * z, order=1) / theta(v=SCALE * z, order=0)


def wp(z: complex) -> tuple[complex, complex]:
    """wp and wp'."""
    t = [theta(v=SCALE * z, order=j) for j in range(4)]
    l1, l2, l3 = t[1] / t[0], t[2] / t[0], t[3] / t[0]
    return -ETA1 / OM1 - SCALE**2 * (l2 - l1**2), -(SCALE**3) * (l3 - 3 * l2 * l1 + 2 * l1**3)


def point(u: complex) -> tuple[complex, complex]:
    """(lam, eta) at the parameter u: eta = wp(u) + (3/4) gamma^2, lam + (b - 3 gamma eta) / 2 = (i/2) wp'(u)."""
    y, dy = wp(z=u)
    eta = y + 0.75 * GAMMA**2
    return 0.5j * dy - 0.5 * (CB - 3 * GAMMA * eta), eta


def curve_one(lam: complex, eta: complex) -> complex:
    return eta**3 + (CA - 3 * GAMMA * lam) * eta + lam**2 + CB * lam + CC


def parameter(lam: complex, eta: complex) -> complex:
    """The inverse of point(), by Newton's method from a grid of starting values."""
    best = (np.inf, 0j)
    for s, t in itertools.product(np.linspace(-0.9, 0.9, 7), np.linspace(-0.9, 0.9, 7)):
        u = s * OM1 + t * OM3 + 0.013 + 0.017j
        for _ in range(60):
            y, dy = wp(z=u)
            step = (y + 0.75 * GAMMA**2 - eta) / dy
            u -= step if abs(step) < 0.3 else 0.3 * step / abs(step)
            if abs(step) < 1e-15:
                break
        for cand in (u, -u):
            best = min(best, (abs(point(u=cand)[0] - lam) + abs(point(u=cand)[1] - eta), cand), key=lambda t: t[0])
        if best[0] < 1e-10:
            break
    assert best[0] < 1e-8, best
    return best[1]


def tau_u(u: complex) -> complex:
    return -complex(np.conj(u))


def form(u: np.ndarray, v: np.ndarray, q: float) -> complex:
    """B(u, v) from the jets (u, u', u'')."""
    return complex(u[2] * np.conj(v[0]) - u[1] * np.conj(v[1]) + u[0] * np.conj(v[2]) + q * u[0] * np.conj(v[0]))


class Background:
    """q = -3 W(x - a) + (3/4) gamma^2, p = -(gamma/2) q + p_0, W(s) = wp(s + omega_3), and its eigenfunctions."""

    def __init__(self, a: float) -> None:
        self.a = a

    def at(self, x: float) -> tuple[float, float, float]:
        w, dw = wp(z=x - self.a + OM3)
        q = -3 * w.real + 0.75 * GAMMA**2
        return q, -3 * dw.real, -GAMMA / 2 * q + P0

    def jet(self, u: complex, x: float) -> np.ndarray:
        """The jet of psi_P(x) = sigma(X + u) exp(-zeta(u) X - i gamma x / 2) / (sigma(X) sigma(u)),
        X = x - a + omega_3, multiplied by a constant that depends on u only."""
        big = x - self.a + OM3
        ratio = theta(v=SCALE * (big + u), order=0) / (theta(v=SCALE * big, order=0) * theta(v=SCALE * u, order=0))
        f = ratio * np.exp(ETA1 * big * u / OM1 - zeta_w(z=u) * big - 0.5j * GAMMA * x)
        f1 = f * (zeta_w(z=big + u) - zeta_w(z=big) - zeta_w(z=u) - 0.5j * GAMMA)
        q = self.at(x=x)[0]
        return np.array([f, f1, (point(u=u)[1] - 2 * q / 3) * f - 1j * GAMMA * f1])


class OnGenusOne:
    """N solitons with the energies lams and the constants c on the background with the translation a."""

    def __init__(self, a: float, us: list[complex], c: np.ndarray) -> None:
        self.bg, self.us, self.c = Background(a=a), us, c
        self.lams = np.array([point(u=u)[0].real for u in us])
        self.memo: dict[float, tuple[float, float, float]] = {}
        if us:
            self.tabulate()

    def multiplier(self, u: complex) -> complex:
        """The Floquet multiplier of psi_(P(u)) for the period 2 omega_1."""
        return complex(self.bg.jet(u=u, x=2 * OM1)[0] / self.bg.jet(u=u, x=0.0)[0])

    def tabulate(self) -> None:
        """Chebyshev coefficients, on PIECES pieces of one period, of the background, the jets of the f_j and
        int_x^inf |f_j|^2; at other x they follow from the multipliers."""
        self.rho = np.array([self.multiplier(u=u) for u in self.us])
        nodes = np.cos(np.pi * (np.arange(DEGREE + 1) + 0.5) / (DEGREE + 1))
        self.table = []
        for k in range(PIECES):
            xs = 2 * OM1 * (k + (nodes + 1) / 2) / PIECES
            rows = [np.concatenate([self.bg.at(x=float(x)), *(self.bg.jet(u=u, x=float(x)) for u in self.us),
                                    [self.diagonal(j=j, x=float(x)) for j in range(len(self.us))]]) for x in xs]
            self.table.append(np.linalg.solve(np.polynomial.chebyshev.chebvander(nodes, DEGREE), np.array(rows)))

    def look_up(self, x: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """(q, q', p), the jets of the f_j as rows, and int_x^inf |f_j|^2."""
        turns = np.floor(x / (2 * OM1))
        place = (x / (2 * OM1) - turns) * PIECES
        k = min(int(place), PIECES - 1)
        row = np.polynomial.chebyshev.chebval(2 * (place - k) - 1, self.table[k])
        n = len(self.us)
        factor = self.rho**turns
        return row[:3].real, row[3: 3 + 3 * n].reshape(n, 3) * factor[:, None], row[3 + 3 * n:].real * np.abs(
            factor) ** 2

    def x_fn(self, u: complex, j: int, x: float) -> complex:
        """X_j(P(u)) at x."""
        lam = point(u=u)[0]
        return -1j * form(u=self.bg.jet(u=u, x=x), v=self.bg.jet(u=self.us[j], x=x),
                          q=self.bg.at(x=x)[0]) / (lam - self.lams[j])

    def diagonal(self, j: int, x: float) -> float:
        """int_x^inf |f_j|^2, as the mean of X_j(P) over a small circle around P_j (X_j is analytic there)."""
        n = 16
        return float(np.mean([self.x_fn(u=self.us[j] + 0.05 * np.exp(2j * np.pi * k / n), j=j, x=x)
                              for k in range(n)]).real)

    def data(self, x: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """The jets of the f_j (rows), M and h."""
        base, jets, diagonal = self.look_up(x=x)
        q = base[0]
        n = len(self.us)
        m = np.zeros((n, n), dtype=complex)
        for i, j in itertools.product(range(n), repeat=2):
            m[i, j] = diagonal[j] + 1 / self.c[j] if i == j else (
                -1j * form(u=jets[i], v=jets[j], q=q) / (self.lams[i] - self.lams[j]))
        return jets, m, np.linalg.solve(m, jets[:, 0])

    def at(self, x: float) -> tuple[float, float, float]:
        if x not in self.memo:
            self.memo[x] = self.compute(x=x)
        return self.memo[x]

    def compute(self, x: float) -> tuple[float, float, float]:
        """(q#, q#', p#) at x."""
        jets, m, h = self.data(x=x)
        q, dq, p = self.look_up(x=x)[0]
        f, f1, f2 = jets.T
        fc, f1c, f2c = np.conj(f), np.conj(f1), np.conj(f2)
        g1, g2 = np.linalg.solve(m, f1), np.linalg.solve(m, f2)
        s = fc @ h  # -(log det M)'
        h1 = g1 + h * s
        s1 = f1c @ h + fc @ h1
        h2 = g2 + h * (fc @ g1) + h1 * s + h * s1
        s2 = f2c @ h + 2 * (f1c @ h1) + fc @ h2
        z1 = f2 @ np.conj(h) + f1 @ np.conj(h1)
        return q - 3 * s1.real, dq - 3 * s2.real, p - 3 * z1.imag

    def potential(self) -> Potential:
        def unused(x: float) -> float:
            raise NotImplementedError(x)

        return (lambda x: self.at(x)[0], lambda x: self.at(x)[1], lambda x: self.at(x)[2], unused)

    def psi(self, u: complex, x: float) -> complex:
        """psi#_P(x)."""
        h = self.data(x=x)[2]
        return complex(self.bg.jet(u=u, x=x)[0] - sum(h[j] * self.x_fn(u=u, j=j, x=x) for j in range(h.size)))

    def ratio(self, u: complex, x: float) -> complex:
        """theta# / dlam = psi#_P conj(psi#_(tau P)) / B(psi_P, psi_(tau P))."""
        b = form(u=self.bg.jet(u=u, x=x), v=self.bg.jet(u=tau_u(u=u), x=x), q=self.bg.at(x=x)[0])
        return self.psi(u=u, x=x) * np.conj(self.psi(u=tau_u(u=u), x=x)) / b

    def green(self, lam: complex, x: float) -> complex:
        """i theta# / dlam at the point P_-(lam) over lam whose eigenfunction decays at -infinity."""
        for eta in np.roots([1, 0, CA - 3 * GAMMA * lam, lam**2 + CB * lam + CC]):
            u = parameter(lam=lam, eta=complex(eta))
            if abs(self.multiplier(u=u)) > 1 and lam.imag > 0:
                return 1j * self.ratio(u=u, x=x)
        raise AssertionError


def soliton_point(lam: float) -> complex:
    """The parameter of P_j over the real energy lam: eta not real, the eigenfunction decays at +infinity."""
    probe = OnGenusOne(a=0.0, us=[], c=np.array([]))
    for eta in np.roots([1, 0, CA - 3 * GAMMA * lam, lam**2 + CB * lam + CC]):
        if abs(eta.imag) > 1e-6:
            u = parameter(lam=lam, eta=complex(eta))
            if abs(probe.multiplier(u=u)) < 1:
                return u
    raise AssertionError


def lattice_part(u: complex) -> tuple[float, float]:
    """u = s omega_1 + t omega_3 with s, t in (-1, 1]."""
    s, t = u.real / OM1, u.imag / OM3.imag
    return s - 2 * np.round(s / 2), t - 2 * np.round(t / 2)


def zeros_on_curve(sol: OnGenusOne, x: float) -> tuple[list[complex], float]:
    """The zeros of theta# at x as parameters u. The function F_eta prod(lam - lam_j) theta#/dlam is a polynomial in the
    monomials of weight at most 8 (lam has weight 3, eta has 2), which is found from its values and solved for."""
    monomials = [(0, 0), (0, 1), (1, 0), (0, 2), (1, 1), (2, 0), (1, 2), (2, 1)]
    rng = np.random.default_rng(1)
    us = [complex(a * OM1 + b * OM3) for a, b in rng.uniform(0.15, 0.9, size=(14, 2))]
    rows, values = [], []
    for u in us:
        lam, eta = point(u=u)
        rows.append([lam**a * eta**b for a, b in monomials])
        slope = 3 * eta**2 + CA - 3 * GAMMA * lam
        values.append(slope * np.prod(lam - sol.lams) * sol.ratio(u=u, x=x))
    coef, *_ = np.linalg.lstsq(np.array(rows), np.array(values), rcond=None)
    fit = float(np.max(np.abs(np.array(rows) @ coef - np.array(values))) / np.max(np.abs(values)))
    fit = max(fit, float(np.max(np.abs(coef.imag))))
    coef = coef.real
    # on the curve lam^2 = -(eta^3 + (A - 3 gamma lam) eta + b lam + C): reduce to a(eta) + b(eta) lam,
    # then take the norm
    poly = np.polynomial.polynomial
    lam2_0 = np.array([-CC, -CA, 0.0, -1.0])
    lam2_1 = np.array([-CB, 3 * GAMMA])
    a0, a1 = np.zeros(1), np.zeros(1)
    for (i, j), val in zip(monomials, coef, strict=True):
        power = val * np.eye(1, 4, j)[0]
        if i == 0:
            a0 = poly.polyadd(a0, power)
        elif i == 1:
            a1 = poly.polyadd(a1, power)
        else:
            a0, a1 = poly.polyadd(a0, poly.polymul(power, lam2_0)), poly.polyadd(a1, poly.polymul(power, lam2_1))
    # norm of a0 + a1 lam: the two lam have the sum lam2_1 and the product -lam2_0
    norm = poly.polysub(poly.polyadd(poly.polymul(a0, a0), poly.polymul(poly.polymul(a0, a1), lam2_1)),
                        poly.polymul(poly.polymul(a1, a1), lam2_0))
    norm = np.trim_zeros(np.where(np.abs(norm) < 1e-9 * np.max(np.abs(norm)), 0, norm), "b")
    out = []
    for eta in poly.polyroots(norm):
        lam = -poly.polyval(eta, a0) / poly.polyval(eta, a1)
        if np.min(np.abs(lam - sol.lams)) > 1e-6:  # the real points R_j over lam_j are zeros of the polynomial only
            out.append(parameter(lam=complex(lam), eta=complex(eta)))
    return out, fit


def part_a(sol: OnGenusOne) -> None:
    print(f"== A: genus one, gamma = {GAMMA}, p_0 = {P0}, energies {np.round(sol.lams, 10)}, c = {sol.c}")
    lam = 1.3 + 0.7j
    for eta in np.roots([1, 0, CA - 3 * GAMMA * lam, lam**2 + CB * lam + CC]):
        u = parameter(lam=lam, eta=complex(eta))
        x, h = 0.21, 1e-3
        f = [sol.bg.jet(u=u, x=x + k * h)[0] for k in range(-3, 4)]
        d1 = (f[6] - 9 * f[5] + 45 * f[4] - 45 * f[2] + 9 * f[1] - f[0]) / (60 * h)
        jet = sol.bg.jet(u=u, x=x)
        f2 = [sol.bg.jet(u=u, x=x + k * h)[2] for k in range(-3, 4)]
        d3 = (f2[6] - 9 * f2[5] + 45 * f2[4] - 45 * f2[2] + 9 * f2[1] - f2[0]) / (60 * h)
        q, dq, p = sol.bg.at(x=x)
        assert abs(d1 - jet[1]) < 1e-9 * np.max(np.abs(jet))
        assert abs(1j * d3 + 1j * q * jet[1] + 0.5j * dq * jet[0] - (p + lam) * jet[0]) < 1e-8 * np.max(np.abs(jet))
    xs = np.linspace(-14, 14, 2801)
    hs = np.array([sol.data(x=float(x))[2] for x in xs])
    gram = hs.T @ np.conj(hs) * (xs[1] - xs[0])
    off = float(np.max(np.abs(gram - np.diag(sol.c))))
    pot = sol.potential()
    step = 1e-4
    slope = max(abs((pot[0](x + step) - pot[0](x - step)) / (2 * step) - pot[1](x)) for x in (-0.7, 0.2, 1.1))
    worst = 0.0
    for lam in (3 + 5j, -9 + 6j, 20 + 12j):
        for x in (-0.5, 0.37):
            worst = max(worst, abs(green_dominant(lam=lam, x0=x, pot=pot) / sol.green(lam=lam, x=x) - 1))
    print(f"   psi_P solves both equations; (h_j, h_l) = c_j delta_jl to {off:.1e}; q#' against differences {slope:.1e};"
          f" G_H# from the Weyl solutions of H# against the formula {worst:.1e}")
    assert off < 1e-6 and slope < 1e-5 and worst < 1e-8


def part_b(sol: OnGenusOne) -> None:
    print("\n== B: the zeros at x0 and the 8 choices")
    zeros, fit = zeros_on_curve(sol=sol, x=X0)
    own = [u for u in zeros if abs(sol.psi(u=u, x=X0)) < 1e-6]
    print(f"   theta# F_eta prod(lam - lam_j) / dlam is a real polynomial to {fit:.1e}; {len(zeros)} zeros, {len(own)} of them zeros of psi#")
    assert fit < 1e-8 and len(zeros) == 6 and len(own) == 3
    h = sol.data(x=X0)[2]
    for j, u in enumerate(sol.us):
        center = tau_u(u=u)
        n = 24
        circle = [center + 0.02 * np.exp(2j * np.pi * k / n) for k in range(n)]
        res = np.mean([sol.ratio(u=v, x=X0) * (point(u=v + 1e-5)[0] - point(u=v - 1e-5)[0]) / 2e-5 * (v - center)
                       for v in circle])
        print(f"   residue of theta# at tau P_{j + 1}: {res:.8f}, i |h_j|^2/c_j = {1j * abs(h[j]) ** 2 / sol.c[j]:.8f}")
        assert abs(res - 1j * abs(h[j]) ** 2 / sol.c[j]) < 1e-6
    for line in (0.0, OM1):
        for t in np.linspace(0.07, 1.93, 25):
            u = complex(line + t * OM3)
            assert abs(point(u=u)[0].imag) < 1e-9
            # d lam / d(Im u); the boundary orientation is that of increasing Im u for Re u = 0 and of decreasing Im u
            # for Re u = omega_1
            lam_dot = ((point(u=u + 1e-5j)[0] - point(u=u - 1e-5j)[0]) / 2e-5).real
            value = (sol.ratio(u=u, x=X0) * lam_dot).real
            assert value * (1 if line == 0 else -1) > 0, (line, t, value)
    print("   theta# has one sign on each of the two circles of real points, opposite signs for the direction of increasing Im u")

    reference = {lam: green_dominant(lam=lam, x0=X0, pot=sol.potential()) for lam in (3 + 5j, -9 + 6j)}
    found: list[tuple[float, float]] = []
    nearby = []
    for flips in itertools.product((False, True), repeat=3):
        chosen = [tau_u(u=u) if flip else u for u, flip in zip(own, flips, strict=True)]
        # psi_P(x0) = 0 at u = -(x0 - a + omega_3)
        s, t = lattice_part(u=sum(chosen) - sum(tau_u(u=u) for u in sol.us) + X0 + OM3)
        a = float(s * OM1)
        new = OnGenusOne(a=a, us=sol.us, c=np.ones(2))
        rows = np.array([[new.x_fn(u=u, j=j, x=X0) for j in range(2)] for u in chosen])
        values = -np.array([new.bg.jet(u=u, x=X0)[0] for u in chosen])
        weights, *_ = np.linalg.lstsq(rows, values, rcond=None)
        misfit = float(np.max(np.abs(rows @ weights - values)) / np.max(np.abs(values)))
        at_poles = []
        for i in range(2):
            others = sum(weights[j] * (new.diagonal(j=j, x=X0) if i == j else new.x_fn(u=sol.us[i], j=j, x=X0))
                         for j in range(2))
            at_poles.append(new.bg.jet(u=sol.us[i], x=X0)[0] + others)
        c = -weights / np.array(at_poles)
        assert abs(t) < 1e-7 and misfit < 1e-7 and np.max(np.abs(c.imag)) < 1e-6 * np.max(np.abs(c)) and np.min(
            c.real) > 0, (t, misfit, c)
        new.c = c.real
        new.memo.clear()
        pot = new.potential()
        err = max(abs(green_dominant(lam=lam, x0=X0, pot=pot) / g - 1) for lam, g in reference.items())
        nearby.append([pot[0](X0), pot[1](X0), pot[0](X0+0.001), pot[0](X0-0.001)])
        found.append((pot[0](X0 + 0.6), pot[2](X0 + 0.6)))
        print(f"   flips {''.join('x' if f else '.' for f in flips)}: background translated to a = {a:+.6f} (distance from the real class {abs(t):.1e}),"
              f" c = ({c[0].real:.6f}, {c[1].real:.6f}), Im c {np.max(np.abs(c.imag)):.1e}; G(x0, x0, lam) from the new operator alone {err:.1e}")
        assert err < 1e-8
        if not any(flips):
            assert abs(np.sin(np.pi * (a - sol.bg.a) / (2 * OM1))) < 1e-7 and np.max(np.abs(c.real / sol.c - 1)) < 1e-6
    gap = min(max(abs(s[0] - t[0]), abs(s[1] - t[1])) for s, t in itertools.combinations(found, 2))
    diffs = np.array([np.abs(np.subtract(a, b)) for a, b in itertools.combinations(nearby, 2)])
    print(f"   two points: q spread {diffs[:, 0].max():.4g}, slope gap {diffs[:, 1].min():.5g}, "
          f"q gap at ±0.001 {diffs[:, 2:].min():.5g}")
    assert diffs[:, 0].max() < 1e-7 and diffs[:, 1].min() > 1e-5 and diffs[:, 2:].min() > 1e-8
    mirror = sol.at(x=X0 - 0.6)
    last = abs(found[-1][0] - mirror[0]) + abs(found[-1][1] - mirror[2])
    # D ~ D_0 + sum (tau P_j - P_j) at -infinity
    before = lattice_part(u=sol.bg.a + sum(tau_u(u=u) - u for u in sol.us))
    far = {side: max(abs(s - t) for x in (12.0, 12.7)
                     for s, t in zip(sol.at(x=side * x), Background(a=a).at(x=side * x), strict=True))
           for side, a in ((1, sol.bg.a), (-1, before[0] * OM1))}
    print(f"   at +infinity the pair tends to the background, a = {sol.bg.a:.6f} (distance at x = 12: {far[1]:.1e}), at -infinity to its translate with"
          f" a = {before[0] * OM1:.6f} (distance at x = -12: {far[-1]:.1e}); the reflection has a = 2 x0 - {before[0] * OM1:.6f} = {2 * X0 - before[0] * OM1:.6f}")
    assert abs(before[1]) < 1e-7 and max(far.values()) < 1e-4
    print(f"   any two of the 8 pairs differ at x0 + 0.6 by at least {gap:.4f}; all three flipped = the reflection about x0 to {last:.1e}")
    assert gap > 1e-3 and last < 1e-7


# ---------------------------------------------------------------- genus four, one soliton
# weight <= 11
MONOMIALS: tuple[tuple[int, int], ...] = ((2, 1), (0, 2), (3, 0), (1, 1), (2, 0), (0, 1), (1, 0), (0, 0))


def monomials(pts: Points) -> np.ndarray:
    return np.array([pts[0] ** a * pts[1] ** b for a, b in MONOMIALS]).T


@dataclass(frozen=True)
class Choice:
    flips: tuple[bool, ...]
    d0: Points
    c: float  # for the normalization f(x0) = 1
    tail: float  # int_x0^inf |f|^2


class GenusFour:
    """One soliton at the real energy lam1 on the background of genus four of check_divisor.py."""

    def __init__(self, lam1: float, strength: float) -> None:
        self.curve, self.num, self.lam1 = Curve(), Numerics(ex=EX1), lam1
        self.w = self.num.state(x0=X0)
        self.d0 = self.curve.divisor(*self.w)
        self.n0 = numerator(points=self.d0).real
        roots = np.roots(np.array(self.curve.cubic(lam1), dtype=float))
        self.real = np.array([[lam1], [float(roots[int(np.argmin(np.abs(roots.imag)))].real)]], dtype=complex)
        pair = [complex(r) for r in roots if abs(r.imag) > 1e-6]
        decays = [self.decay(eta=r) for r in pair]
        self.p1 = np.array([[lam1], [pair[int(np.argmin(decays))]]], dtype=complex)
        assert min(decays) < 1 < max(decays)
        self.tail = self.mean_x()
        self.strength = strength  # -s tail in (0, 1) for W = 1 + s X
        self.s = -strength / self.tail
        self.c = -self.s / (1 + self.s * self.tail)

    def decay(self, eta: complex) -> float:
        """|rho| of the eigenfunction at (lam1, eta)."""
        multipliers, vectors = self.num.floquet(lam0=self.lam1, x0=X0)
        v = self.jet(lam=self.lam1, eta=eta)
        size = [abs(np.vdot(vectors[:, k], v)) / np.linalg.norm(vectors[:, k]) / np.linalg.norm(v) for k in range(3)]
        return float(abs(multipliers[int(np.argmax(size))]))

    def jet(self, lam: complex, eta: complex) -> np.ndarray:
        """The eigenvector of J(x0, lam) with first component one."""
        j = np.array(self.curve.jet_fn(*self.w, lam), dtype=complex)
        _, _, vh = np.linalg.svd(j - eta * np.eye(3))
        v = np.conj(vh[-1])
        return v / v[0]

    def x_fn(self, lam: complex, eta: complex) -> complex:
        return -1j * form(u=self.jet(lam=lam, eta=eta), v=self.jet(*self.p1[:, 0]),
                          q=-24 * self.w[0]) / (lam - self.lam1)

    def mean_x(self) -> float:
        """X(P_1) = int_x0^inf |f|^2 as a mean over a circle around P_1."""
        n, total = 16, 0j
        for k in range(n):
            lam = self.lam1 + 0.05 * np.exp(2j * np.pi * k / n)
            roots = np.roots(np.array(self.curve.cubic(lam), dtype=complex))
            total += self.x_fn(lam=lam, eta=complex(roots[int(np.argmin(np.abs(roots - self.p1[1, 0])))]))
        assert abs((total / n).imag) < 1e-9
        return float((total / n).real)

    def green_at(self, lam: complex, eta: complex) -> complex:
        """i theta# / dlam = i (N / F_eta) W conj(W o tau) at a point over lam."""
        w1 = 1 + self.s * self.x_fn(lam=lam, eta=eta)
        w2 = 1 + self.s * self.x_fn(lam=np.conj(lam), eta=complex(np.conj(eta)))
        return complex(1j * n_value(coeffs=self.n0, lams=np.array([lam]),
                                    etas=np.array([eta]))[0] / self.curve.f_eta(lam, eta) * w1 * np.conj(w2))

    def polynomial(self) -> tuple[np.ndarray, float]:
        """n# = N# (lam - lam1), N# = N W conj(W o tau): the coefficients in MONOMIALS, from values at points."""
        rows, values = [], []
        for lam in (2 + 3j, -8 + 2j, 11 - 6j, 5 + 12j, -21 - 4j):
            for eta in np.roots(np.array(self.curve.cubic(lam), dtype=complex)):
                pt = np.array([[lam], [eta]])
                w1 = 1 + self.s * self.x_fn(lam=lam, eta=complex(eta))
                w2 = 1 + self.s * self.x_fn(lam=np.conj(lam), eta=complex(np.conj(eta)))
                rows.append(monomials(pts=pt)[0])
                values.append(n_value(coeffs=self.n0, lams=pt[0], etas=pt[1])[0] * w1 * np.conj(w2) * (lam - self.lam1))
        scale = np.max(np.abs(rows), axis=0)
        coef, *_ = np.linalg.lstsq(np.array(rows) / scale, np.array(values), rcond=None)
        misfit = float(np.max(np.abs(np.array(rows) / scale @ coef - np.array(values))) / np.max(np.abs(values)))
        coef = coef / scale
        return coef, max(misfit, abs(coef[0] - 1), float(np.max(np.abs(coef.imag) / (1 + np.abs(coef.real)))))

    def common_zeros(self, coef: np.ndarray, known: Points) -> Points:
        """The zeros on the curve of the polynomial with these coefficients in MONOMIALS, except the known ones."""
        c = dict(zip(MONOMIALS, coef, strict=True))
        samples = 40.0 * np.exp(2j * np.pi * np.arange(12) / 12)
        norms = []
        for lam in samples:
            etas = np.roots(np.array(self.curve.cubic(lam), dtype=complex))
            norms.append(np.prod([sum(v * lam**a * eta**b for (a, b), v in c.items()) for eta in etas]))
        norm = np.fft.fft(np.array(norms)) / 12 / 40.0 ** np.arange(12)
        quotient, rest = np.polydiv(norm[::-1], np.poly(known[0]))  # two known zeros may have the same lam
        assert np.max(np.abs(np.polyval(rest, samples))) < 1e-6 * np.max(np.abs(norms))
        out = []
        for lam in np.roots(quotient):
            etas = np.roots(np.array(self.curve.cubic(lam), dtype=complex))
            eta = min(etas, key=lambda e, lam=lam: abs(sum(v * lam**a * e**b for (a, b), v in c.items())))
            pt = np.array([lam, eta], dtype=complex)
            for _ in range(30):  # Newton for F = 0 and the polynomial = 0
                value = np.array([self.curve.f(*pt), sum(v * pt[0] ** a * pt[1] ** b for (a, b), v in c.items())])
                d_lam = sum(v * a * pt[0] ** (a - 1) * pt[1] ** b for (a, b), v in c.items() if a)
                d_eta = sum(v * b * pt[0] ** a * pt[1] ** (b - 1) for (a, b), v in c.items() if b)
                step = np.linalg.solve(np.array([[self.curve.f_lam(*pt), self.curve.f_eta(*pt)], [d_lam, d_eta]]),
                                       value)
                pt = pt - step
            out.append(pt)
        return np.array(out).T

    def split(self, flips: tuple[bool, ...], own: Points, coef: np.ndarray) -> Choice:
        """The background divisor and the constant for the choice D'.
        v = A / n# with A of weight 11 that vanishes on tau D',
        at the real point over lam1 and at tau P_1 has the poles D' and the zeros D_0 + tau P_1; W = 1 / v."""
        chosen = np.where(np.array(flips), np.conj(own), own)
        known = np.hstack([np.conj(chosen), self.real, np.conj(self.p1)])
        rows = monomials(pts=known)
        scale = np.max(np.abs(rows), axis=0)
        a = np.append(1.0, np.linalg.solve(rows[:, 1:] / scale[1:], -rows[:, 0]) / scale[1:])
        d0 = self.common_zeros(coef=a, known=known)
        n_new = numerator(points=d0)

        def w_fn(lam: complex, near: complex) -> tuple[complex, np.ndarray]:
            roots = np.roots(np.array(self.curve.cubic(lam), dtype=complex))
            pt = np.array([[lam], [roots[int(np.argmin(np.abs(roots - near)))]]])
            row = monomials(pts=pt)[0]
            return complex(row @ coef / (row @ a)), pt

        circle = 0.05 * np.exp(2j * np.pi * np.arange(16) / 16)
        residue = np.mean([w_fn(lam=self.lam1 + z, near=np.conj(self.p1[1, 0]))[0] * z for z in circle])
        value = np.mean([w_fn(lam=self.lam1 + z, near=self.p1[1, 0])[0] for z in circle])
        pole = np.conj(self.p1)
        # B(psi_P, psi_tauP) = F_eta / N
        pairing = self.curve.f_eta(*pole[:, 0]) / n_value(coeffs=n_new, lams=pole[0], etas=pole[1])[0]
        s = residue / (-1j * pairing)
        c = -s / value
        assert np.max(np.abs(n_new.imag)) < 1e-5 * (1 + np.max(np.abs(n_new))) and abs(c.imag) < 1e-6 * abs(
            c) and c.real > 0, (n_new, c)
        return Choice(flips=flips, d0=d0, c=float(c.real), tail=float(((value - 1) / s).real))


def green_on_background(g4: GenusFour, choice: Choice, lam: complex,
                        reach: float) -> tuple[complex, float, float] | None:
    """G_H#(x0, x0, lam) from the differential equation of H#,
    with the background from the flow of the divisor and f from its equation;
    also q# and p# at the end of the first segment. Coordinates (u, u', v = u'' + q u / 2), which do not need q'.
    None if two points of the divisor come close to each other on the way (then the flow on the real axis is not
    accurate)."""
    track = follow(curve=g4.curve, points=choice.d0, a=X0, b=X0 + PERIOD, grid=np.array([]), zs=(-1j * g4.lam1,))
    assert track.pole is None
    multipliers, vectors = np.linalg.eig(track.transfers[0])
    k0 = int(np.argmin(np.abs(multipliers)))
    f0 = vectors[:, k0] / vectors[0, k0]  # the Floquet solution that decays at +infinity

    def coefficient_matrix(q: complex, p: complex, z: complex) -> np.ndarray:
        return np.array([[0, 1, 0], [-q / 2, 0, 1], [z - 1j * p, -q / 2, 0]])

    options = {"rtol": 1e-11, "atol": 1e-13, "method": "DOP853"}

    def sharp(y: np.ndarray) -> tuple[complex, complex, complex, complex]:
        """q, p and q#, p#."""
        q, p = coefficients(points=y[:8].reshape(2, 4))
        f = y[8:11]
        tau = 1 / choice.c + choice.tail - y[11].real
        f2 = f[2] - q / 2 * f[0]
        m, slope = abs(f[0]) ** 2 / tau, 2 * (f[1] * np.conj(f[0])).real / tau
        w, w1 = (f[1] * np.conj(f[0])).imag / tau, (f2 * np.conj(f[0])).imag / tau
        return q, p, q - 3 * (slope + m**2), p - 3 * (w1 + w * m)

    def system(x: float, y: np.ndarray) -> np.ndarray:
        """The divisor (8), f (3), int |f|^2 (1), and the transfer matrices of H# at lam and conj(lam) (18)."""
        q, p, qs, ps = sharp(y=y)
        out = [rhs(x, y[:8], g4.curve, (), 0.0, 0.0), coefficient_matrix(q=q, p=p, z=-1j * g4.lam1) @ y[8:11],
               [abs(y[8]) ** 2]]
        for k, ev in enumerate((lam, np.conj(lam))):
            out.append((coefficient_matrix(q=qs, p=ps, z=-1j * ev) @ y[12 + 9 * k: 21 + 9 * k].reshape(3, 3)).ravel())
        return np.concatenate(out)

    # in segments: T^-1 w for the product T of the transfer matrices tends to the solution that decays outward
    unit = np.concatenate([np.eye(3).ravel(), np.eye(3).ravel()])
    waves, far = [], (0.0, 0.0)
    for sign, block in ((-1, 0), (1, 1)):
        y, x, parts = np.concatenate([choice.d0.ravel(), f0, [0], unit]).astype(complex), X0, []
        for k in range(SEGMENTS):
            run = solve_ivp(system, (x, x + sign * reach / SEGMENTS), y, events=NearCollision(), **options)
            if run.status != 0:
                return None
            x, y = float(run.t[-1]), run.y[:, -1]
            parts.append(y[12 + 9 * block: 21 + 9 * block].reshape(3, 3))
            y = np.concatenate([y[:12], unit])
            if k == 0:
                _, _, qs, ps = sharp(y=y)
                far = (float(qs.real), float(ps.real))
        v = np.array([1.0, 0.3 - 0.2j, 0.1 + 0.4j])
        for part in reversed(parts):
            v = np.linalg.solve(part, v)
            v = v / np.linalg.norm(v)
        waves.append(v)
    psi, chi = waves
    b = psi[2] * np.conj(chi[0]) - psi[1] * np.conj(chi[1]) + psi[0] * np.conj(chi[2])  # B in these coordinates
    return complex(1j * psi[0] * np.conj(chi[0]) / b), far[0], far[1]


def part_c(g4: GenusFour) -> list[Choice]:
    print(f"\n== C: genus four with one soliton at lam_1 = {g4.lam1}, c |f(x0)|^2 = {g4.c:.6f}")
    coef, misfit = g4.polynomial()
    zeros = g4.common_zeros(coef=coef, known=g4.real)
    size = np.array([abs(1 + g4.s * g4.x_fn(lam=complex(p[0]), eta=complex(p[1]))) for p in zeros.T])
    own = zeros[:, size < 1e-6]
    print(f"   n# is a real polynomial of weight 11 with leading coefficient one to {misfit:.1e}; {zeros.shape[1]} zeros, {own.shape[1]} of them zeros of psi#")
    assert misfit < 1e-7 and zeros.shape[1] == 10 and own.shape[1] == 5
    edges = g4.curve.real_branch_points()
    sample = real_sample(curve=g4.curve, edges=edges, count=60)
    base = n_value(coeffs=g4.n0, lams=sample[0], etas=sample[1])
    out, least = [], np.inf
    for flips in itertools.product((False, True), repeat=5):
        choice = g4.split(flips=flips, own=own, coef=coef)
        ratio = float(np.min(n_value(coeffs=numerator(points=choice.d0).real, lams=sample[0], etas=sample[1]) / base))
        least = min(least, ratio)
        assert ratio > 0 and choice.tail > 0, (flips, ratio, choice.tail)
        out.append(choice)
    first = out[0]
    back = float(max(np.min(np.abs(first.d0[0] - z)) for z in g4.d0[0]))
    print(f"   all 32 choices: the background numerator is real and has the sign of N at {sample.shape[1]} real points (smallest quotient {least:.1e}), c > 0:")
    print("   c |f(x0)|^2 = " + ", ".join(f"{ch.c:.4f}" for ch in out))
    print(f"   no flip gives back D_0 to {back:.1e}, c to {abs(first.c - g4.c):.1e} and int |f|^2 to {abs(first.tail - g4.tail):.1e}")
    assert back < 1e-6 and abs(first.c - g4.c) < 1e-6 and abs(first.tail - g4.tail) < 1e-6
    values = np.array([coefficients(points=ch.d0) for ch in out])
    gap = min(abs(values[i] - values[j]).max() + abs(out[i].c - out[j].c)
              for i, j in itertools.combinations(range(32), 2))
    print(f"   background (q_1, p) at x0: q_1 in [{values[:, 0].real.min():.3f}, {values[:, 0].real.max():.3f}],"
          f" p in [{values[:, 1].real.min():.3f}, {values[:, 1].real.max():.3f}]; any two choices differ by at least {gap:.4f} in (q_1, p, c)")
    assert gap > 1e-4
    return out


def part_d(g4: GenusFour, choices: list[Choice]) -> None:
    print("\n== D: the Green's function at x0 for the new operators, from the differential equation alone")
    lam = 12 + 60j
    pt = np.array([lam, min(np.roots(np.array(g4.curve.cubic(lam), dtype=complex)),
                            key=lambda e: abs(g4.green_at(lam=lam, eta=e) - free_green(lam=lam)))])
    formula = g4.green_at(lam=lam, eta=complex(pt[1]))
    done, worst = [], 0.0
    for choice in choices:
        result = green_on_background(g4=g4, choice=choice, lam=lam, reach=REACH)
        if result is None:
            continue
        worst = max(worst, abs(result[0] / formula - 1))
        done.append(result[1:])
    gap = min(abs(s[0] - t[0]) + abs(s[1] - t[1]) for s, t in itertools.combinations(done, 2))
    print(f"   {len(done)} of the 32 choices (those for which the points of the background divisor stay apart on [x0 - {REACH}, x0 + {REACH}]):"
          f" G(x0, x0, {lam}) agrees with i theta#/dlam = {formula:.8f} to {worst:.1e}; any two of them differ at x0 + {REACH / SEGMENTS:.1f} by at least {gap:.4f}")
    assert len(done) >= 4 and worst < 1e-6 and gap > 1e-3


def main() -> None:
    us = [soliton_point(lam=-3.0), soliton_point(lam=4.0)]
    sol = OnGenusOne(a=0.15, us=us, c=np.ones(2))
    # constants of a size at which both solitons are near x0
    for j in range(2):
        sol.c[j] = (0.8, 2.0)[j] / abs(sol.bg.jet(u=us[j], x=X0)[0]) ** 2
    part_a(sol=sol)
    part_b(sol=sol)
    g4 = GenusFour(lam1=31.0, strength=0.6)
    choices = part_c(g4=g4)
    part_d(g4=g4, choices=choices)
    print("\nALL PASS")


if __name__ == "__main__":
    main()

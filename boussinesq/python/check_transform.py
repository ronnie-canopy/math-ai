"""Double commutation for H = i L_3, and what xi at one point does not see (Theorem V.3.1, Propositions V.3.2 and
V.3.3).

H u = i u''' + i q u' + (i/2) q' u - p u, B(u, v) = u'' conj(v) - u' conj(v') + u conj(v'') + q u conj(v).
Let H f = lam0 f with f square integrable at +infinity, nu = Im lam0 >= 0, and
    tau = alpha + int_x^inf |f|^2   (alpha = 0 if nu > 0, where tau = -B(f, f) / (2 nu); alpha > 0 if nu = 0, B(f, f) =
    0),
    q# = q + 3 (log tau)'',   p# = p - 3 (Im(f' conj f) / tau)',   psi# = psi - f X / tau,
      X = -i B(psi, f) / (lam - conj lam0).

 A. Exact, with the jets of q, p, f, psi, chi, g as independent symbols (so for arbitrary coefficients): for any g and Y
    with Y' = -conj(f) g, H#(g - f Y / tau) = H g - (f / tau)(conj(lam0) Y - i B(g, f)), up to a multiple of
    B(f, f) + 2 nu tau; so H# psi# = lam psi#; |psi#|^2 = |psi|^2 + (|X|^2 / tau)'; B#(psi#, chi#) = B(psi, chi)
    - i (lam - conj mu) X_psi conj(X_chi) / tau; and the jets at a zero of f: q# = q, p# = p, q#' = q' - 12 nu.
 B. Exact: the example q# = 9 r^2 (2 cos t - 1) / (2 - cos t)^2, p# = 0, t = sqrt(3) r x + pi/3, lam0 = i r^3,
    from q = p = 0: the formulas, the eigenfunctions, the commuting operator P_4 + r^2 P_2, and d_6, d_7,
    d_8 = 0 at x = 0. Numerical, from the monodromy matrix: the Floquet multipliers are those of i d^3,
    and G_H(0, 0, lam) = G_0(lam), while G_H(x, x, lam) != G_0(lam) at other x.
 C. Numerical, for the periodic potential of check_boundary_xi.py: a solution f in N_+(lam0) with f(x0) = 0 gives
    coefficients that are not periodic, with the same G_H(x0, x0, lam); and a Floquet solution f gives periodic
    coefficients with the same multipliers. In both cases G_H# is computed from H# alone.
 D. q = p = 0 and lam0 not imaginary: q#, p# decay at both ends; int (G# - G_0) dx = -D'/D with the stated D.
 E. An eigenvalue added at a real lam0 to a background with compact support, and a second one after it:
    the diagonal atom masses from the Weyl solutions of H#. With (H-z)^-1 these are coefficients of 1/(lam0-z).
 F. N solitons: the formulas, the eigenfunctions, G_H against the Weyl solutions, and for N = 3 the 2^3 pairs with the
    same G_H(x0, x0, .). An eigenfunction that vanishes at a point: the soliton is not seen there.
"""

import itertools
from collections.abc import Callable

import numpy as np
import sympy as sp
from check_boundary_xi import Potential, green_dominant, green_monodromy, periodic, rhs
from check_reality_flows import L3, Series, cube_root, multiply, positive, subtract
from check_reality_flows import A as JET_Q
from check_reality_flows import C as JET_P
from check_scattering import POT as COMPACT
from scipy.integrate import quad, solve_ivp

I = sp.I
ORDER: int = 8
Coefficients = tuple[float, float, float]  # q, q', p at a point


# ---------------------------------------------------------------- A: exact identities in jets
MU, NU, LAM, LAMC, MM, MMC, T = sp.symbols("mu nu lam lamc m mc T")
QS = sp.symbols(f"q0:{ORDER}")
PS = sp.symbols(f"p0:{ORDER}")
F, FC, S, SC, C, CC = (sp.symbols(f"{name}0:3") for name in ("f", "fc", "s", "sc", "c", "cc"))
LAM0 = MU + I * NU
LAM0C = MU - I * NU


def third(u: tuple[sp.Symbol, ...], ev: sp.Expr, conj: bool) -> sp.Expr:
    """u''' from H u = ev u, or from the complex conjugate equation with the conjugate eigenvalue ev."""
    sign = 1 if conj else -1
    return sign * I * (ev + PS[0]) * u[0] - QS[0] * u[1] - QS[1] * u[0] / 2


THIRDS = ((F, third(u=F, ev=LAM0, conj=False)), (FC, third(u=FC, ev=LAM0C, conj=True)),
          (S, third(u=S, ev=LAM, conj=False)), (SC, third(u=SC, ev=LAMC, conj=True)),
          (C, third(u=C, ev=MM, conj=False)), (CC, third(u=CC, ev=MMC, conj=True)))


def dx(e: sp.Expr) -> sp.Expr:
    """d/dx of an expression in the jets and tau, with tau' = -|f|^2."""
    out = -F[0] * FC[0] * sp.diff(e, T)
    for j in range(ORDER - 1):
        out += sp.diff(e, QS[j]) * QS[j + 1] + sp.diff(e, PS[j]) * PS[j + 1]
    for u, top in THIRDS:
        out += sp.diff(e, u[0]) * u[1] + sp.diff(e, u[1]) * u[2] + sp.diff(e, u[2]) * top
    return out


def form(u: tuple, vc: tuple, q: sp.Expr) -> sp.Expr:
    """B(u, v) with the jet of conj(v) given."""
    return u[2] * vc[0] - u[1] * vc[1] + u[0] * vc[2] + q * u[0] * vc[0]


def vanishes(e: sp.Expr) -> bool:
    return sp.expand(sp.numer(sp.together(e))) == 0


def part_a() -> None:
    print("== A: exact identities for arbitrary coefficients")
    q_new = QS[0] + 3 * dx(-F[0] * FC[0] / T)
    current = (F[1] * FC[0] - F[0] * FC[1]) / (2 * I)  # Im(f' conj f)
    p_new = PS[0] - 3 * dx(current / T)
    x_s = -I * form(u=S, vc=FC, q=QS[0]) / (LAM - LAM0C)
    x_sc = I * form(u=F, vc=SC, q=QS[0]) / (LAMC - LAM0)
    x_cc = I * form(u=F, vc=CC, q=QS[0]) / (MMC - LAM0)
    assert vanishes(dx(x_s) + FC[0] * S[0]) and vanishes(dx(x_cc) + F[0] * CC[0])
    bff = form(u=F, vc=FC, q=QS[0])
    assert vanishes(dx(bff) - 2 * NU * F[0] * FC[0])

    new = S[0] - F[0] * x_s / T
    jet = [new]
    for _ in range(3):
        jet.append(dx(jet[-1]))
    residual = I * jet[3] + I * q_new * jet[1] + I / 2 * dx(q_new) * new - p_new * new - LAM * new
    numerator = sp.Poly(sp.expand(sp.numer(sp.together(residual))), *S, *F, *FC, *QS[:4], *PS[:3], T, NU, MU, LAM)
    rest = sp.div(numerator.as_expr(), sp.expand(bff + 2 * NU * T), T, *F, *FC)[1]
    assert numerator.as_expr() != 0 and sp.expand(rest) == 0
    tau = -bff / (2 * NU)
    assert vanishes(residual.subs(T, tau))
    wrong = residual + I * jet[1] * dx(-F[0] * FC[0] / T)  # the factor 4 in place of 3: must fail
    assert not vanishes(wrong.subs(T, tau))
    print("   H# psi# - lam psi# is a multiple of B(f, f) + 2 nu tau, so it vanishes for nu > 0 and for nu = 0 = B(f, f)")

    # the operator identity: g arbitrary (jet g0..g4 independent), Y' = -conj(f) g
    g = sp.symbols("g0:5")
    y = sp.symbols("Y")

    def dg(e: sp.Expr) -> sp.Expr:
        return dx(e) - FC[0] * g[0] * sp.diff(e, y) + sum(sp.diff(e, g[j]) * g[j + 1] for j in range(4))

    jet_g = [g[0] - F[0] * y / T]
    for _ in range(3):
        jet_g.append(dg(jet_g[-1]))
    left = I * jet_g[3] + I * q_new * jet_g[1] + I / 2 * dx(q_new) * jet_g[0] - p_new * jet_g[0]
    h_g = I * g[3] + I * QS[0] * g[1] + I / 2 * QS[1] * g[0] - PS[0] * g[0]
    right = h_g - F[0] / T * (LAM0C * y - I * form(u=g[:3], vc=FC, q=QS[0]))
    rest = sp.div(sp.expand(sp.numer(sp.together(left - right))), sp.expand(bff + 2 * NU * T), T, *F, *FC)[1]
    assert sp.expand(rest) == 0
    print("   H#(g - f Y/tau) = H g - (f/tau)(conj(lam0) Y - i B(g, f)) for every g and Y with Y' = -conj(f) g")

    newc = SC[0] - FC[0] * x_sc / T
    assert vanishes(new * newc - S[0] * SC[0] - dx(x_s * x_sc / T))
    jc = [CC[0] - FC[0] * x_cc / T]
    for _ in range(2):
        jc.append(dx(jc[-1]))
    diff = form(u=tuple(jet[:3]), vc=tuple(jc), q=q_new) - form(u=S, vc=CC, q=QS[0]) + I * (LAM - MMC) * x_s * x_cc / T
    rest = sp.div(sp.expand(sp.numer(sp.together(diff))), sp.expand(bff + 2 * NU * T), T, *F, *FC)[1]
    assert sp.expand(rest) == 0
    print("   |psi#|^2 = |psi|^2 + (|X|^2/tau)' and B#(psi#, chi#) = B(psi, chi) - i (lam - conj mu) X_psi conj(X_chi)/tau")

    zero = {F[0]: 0, FC[0]: 0}
    tau0 = sp.simplify(tau.subs(zero))
    assert sp.simplify(tau0 - F[1] * FC[1] / (2 * NU)) == 0
    at_zero = {**zero, T: tau0}
    assert sp.simplify((q_new - QS[0]).subs(at_zero)) == 0 and sp.simplify((p_new - PS[0]).subs(at_zero)) == 0
    assert sp.simplify((dx(q_new) - QS[1]).subs(at_zero) + 12 * NU) == 0
    dp = sp.simplify((dx(p_new) - PS[1]).subs(at_zero))
    assert sp.simplify(dp + 6 * NU * (F[2] / F[1] - FC[2] / FC[1]) / (2 * I)) == 0
    print("   where f = 0: tau = |f'|^2 / (2 nu), q# = q, p# = p, q#' = q' - 12 nu, p#' = p' - 6 nu Im(f''/f')")


# ---------------------------------------------------------------- B: the closed example
def free_green(lam: complex) -> complex:
    """G_0(lam) = -i / (3 k^2), k the cube root of lam in the lower half plane (Im lam > 0)."""
    roots = np.roots([1, 0, 0, -lam])
    k = roots[int(np.argmin(roots.imag))]
    return complex(-1j / (3 * k**2))


def multipliers(lam: complex, pot: Potential) -> np.ndarray:
    """The coefficients of the characteristic polynomial of the monodromy matrix over one period [0, 1]."""
    s = solve_ivp(rhs, (0.0, 1.0), np.eye(3, dtype=complex).ravel(), args=(-1j * lam, pot), rtol=1e-12, atol=1e-13,
                  method="DOP853")
    return np.poly(np.linalg.eigvals(s.y[:, -1].reshape(3, 3)))


def unused(x: float) -> float:
    raise NotImplementedError(x)


def part_b() -> None:
    print("\n== B: q# = 9 r^2 (2 cos t - 1)/(2 - cos t)^2, p# = 0, t = sqrt(3) r x + pi/3")
    x = sp.symbols("x", real=True)
    r = sp.symbols("r", positive=True)
    f = 2 * I * sp.exp(-r * x / 2) * sp.sin(sp.sqrt(3) * r * x / 2)
    assert sp.simplify(I * sp.diff(f, x, 3) - I * r**3 * f) == 0
    t = sp.sqrt(3) * r * x + sp.pi / 3
    tau = (2 - sp.cos(t)) * sp.exp(-r * x) / r
    assert sp.simplify(sp.expand_trig(sp.diff(tau, x) + 4 * sp.exp(-r * x) * sp.sin(sp.sqrt(3) * r * x / 2) ** 2)) == 0
    q_new = 9 * r**2 * (2 * sp.cos(t) - 1) / (2 - sp.cos(t)) ** 2
    assert sp.simplify(3 * sp.diff(sp.log(tau), x, 2) - q_new) == 0
    k = sp.symbols("k")
    # psi# = e^(ikx) - f X / tau, X = int_x^inf conj(f) e^(iky) dy
    a, b = r * sp.exp(I * sp.pi / 6), r * sp.exp(5 * I * sp.pi / 6)
    ac, bc = sp.conjugate(a), sp.conjugate(b)
    xx = I * sp.exp(I * (k - ac) * x) / (k - ac) - I * sp.exp(I * (k - bc) * x) / (k - bc)
    wave = sp.exp(I * a * x) - sp.exp(I * b * x)
    psi = sp.exp(I * k * x) - wave * xx / tau
    res = I * sp.diff(psi, x, 3) + I * q_new * sp.diff(psi, x) + I / 2 * sp.diff(q_new, x) * psi - k**3 * psi
    for vals in ({x: 0.37, k: 0.9 - 0.4j, r: 1.3}, {x: -1.1, k: -0.3 + 0.2j, r: 0.8}):
        assert abs(sp.N(res.subs(vals), 30)) < 1e-12
    qj = [sp.simplify(sp.diff(q_new, x, j).subs(x, 0)) for j in range(7)]
    assert qj[0] == 0 and sp.simplify(qj[1] + 12 * r**3) == 0
    d6 = 16 * qj[0]**3 + 60 * qj[0] * qj[2] + 45 * qj[1] ** 2 + 12 * qj[4]
    d8 = (-sp.Rational(11, 972) * qj[0] ** 4 - qj[0] ** 2 * qj[2] / 9 - sp.Rational(55, 324) * qj[0] * qj[1] ** 2
          - sp.Rational(2, 27) * qj[0] * qj[4] - sp.Rational(35, 162) * qj[1] * qj[3]
          - sp.Rational(49, 324) * qj[2] ** 2 - qj[6] / 81)
    assert sp.simplify(d6) == 0 and sp.simplify(d8) == 0
    print(f"   exact: tau, q#, q#(0) = 0, q#'(0) = -12 r^3, d_6(0) = d_7(0) = d_8(0) = 0 although q#''''(0) = {sp.factor(qj[4])}")

    root = cube_root()
    second = multiply(a=root, b=root)
    fourth = multiply(a=second, b=second)
    u, v = sp.symbols("u v", real=True)  # cos t, sin t
    jets = [9 * (2 * u - 1) / (2 - u) ** 2]  # q# and its derivatives for r = 1
    for _ in range(7):
        jets.append(sp.factor(sp.sqrt(3) * (-v * sp.diff(jets[-1], u) + u * sp.diff(jets[-1], v))))
    values = {**dict(zip(JET_Q, jets, strict=False)), **dict.fromkeys(JET_P, 0)}

    def commutator(power: Series) -> Series:
        p_r = positive(a=power)
        return subtract(a=multiply(a=p_r, b=L3), b=multiply(a=L3, b=p_r))

    c4, c2 = commutator(power=fourth), commutator(power=second)
    for order in (0, 1):
        total = (c4.get(order, sp.Integer(0)) + c2.get(order, sp.Integer(0))).subs(values)
        numerator = sp.expand(sp.numer(sp.together(total)))
        assert sp.expand(sp.rem(numerator, v**2 + u**2 - 1, v)) == 0
    alone = sp.expand(sp.numer(sp.together(c4[0].subs(values))))
    assert sp.expand(sp.rem(alone, v**2 + u**2 - 1, v)) != 0
    print("   exact: [P_4 + r^2 P_2, L_3#] = 0 (r = 1), while P_4 alone does not commute")

    rr = 2 * np.pi / np.sqrt(3)  # period one
    fq = sp.lambdify(x, q_new.subs(r, rr), "math")
    fdq = sp.lambdify(x, sp.diff(q_new, x).subs(r, rr), "math")
    pot: Potential = (fq, fdq, lambda s: 0.0, unused)
    zero: Potential = (lambda s: 0.0, lambda s: 0.0, lambda s: 0.0, unused)
    grid = np.linspace(0, 1, 2001)
    values = np.array([fq(float(s)) for s in grid])
    worst_m = worst_g = 0.0
    least = np.inf
    for lam in (3 + 5j, -40 + 8j, 60 + 1j, 0.5 + 30j):
        m0, m1 = multipliers(lam=lam, pot=zero), multipliers(lam=lam, pot=pot)
        worst_m = max(worst_m, float(np.max(np.abs(m1 - m0)) / np.max(np.abs(m0))))
        g0 = free_green(lam=lam)
        worst_g = max(worst_g, abs(green_monodromy(lam=lam, x0=0.0, pot=pot) / g0 - 1))
        least = min(least, abs(green_monodromy(lam=lam, x0=0.3, pot=pot) / g0 - 1))
    print(f"   period 1 (r = {rr:.4f}): q# between {values.min():.3f} and {values.max():.3f}; characteristic polynomial of the monodromy"
          f" matrix against i d^3: {worst_m:.1e}; G_H(0,0,lam)/G_0 - 1: {worst_g:.1e}; at x = 0.3 at least {least:.2e}")
    assert worst_m < 1e-8 and worst_g < 1e-8 and least > 1e-3


# ---------------------------------------------------------------- C: general background
class Transformed:
    """q#, q#', p# from a function that returns the jet (f, f', f'') and from alpha (alpha = 0 for nu > 0)."""

    def __init__(self, base: Potential, jet: Callable[[float], np.ndarray], nu: float,
                 tail: Callable[[float], float] | None = None) -> None:
        self.base, self.jet, self.nu, self.tail = base, jet, nu, tail

    def tau(self, x: float) -> float:
        if self.tail is not None:
            return self.tail(x)
        f, f1, f2 = self.jet(x)
        return -(2 * (f2 * np.conj(f)).real - abs(f1) ** 2 + self.base[0](x) * abs(f) ** 2) / (2 * self.nu)

    def at(self, x: float) -> Coefficients:
        f, f1, f2 = self.jet(x)
        tau = self.tau(x=x)
        m, m1 = abs(f) ** 2 / tau, 2 * (f1 * np.conj(f)).real / tau
        m2 = (2 * (f2 * np.conj(f)).real + 2 * abs(f1) ** 2) / tau
        w, w1 = (f1 * np.conj(f)).imag / tau, (f2 * np.conj(f)).imag / tau
        return (self.base[0](x) - 3 * (m1 + m**2), self.base[1](x) - 3 * (m2 + 3 * m * m1 + 2 * m**3),
                self.base[2](x) - 3 * (w1 + w * m))

    def potential(self) -> Potential:
        return (lambda x: self.at(x)[0], lambda x: self.at(x)[1], lambda x: self.at(x)[2], unused)


def decaying_solution(lam0: complex, x0: float, pot: Potential, reach: float) -> Callable[[float], np.ndarray]:
    """The jet of the solution in N_+(lam0) with f(x0) = 0, on [x0 - reach, x0 + reach]."""
    start = x0 + reach + 12.0
    v0 = np.array([[1, 0.3], [0.2j, 1], [0.5, -0.4j]], dtype=complex)
    first = solve_ivp(rhs, (start, x0 + reach), v0.ravel(), args=(-1j * lam0, pot), rtol=1e-12, atol=1e-13,
                      method="DOP853")
    basis = np.linalg.qr(first.y[:, -1].reshape(3, 2))[0]
    sol = solve_ivp(rhs, (x0 + reach, x0 - reach), basis.ravel(), args=(-1j * lam0, pot), rtol=1e-12, atol=1e-13,
                    method="DOP853", dense_output=True)
    at_x0 = sol.sol(x0).reshape(3, 2)
    weights = np.array([at_x0[0, 1], -at_x0[0, 0]])
    weights /= np.linalg.norm(at_x0 @ weights)
    return lambda x: sol.sol(x).reshape(3, 2) @ weights


def part_c() -> None:
    print("\n== C: the periodic potential of check_boundary_xi.py, G_H# from the Weyl solutions of H# alone")
    pot = periodic()
    x0 = 0.3
    # the two decay rates must not differ much, or the numerical basis of N_+ degenerates
    for lam0 in (4 + 9j, -6 + 12j):
        tr = Transformed(base=pot, jet=decaying_solution(lam0=lam0, x0=x0, pot=pot, reach=14.0), nu=lam0.imag)
        new = tr.potential()
        shift = tr.at(x0)[1] - pot[1](x0)
        assert abs(shift + 12 * lam0.imag) < 1e-6
        worst, least = 0.0, np.inf
        for lam in (90 + 20j, -110 + 30j, 60 + 100j):
            g = green_dominant(lam=lam, x0=x0, pot=pot)
            worst = max(worst, abs(green_dominant(lam=lam, x0=x0, pot=new) / g - 1))
            g1 = green_dominant(lam=lam, x0=x0 + 0.2, pot=pot)
            least = min(least, abs(green_dominant(lam=lam, x0=x0 + 0.2, pot=new) / g1 - 1))
        sup = max(abs(tr.at(x)[0] - pot[0](x)) for x in np.linspace(-8, 8, 1601))
        print(f"   lam0 = {lam0}: q#'(x0) - q'(x0) = {shift:.6f} (-12 nu = {-12 * lam0.imag}); sup |q# - q| on [-8, 8] = {sup:.2f};"
              f" G#/G - 1 at x0: {worst:.1e}, at x0 + 0.2 at least {least:.1e}")
        assert worst < 1e-8 and least > 1e-3 and sup > 1

    lam0 = 4 + 9j
    mono = solve_ivp(rhs, (0.0, 1.0), np.eye(3, dtype=complex).ravel(), args=(-1j * lam0, pot), rtol=1e-12, atol=1e-13,
                     method="DOP853", dense_output=True)
    ev, er = np.linalg.eig(mono.y[:, -1].reshape(3, 3))
    for j in np.flatnonzero(np.abs(ev) < 1):
        def jet(x: float, v: np.ndarray = er[:, j], rho: complex = complex(ev[j])) -> np.ndarray:
            n = np.floor(x)
            return rho**n * (mono.sol(x - n).reshape(3, 3) @ v)

        new = Transformed(base=pot, jet=jet, nu=lam0.imag).potential()
        worst = 0.0
        for lam in (3 + 5j, -30.0, 12.0, 40 + 2j):
            m0, m1 = multipliers(lam=lam, pot=pot), multipliers(lam=lam, pot=new)
            worst = max(worst, float(np.max(np.abs(m1 - m0)) / np.max(np.abs(m0))))
        sup = max(abs(new[0](x) - pot[0](x)) for x in np.linspace(0, 1, 501))
        print(f"   f the Floquet solution with |rho| = {abs(ev[j]):.4f}: sup |q# - q| = {sup:.2f}, characteristic polynomials agree to {worst:.1e}")
        assert worst < 1e-8 and sup > 1


# ---------------------------------------------------------------- D: decaying coefficients without an eigenvalue
def part_d() -> None:
    print("\n== D: q = p = 0, lam0 = 1 + 2i, f = exp(i a x) - exp(i b x): decaying coefficients with G#(0, 0, .) = G_0")
    lam0 = 1 + 2j
    roots = np.roots([1, 0, 0, -lam0])
    a, b = sorted(roots[roots.imag > 0], key=lambda z: z.imag)
    zero: Potential = (lambda s: 0.0, lambda s: 0.0, lambda s: 0.0, unused)

    def jet(x: float) -> np.ndarray:
        ea, eb = np.exp(1j * a * x), np.exp(1j * b * x)
        return np.array([ea - eb, 1j * (a * ea - b * eb), -(a**2 * ea - b**2 * eb)])

    tr = Transformed(base=zero, jet=jet, nu=lam0.imag)
    far = max(abs(v) for x in (-60.0, 60.0) for v in tr.at(x))
    sup = max(abs(tr.at(x)[2]) for x in np.linspace(-10, 10, 2001))
    print(f"   Im a = {a.imag:.4f}, Im b = {b.imag:.4f}; sup |p#| = {sup:.3f}; |q#|, |q#'|, |p#| at x = -60, 60: at most {far:.1e}")
    assert far < 1e-6

    def waves(lam: complex, x: float) -> complex:
        """G#(x, x, lam) - G_0(lam), from psi# conj(chi#) (formula (ii))."""
        rts = np.roots([1, 0, 0, -lam])
        k = rts[int(np.argmin(rts.imag))]
        f = jet(x)[0]
        x_psi = 1j * np.exp(1j * k * x) * (np.exp(-1j * np.conj(a) * x) / (k - np.conj(a))
                                           - np.exp(-1j * np.conj(b) * x) / (k - np.conj(b)))
        x_chic = -1j * np.exp(-1j * k * x) * (np.exp(1j * a * x) / (k - a) - np.exp(1j * b * x) / (k - b))
        tau = tr.tau(x=x)
        prod = (1 - f * x_psi * np.exp(-1j * k * x) / tau) * (1 - np.conj(f) * x_chic * np.exp(1j * k * x) / tau)
        return complex(free_green(lam=lam) * (prod - 1))

    def big_d(lam: complex) -> complex:
        rts = np.roots([1, 0, 0, -lam])
        k = rts[int(np.argmin(rts.imag))]
        return complex((k - a) * (k - np.conj(b)) / ((k - np.conj(a)) * (k - b)))

    new = tr.potential()
    for lam in (3 + 4j, -6 + 5j):
        g = green_dominant(lam=lam, x0=0.4, pot=new)
        assert abs(g - free_green(lam=lam) - waves(lam=lam, x=0.4)) < 1e-9
        assert abs(green_dominant(lam=lam, x0=0.0, pot=new) / free_green(lam=lam) - 1) < 1e-9
        total = sum(1j**j * quad(lambda s, j=j, lam=lam: (waves(lam=lam, x=s) / 1j**j).real, -60, 60, limit=800,
                                 epsabs=1e-11)[0] for j in (0, 1))
        h = 1e-5
        want = -(big_d(lam=lam + h) - big_d(lam=lam - h)) / (2 * h) / big_d(lam=lam)
        print(f"   lam = {lam}: int (G# - G_0) dx = {total:.9f}, -D'/D = {want:.9f}")
        assert abs(total - want) < 1e-7


# ---------------------------------------------------------------- E: eigenvalues added at real energies
def insert(base: Potential, lam0: float, alpha: float, reach: float) -> tuple[Potential, Callable[[float], float]]:
    """Add the eigenvalue lam0: f spans N_+(lam0), tau = alpha + int_x^inf |f|^2. Returns H# and |f|^2 alpha / tau^2."""
    roots = np.roots([1, 0, 0, -lam0]).astype(complex)
    k = roots[int(np.argmax(roots.imag))]
    v0 = np.array([1, 1j * k, -(k**2), 0], dtype=complex)

    def system(x: float, v: np.ndarray) -> np.ndarray:
        return np.append(rhs(x, v[:3], -1j * lam0, base), -abs(v[0]) ** 2)

    v0[3] = 1 / (2 * k.imag)  # the integral of |exp(ik(x - reach))|^2 beyond x = reach
    sol = solve_ivp(system, (reach, -reach), v0, rtol=1e-12, atol=1e-14, method="DOP853", dense_output=True)
    scale = np.exp(-k.imag * reach)

    def tail(x):
        return alpha + scale**2 * sol.sol(x)[3].real
    tr = Transformed(base=base, jet=lambda x: scale * sol.sol(x)[:3], nu=0.0, tail=tail)
    return tr.potential(), lambda x: alpha * scale**2 * abs(sol.sol(x)[0]) ** 2 / tail(x) ** 2


def atom_mass(lam0: float, x: float, pot: Potential) -> float:
    """-lim i eps G(x, x, lam0 + i eps), by extrapolation in eps."""
    vals = []
    for eps in (0.02, 0.01, 0.005, 0.0025):
        vals.append(-(1j * eps * green_dominant(lam=lam0 + 1j * eps, x0=x, pot=pot)))
    table = vals
    for level in range(1, len(vals)):
        table = [(2**level * table[i + 1] - table[i]) / (2**level - 1) for i in range(len(table) - 1)]
    return float(table[0].real)


def part_e() -> None:
    print("\n== E: eigenvalues 5 and then -8 added to the potential with compact support of check_scattering.py")
    one, density = insert(base=COMPACT, lam0=5.0, alpha=0.7, reach=36.0)
    for x in (-0.4, 0.3):
        r1 = atom_mass(lam0=5.0, x=x, pot=one)
        print(f"   one:  x = {x}: atom mass {r1:.8f}, |phi|^2/||phi||^2 = {density(x):.8f}; for the old H {atom_mass(lam0=5.0, x=x, pot=COMPACT):.1e}")
        assert abs(r1 - density(x)) < 1e-5 * max(1, density(x))
    two, density2 = insert(base=one, lam0=-8.0, alpha=1.3, reach=30.0)
    for x in (-0.4, 0.3):
        r1, r2 = atom_mass(lam0=5.0, x=x, pot=two), atom_mass(lam0=-8.0, x=x, pot=two)
        print(f"   both: x = {x}: atom mass at -8 {r2:.8f}, expected {density2(x):.8f}; atom mass at 5 {r1:.6f}")
        assert abs(r2 - density2(x)) < 1e-5 * max(1, density2(x)) and r1 > 1e-3


# ---------------------------------------------------------------- F: N solitons
class Solitons:
    """k_j = u_j + i v_j with v_j^2 = 3 u_j^2 - c, so that Lambda(k_j) is real, and constants c_j > 0."""

    def __init__(self, c: float, p_inf: float, u: np.ndarray, weights: np.ndarray) -> None:
        self.c, self.p_inf, self.weights = c, p_inf, np.asarray(weights, dtype=float)
        self.k = np.asarray(u) + 1j * np.sqrt(3 * np.asarray(u) ** 2 - c)

    def big_lambda(self, k: complex) -> complex:
        return k**3 - self.c * k - self.p_inf

    def h(self, x: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """e, M and h = M^-1 e, with M_ji = delta_ji / c_j + i e_j conj(e_i) / (k_j - conj k_i)."""
        e = np.exp(1j * self.k * x)
        m = np.diag(1 / self.weights) + 1j * np.outer(e, np.conj(e)) / np.subtract.outer(self.k, np.conj(self.k))
        return e, m, np.linalg.solve(m, e)

    def at(self, x: float) -> Coefficients:
        e, m, h = self.h(x=x)
        k, ec = self.k, np.conj(e)
        kc = np.conj(k)
        s = ec @ h
        g = np.linalg.solve(m, 1j * k * e)
        h1 = g + h * s
        s1 = (-1j * kc * ec) @ h + ec @ h1
        g1 = h * (ec @ g) + np.linalg.solve(m, -(k**2) * e)
        h2 = g1 + h1 * s + h * s1
        s2 = -(kc**2 * ec) @ h + 2 * (-1j * kc * ec) @ h1 + ec @ h2
        z1 = (-1j * kc**2 * ec) @ h + (kc * ec) @ h1
        return self.c - 3 * s1.real, -3 * s2.real, self.p_inf - 3 * z1.real

    def potential(self) -> Potential:
        return (lambda x: self.at(x)[0], lambda x: self.at(x)[1], lambda x: self.at(x)[2], unused)

    def numerator(self, x: float) -> np.ndarray:
        """The monic polynomial P(x; k) with psi = e^(ikx) P / prod (k - conj k_j)."""
        e, _, h = self.h(x=x)
        residues = -1j * h * np.conj(e)
        kc = np.conj(self.k)
        out = np.poly(kc).astype(complex)
        for j in range(kc.size):
            out[1:] += residues[j] * np.poly(np.delete(kc, j))
        return out

    def green(self, lam: complex, x: float) -> complex:
        roots = np.roots([1, 0, -self.c, -self.p_inf - lam])
        k = roots[int(np.argmin(roots.imag))]
        num = self.numerator(x=x)
        e = np.polyval(num, k) * np.polyval(np.conj(num), k) / np.prod((k - self.k) * (k - np.conj(self.k)))
        return complex(-1j * e / (3 * k**2 - self.c))


def green_weyl(lam: complex, x: float, sol: Solitons) -> complex:
    """G_H(x, x, lam) from the Weyl solutions of the differential equation."""
    return green_dominant(lam=lam, x0=x, pot=sol.potential())


def part_f() -> None:
    print("\n== F: N solitons")
    sol = Solitons(c=-1.0, p_inf=0.4, u=np.array([-0.5, 0.2, 0.8]), weights=np.array([1.5, 0.6, 4.0]))
    eigenvalues = sol.big_lambda(k=sol.k)
    assert np.max(np.abs(eigenvalues.imag)) < 1e-13
    worst = max(abs(green_weyl(lam=lam, x=x, sol=sol) / sol.green(lam=lam, x=x) - 1)
                for lam in (3 + 4j, -7 + 5j, 1 + 9j) for x in (-0.6, 0.1, 0.9))
    grid = np.linspace(-30, 30, 60001)
    hs = np.array([sol.h(x=float(s))[2] for s in grid])
    gram = hs.T @ np.conj(hs) * (grid[1] - grid[0])
    off = float(np.max(np.abs(gram - np.diag(sol.weights))))
    print(f"   N = 3, eigenvalues {np.round(eigenvalues.real, 5)}: G_H against the Weyl solutions {worst:.1e};"
          f" (h_i, h_j) = c_j delta_ij to {off:.1e}")
    assert worst < 1e-8 and off < 1e-8

    x0 = 0.1
    num = sol.numerator(x=x0)
    zeros = np.roots(num)
    assert np.min(np.abs(zeros.imag)) > 1e-3
    found: list[Coefficients] = []
    for flips in itertools.product((False, True), repeat=3):
        chosen = np.array([np.conj(z) if flip else z for z, flip in zip(zeros, flips, strict=True)])
        other = np.poly(chosen)
        ratio = np.abs(np.polyval(num, sol.k)) ** 2 / np.abs(np.polyval(other, sol.k)) ** 2
        new = Solitons(c=sol.c, p_inf=sol.p_inf, u=sol.k.real, weights=sol.weights * ratio)
        assert np.max(np.abs(new.numerator(x=x0) - other)) < 1e-10
        found.append(new.at(x=x0 + 0.5))
        for lam in (3 + 4j, -7 + 5j):
            assert abs(green_weyl(lam=lam, x=x0, sol=new) / sol.green(lam=lam, x=x0) - 1) < 1e-8
    gap = min(max(abs(a - b) for a, b in zip(s, t, strict=True)) for s, t in itertools.combinations(found, 2))
    mirrored = sol.at(x=x0 - 0.5)
    last = found[-1]
    print(f"   the 8 choices of zeros at x0 = {x0}: positive constants, the chosen zeros, the same G_H(x0, x0, lam) (from the Weyl"
          f" solutions, 1e-8); any two differ at x0 + 0.5 by at least {gap:.3f}; all zeros flipped = the reflection to {abs(last[0] - mirrored[0]):.1e}")
    assert gap > 1e-3 and abs(last[0] - mirrored[0]) < 1e-9 and abs(last[2] - mirrored[2]) < 1e-9

    # an eigenfunction with a zero: k_1 = i, k_2 = -u + i v, k_3 = u + i v, c = -1
    u = 0.7
    v = np.sqrt(3 * u**2 + 1)
    rho = (1j - (-u + 1j * v)) / (1j - (-u - 1j * v))
    y = -rho.real / (abs(rho) ** 2 * u**2 / (4 * u**2 + 1))
    three = Solitons(c=-1.0, p_inf=0.0, u=np.array([0.0, -u, u]), weights=np.array([2.0, 2 * v * y, 2 * v * y]))
    h = three.h(x=0.0)[2]
    num = three.numerator(x=0.0)
    print(f"   k = (i, -u + iv, u + iv), u = {u}: h_1(0) = {abs(h[0]):.1e}, |h_1(1)| = {abs(three.h(x=1.0)[2][0]):.3f};"
          f" P(0; k) vanishes at k_1 and conj(k_1): {abs(np.polyval(num, 1j)):.1e}, {abs(np.polyval(num, -1j)):.1e}")
    assert abs(h[0]) < 1e-12 and abs(np.polyval(num, 1j)) < 1e-12 and abs(np.polyval(num, -1j)) < 1e-12


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    part_f()
    print("\nALL PASS")

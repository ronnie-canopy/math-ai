"""Local Borg-Marchenko theorem for H = i L_3 (Part I, Theorem 6.4): Weyl data at 0 of the half line (-inf, 0].

Setting: q_1, q_1', p real and bounded; for Im lam > 0, psi spans N_-(lam) (Lemma I.2.3) and the Weyl functions are
m_1 = psi_x(0) / psi(0), m_2 = psi_xx(0) / psi(0). zeta = zeta_+(lam), and
    r(lam) = Re zeta - max(Re omega zeta, Re omega^2 zeta) = sqrt(3) |zeta| cos(|arg zeta| + pi/6),
the gap between the decay rate of psi at -infinity and the next exponent; r = (3/2) |zeta| on the ray lam in i R_+.
Theorem: (i) the coefficients agree on [-a, 0]  =>  (ii) m_1 - m~_1 = O(|zeta|^-1 e^{-r a}), m_2 - m~_2 = O(e^{-r a}),
uniformly in Im lam > 0, |lam| large  =>  (iii) along lam = i kappa, m_j - m~_j = O(kappa^N e^{-(3/2) kappa^(1/3) a})
for some N  =>  (i).

A (exact, sympy). The last step of (iii) => (i): if T(x) does not depend on lam, T(0) = I, and
   A(x, lam) T - T A~(x, lam) = T'   for all lam   (A the companion matrix of the jets),
then the lam-coefficient gives T = [[tau,0,0],[a,b,0],[c,d,tau]], the lam^0-coefficient gives b = tau, a = tau',
c = tau'', d = 2 tau', and -3 tau' = 0; so T = I, q_1 = q~_1 and alpha = alpha~ (alpha = -i p - q_1'/2), i.e. p = p~.
Also the identity (A u) x v + u x (A v) = -A^T (u x v) for trace-free A, used to integrate u ^ v (part B).
B (ODE). (i) => (ii) and the rate is attained: coefficients equal on [-b, 0], different on (-2, -b) (a C^1 bump in q_1
and p: a C^3 bump makes the difference at -b of size r^-5, near the noise of the integration at |zeta| = 70), zero for x < -2 (so the Weyl solution there is e^{zeta x}). Delta m_j = (u ^ v)_j / (u_0 v_0), with
u ^ v integrated by its own equation (no cancellation). On rays arg lam = pi/2, pi/4, pi/12, 0.02 the fit
log|Delta m_j| = c + k log|zeta| - A r(lam) over |zeta| in [12, 70] gives A = b to 1.5% (0.6% observed), and k <= -1 (m_1), k <= 0 (m_2).
C (ODE). The rate reads off the interval of agreement: on lam in i R_+ the quantity of (iii),
|Delta m_1|/|zeta| + |Delta m_2|/|zeta|^2, recovers b = 0.5, 1, 1.5 to 0.015. (Each Delta m_j alone oscillates there, since
the two exponents omega zeta, omega^2 zeta have equal real parts; the fit window has 15 points, |zeta| in [12, 70].)
D (ODE, the known second-order case, Gesztesy-Simon arXiv:math/9910089, Theorem 2.3). For -u'' + q u = z u on
(-inf, 0], the same computation gives |m - m~| ~ e^{-2 Im(z^(1/2)) a} along three rays: fitted a to 1%.
E (ODE). The cone of the proof: in the coordinates w = D V v (D = diag(1, zeta, zeta^2), V = (omega^{(i-1)(j-1)})),
the Weyl line at 0 has |v_2 / v_1| + |v_3 / v_1| <= C |zeta|^-2: the product with |zeta|^2 stays bounded, on four rays.
Traps: integrate the Weyl solution forward (it is dominant there), and u ^ v by its own equation c' = -A^T c, never as
a difference of m-functions (which are 1e-30 apart at |zeta| = 70).
Run from inside spectral/checks.
"""

import sys

import numpy as np
import sympy as sp
from lax3 import ROOT3, zeta_plus
from scipy.integrate import solve_ivp

L = 2.0
OMEGA = np.exp(2j * np.pi / 3)
ZETAS = tuple(np.geomspace(12.0, 70.0, 15))


def part_a() -> None:
    x, lam = sp.symbols("x lam")
    q, qt, al, alt = (sp.Function(n)(x) for n in ("q", "qt", "al", "alt"))

    def comp(q1, alpha):
        return sp.Matrix([[0, 1, 0], [0, 0, 1], [alpha - sp.I * lam, -q1, 0]])

    tg = sp.Matrix(3, 3, lambda i, j: sp.Function(f"t{i}{j}")(x))
    e1 = sp.expand(comp(q, al) * tg - tg * comp(qt, alt) - tg.diff(x)).applyfunc(lambda e: e.coeff(lam, 1))
    # lam-coefficient: i t02, i t12, i(t22 - t00), -i t01 must vanish (the rest is zero)
    want = (sp.I * tg[0, 2], sp.I * tg[1, 2], sp.I * (tg[2, 2] - tg[0, 0]), -sp.I * tg[0, 1], -sp.I * tg[0, 2])
    assert {sp.expand(v) for v in e1} - {0} == {sp.expand(v) for v in want}
    tau, a, b, c, d = (sp.Function(n)(x) for n in ("tau", "a", "b", "c", "d"))
    t = sp.Matrix([[tau, 0, 0], [a, b, 0], [c, d, tau]])
    e = sp.expand(comp(q, al) * t - t * comp(qt, alt) - t.diff(x))
    assert all(sp.expand(v.coeff(lam, 1)) == 0 for v in e)
    e0 = e.applyfunc(lambda v: v.coeff(lam, 0))
    sol = {b: tau, a: tau.diff(x)}
    sol[c] = sol[a].diff(x)
    sol[d] = sp.expand(sol[a] + sol[b].diff(x))
    assert sp.expand(sol[d] - 2 * tau.diff(x)) == 0
    r = sp.simplify(e0.subs(sol).doit())
    # every entry except row 3 vanishes; row 3 is (alpha - alpha~) tau - q tau' - tau''',  (q~ - q) tau + ..., -3 tau'
    assert all(sp.simplify(v) == 0 for v in r[:2, :])
    assert sp.simplify(r[2, 2] + 3 * tau.diff(x)) == 0
    one = r.subs(tau, sp.Integer(1)).doit()
    assert sp.simplify(one[2, 0] - (al - alt)) == 0 and sp.simplify(one[2, 1] - (qt - q)) == 0
    # the cross product identity for trace-free A
    m = sp.Matrix(3, 3, sp.symbols("m0:9"))
    m[2, 2] = -m[0, 0] - m[1, 1]
    u, v = sp.Matrix(sp.symbols("u0:3")), sp.Matrix(sp.symbols("v0:3"))
    assert sp.expand((m * u).cross(v) + u.cross(m * v) + m.T * u.cross(v)) == sp.zeros(3, 1)
    print("A. [N, T] = 0 and the lam^0 equation force -3 tau' = 0, T = I, q_1 = q~_1, alpha = alpha~; "
          "(Au) x v + u x (Av) = -A^T (u x v) (exact)")


def coefficients(b: float):
    """Common part (C^3 at -L) and a C^1 bump on (-L, -b), for q_1 and p; returns q_1, q_1', p for both."""
    def f(x):
        return np.cos(3 * x) * (x + L) ** 4 / 16 if x > -L else 0.0

    def df(x):
        return (-3 * np.sin(3 * x) * (x + L) ** 4 + 4 * np.cos(3 * x) * (x + L) ** 3) / 16 if x > -L else 0.0

    def bump(x):
        return ((x + L) * (x + b)) ** 2 if -L < x < -b else 0.0

    def dbump(x):
        return 2 * (x + L) * (x + b) * (2 * x + L + b) if -L < x < -b else 0.0

    one = (f, df, lambda x: 0.5 * f(x))
    two = (lambda x: f(x) + 3 * bump(x), lambda x: df(x) + 3 * dbump(x), lambda x: 0.5 * f(x) - 2 * bump(x))
    return one, two


def amat(x: float, z: complex, pot) -> np.ndarray:
    q1, dq1, p = pot
    return np.array([[0, 1, 0], [0, 0, 1], [z - 1j * p(x) - 0.5 * dq1(x), -q1(x), 0]], dtype=complex)


def weyl_pair(lam: complex, b: float):
    """Jets u, v at 0 of the two Weyl solutions and c = u x v (integrated), all normalized at -b."""
    z, zeta = -1j * lam, zeta_plus(lam)
    one, two = coefficients(b)
    u0 = np.array([1, zeta, zeta**2], dtype=complex)

    def rhs1(x, y):
        return np.r_[amat(x, z, one) @ y[:3], amat(x, z, two) @ y[3:]]

    s = solve_ivp(rhs1, (-L, -b), np.r_[u0, u0], rtol=1e-12, atol=1e-14, method="DOP853")
    u, v = s.y[:3, -1], s.y[3:, -1]
    u, v = u / np.linalg.norm(u), v / np.linalg.norm(v)

    def rhs2(x, y):
        a = amat(x, z, one)
        return np.r_[a @ y[:3], a @ y[3:6], -a.T @ y[6:]]

    s = solve_ivp(rhs2, (-b, 0.0), np.r_[u, v, np.cross(u, v)], rtol=1e-12, atol=1e-300, method="DOP853")
    return s.y[:3, -1], s.y[3:6, -1], s.y[6:, -1], zeta


def rate(zeta: complex) -> float:
    return ROOT3 * abs(zeta) * np.cos(abs(np.angle(zeta)) + np.pi / 6)


def lam_of(zabs: float, arg_lam: float) -> complex:
    return zabs**3 * np.exp(1j * arg_lam)


def fit(zetas, logs, rates):
    m = np.c_[np.ones(len(zetas)), np.log(zetas), -np.array(rates)]
    return np.linalg.lstsq(m, np.array(logs), rcond=None)[0]


def third_order_fit(arg_lam: float, b: float):
    """Fits of log|Delta m_1|, log|Delta m_2| and log(|Delta m_1|/|zeta| + |Delta m_2|/|zeta|^2); cone sizes."""
    zs, l1, l2, l12, rs, cone = [], [], [], [], [], []
    vinv = np.linalg.inv(np.array([[OMEGA ** (i * j) for j in range(3)] for i in range(3)]))
    for za in ZETAS:
        u, v, c, zeta = weyl_pair(lam_of(za, arg_lam), b)
        dm1, dm2 = c[2] / (u[0] * v[0]), -c[1] / (u[0] * v[0])
        zs.append(abs(zeta))
        l1.append(np.log(abs(dm1)))
        l2.append(np.log(abs(dm2)))
        l12.append(np.log(abs(dm1) / abs(zeta) + abs(dm2) / abs(zeta) ** 2))
        rs.append(rate(zeta))
        w = vinv @ (u / np.array([1, zeta, zeta**2]))
        cone.append((abs(w[1]) + abs(w[2])) / abs(w[0]) * abs(zeta) ** 2)
    return fit(zs, l1, rs), fit(zs, l2, rs), fit(zs, l12, rs), cone


def part_b() -> None:
    b = 1.0
    for arg_lam in (np.pi / 2, np.pi / 4, np.pi / 12, 0.02):
        f1, f2, _, _ = third_order_fit(arg_lam, b)
        print(f"   arg lam = {arg_lam:.3f}: m_1: A = {f1[2]:.4f}, k = {f1[1]:6.2f};  m_2: A = {f2[2]:.4f}, k = {f2[1]:6.2f}")
        assert abs(f1[2] - b) < 0.015 * b and abs(f2[2] - b) < 0.015 * b, (f1, f2)
        assert f1[1] <= -1 and f2[1] <= 0
    print("B. coefficients equal on [-1, 0]: |Delta m_j| ~ |zeta|^k e^{-A r(lam)} with A = 1 to 1.5%, k <= -1 and <= 0")


def part_c() -> None:
    for b in (0.5, 1.0, 1.5):
        _, _, f, _ = third_order_fit(np.pi / 2, b)
        print(f"   b = {b}: A = {f[2]:.4f}")
        assert abs(f[2] - b) < 0.015
    print("C. on lam in i R_+, |Delta m_1|/|zeta| + |Delta m_2|/|zeta|^2 ~ e^{-(3/2)|zeta| A}: A recovers the interval of agreement [-b, 0] to 0.015")


def part_d() -> None:
    a = 1.0

    def q(x):
        return np.sin(2 * x) * (x + L) ** 4 / 8 if x > -L else 0.0

    def qt(x):
        return q(x) + (((x + L) * (x + a)) ** 2 if -L < x < -a else 0.0)

    for arg_z in (np.pi / 2, 3 * np.pi / 4, np.pi - 0.3):
        zs, logs, rs = [], [], []
        for kk in ZETAS:
            z = kk**2 * np.exp(1j * arg_z)
            kap = np.sqrt(-z)  # Re kap > 0: e^{kap x} decays at -infinity
            if kap.real < 0:
                kap = -kap

            def rhs(x, y, z=z):
                return np.array([y[1], (q(x) - z) * y[0], y[3], (qt(x) - z) * y[2]])

            s = solve_ivp(rhs, (-L, 0.0), np.array([1, kap, 1, kap], dtype=complex), rtol=1e-12, atol=1e-300,
                          method="DOP853")
            u0, _, v0, _ = s.y[:, -1]
            # the Wronskian is constant on [-a, 0]: evaluate it at -a by a second run to keep full relative accuracy
            s2 = solve_ivp(rhs, (-L, -a), np.array([1, kap, 1, kap], dtype=complex), rtol=1e-12, atol=1e-300,
                           method="DOP853")
            w0, w1, x0, x1 = s2.y[:, -1]
            wr = w0 * x1 - w1 * x0
            dm = wr / (u0 * v0)
            zs.append(kk)
            logs.append(np.log(abs(dm)))
            rs.append(2 * abs(np.sqrt(z).imag))
        f = fit(zs, logs, rs)
        print(f"   arg z = {arg_z:.3f}: A = {f[2]:.4f}, k = {f[1]:6.2f}")
        assert abs(f[2] - a) < 0.01 * a
    print("D. Schroedinger, potentials equal on [-1, 0]: |m - m~| ~ e^{-2 Im(z^(1/2)) A} with A = 1 to 1%, "
          "as in Gesztesy-Simon Theorem 2.3")


def part_e() -> None:
    worst = 0.0
    for arg_lam in (np.pi / 2, np.pi / 4, np.pi / 12, 0.02):
        _, _, _, cone = third_order_fit(arg_lam, 1.0)
        worst = max(worst, max(cone))
        assert cone[-1] < 2 * cone[0] + 1, cone
    print(f"E. the Weyl line at 0 lies in the cone |v_2/v_1| + |v_3/v_1| <= C |zeta|^-2: max |zeta|^2 ratio {worst:.3f}")


def main() -> None:
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    print("ALL PASS")


if __name__ == "__main__":
    sys.exit(main())

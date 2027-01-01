"""Shared numerical core for the checks of the spectral papers: H = i L_3 with q_0 = i p.

L_3 = d^3 + q_1 d + (1/2) q_1' + q_0, so H psi = lam psi is psi''' = (z - i p - q_1'/2) psi - q_1 psi' with z = -i lam.
A potential is the tuple (q_1, q_1', p, p'') of functions of x (p'' is used only by the expansions).

Contents:
    zeta_plus(lam)               cube root of -i lam with |arg| <= pi/6 (Im lam >= 0)
    xi0(lam)                     xi-function of the free operator i d^3: 5/6 for lam > 0, 1/6 for lam < 0
    g0(lam)                      free diagonal Green's function (i/3) zeta_plus^-2
    rhs(x, v, z, pot)            the equation in jets (psi, psi', psi''), for one jet or 3 x k of them, flattened
    b_matrix(q1) / lagrange_form B(u, v) of Lemma I.2.2 on jets: v* B u
    monodromy(lam, x0, pot, period)          transfer matrix over one period
    floquet(lam, x0, pot, period)            multipliers and Floquet jets, by decreasing modulus of the multiplier
    green_monodromy(lam, x0, pot, period)    G_H(x0, x0, lam), Im lam > 0, periodic coefficients (projector)
    green_dominant(lam, x0, pot)             G_H(x0, x0, lam), Im lam >= 0, |lam| large (Theorem I.4.2)
Rule learned the hard way: pick the growing Floquet solution by argmax |multiplier|, never by |multiplier| > 1.
`python lax3.py` tests everything against closed forms: the free operator, constant coefficients, the decaying
soliton of Proposition V.2.4, and the two Green's functions against each other for a periodic potential.
"""

from collections.abc import Callable

import numpy as np
from scipy.integrate import solve_ivp

TWO_PI: float = 2 * np.pi
ROOT3: float = float(np.sqrt(3))
Fn = Callable[[float], float]
Potential = tuple[Fn, Fn, Fn, Fn]  # q_1, q_1', p, p''


def zeta_plus(lam: complex) -> complex:
    """The cube root of z = -i lam with |arg| <= pi/6, for Im lam >= 0."""
    z = -1j * complex(lam)
    return abs(z) ** (1 / 3) * np.exp(1j * np.angle(z) / 3)


def xi0(lam: float) -> float:
    """The xi-function of i d^3 on the real axis."""
    return 5 / 6 if lam > 0 else 1 / 6


def g0(lam: complex) -> complex:
    """The diagonal Green's function of i d^3, (i/3) zeta_plus^-2, for Im lam >= 0."""
    return 1j / 3 * zeta_plus(lam) ** -2


def constant(q1: float = 0.0, p: float = 0.0) -> Potential:
    return (lambda x: q1, lambda x: 0.0, lambda x: p, lambda x: 0.0)


def rhs(x: float, v: np.ndarray, z: complex, pot: Potential) -> np.ndarray:
    q1, dq1, p, _ = pot
    m = v.reshape(3, -1)
    out = np.empty(m.shape, dtype=complex)  # filled in place: np.vstack dominated the cost of this hot loop
    out[0], out[1] = m[1], m[2]
    out[2] = (z - 1j * p(x) - 0.5 * dq1(x)) * m[0] - q1(x) * m[1]
    return out.ravel()


def b_matrix(q1: float) -> np.ndarray:
    return np.array([[q1, 0, 1], [0, -1, 0], [1, 0, 0]], dtype=complex)


def lagrange_form(u: np.ndarray, v: np.ndarray, q1: float) -> complex:
    """B(u, v) = u'' conj v - u' conj v' + u conj v'' + q_1 u conj v, from the jets at a point where q_1 = q1."""
    return complex(np.conj(v) @ b_matrix(q1) @ u)


def monodromy(lam: complex, x0: float, pot: Potential, period: float = 1.0, rtol: float = 1e-12) -> np.ndarray:
    s = solve_ivp(rhs, (x0, x0 + period), np.eye(3, dtype=complex).ravel(), args=(-1j * lam, pot), rtol=rtol,
                  atol=rtol / 10, method="DOP853")
    return s.y[:, -1].reshape(3, 3)


def floquet(lam: complex, x0: float, pot: Potential, period: float = 1.0) -> tuple[np.ndarray, np.ndarray]:
    """Multipliers and Floquet jets at x0 (columns), sorted by decreasing modulus of the multiplier."""
    ev, er = np.linalg.eig(monodromy(lam, x0, pot, period))
    order = np.argsort(-np.abs(ev))
    return ev[order], er[:, order]


def green_monodromy(lam: complex, x0: float, pot: Potential, period: float = 1.0) -> complex:
    """G_H(x0, x0, lam) for Im lam > 0, periodic coefficients: -i times entry (1,3) of the projector on the two
    Floquet solutions that decay at +infinity."""
    ev, er = np.linalg.eig(monodromy(lam, x0, pot, period, rtol=1e-11))
    inv = np.linalg.inv(er)
    grow = int(np.argmax(np.abs(ev)))
    return complex(-1j * sum(er[0, j] * inv[j, 2] for j in range(3) if j != grow))


def dominant_jet(lam: complex, x0: float, pot: Potential, forward: bool) -> np.ndarray:
    """Jet at x0 of the solution of H psi = lam psi that decays fastest at -infinity (forward) or +infinity."""
    length = 45 / (ROOT3 / 2 * abs(lam) ** (1 / 3))  # 45 e-foldings of the gap between the exponents
    start = x0 - length if forward else x0 + length
    v0 = np.array([1.0, 0.3 - 0.2j, 0.1 + 0.4j], dtype=complex)
    s = solve_ivp(rhs, (start, x0), v0, args=(-1j * lam, pot), rtol=1e-12, atol=1e-13, method="DOP853")
    v = s.y[:, -1]
    return v / np.linalg.norm(v)


def green_dominant(lam: complex, x0: float, pot: Potential) -> complex:
    """G_H(x0, x0, lam) for Im lam >= 0 and |lam| large, from the two dominant solutions (Theorem I.4.2)."""
    psi = dominant_jet(lam=lam, x0=x0, pot=pot, forward=True)
    chi = dominant_jet(lam=np.conj(lam), x0=x0, pot=pot, forward=False)
    return 1j * psi[0] * np.conj(chi[0]) / lagrange_form(u=psi, v=chi, q1=pot[0](x0))


def _test() -> None:
    worst = 0.0
    # 1. the free operator: G_H = (1/2 pi) int dk / (k^3 - lam), by residues at the roots in the upper half plane
    for lam in (3 + 1j, -2 + 0.5j, 40j, 100 + 1e-7j, -100 + 1e-7j):
        ks = [k for k in np.roots([1, 0, 0, -lam]) if k.imag > 0]
        worst = max(worst, abs(g0(lam) - 1j / 3 * sum(k**-2 for k in ks)) / abs(g0(lam)))
        if abs(lam) > 50:
            worst = max(worst, abs(green_dominant(lam, 0.2, constant()) / g0(lam) - 1))
    print(f"free operator: g0 by residues, green_dominant against g0: {worst:.1e}")
    assert worst < 1e-9
    # 2. constant coefficients: G_H = (i/(2 pi)) ... = i sum over roots k of k^3 - c k - p - lam in Im k > 0 of
    # 1/Lambda'(k)
    c, p0, worst = 2.0, 0.7, 0.0
    for lam in (5 + 2j, -4 + 1j, 200 + 1e-7j):
        ks = [k for k in np.roots([1, 0, -c, -p0 - lam]) if k.imag > 0]
        exact = 1j * sum(1 / (3 * k**2 - c) for k in ks)
        worst = max(worst, abs(green_monodromy(lam, 0.0, constant(c, p0)) - exact) / abs(exact))
        if abs(lam) > 50:
            worst = max(worst, abs(green_dominant(lam, 0.0, constant(c, p0)) - exact) / abs(exact))
    print(f"constant coefficients: both Green's functions against residues: {worst:.1e}")
    assert worst < 1e-8
    # 3. the decaying soliton (Proposition V.2.4, kappa = 1, c = p_inf = 0): q_1 = 3 sech^2, p = k_c q_1, k_c = 1/sqrt 3
    kap, kc = 1.0, 1 / ROOT3
    sol: Potential = (lambda x: 3 / np.cosh(x) ** 2, lambda x: -6 * np.tanh(x) / np.cosh(x) ** 2,
                      lambda x: 3 * kc / np.cosh(x) ** 2, lambda x: 0.0)
    worst = 0.0
    for lam in (60 + 1e-7j, -80 + 1e-7j, 30 + 20j):
        for x0 in (0.0, 0.6):
            k = next(r for r in np.roots([1, 0, kap**2 - 3 * kc**2, -lam]) if r.imag < 0)
            exact = -1j / (3 * k**2 + kap**2 - 3 * kc**2) * (1 - kap**2 / np.cosh(kap * x0) ** 2
                                                             / ((k - kc) ** 2 + kap**2))
            worst = max(worst, abs(green_dominant(lam, x0, sol) - exact) / abs(exact))
    print(f"decaying soliton: green_dominant against the closed form: {worst:.1e}")
    assert worst < 1e-8
    # 4. a periodic potential with no curve: the two Green's functions agree, Floquet sorting, B on Floquet solutions
    per: Potential = (lambda x: 4 * np.cos(TWO_PI * x), lambda x: -4 * TWO_PI * np.sin(TWO_PI * x),
                      lambda x: 3 * np.sin(TWO_PI * x) + 1, lambda x: -3 * TWO_PI**2 * np.sin(TWO_PI * x))
    worst = max(abs(green_dominant(lam, 0.3, per) / green_monodromy(lam, 0.3, per) - 1) for lam in (90 + 2j, -150 + 1j))
    ev, _ = floquet(-150 + 1j, 0.3, per)
    assert abs(ev[0]) > 1 > abs(ev[2]) and abs(np.prod(ev) - 1) < 1e-8, "multipliers sorted, product 1 (trace 0)"
    print(f"periodic potential: green_dominant against green_monodromy: {worst:.1e}")
    assert worst < 1e-7
    print("ALL PASS")


if __name__ == "__main__":
    _test()

"""Kotani theory for H (Theorem III.2.4).

For Im z = eps > 0 let v be the jet at 0 of psi_- (spanning N_-(z)) and u that of chi (spanning N_+(conj z)).
With the form B of the Lagrange identity (signature (1, 2)),
    B(v, v) = 2 eps int_{-inf}^0 |psi|^2 > 0 and B(u, u) = 2 eps int_0^inf |chi|^2 > 0,
    a = |v_1|^2 / B(v, v),   b = |u_1|^2 / B(u, u),   G = G_H(0, 0, z) = i v_1 conj(u_1) / B(v, u),
and the theorem's proof uses
    E[a] = E[b] = gamma(z) / eps,                           (the analogue of Kotani's E[(Im h)^-1] = 2 gamma / Im E)
    Im G <= |G| <= sqrt(a b) <= (a + b) / 2,                 (reverse Cauchy-Schwarz for a form of signature (1, 2))
with equality if and only if [v] = [u]. On {gamma = 0} the deficit E[(a + b)/2 - Im G] = -eps d(gamma/eps)/d eps tends
to 0 along a sequence, and the boundary lines [v(E + i0)] and [u(E - i0)] agree: H is reflectionless there. The defect
delta = 1 - B(v, v) B(u, u) / |B(v, u)|^2 in [0, 1) measures how far the two lines are apart.

 A. Constant coefficients q_1 = 12, p = 0 (closed form by the roots): a = b = gamma / eps exactly; delta -> 0 like eps^2
    at E = 5 (multiplicity three, gamma = 0) and delta stays near a positive constant at E = 20 (gamma > 0).
 B. Period one (the shifted family of `check_thouless_real.py`): v and u from the Floquet multipliers;
    the period average of a equals log|rho| / eps (the identity), the chain of inequalities,
    and delta -> 0 in a band of multiplicity three, not in the region with gamma > 0.
 C. Quasi-periodic (beta = sqrt 2, q_1 shifted by 12, oscillation times 0.3; no closed form): v and u by integrating the
    dominant direction from far away; the orbit average of a against T(z)/eps from QR steps; delta at E = 5 for
    eps = 0.1, 0.03, 0.01 decreases; at E = 25 (gamma > 0) it does not.
"""

import itertools

import julia_transfer as jt
import numpy as np
from check_ergodic import BETA, make_pot
from check_thouless_real import periodic_pot, qr_t
from lax3 import rhs
from parallel import pmap
from scipy.integrate import solve_ivp


def bform(v: np.ndarray, u: np.ndarray, q1: float) -> complex:
    return complex(v[2] * np.conj(u[0]) - v[1] * np.conj(u[1]) + v[0] * np.conj(u[2]) + q1 * v[0] * np.conj(u[0]))


def quantities(v: np.ndarray, u: np.ndarray, q1: float) -> tuple[float, float, complex, float]:
    """(a, b, G, delta) for the jets v of psi_- and u of chi at a point where q_1 = q1."""
    bvv, buu, bvu = bform(v, v, q1).real, bform(u, u, q1).real, bform(v, u, q1)
    a, b = abs(v[0]) ** 2 / bvv, abs(u[0]) ** 2 / buu
    g = 1j * v[0] * np.conj(u[0]) / bvu
    return a, b, g, 1 - bvv * buu / abs(bvu) ** 2


def part_a() -> None:
    print("== A: constant coefficients q_1 = 12, p = 0")
    q1 = 12.0
    for e, label in ((5.0, "gamma = 0"), (20.0, "gamma > 0")):
        deltas = []
        for eps in (0.1, 0.01, 0.001):
            z = e + 1j * eps
            rz = np.roots([1, 0, q1, 1j * z])  # r^3 + q_1 r = -i z
            rzc = np.roots([1, 0, q1, 1j * np.conj(z)])
            r_minus = rz[np.argmax(rz.real)]  # psi_- = e^(r x) decays at -infinity
            r_plus = rzc[np.argmin(rzc.real)]  # chi = e^(r x) decays at +infinity, at conj z
            v, u = np.array([1, r_minus, r_minus**2]), np.array([1, r_plus, r_plus**2])
            a, b, g, delta = quantities(v, u, q1)
            gamma = r_minus.real
            assert abs(a - gamma / eps) < 1e-9 * a and abs(b - gamma / eps) < 1e-9 * b
            assert g.imag <= abs(g) * (1 + 1e-12) and abs(g) <= np.sqrt(a * b) * (1 + 1e-12)
            deltas.append(delta)
        print(f"   E = {e:4.1f} ({label}): a = b = gamma/eps exactly; defect delta for eps = 0.1, 0.01, 0.001:"
              f" {np.array2string(np.array(deltas), precision=3)}")
        if e == 5.0:
            assert deltas[-1] < 1e-5 and deltas[-1] < 0.02 * deltas[-2]
        else:
            assert deltas[-1] > 0.1


# ---------------------------------------------------------------- periodic
def monodromy(z: complex, pot) -> np.ndarray:
    one = np.eye(3, dtype=complex)
    if (eq := jt.equation(pot)) is not None:
        return jt.step(eq, z, one, 0.0, 1.0, rtol=1e-12)
    s = solve_ivp(rhs, (0.0, 1.0), one.ravel(), args=(-1j * z, pot), rtol=1e-12, atol=1e-14, method="DOP853")
    return s.y[:, -1].reshape(3, 3)


def periodic_case(e: float, eps: float, pot) -> tuple[float, float, float, float]:
    """(period average of a, log|rho|/eps, defect delta at 0, deficit (a+b)/2 - Im G at 0)."""
    z = e + 1j * eps
    rho, vecs = np.linalg.eig(monodromy(z, pot))
    k = np.argmax(np.abs(rho))  # psi_- grows towards +infinity
    rhoc, vecsc = np.linalg.eig(monodromy(np.conj(z), pot))
    kc = np.argmin(np.abs(rhoc))  # chi decays towards +infinity
    v0, u0 = vecs[:, k], vecsc[:, kc]
    xs = np.linspace(0.0, 1.0, 401)
    s = solve_ivp(rhs, (0.0, 1.0), v0, args=(-1j * z, pot), rtol=1e-12, atol=1e-14, method="DOP853", t_eval=xs)
    q1 = pot[0](xs)
    avals = np.array([abs(s.y[0, i]) ** 2 / bform(s.y[:, i], s.y[:, i], q1[i]).real for i in range(xs.size)])
    mean_a = float(np.sum((avals[1:] + avals[:-1]) / 2) * (xs[1] - xs[0]))
    a, b, g, delta = quantities(v0, u0, float(q1[0]))
    return mean_a, float(np.log(abs(rho[k]))) / eps, delta, (a + b) / 2 - g.imag


def part_b() -> None:
    print("\n== B: period one, q_1 -> 12 + 0.3 q_1, p -> 0.3 p")
    pot = periodic_pot(0.3, 12.0)
    for e, label in ((2.0, "gamma = 0"), (9.0, "gamma = 0"), (25.0, "gamma > 0")):
        deltas = []
        for eps in (0.1, 0.01, 0.001):
            mean_a, ratio, delta, deficit = periodic_case(e, eps, pot)
            assert abs(mean_a - ratio) < 1e-6 * ratio and deficit >= -1e-9
            deltas.append(delta)
        print(f"   E = {e:4.1f} ({label}): period average of a = log|rho|/eps to 1e-6; defect for eps = 0.1, 0.01, 0.001:"
              f" {np.array2string(np.array(deltas), precision=3)}")
        if label == "gamma = 0":
            assert deltas[-1] < 1e-4
        else:
            assert deltas[-1] > 0.05


# ---------------------------------------------------------------- quasi-periodic
def dominant_line(z: complex, x_from: float, pot) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Jets on [0, 50] of the solution that dominates when integrated from x_from towards 0 (normalized)."""
    y = np.array([1.0, 0.3 + 0.2j, -0.4 + 0.1j], dtype=complex)
    step = 25.0 if x_from < 0 else -25.0
    edges = np.arange(x_from, 0.0, step).tolist() + [0.0]
    xs = np.linspace(0.0, 50.0, 2501)
    if (eq := jt.equation(pot)) is not None:
        y = jt.line(eq, z, y, edges, rtol=1e-11)[0][-1]
        return y, xs, jt.samples(eq, z, y[:, None], xs, rtol=1e-11)[:, :, 0].T
    for lo, hi in itertools.pairwise(edges):
        s = solve_ivp(rhs, (lo, hi), y, args=(-1j * z, pot), rtol=1e-11, atol=1e-13, method="DOP853")
        y = s.y[:, -1] / np.linalg.norm(s.y[:, -1])
    s = solve_ivp(rhs, (0.0, 50.0), y, args=(-1j * z, pot), rtol=1e-11, atol=1e-13, method="DOP853", t_eval=xs)
    return y, xs, s.y


def qp_case(args: tuple) -> tuple[float, float]:
    """(defect delta at 0, average of a over [0, 50]) for the shifted quasi-periodic pair."""
    e, eps = args
    pot = make_pot(BETA, 0.3, 12.0)
    z = e + 1j * eps
    reach = 40.0 / eps
    v, xs, jets = dominant_line(z, -reach, pot)
    u, _, _ = dominant_line(np.conj(z), reach, pot)
    q1 = pot[0](xs)
    avals = np.array([abs(jets[0, i]) ** 2 / bform(jets[:, i], jets[:, i], q1[i]).real for i in range(xs.size)])
    return quantities(v, u, float(pot[0](0.0)))[3], float(np.mean(avals))


def part_c() -> None:
    print("\n== C: quasi-periodic, q_1 -> 12 + 0.3 q_1, p -> 0.3 p, beta = sqrt 2")
    epss = (0.1, 0.03, 0.01)
    cases = [(5.0, eps) for eps in epss] + [(25.0, eps) for eps in epss]
    res = pmap(qp_case, cases)
    ts = pmap(qr_t, [(5.0 + 0.1j, 4000.0, 0.3, 12.0), (25.0 + 0.1j, 4000.0, 0.3, 12.0)])
    for k, e in enumerate((5.0, 25.0)):
        deltas = np.array([res[3 * k + j][0] for j in range(3)])
        print(f"   E = {e:4.1f}: defect delta for eps = {epss}: {np.array2string(deltas, precision=3)}")
        print(f"      average of a over [0, 50] at eps = 0.1: {res[3 * k][1]:.4f}; T(E + 0.1 i)/0.1 by QR (orbit 4000): {ts[k] / 0.1:.4f}")
    d5 = np.array([res[j][0] for j in range(3)])
    d25 = np.array([res[3 + j][0] for j in range(3)])
    assert np.all(np.diff(d5) < 0) and d5[-1] < 0.2 * d5[0] and d25[-1] > 0.05


def main() -> None:
    part_a()
    part_b()
    part_c()
    print("\nALL PASS")


if __name__ == "__main__":
    main()

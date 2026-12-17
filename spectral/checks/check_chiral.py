"""The chiral channel of H (paper 2 Part I, Theorem 5.15): absolutely continuous spectrum on all of R.

At a real energy E with gamma(E) > 0 the solutions decaying at -infinity and at +infinity span two lines L_-, L_+ on which the
Lagrange form B vanishes, with B(L_-, L_+) != 0; the solution psi_0 with jets B-orthogonal to both has exponent 0 and
B(psi_0, psi_0) < 0. The theorem says that the boundary lines [v(E + i0)], [u(E + i0)] of the Weyl solutions are L_- and
L_+, and then, since the (1,1) entry of the inverse of the matrix of B on jets is zero,
    Im G_H(x, x, E + i0) = Re(l_-,1 conj(l_+,1) / B(l_-, l_+)) = |psi_0,1(x)|^2 / (2 |B(psi_0, psi_0)|) > 0.

 A. Exact (sympy, rational numbers): for null jets l_-, l_+ of the form at q_1 and psi_0 their B-orthogonal complement, the
    identity 2 Re(l_-,1 conj(l_+,1) / B(l_-, l_+)) = |psi_0,1|^2 / |B(psi_0, psi_0)|, and B(psi_0, psi_0) < 0.
 B. Constant coefficients q_1 = 12, p = 0 (the roots in closed form), E = 20, 40, -30 (gamma > 0): Im G(E + i eps) from
    the Weyl solutions tends to the right side, with an error linear in eps.
 C. Period one (the shifted family of `check_thouless_real.py`), E = 25, 30, -25: L_+-, psi_0 from the Floquet multipliers;
    the same limit, and [v(E + i eps)] tends to L_- (not L_+), [u] to L_+.
 D. Quasi-periodic (beta = sqrt 2, as in `check_kotani.py`; no closed form), E = 25, -20, 18: L_+- by integrating the
    dominant direction at E from -+300; Im G at eps = 0.1, 0.05, 0.02 from the Weyl solutions, extrapolated linearly to
    eps = 0, against the right side.
"""

import numpy as np
import sympy as sp
from check_ergodic import BETA, make_pot
from check_kotani import bform, dominant_line, monodromy, quantities
from check_thouless_real import periodic_pot
from parallel import pmap


def b_mat(q1: float) -> np.ndarray:
    return np.array([[q1, 0, 1], [0, -1, 0], [1, 0, 0]], dtype=complex)


def predicted(lm: np.ndarray, lp: np.ndarray, q1: float) -> tuple[float, float, float]:
    """(|psi_0,1|^2 / (2 |B(psi_0, psi_0)|), B(psi_0, psi_0) normalized, Re(l_-,1 conj(l_+,1) / B(l_-, l_+)))."""
    lm, lp = lm / np.linalg.norm(lm), lp / np.linalg.norm(lp)
    rows = np.vstack([lm.conj() @ b_mat(q1), lp.conj() @ b_mat(q1)])  # B(psi, l) = l^* B psi = 0
    psi0 = np.linalg.svd(rows)[2][-1].conj()
    n = bform(psi0, psi0, q1).real
    lhs = (lm[0] * np.conj(lp[0]) / bform(lm, lp, q1)).real
    return abs(psi0[0]) ** 2 / (2 * abs(n)), n, lhs


def part_a() -> None:
    print("== A: exact identity for null jets")
    i = sp.I
    for q1, (a1, b1, t1), (a2, b2, t2) in ((sp.Rational(3), (1, 2, 5), (-2, 1, -1)),
                                         (sp.Rational(-7, 2), (sp.Rational(1, 3), -4, 2), (5, sp.Rational(2, 7), 3)),
                                         (sp.Rational(12), (0, 1, sp.Rational(1, 5)), (3, -1, 0))):
        bm = sp.Matrix([[q1, 0, 1], [0, -1, 0], [1, 0, 0]])

        def form(u, v, bm=bm):  # B(u, v) = v^* B u
            return sp.expand((v.H * bm * u)[0])

        def null(a, b, t, q1=q1):
            e2 = a + i * b
            return sp.Matrix([1, e2, (a**2 + b**2 - q1) / 2 + i * t])

        lm, lp = null(a1, b1, t1), null(a2, b2, t2)
        assert form(lm, lm) == 0 and form(lp, lp) == 0 and form(lm, lp) != 0
        rows = sp.Matrix.vstack(lm.H * bm, lp.H * bm)
        psi0 = rows.nullspace()[0]
        n = sp.simplify(form(psi0, psi0))
        assert n.is_real and n < 0
        lhs = sp.simplify(2 * sp.re(sp.expand(lm[0] * sp.conjugate(lp[0]) / form(lm, lp))))
        rhs = sp.simplify(sp.Abs(psi0[0]) ** 2 / (-n))
        assert sp.simplify(lhs - rhs) == 0
        print(f"   q_1 = {q1}: B(psi_0, psi_0) = {n} < 0, 2 Re(l_-,1 conj l_+,1 / B(l_-, l_+)) = |psi_0,1|^2/|B| = {rhs}")


def part_b() -> None:
    print("\n== B: constant coefficients q_1 = 12, p = 0")
    q1 = 12.0
    for e in (20.0, 40.0, -30.0):
        r = np.roots([1, 0, q1, 1j * e])
        lm, lp = r[np.argmax(r.real)], r[np.argmin(r.real)]
        pred, n, lhs = predicted(np.array([1, lm, lm**2]), np.array([1, lp, lp**2]), q1)
        assert n < 0 and abs(lhs - pred) < 1e-12
        errs = []
        for eps in (1e-2, 1e-3, 1e-4):
            z = e + 1j * eps
            rz, rzc = np.roots([1, 0, q1, 1j * z]), np.roots([1, 0, q1, 1j * np.conj(z)])
            v, u = rz[np.argmax(rz.real)], rzc[np.argmin(rzc.real)]
            g = quantities(np.array([1, v, v**2]), np.array([1, u, u**2]), q1)[2]
            errs.append(g.imag - pred)
        print(f"   E = {e:5.1f}: predicted Im G(E + i0) = {pred:.10f}; Im G(E + i eps) - predicted for eps = 1e-2, 1e-3,"
              f" 1e-4: {np.array2string(np.array(errs), precision=2)}")
        assert abs(errs[-1]) < 5e-6 and abs(errs[-1]) < 0.02 * abs(errs[0])


def part_c() -> None:
    print("\n== C: period one, q_1 -> 12 + 0.3 q_1, p -> 0.3 p")
    pot = periodic_pot(0.3, 12.0)
    q1 = float(pot[0](0.0))
    for e in (25.0, 30.0, -25.0):
        rho, vec = np.linalg.eig(monodromy(e + 0j, pot))
        order = np.argsort(np.abs(rho))
        lp, lm = vec[:, order[0]], vec[:, order[2]]
        assert abs(abs(rho[order[1]]) - 1) < 1e-4  # the middle multiplier is on the unit circle
        pred, n, lhs = predicted(lm, lp, q1)
        assert n < 0 and abs(lhs - pred) < 1e-10
        errs, angles = [], []
        for eps in (1e-2, 1e-3, 1e-4):
            z = e + 1j * eps
            rz, vz = np.linalg.eig(monodromy(z, pot))
            rzc, vzc = np.linalg.eig(monodromy(np.conj(z), pot))
            v, u = vz[:, np.argmax(np.abs(rz))], vzc[:, np.argmin(np.abs(rzc))]
            errs.append(quantities(v, u, q1)[2].imag - pred)
            angles.append(max(1 - abs(np.vdot(v, lm)) / np.linalg.norm(v) / np.linalg.norm(lm),
                              1 - abs(np.vdot(u, lp)) / np.linalg.norm(u) / np.linalg.norm(lp)))
        print(f"   E = {e:5.1f}: |rho| = {np.array2string(np.abs(rho[order]), precision=4)}; predicted {pred:.10f};"
              f" error for eps = 1e-2, 1e-3, 1e-4: {np.array2string(np.array(errs), precision=2)};"
              f" [v] -> L_-, [u] -> L_+: 1 - |cos| = {angles[-1]:.1e}")
        assert abs(errs[-1]) < 5e-6 and abs(errs[-1]) < 0.02 * abs(errs[0]) and angles[-1] < 1e-6


def qp_case(args: tuple) -> tuple[float, float, float, float]:
    e, eps = args
    pot = make_pot(BETA, 0.3, 12.0)
    q1 = float(pot[0](0.0))
    z = e + 1j * eps
    reach = 300.0 if eps == 0 else 40.0 / eps
    v = dominant_line(z, -reach, pot)[0]
    u = dominant_line(np.conj(z), reach, pot)[0]
    if eps == 0:
        pred, n, _ = predicted(v, u, q1)
        null = max(abs(bform(v, v, q1)), abs(bform(u, u, q1))) / max(np.linalg.norm(v), np.linalg.norm(u)) ** 2
        return pred, n, null, abs(bform(v, u, q1)) / np.linalg.norm(v) / np.linalg.norm(u)
    return quantities(v, u, q1)[2].imag, 0.0, 0.0, 0.0


def part_d() -> None:
    print("\n== D: quasi-periodic, q_1 -> 12 + 0.3 q_1, p -> 0.3 p, beta = sqrt 2 (no closed form)")
    energies, epss = (25.0, -20.0, 18.0), (0.0, 0.1, 0.05, 0.02)
    res = pmap(qp_case, [(e, eps) for e in energies for eps in epss])
    for k, e in enumerate(energies):
        pred, n, null, cross = res[4 * k]
        gs = np.array([res[4 * k + j][0] for j in (1, 2, 3)])
        slope, icpt = np.polyfit(np.array(epss[1:]), gs, 1)
        print(f"   E = {e:5.1f}: B(L,L) = {null:.0e} on both lines, |B(L_-, L_+)| = {cross:.3f}, B(psi_0, psi_0) = {n:.4f};"
              f" Im G at eps = 0.1, 0.05, 0.02: {np.array2string(gs, precision=6)}; linear extrapolation {icpt:.7f},"
              f" predicted {pred:.7f}")
        assert n < 0 and null < 1e-10 and cross > 0.1 and abs(icpt - pred) < 2e-5 and slope > 0


def main() -> None:
    part_a()
    part_b()
    part_c()
    part_d()
    print("\nALL PASS")


if __name__ == "__main__":
    main()

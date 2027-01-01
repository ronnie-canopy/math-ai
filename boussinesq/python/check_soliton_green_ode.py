"""VIII.2.2, eq:gasmeasure, and V.3.3(ii), tested against the operator itself (Claude, 2026-12-18).

Two solitons on the free background (energies 1.3, 1.8; norming constants 1, 40) from the Gram matrix
M = diag(1/c) + i e e*/(k_i - conj k_j). The coefficients q_1 = 6 sum v_j m_j, p = 6 sum u_j v_j m_j (m_j = |h_j|^2/c_j)
go into the third-order equation; G_H(0, 0, lam) is computed from the two decaying solutions (lax3.green_dominant)
and compared with the measure identity sum_j m_j/(E_j - lam) + int R_0(k) dk/(2 pi (k^3 - lam)),
R_0 = 1 - sum_j 2 v_j m_j/|k - k_j|^2, at four lam, one of them 0.05 from an embedded eigenvalue.
Also q_1 = 3 (log det M)'' by second differences. Independent of check_soliton_density.py, which compares the
identity with the closed form of V.3.3(ii) rather than with a solution of the equation.
Tolerance 1e-6 relative; the error, about 1e-8, comes from the difference quotient for q_1'.
"""

import numpy as np
from lax3 import green_dominant
from scipy.integrate import quad


def coeffs(E, c):
    k = np.cbrt(np.asarray(E, float)) * np.exp(2j * np.pi / 3)
    c = np.asarray(c, float)

    def at(x):
        e = np.exp(1j * k * x)
        M = np.diag(1 / c) + 1j * np.outer(e, e.conj()) / (k[:, None] - k.conj())
        h = np.linalg.solve(M, e)
        m = abs(h) ** 2 / c
        return m

    def logZ(x):
        e = np.exp(1j * k * x)
        M = np.diag(1 / c) + 1j * np.outer(e, e.conj()) / (k[:, None] - k.conj())
        return np.log(abs(np.linalg.det(M)))

    return k, at, logZ


def main():
    E, c = [1.3, 1.8], [1.0, 40.0]
    k, mass, logZ = coeffs(E, c)
    v, u = k.imag, k.real

    def q1(x):
        return 6 * v @ mass(x)

    def p(x):
        return 6 * (u * v) @ mass(x)
    d = 1e-4

    def dq1(x):
        return (q1(x + d) - q1(x - d)) / (2 * d)
    # q_1 = 3 (log Z)'' independently of the m-formula
    for x in (-1.0, 0.0, 0.8):
        q_alt = 3 * (logZ(x + 1e-3) - 2 * logZ(x) + logZ(x - 1e-3)) / 1e-6
        assert abs(q_alt - q1(x)) < 1e-4, (q_alt, q1(x))
    pot = (q1, dq1, p, lambda x: 0.0)
    m0 = mass(0.0)
    worst = 0.0
    for lam in (0.7 + 0.8j, 1.5 + 0.3j, -2.0 + 1.0j, 1.31 + 0.05j):
        g_ode = green_dominant(lam, 0.0, pot)

        def integrand(t, lam=lam):
            r = 1 - np.sum(2 * v * m0 / abs(t - k) ** 2)
            return r / (t ** 3 - lam) / (2 * np.pi)

        wave = quad(integrand, -np.inf, np.inf, complex_func=True, epsabs=1e-12, epsrel=1e-12, limit=400)[0]
        g_meas = wave + np.sum(m0 / (np.asarray(E) - lam))
        err = abs(g_ode - g_meas) / abs(g_ode)
        worst = max(worst, err)
        print(f"lam={lam}: ODE {g_ode:.10f}  measure {g_meas:.10f}  rel {err:.2e}")
    print(f"masses at 0: {m0}, q1(0)={q1(0):.6f}, p(0)={p(0):.6f}")
    assert worst < 1e-6
    print("ALL PASS")


if __name__ == "__main__":
    main()

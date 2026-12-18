"""Schroedinger analogue of Theorem V.3.1(iii): the Dirichlet flip keeps G(z, x0, x0).

Gesztesy, Simon and Teschl, "Spectral deformations of one-dimensional Schroedinger operators",
J. d'Analyse Math. 70 (1996), Remark B.3(i) and Remark 4.6(iii): the limit gamma -> infinity of the
double commutation method,
    V~ = V - 2 (ln tau)'',   tau(x) = int_x^{+infinity} psi^2   (or int_{-infinity}^x psi^2),
with psi(mu, .) real and square integrable at +infinity (or -infinity), is the isospectral flip
(mu, sigma) -> (mu, -sigma) of a Dirichlet eigenvalue mu from one side of x0 to the other.  When
psi(mu, x0) = 0 the transformed Weyl solutions (Gesztesy-Teschl, PAMS 124 (1996), (3.14)) agree with
the old ones at x0 and their Wronskian is unchanged ((3.16) with z = z^), so G(z, x0, x0) is unchanged.
This is the Schroedinger case of Theorem V.3.1(iii), where f(x0) = 0 plays the role of psi(mu, x0) = 0.
There lambda_0 is any point of the upper half-plane; here mu must be a Dirichlet eigenvalue mu_j(x0).

Test: V = 2 a cos(2 pi x) (Mathieu, period one, a = 3), x0 = 0.17.  In the first two gaps the Dirichlet
eigenvalue mu with psi(x0) = psi(x0 + 1) = 0 is found; psi is a Floquet solution with multiplier rho,
and the flip V~ is again periodic (phi phi' tau / tau^2 and phi^4 / tau^2 are invariant under x -> x + 1).
For V and V~ the Weyl solutions are the Floquet eigenvectors of the monodromy matrix, and
G(z, x, x) = psi_+(x) psi_-(x) / W(psi_+, psi_-) (W(f, g) = f g' - f' g, H = -d^2 + V).
Asserted: the discriminants agree (isospectral); G(z, x0, x0) agrees for V and V~ to 1e-8 at four z;
G(z, x0 + 0.3, x0 + 0.3) differs by more than 1e-3 (the flip is not trivial); and, as a test of the
Green's function code, V = 0 gives G = i / (2 sqrt z).
Floating point (solve_ivp, rtol 1e-12).  Run time: a few seconds.
"""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

A = 3.0
X0 = 0.17
RT = {"rtol": 1e-12, "atol": 1e-14, "method": "DOP853"}


def V(x):
    return 2 * A * np.cos(2 * np.pi * x)


def dirichlet_solution(E):
    """phi with phi(X0) = 0, phi'(X0) = 1 over one period; returns (phi(X0+1), phi'(X0+1), int phi^2)."""

    def rhs(x, s):
        return [s[1], (V(x) - E) * s[0], s[0] ** 2]

    s = solve_ivp(rhs, (X0, X0 + 1), [0.0, 1.0, 0.0], **RT).y[:, -1]
    return s


def discriminant(E, pot):
    def rhs(x, y):
        y = y.reshape(2, 2)
        return np.array([y[1], (pot(x) - E) * y[0]]).ravel()

    y = solve_ivp(rhs, (X0, X0 + 1), np.eye(2).ravel().astype(complex), **RT).y[:, -1].reshape(2, 2)
    return np.trace(y)


def flipped(mu):
    """V~ for the Dirichlet eigenvalue mu; returns a function of x (any real x, by periodicity)."""
    _, dphi1, intsq = dirichlet_solution(mu)
    rho = dphi1  # phi(X0+1) = 0, phi'(X0) = 1, so the Floquet multiplier is phi'(X0+1)
    if abs(rho) < 1:  # decays at +infinity: tau = int_x^infinity phi^2, tau' = -phi^2
        sgn, tau0 = -1.0, intsq / (1 - rho**2)
    else:  # decays at -infinity: tau = int_{-infinity}^x phi^2, tau' = +phi^2
        sgn, tau0 = 1.0, intsq / (rho**2 - 1)

    def rhs(x, s):
        return [s[1], (V(x) - mu) * s[0], sgn * s[0] ** 2]

    sol = solve_ivp(rhs, (X0, X0 + 1), [0.0, 1.0, tau0], dense_output=True, **RT)

    def Vt(x):
        xr = X0 + np.mod(x - X0, 1.0)
        ph, dph, tau = sol.sol(xr)
        # (ln tau)'' = (tau'' tau - tau'^2) / tau^2 with tau' = sgn phi^2
        lnpp = (sgn * 2 * ph * dph * tau - ph**4) / tau**2
        return V(xr) - 2 * lnpp

    return Vt, rho


def green_diag(z, x, pot):
    def rhs(t, y):
        y = y.reshape(2, 2)
        return np.array([y[1], (pot(t) - z) * y[0]]).ravel()

    M = solve_ivp(rhs, (x, x + 1), np.eye(2).ravel().astype(complex), **RT).y[:, -1].reshape(2, 2)
    w, vecs = np.linalg.eig(M)
    i_plus = int(np.argmin(abs(w)))  # decays at +infinity
    up, um = vecs[:, i_plus], vecs[:, 1 - i_plus]
    W = up[0] * um[1] - up[1] * um[0]
    return up[0] * um[0] / W


def main():
    zs = [2 + 1j, 15 + 3j, -5 + 0.5j, 40 + 0.2j]
    # The Green's function code against V = 0: G = i / (2 sqrt z), Im sqrt z > 0.
    for z in zs:
        g = green_diag(z, X0, lambda x: 0.0 * x)
        assert abs(g - 1j / (2 * np.sqrt(z))) < 1e-10, (z, g)
    print("free case: G = i/(2 sqrt z) to 1e-10")

    Es = np.linspace(-8, 60, 1400)
    D = np.array([discriminant(E, V).real for E in Es])
    gaps = []
    for i in range(len(Es) - 1):
        if abs(D[i]) <= 2 < abs(D[i + 1]):
            j = i + 1
            while j < len(Es) - 1 and abs(D[j + 1]) > 2:
                j += 1
            gaps.append((Es[i], Es[j + 1]))
    gaps = gaps[:2]
    assert len(gaps) == 2, gaps
    for lo, hi in gaps:
        mu = brentq(lambda E: dirichlet_solution(E)[0], lo, hi, xtol=1e-14)
        Vt, rho = flipped(mu)
        xs = np.linspace(0, 1, 7)
        dv = max(abs(Vt(x) - V(x)) for x in xs)
        dd = max(abs(discriminant(E, Vt) - discriminant(E, V)) for E in (-3.0, 5.0, 20.0, mu))
        print(f"gap ({lo:.3f}, {hi:.3f}): mu = {mu:.10f}, rho = {rho:.4f}, max|V~ - V| = {dv:.3f}, "
              f"discriminants agree to {dd:.1e}")
        assert dv > 0.1 and dd < 1e-8
        for z in zs:
            g0, g1 = green_diag(z, X0, V), green_diag(z, X0, Vt)
            h0, h1 = green_diag(z, X0 + 0.3, V), green_diag(z, X0 + 0.3, Vt)
            r0, r1 = abs(g1 - g0) / abs(g0), abs(h1 - h0) / abs(h0)
            print(f"  z = {z}: at x0 rel. diff {r0:.1e}; at x0 + 0.3 rel. diff {r1:.1e}")
            assert r0 < 1e-8 and r1 > 1e-3
    print("ALL PASS")


if __name__ == "__main__":
    main()

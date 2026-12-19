"""Proposition VII.2.4: the inequality over windows of length L, and the condition of order eps on the central exponents.

Setting: n = 5, H = i d^5 + (i/2)(a d^3 + d^3 a) + (i/2)(b d + d b) with the quasi-periodic coefficients of
check_ergodic_odd.py (frequencies 1 and sqrt 2; "weak" around a = 5, b = 4, "strong" around a = b = 0; no closed form).
p_+ = 3. At lam = E + i eps, V is the Weyl space (jets of N_-(lam)), Gamma = W^* B W, O = int_x^{x+L} W^* e_1 e_1^T W dy,
rho_1 >= rho_2 >= rho_3 the eigenvalues of Gamma^-1 O, kappa_1 >= kappa_2 >= kappa_3 the exponents of the cocycle on V.

A. Along an orbit (lam = 2.5 + 0.25 i, weak; r(2.5) = 1), windows of length L = 1:
   - the identity Gamma(x + L) = Gamma(x) + 2 eps O(x) for the transported basis (relative error printed);
   - the inequality 2 L (kappa_{l+1} + ... + kappa_3) >= E[sum_{i > l} log(1 + 2 eps rho_i)] for l = 0, 1, 2, with
     equality for l = 0 (both sides are orbit averages; the slack allowed is the boundary term over the orbit length).
B. The condition of Proposition VII.2.4(ii) at r = 1: kappa_2 + kappa_3 = gamma_2 + gamma_3 at lam = E + i eps (V is the
   top-3 Oseledets space; gamma_3 > 0 > gamma_4 is checked), exponents by QR over [L, 2L] on one orbit (the start-up transient
   cancels), and the bias of the vanishing exponents removed by subtracting the same computation at eps = 0. The ratio
   (gamma_2 + gamma_3)/eps then stays constant within 15% for eps = 0.08 ... 0.005 (weak, E = 2.5) and 0.04 ... 0.01
   (strong, E = 0.5), where a law c sqrt(eps) would change it by a factor 4 and 2. Numerical evidence only.

Run from spectral/checks: python check_window_odd.py   (about 1 minute on 7 cores)
"""

import numpy as np
from check_ergodic_odd import Bmat, dominant, family, rhs_factory, step
from parallel import pmap
from scipy.integrate import solve_ivp

N = 5


def herm(M):
    return 0.5 * (M + M.conj().T)


def part_a() -> None:
    coeffs = family("weak")
    E, eps, L, nwin = 2.5, 0.25, 1.0, 400
    lam = E + 1j * eps
    Q = dominant(coeffs, lam, -400, 0, 3)  # V at x = 0
    logs = np.zeros(3)
    sums = {0: [], 1: [], 2: []}
    ident = 0.0
    for m in range(nwin):
        x0 = m * L
        grid = np.linspace(x0, x0 + L, 81)
        sol = solve_ivp(rhs_factory(coeffs, lam), (x0, x0 + L), Q.ravel(), method="DOP853", rtol=1e-11, atol=1e-13, t_eval=grid)
        Ys = sol.y.T.reshape(len(grid), N, 3)
        G0 = herm(Q.conj().T @ herm(Bmat(coeffs, x0)) @ Q)
        first = Ys[:, 0, :]  # e_1^T W(y), shape (grid, 3)
        integrand = np.einsum("ti,tj->tij", first.conj(), first)
        O = herm(np.trapezoid(integrand, grid, axis=0))
        # Simpson would be better; check the identity with a finer quadrature error budget
        G1 = herm(Ys[-1].conj().T @ herm(Bmat(coeffs, x0 + L)) @ Ys[-1])
        ident = max(ident, np.abs(G1 - G0 - 2 * eps * O).max() / np.abs(G1).max())
        rho = np.sort(np.linalg.eigvals(np.linalg.solve(G0, O)).real)[::-1]
        for ell in (0, 1, 2):
            sums[ell].append(np.log1p(2 * eps * rho[ell:]).sum())
        Q, R = np.linalg.qr(Ys[-1])
        logs += np.log(np.abs(np.diag(R)))
    kappa = np.sort(logs / (nwin * L))[::-1]
    assert ident < 1e-4, ident  # trapezoid on 81 points
    lhs = [2 * L * kappa[ell:].sum() for ell in (0, 1, 2)]
    rhs = [np.mean(sums[ell]) for ell in (0, 1, 2)]
    slack = 20.0 / nwin  # boundary terms of log Gamma over the orbit
    assert abs(lhs[0] - rhs[0]) < slack, (lhs, rhs)
    for ell in (1, 2):
        assert lhs[ell] >= rhs[ell] - slack, (ell, lhs, rhs)
    print(f"A. lam = {lam}, L = {L}, {nwin} windows: Gamma(x+L) = Gamma(x) + 2 eps O to {ident:.1e}; kappa = "
          + ", ".join(f"{v:.4f}" for v in kappa))
    for ell in (0, 1, 2):
        rel = "=" if ell == 0 else ">="
        print(f"   l = {ell}: 2L(kappa_{ell + 1} + ... + kappa_3) = {lhs[ell]:.4f} {rel} E[sum_(i>{ell}) log(1 + 2 eps rho_i)] = {rhs[ell]:.4f}")


def job(item):
    kind, E, eps, L = item
    coeffs = family(kind)
    Q = np.eye(N, dtype=complex)
    acc = np.zeros(N)
    for i in range(2 * L):
        Q, R = np.linalg.qr(step(coeffs, E + 1j * eps, Q, i, i + 1))
        if i >= L:
            acc += np.log(np.abs(np.diag(R)))
    return np.sort(acc / L)[::-1]


def part_b() -> None:
    L = 2000
    cases = {("weak", 2.5): (0.08, 0.04, 0.02, 0.01, 0.005), ("strong", 0.5): (0.04, 0.02, 0.01)}
    items = [(k, E, e, L) for (k, E), es in cases.items() for e in (0.0, *es)]
    res = dict(zip(items, pmap(job, items), strict=True))
    for (k, E), es in cases.items():
        g0 = res[(k, E, 0.0, L)]
        assert g0[0] > 0.3 and abs(g0[1]) < 2e-3 and abs(g0[2]) < 2e-3, g0  # r = 1 at eps = 0
        base = g0[1] + g0[2]
        ratios = []
        for e in es:
            g = res[(k, E, e, L)]
            assert g[2] > g0[2] and g[3] < 0, g  # V = top-3 Oseledets space
            ratios.append((g[1] + g[2] - base) / e)
        spread = max(ratios) / min(ratios)
        assert spread < 1.15, ratios
        sq = (max(es) / min(es)) ** 0.5
        print(f"B. {k}, E = {E} (r = 1): (gamma_2 + gamma_3 - bias)/eps at eps = {', '.join(str(e) for e in es)}: "
              + ", ".join(f"{v:.3f}" for v in ratios) + f"  (spread {spread:.2f}; sqrt(eps) would give {sq:.1f})")


def main() -> None:
    part_a()
    part_b()
    print("ALL PASS")


if __name__ == "__main__":
    main()

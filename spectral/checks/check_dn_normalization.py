"""Normalizations of Dubrovin and Natanzon (KP1) against Proposition II.3.3 (prop:divisor).

Dubrovin and Natanzon, Math. USSR-Izv. 32 (1989), Section 3, after the change x -> ix:
  - the Baker-Akhiezer function is psi ~ e^(i k x), with L psi = k psi for L = -i d + ...;
  - the quasimomentum p(P) ~ k at P_inf (their (3.8)), and Gamma^+ = {Im p < 0};
  - Omega(x; P) = psi(x, P) phi(x, P) d lambda (their (3.22)), phi the last entry of the
    inverse of the Wronskian matrix, whose rows are the jets in the variable of L, so
    (u, -i u', (-i)^2 u''); its principal part at P_inf is dk (their (3.18)), and its mean
    over a period is dp (their (3.23)).
Part II: theta(x) = -i G d lambda = [Pi_P(x)]_13 d lambda, Pi_P the spectral projector of J
in the jets (u, u', u''), K^+ the half that contains the Weyl sheet X_-, Stokes orientation.

Checked here, exactly:
  A. For any matrix Pi and D = diag(1, -i, -1): (D Pi D^-1)_13 = -Pi_13. So Omega = -theta
     for all coefficients (the jets of Dubrovin and Natanzon are D times ours).
  B. Constant coefficients q_1 = c, p = p_0 (Lambda(k) = k^3 - c k - p_0): theta = -dk on the
     real line, Omega = dk = dp; theta = |psi|^2 d lambda / B(psi, psi).
  C. The Weyl sheet over the upper half plane has Im k < 0 (psi decays at -infinity), so
     X_- lies in Gamma^+ = {Im p < 0}; the Stokes orientation of the boundary of the lower
     half k-plane is decreasing k, where theta > 0. Hence the orientation of Dubrovin and
     Natanzon ("dp positive on the ovals oriented as the boundary of Gamma^+", with p ~ k) is
     the opposite one, and their statement "Omega > 0" is the statement "theta > 0" of
     Proposition II.3.3: the two sign changes cancel.
"""

import sympy as sp


def part_a():
    entries = sp.symbols("a0:9")
    pi = sp.Matrix(3, 3, entries)
    d = sp.diag(1, -sp.I, -1)
    assert sp.simplify((d * pi * d.inv())[0, 2] + pi[0, 2]) == 0
    print("A. (D Pi D^-1)_13 = -Pi_13 for D = diag(1, -i, -1): Omega = -theta.  PASS")


def projector_13(roots_zeta, m):
    """(1,3) entry of the projector onto the m-th exponential, jets (u, u', u'')."""
    w = sp.Matrix(3, 3, lambda i, j: roots_zeta[j] ** i)
    return sp.simplify(w[0, m] * w.inv()[m, 2])


def part_b():
    k, c, p0 = sp.symbols("k c p0", real=True)
    lam = k**3 - c * k - p0
    # the other two exponents i k' with Lambda(k') = Lambda(k): k' roots of the quotient
    kk = sp.symbols("kk")
    quot = sp.quo(sp.expand((kk**3 - c * kk - p0) - lam), kk - k, kk)
    k2, k3 = sp.solve(quot, kk)
    zetas = [sp.I * k, sp.I * k2, sp.I * k3]
    # check that e^(zeta x) solve H u = lambda u: i zeta^3 + i c zeta - p0 = lambda
    for z in zetas:
        assert sp.simplify(sp.I * z**3 + sp.I * c * z - p0 - lam) == 0
    pi13 = projector_13(zetas, 0)
    theta_dk = sp.simplify(pi13 * sp.diff(lam, k))  # theta = pi13 d lambda, per dk
    assert sp.simplify(theta_dk + 1) == 0, theta_dk
    # Lagrange form B(u,u) = u'' conj u - u' conj u' + u conj u'' + q1 |u|^2 at u = e^{ikx}
    b = (sp.I * k) ** 2 - (sp.I * k) * (-sp.I * k) + (-sp.I * k) ** 2 + c
    assert sp.simplify(b + sp.diff(lam, k)) == 0  # B = -Lambda'(k)
    assert sp.simplify(sp.diff(lam, k) / b - theta_dk) == 0  # theta = |psi|^2 dlam / B
    # Omega in the jets of Dubrovin and Natanzon: (u, -i u', -u'')
    wdn = sp.Matrix(3, 3, lambda i, j: ((-sp.I) * zetas[j]) ** i)
    omega_dk = sp.simplify(wdn[0, 0] * wdn.inv()[0, 2] * sp.diff(lam, k))
    assert sp.simplify(omega_dk - 1) == 0, omega_dk
    print("B. constant coefficients: theta = -dk, Omega = dk = dp, B = -Lambda'(k),")
    print("   theta = |psi|^2 dlam / B.  PASS")


def part_c():
    y = sp.symbols("y", positive=True)
    lam = sp.I * y
    # free operator: lambda = k^3; Weyl sheet: G = -i/(3k^2) at the root with Im k < 0
    ks = [y ** sp.Rational(1, 3) * sp.exp(sp.I * a) for a in (sp.pi / 6, 5 * sp.pi / 6, -sp.pi / 2)]
    for kv in ks:
        assert sp.simplify(kv**3 - lam) == 0
    # G_0(i y) = (1/2 pi) int dk/(k^3 - i y) = i sum_{Im k_j > 0} 1/(3 k_j^2)
    g0 = sp.simplify(sp.I * sum(1 / (3 * kv**2) for kv in ks[:2]))
    k_minus = ks[2]
    assert sp.simplify(sp.expand_complex(g0 - (-sp.I / (3 * k_minus**2)))) == 0
    assert sp.simplify(sp.expand_complex(g0 - sp.I / (3 * y ** sp.Rational(2, 3)))) == 0
    assert sp.simplify(sp.im(sp.expand_complex(k_minus)) + y ** sp.Rational(1, 3)) == 0  # Im k = -y^(1/3) < 0
    # theta = -dk positive along decreasing k on the real line (Stokes orientation of the
    # boundary of the lower half plane); Omega = dk = dp positive along increasing k.
    print("C. Weyl sheet over the upper half plane has Im k < 0, so X_- lies in Gamma^+;")
    print("   Stokes orientation of its boundary = decreasing k, where theta = -dk > 0;")
    print("   Dubrovin-Natanzon: dp = dk > 0 along increasing k (Gamma^+ on the right).  PASS")


def main():
    part_a()
    part_b()
    part_c()
    print("ALL PASS")


if __name__ == "__main__":
    main()

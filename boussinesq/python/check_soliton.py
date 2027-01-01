"""Order two with a singular curve: the soliton, its embedded eigenvalue, and xi at one point (Proposition V.2.4).

Coefficients: q_1 = c + 3 kappa^2 sech^2(kappa (x - a)), p = k_c q_1 + p_0, with c = 3 k_c^2 - kappa^2, kappa > 0.
In the notation of Proposition 6.5: gamma = -2 k_c, w = e - 3 e sech^2, e = kappa^2 / 3, g_2 = 12 e^2, g_3 = -8 e^3,
and Q_gamma = d^2 + (2/3) q_1 + i gamma d commutes with H = i L_3. With T = tanh(kappa (x - a)), T' = kappa (1 - T^2),
every function below is e^(ikx) times a polynomial in T, so the checks of parts A to C are exact polynomial algebra.

 A. psi(x, k) = e^(ikx) (k - k_c + i kappa T) satisfies H psi = Lambda(k) psi and Q_gamma psi = eta(k) psi, with
    Lambda(k) = k^3 - c k - p_inf, p_inf = k_c c + p_0, eta(k) = -k^2 + 2 k_c k + (2/3) c. The point (Lambda, eta)(k)
    lies on the curve of Proposition 6.5(i), and k_1 = k_c + i kappa and conj(k_1) give the same point.
 B. B(psi(k), psi(conj k)) = -Lambda'(k) ((k - k_c)^2 + kappa^2), and the Green's function on the curve is
        G(k, x) = i psi(k) conj(psi(conj k)) / B = -(i / Lambda'(k)) (1 - kappa^2 sech^2 / ((k - k_c)^2 + kappa^2)),
    which is also i N / F_eta with N = [adj(eta - J)]_13 from the matrix J of Q_gamma on the jets.
 C. The eigenvalue: psi(x, k_1) = -psi(x, conj k_1) = i kappa e^(i k_c x) sech(kappa (x - a)) (up to a constant),
    H phi = lambda_b phi for phi = e^(i k_c x) sech(kappa (x - a)), lambda_b = -2 k_c (k_c^2 + kappa^2) - p_inf, checked
    directly with hyperbolic functions; the residue of G at lambda_b is -(kappa / 2) sech^2 = -|phi|^2 / ||phi||^2;
    the third solution at lambda_b, from (H - Lambda(k)) d psi/dk = Lambda'(k) psi.
    The trace identity int (G - G_background) dx = -(d/dlambda) log D with D = (k - conj k_1) / (k - k_1).
    The decaying case c = p_inf = 0: k_c = +-kappa / sqrt 3, p = +-sqrt 3 kappa^3 sech^2,
    lambda_b = -+8 kappa^3 / (3 sqrt 3).
 D. Numerical: G_H(x, x, lambda) from the Weyl solutions (Lemma 2.3), found by integrating the differential equation
    from far left and far right, against the formula of B at the root k of Lambda(k) = lambda with Im k < 0. Two sets
    of parameters: decaying coefficients, and a background with spectrum of multiplicity three.
 E. xi near the eigenvalue, from the formula: xi -> 0 from the left and xi -> 1 from the right.
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

k, kc, p0, t_var, x = sp.symbols("k k_c p_0 T x", real=True)
kap = sp.symbols("kappa", positive=True)
lam = sp.symbols("lambda")
I = sp.I

C_BG = 3 * kc**2 - kap**2
Q1 = C_BG + 3 * kap**2 * (1 - t_var**2)
P = kc * Q1 + p0
P_INF = kc * C_BG + p0
GAMMA = -2 * kc
LAMBDA = k**3 - C_BG * k - P_INF
ETA = -(k**2) + 2 * kc * k + sp.Rational(2, 3) * C_BG


def dx_poly(f: sp.Expr) -> sp.Expr:
    """The derivative in x of a polynomial in T = tanh(kappa (x - a)) and x."""
    return sp.expand(kap * (1 - t_var**2) * sp.diff(f, t_var) + sp.diff(f, x))


def dx_wave(g: sp.Expr, wave: sp.Expr) -> sp.Expr:
    """The amplitude of the derivative of e^(i wave x) g(T)."""
    return sp.expand(I * wave * g + dx_poly(f=g))


def h_wave(g: sp.Expr, wave: sp.Expr) -> sp.Expr:
    """The amplitude of H (e^(i wave x) g): H u = i u''' + i q_1 u' + (i/2) q_1' u - p u."""
    g1 = dx_wave(g=g, wave=wave)
    g2 = dx_wave(g=g1, wave=wave)
    g3 = dx_wave(g=g2, wave=wave)
    return sp.expand(I * g3 + I * Q1 * g1 + I / 2 * dx_poly(f=Q1) * g - P * g)


def q_wave(g: sp.Expr, wave: sp.Expr) -> sp.Expr:
    """The amplitude of Q_gamma (e^(i wave x) g): Q u = u'' + i gamma u' + (2/3) q_1 u."""
    g1 = dx_wave(g=g, wave=wave)
    g2 = dx_wave(g=g1, wave=wave)
    return sp.expand(g2 + I * GAMMA * g1 + sp.Rational(2, 3) * Q1 * g)


def curve(lam0: sp.Expr, eta0: sp.Expr) -> sp.Expr:
    """F_{Q_gamma} of Proposition 6.5(i), for g_2 = 12 e^2, g_3 = -8 e^3, e = kappa^2 / 3."""
    e = kap**2 / 3
    g2, g3 = 12 * e**2, -8 * e**3
    a = -g2 / 4 + sp.Rational(3, 16) * GAMMA**4 - 3 * GAMMA * p0
    b = GAMMA**3 + 2 * p0
    c = sp.Rational(3, 16) * g2 * GAMMA**2 - g3 / 4 - sp.Rational(11, 64) * GAMMA**6 + GAMMA**3 * p0 + p0**2
    return eta0**3 + (a - 3 * GAMMA * lam0) * eta0 + lam0**2 + b * lam0 + c


def jet_matrix() -> sp.Matrix:
    """The matrix of Q_gamma on the jets (u, u', u'') of solutions of H u = lambda u."""
    u_mat = sp.Matrix([[0, 1, 0], [0, 0, 1], [-(dx_poly(f=Q1) / 2 + I * (lam + P)), -Q1, 0]])
    rows = [sp.Matrix([[sp.Rational(2, 3) * Q1, I * GAMMA, 1]])]
    for _ in range(2):
        rows.append((rows[-1].applyfunc(lambda f: dx_poly(f=f)) + rows[-1] * u_mat).applyfunc(sp.expand))
    return sp.Matrix.vstack(*rows)


AMP = k - kc + I * kap * t_var  # psi = e^(ikx) AMP
AMP_DUAL = k - kc - I * kap * t_var  # conj(psi(x, conj k)) = e^(-ikx) AMP_DUAL, for real parameters
GREEN = -(I / sp.diff(LAMBDA, k)) * (1 - kap**2 * (1 - t_var**2) / ((k - kc) ** 2 + kap**2))


def part_a() -> None:
    print("== A: the eigenfunctions psi(x, k) = e^(ikx) (k - k_c + i kappa tanh), exact")
    assert sp.expand(h_wave(g=AMP, wave=k) - LAMBDA * AMP) == 0
    assert sp.expand(q_wave(g=AMP, wave=k) - ETA * AMP) == 0
    print("   H psi = (k^3 - c k - p_inf) psi and Q_gamma psi = (-k^2 + 2 k_c k + (2/3) c) psi")
    assert sp.expand(curve(lam0=LAMBDA, eta0=ETA)) == 0
    k1 = kc + I * kap
    node = [sp.expand(f.subs(k, k1) - f.subs(k, sp.conjugate(k1))) for f in (LAMBDA, ETA)]
    lam_b = sp.expand(LAMBDA.subs(k, k1))
    assert node == [0, 0] and sp.expand(lam_b - (-2 * kc * (kc**2 + kap**2) - P_INF)) == 0
    assert sp.expand(sp.diff(curve(lam0=lam, eta0=sp.Symbol("eta")),
                             lam).subs({lam: lam_b, sp.Symbol("eta"): ETA.subs(k, k1)})) == 0
    assert sp.expand(sp.diff(curve(lam0=lam, eta0=sp.Symbol("eta")),
                             sp.Symbol("eta")).subs({lam: lam_b, sp.Symbol("eta"): ETA.subs(k, k1)})) == 0
    print("   (Lambda, eta)(k) lies on the curve of Proposition 6.5(i); k_c + i kappa and k_c - i kappa give the same")
    print("   point, with lambda_b = -2 k_c (k_c^2 + kappa^2) - p_inf, and both partial derivatives of F vanish there")


def part_b() -> None:
    print("\n== B: the form B and the Green's function on the curve, exact")
    u0, u1, u2 = AMP, dx_wave(g=AMP, wave=k), dx_wave(g=dx_wave(g=AMP, wave=k), wave=k)
    v0, v1, v2 = AMP_DUAL, dx_wave(g=AMP_DUAL, wave=-k), dx_wave(g=dx_wave(g=AMP_DUAL, wave=-k), wave=-k)
    form = sp.expand(u2 * v0 - u1 * v1 + u0 * v2 + Q1 * u0 * v0)
    assert sp.expand(form + sp.diff(LAMBDA, k) * ((k - kc) ** 2 + kap**2)) == 0
    assert sp.simplify(I * AMP * AMP_DUAL / form - GREEN) == 0
    print("   B(psi(k), psi(conj k)) = -Lambda'(k) ((k - k_c)^2 + kappa^2), and")
    print("   G(k, x) = i psi conj(psi) / B = -(i / Lambda') (1 - kappa^2 sech^2 / ((k - k_c)^2 + kappa^2))")
    jm = jet_matrix()
    eta_sym = sp.Symbol("eta")
    numerator = jm[0, 2] * eta_sym + jm[0, 1] * jm[1, 2] - jm[0, 2] * jm[1, 1]
    char = sp.expand((eta_sym * sp.eye(3) - jm).det())
    assert sp.expand(char - curve(lam0=lam, eta0=eta_sym)) == 0, "det(eta - J) is the curve, independent of x"
    on_curve = {lam: LAMBDA, eta_sym: ETA}
    ratio = I * numerator.subs(on_curve) / sp.diff(char, eta_sym).subs(on_curve)
    assert sp.simplify(ratio - GREEN) == 0
    print("   det(eta - J) is the curve of Proposition 6.5(i), and i N / F_eta on it is the same function of k")


def part_c_discriminant(lam_b: sp.Expr) -> None:
    """The possible eigenvalues, the transmission factor, and the equation w'^2 = 4 (w - e)^2 (w + 2 e)."""
    eta_sym, mu, nu = sp.symbols("eta mu nu")
    e = kap**2 / 3
    w = e - 3 * e * (1 - t_var**2)
    assert sp.expand(dx_poly(f=w) ** 2 - 4 * (w - e) ** 2 * (w + 2 * e)) == 0
    assert sp.expand(-3 * w + sp.Rational(3, 4) * GAMMA**2 - Q1) == 0 and sp.expand(-GAMMA / 2 * Q1 + p0 - P) == 0
    disc = sp.discriminant(curve(lam0=lam, eta0=eta_sym), eta_sym)
    expected = -27 * (lam - lam_b) ** 2 * ((lam + P_INF) ** 2 - sp.Rational(4, 27) * C_BG**3)
    assert sp.expand(disc - expected) == 0
    print("   w = e - 3 e sech^2, e = kappa^2/3, solves w'^2 = 4 (w - e)^2 (w + 2 e), and q_1 = -3 w + (3/4) gamma^2;")
    print("   discriminant of the curve = -27 (lambda - lambda_b)^2 ((lambda + p_inf)^2 - 4 c^3 / 27)")
    k1, k1_bar = kc + I * kap, kc - I * kap
    # k, mu, nu: the three roots of Lambda = lambda; their product with (. - k_1) is lambda - lambda_b,
    # the same for conj k_1
    third = -mu - nu
    lam_sum = sp.expand(LAMBDA.subs(k, third) - LAMBDA.subs(k, mu))
    product = sp.expand((mu - k1) * (nu - k1) * (third - k1) - (mu - k1_bar) * (nu - k1_bar) * (third - k1_bar))
    relation = mu**2 + mu * nu + nu**2 - C_BG
    assert sp.rem(lam_sum, relation, mu) == 0 and sp.rem(product, relation, mu) == 0
    print("   over the three roots k_j of Lambda = lambda, prod (k_j - k_1) = prod (k_j - conj k_1); so conj(D)/D at real")
    print("   lambda with one real root r is (r - k_c + i kappa)/(r - k_c - i kappa), the transmission factor of psi(x, r)")


def part_c() -> None:
    print("\n== C: the eigenvalue, exact")
    k1 = kc + I * kap
    assert sp.expand(AMP.subs(k, k1) - I * kap * (1 + t_var)) == 0 and sp.expand(AMP.subs(k, sp.conjugate(k1))
                                                                                 + I * kap * (1 - t_var)) == 0
    a = sp.Symbol("a", real=True)
    s = kap * (x - a)
    phi = sp.exp(I * kc * x) / sp.cosh(s)
    q1 = C_BG + 3 * kap**2 / sp.cosh(s) ** 2
    p = kc * q1 + p0
    lam_b = -2 * kc * (kc**2 + kap**2) - P_INF
    h_phi = I * sp.diff(phi, x, 3) + I * q1 * sp.diff(phi, x) + I / 2 * sp.diff(q1, x) * phi - p * phi
    assert sp.simplify(((h_phi - lam_b * phi) / phi).rewrite(sp.exp)) == 0
    print("   H phi = lambda_b phi for phi = e^(i k_c x) sech(kappa (x - a)), which is psi(x, k_c + i kappa) and")
    print("   -psi(x, k_c - i kappa) up to a constant factor: (1 + T) e^(-s) = (1 - T) e^(s) = sech(s)")
    residue = sp.simplify(sp.limit((k - sp.conjugate(k1)) * GREEN, k,
                                   sp.conjugate(k1)) * sp.diff(LAMBDA, k).subs(k, sp.conjugate(k1)))
    assert sp.simplify(residue + kap / 2 * (1 - t_var**2)) == 0
    print("   residue of G at lambda_b: -(kappa/2) sech^2 = -|phi|^2 / ||phi||^2, since the integral of sech^2 is 2/kappa")
    d_amp = sp.expand(I * x * AMP + 1)  # the amplitude of d psi / dk
    assert sp.expand(h_wave(g=d_amp, wave=k) - LAMBDA * d_amp - sp.diff(LAMBDA, k) * AMP) == 0
    print("   (H - Lambda(k)) d psi/dk = Lambda'(k) psi for every k. With psi(k_1) = i kappa e^(-kappa a) phi and")
    print("   psi(conj k_1) = -i kappa e^(kappa a) phi, the third solution at lambda_b is")
    print("   e^(kappa a) Lambda'(conj k_1) d psi/dk(k_1) + e^(-kappa a) Lambda'(k_1) d psi/dk(conj k_1)")
    slope = sp.expand(sp.diff(LAMBDA, k).subs(k, k1))
    assert sp.expand(slope - (-2 * kap**2 + 6 * I * kc * kap)) == 0
    zero_set = sp.together(GREEN * sp.diff(LAMBDA, k) * ((k - kc) ** 2 + kap**2) / (-I))
    assert sp.expand(zero_set - ((k - kc) ** 2 + kap**2 * t_var**2)) == 0
    print("   Lambda'(k_1) = -2 kappa^2 + 6 i k_c kappa is not 0; G = -(i / Lambda') ((k - k_c)^2 + kappa^2 T^2) / ((k - k_c)^2 + kappa^2)")
    trace = I / sp.diff(LAMBDA, k) * kap**2 / ((k - kc) ** 2 + kap**2) * 2 / kap
    log_d = -sp.diff(sp.log((k - sp.conjugate(k1)) / (k - k1)), k) / sp.diff(LAMBDA, k)
    assert sp.simplify(trace - log_d) == 0
    print("   int (G - G_background) dx = -(d/dlambda) log D with D = (k - conj k_1) / (k - k_1)")
    part_c_discriminant(lam_b=lam_b)
    for sign in (1, -1):
        special = {kc: sign * kap / sp.sqrt(3), p0: 0}
        assert sp.simplify(C_BG.subs(special)) == 0 and sp.simplify(P_INF.subs(special)) == 0
        assert sp.simplify(P.subs(special) - sign * sp.sqrt(3) * kap**3 * (1 - t_var**2)) == 0
        assert sp.simplify(lam_b.subs(special) + sign * 8 * kap**3 / (3 * sp.sqrt(3))) == 0
    print("   c = p_inf = 0 for k_c = +-kappa/sqrt 3, p_0 = 0: q_1 = 3 kappa^2 sech^2, p = +-sqrt 3 kappa^3 sech^2,"
          " lambda_b = -+8 kappa^3 / (3 sqrt 3)")


class Soliton:
    """Numerical values for one set of parameters."""

    def __init__(self, kappa: float, k_c: float, p_0: float, a: float) -> None:
        self.kappa, self.k_c, self.p_0, self.a = kappa, k_c, p_0, a
        self.c = 3 * k_c**2 - kappa**2
        self.p_inf = k_c * self.c + p_0
        self.lam_b = -2 * k_c * (k_c**2 + kappa**2) - self.p_inf

    def coefficients(self, x0: float) -> tuple[float, float, float]:
        s = self.kappa * (x0 - self.a)
        q1 = self.c + 3 * self.kappa**2 / np.cosh(s) ** 2
        dq1 = -6 * self.kappa**3 * np.tanh(s) / np.cosh(s) ** 2
        return q1, dq1, self.k_c * q1 + self.p_0

    def lower_root(self, lam0: complex) -> complex:
        """The root k of Lambda(k) = lam0 with Im k < 0; there is exactly one if Im lam0 > 0."""
        roots = np.roots([1, 0, -self.c, -self.p_inf - lam0])
        below = roots[roots.imag < 0]
        assert below.size == 1 or abs(lam0.imag) < 1e-12, roots
        return complex(below[int(np.argmin(below.imag))])

    def formula(self, lam0: complex, x0: float) -> complex:
        root = self.lower_root(lam0=lam0)
        sech2 = 1 / np.cosh(self.kappa * (x0 - self.a)) ** 2
        return complex(-1j / (3 * root**2
                              - self.c) * (1 - self.kappa**2 * sech2 / ((root - self.k_c) ** 2 + self.kappa**2)))

    def jet(self, lam0: complex, wave: complex, start: float, x0: float) -> np.ndarray:
        """The jet at x0 of the solution of H u = lam0 u that is e^(i wave x) at x = start."""

        def rhs(s: float, y: np.ndarray) -> np.ndarray:
            q1, dq1, p = self.coefficients(x0=s)
            return np.array([y[1], y[2], -q1 * y[1] - (dq1 / 2 + 1j * (lam0 + p)) * y[0]])

        y0 = np.array([1, 1j * wave, -(wave**2)], dtype=complex)
        return solve_ivp(rhs, (start, x0), y0, rtol=1e-12, atol=1e-14, method="DOP853").y[:, -1]

    def green(self, lam0: complex, x0: float) -> complex:
        """G_H(x0, x0, lam0) = i psi_-(x0) conj(chi_+(x0)) / B(psi_-, chi_+), from the differential equation alone."""
        far = 16 / self.kappa
        root = self.lower_root(lam0=lam0)
        u = self.jet(lam0=lam0, wave=root, start=self.a - far, x0=x0)
        v = self.jet(lam0=np.conj(lam0), wave=np.conj(root), start=self.a + far, x0=x0)
        q1 = self.coefficients(x0=x0)[0]
        form = u[2] * np.conj(v[0]) - u[1] * np.conj(v[1]) + u[0] * np.conj(v[2]) + q1 * u[0] * np.conj(v[0])
        return complex(1j * u[0] * np.conj(v[0]) / form)


def part_d() -> list[Soliton]:
    print("\n== D: G_H(x, x, lambda) from the Weyl solutions against the formula")
    cases = [Soliton(kappa=1.0, k_c=1 / np.sqrt(3), p_0=0.0, a=0.3), Soliton(kappa=0.7, k_c=0.9, p_0=0.3, a=-0.2)]
    for sol in cases:
        worst = 0.0
        for lam0 in (2 + 1j, -3 + 0.5j, 0.4 + 2j, sol.lam_b + 0.3j):
            for shift in (0.5, -1.2, 0.0):
                exact = sol.formula(lam0=lam0, x0=sol.a + shift)
                worst = max(worst, abs(sol.green(lam0=lam0, x0=sol.a + shift) - exact) / abs(exact))
        band = f"multiplicity three for |lambda + p_inf| < {2 * (sol.c / 3) ** 1.5:.4f}" if sol.c > 0 else "multiplicity one everywhere"
        print(f"   kappa = {sol.kappa}, k_c = {sol.k_c:.4f}, p_0 = {sol.p_0}: c = {sol.c:+.4f}, p_inf = {sol.p_inf:+.4f} ({band}),"
              f" lambda_b = {sol.lam_b:+.6f}; 12 values of (lambda, x), largest relative difference {worst:.1e}")
        assert worst < 1e-8, worst
    return cases


def part_e(cases: list[Soliton]) -> None:
    print("\n== E: xi = (1/pi) arg G_H(x, x, lambda + i0) near the eigenvalue, from the formula")
    for sol in cases:
        values = []
        for offset in (-1e-2, -1e-4, -1e-6, 1e-6, 1e-4, 1e-2):
            g = sol.formula(lam0=sol.lam_b + offset + 1e-13j, x0=sol.a + 0.4)
            values.append(float(np.angle(g) / np.pi))
        print(f"   kappa = {sol.kappa}: xi at lambda_b + (-1e-2, -1e-4, -1e-6, 1e-6, 1e-4, 1e-2): "
              + ", ".join(f"{v:.6f}" for v in values))
        assert values[2] < 1e-4 and values[3] > 1 - 1e-4 and all(0 <= v <= 1 for v in values)
        roots = np.roots([1, 0, -sol.c, -sol.p_inf - sol.lam_b])
        assert np.sum(np.abs(roots.imag) > 1e-9) == 2, "lambda_b lies in the spectrum of multiplicity one"


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_e(cases=part_d())
    print("\nALL PASS")

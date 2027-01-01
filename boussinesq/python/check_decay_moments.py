"""Proposition IV.3.3 (prop:moments): zero energy for coefficients with moments instead of exponential decay.

A. Exact (sympy): at lam = 0 the jets v = (u, u', u'' + q_1 u / 2) satisfy v' = (E + Q) v.
   With V = (v_1, x v_2, x^2 v_3) and tau = log abs(x), dV/dtau = (A_0 + R) V with A_0 = [[0,1,0],[0,1,1],[0,0,2]] and
   R = [[0,0,0],[-x^2 q_1/2,0,0],[-i x^3 p,-x^2 q_1/2,0]],
   so int abs(R) dtau = int (abs(x) abs(q_1)/2 + x^2 abs(p) + ...) dx/abs(x)
   is finite under the moment condition; A_0 has the eigenvalues 0, 1, 2 with eigenvectors (1,0,0), (1,1,0), (1,2,2),
   whose first components are 1 (so the three Levinson solutions are abs(x)^j (1 + o(1)), j = 0, 1, 2).
B. Numerical, q_1 = 2/(1+x^2)^2, p = x/(1+x^2)^(5/2) + 0.5/(1+(x-1)^2)^2 (algebraic decay x^-4, not exponential):
   the smallest eigenvalue of the Gram matrix int_{1 <= abs(x) <= L} u_i conj(u_j) dx of a basis of solutions of H u = 0
   grows linearly in L on each half-line, so no solution is square integrable at either end (0 is not an eigenvalue).
C. Sharpness of the weights: for p = b/x^3 (q_1 = 0) on x <= -1, u = abs(x)^s solves H u = 0 exactly when
   s(s-1)(s-2) = -i b, and for b = 10 one root has Re s < -1/2: a solution square integrable at -infinity,
   while int x^2 abs(p) diverges only logarithmically.
   Separately check a smooth integrable whole-line coefficient with a zero eigenvalue when the moment diverges.
D. Continuity of n = 3 zeta^2 D at zeta = 0 for the example of B:
   n(0) = B_0(psi_0, chi_0) from the zero-energy solutions with jets tending to e_1 at -infinity and +infinity
   (extrapolated in the starting point L), and n(zeta) at zeta = zeta_+(lam), lam = +-10^-k,
   tends to n(0) != 0; so D has no zeros near 0 and Z is finite.
Traps: starting the Volterra solutions at a finite L leaves an error of the order of the tail int_L^inf (1+y)^2 abs(Q),
here 1/L; extrapolate in 1/L.
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

EM = np.array([[0, 1, 0], [0, 0, 1], [0, 0, 0]], dtype=complex)
XM = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0]], dtype=complex)
YM = np.array([[0, 0, 0], [0, 0, 0], [1j, 0, 0]], dtype=complex)


def q1f(x):
    return 2 / (1 + x**2) ** 2


def pf(x):
    return x / (1 + x**2) ** 2.5 + 0.5 / (1 + (x - 1) ** 2) ** 2


def part_a():
    x = sp.symbols("x", negative=True)
    q1, p = sp.Function("q1")(x), sp.Function("p")(x)
    v1, v2, v3 = (sp.Function(f"v{i}")(x) for i in (1, 2, 3))
    # v' = (E + Q) v at lam = 0, Q = -q1/2 X - p Y
    dv = {sp.Derivative(v1, x): v2, sp.Derivative(v2, x): v3 - q1 * v1 / 2,
          sp.Derivative(v3, x): -q1 * v2 / 2 - sp.I * p * v1}
    big_v = [v1, x * v2, x**2 * v3]
    a0 = sp.Matrix([[0, 1, 0], [0, 1, 1], [0, 0, 2]])
    r = sp.Matrix([[0, 0, 0], [-x**2 * q1 / 2, 0, 0], [-sp.I * x**3 * p, -x**2 * q1 / 2, 0]])
    lhs = sp.Matrix([x * sp.diff(c, x).subs(dv) for c in big_v])
    rhs = (a0 + r) * sp.Matrix(big_v)
    assert sp.simplify(lhs - rhs) == sp.zeros(3, 1)
    for mu, vec in ((0, (1, 0, 0)), (1, (1, 1, 0)), (2, (1, 2, 2))):
        assert (a0 - mu * sp.eye(3)) * sp.Matrix(vec) == sp.zeros(3, 1)
    print("A tau = log abs(x): x dV/dx = (A_0 + R) V exactly; A_0 eigenvalues 0, 1, 2, eigenvectors with first component 1   ok")


def zero_energy_basis(xs):
    """Values u(x) at the points xs (sorted away from 0) for the three solutions with jets e_1, e_2, e_3 at x = 0."""
    def rhs(x, v):
        return (EM - 0.5 * q1f(x) * XM - pf(x) * YM) @ v
    out = []
    for j in range(3):
        v0 = np.zeros(3, complex)
        v0[j] = 1
        sol = solve_ivp(rhs, (0.0, xs[-1]), v0, t_eval=xs, rtol=1e-11, atol=1e-13, method="DOP853")
        out.append(sol.y[0])
    return np.array(out)


def part_b():
    for side in (-1, 1):
        rates = []
        for big_l in (100.0, 400.0, 1600.0):
            xs = side * np.linspace(1.0, big_l, int(40 * big_l))
            u = zero_energy_basis(xs)
            dx = abs(xs[1] - xs[0])
            gram = (u * dx) @ u.conj().T
            rates.append(np.linalg.eigvalsh(gram)[0] / big_l)
        print(f"B side {'-' if side < 0 else '+'}: lambda_min(Gram on 1 <= abs(x) <= L)/L at L = 100, 400, 1600: "
              f"{np.round(rates, 5)}")
        assert min(rates) > 1e-3 and abs(rates[2] - rates[1]) < 0.2 * rates[2]
    print("   no solution of H u = 0 is square integrable at either end: 0 is not an eigenvalue   ok")


def part_c():
    s, b = sp.symbols("s b")
    t = sp.symbols("t", positive=True)  # t = -x = abs(x)
    u = t**s
    # L_3 u + i p u with x = -t: d/dx = -d/dt, q_1 = 0, p = b/x^3 = -b/t^3
    expr = sp.simplify((-sp.diff(u, t, 3) + sp.I * (-b / t**3) * u) / t ** (s - 3))
    indicial = sp.expand(expr)
    print(f"C indicial polynomial for u = abs(x)^s, p = b/x^3 on x < 0: {indicial} = 0")
    roots = np.roots([complex(c) for c in sp.Poly(indicial.subs(b, 10), s).all_coeffs()])
    print(f"   b = 10: roots {np.round(roots, 4)}")
    assert min(roots.real) < -0.5
    # exactness for the root with the smallest real part
    s0 = roots[np.argmin(roots.real)]
    val = complex(expr.subs({b: 10, s: s0}))
    assert abs(val) < 1e-9
    print(f"   s = {s0:.4f}: abs(x)^s is square integrable at -infinity; int x^2 abs(p) dx diverges like log   ok")


def zero_eigenvalue():
    # IV.3.1(ii) excludes zero from the determinant criterion. With p=0,
    # u=1/(1+x^2) is in H^3, while |x|*abs(q1) has a logarithmically divergent tail.
    x = sp.Symbol("x", real=True)
    u = 1/(1+x**2)
    q1 = 4*(1-2*x**2)/(1+x**2)**2
    assert sp.cancel(u.diff(x, 3) + q1*u.diff(x) + q1.diff(x)*u/2) == 0
    assert sp.limit(x**2*q1, x, sp.oo) == -8
    assert sp.integrate(u**2, (x, -sp.oo, sp.oo)) == sp.pi/2
    print("C: smooth L1 coefficients with a whole-line zero eigenvalue verified exactly")


def jet_at_zero(zeta, lam, theta, start):
    def rhs(x, w):
        return (EM - lam * YM - 0.5 * q1f(x) * XM - pf(x) * YM - theta * np.eye(3)) @ w
    w0 = np.array([1, theta, theta**2], dtype=complex)
    return solve_ivp(rhs, (start, 0.0), w0, rtol=1e-11, atol=1e-13, method="DOP853").y[:, -1]


def n_of(zeta, big_l):
    lam = 1j * zeta**3
    wpsi = jet_at_zero(zeta, lam, zeta, -big_l)
    wchi = jet_at_zero(np.conj(zeta), np.conj(lam), -np.conj(zeta), big_l)
    return complex(wpsi[2] * np.conj(wchi[0]) - wpsi[1] * np.conj(wchi[1]) + wpsi[0] * np.conj(wchi[2]))


def n_extrap(zeta):
    a, b = n_of(zeta, 1000.0), n_of(zeta, 2000.0)
    return 2 * b - a  # error O(1/L)


def zeta_plus(lam):
    z = -1j * lam
    return abs(z) ** (1 / 3) * np.exp(1j * np.angle(z) / 3)


def part_d():
    n0 = n_extrap(0.0)
    print(f"D n(0) = B_0(psi_0, chi_0) = {n0:.6f} (extrapolated in 1/L from L = 1000, 2000)")
    assert abs(n0) > 0.1
    errs = []
    for k in (2, 4, 6):
        for sgn in (1, -1):
            z = zeta_plus(sgn * 10.0**-k)
            errs.append((k, sgn, abs(n_extrap(z) - n0)))
    for k, sgn, e in errs:
        print(f"   lam = {'+' if sgn > 0 else '-'}1e-{k}: abs(zeta) = {10 ** (-k / 3):.4f}, abs(n(zeta) - n(0)) = {e:.2e}")
    by_k = {k: max(e for kk, _, e in errs if kk == k) for k in (2, 4, 6)}
    assert by_k[6] < by_k[4] < by_k[2] and by_k[6] < 0.05 * abs(n0)
    print("   n is continuous at zeta = 0 with n(0) != 0, so D has no zeros near 0 and Z is finite   ok")


def main():
    part_a()
    part_b()
    part_c()
    zero_eigenvalue()
    part_d()
    print("ALL PASS")


if __name__ == "__main__":
    main()

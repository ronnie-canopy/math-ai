"""Singular multiplicity at most k in order 2k+1, sharpness by symmetric powers, and the sharp
constant 16 in the two-spectra corollary of #119 (notes/sym-power.md).

(a) Kernel formula. For H = i d^n (n = 2k+1) and z = E + iy, the anchor jet matrix of Im R,
    K_ab = (1/2 pi) int (i xi)^a conj((i xi)^b) y / ((sigma(xi) - E)^2 + y^2) d xi, sigma = (-1)^((n+1)/2) xi^n,
    equals Herm((1 - P) B^{-1}) - B^{-1}/2 = -Herm(P B^{-1}) + B^{-1}/2, where P projects onto the
    jets of N_+(z) along those of N_-(z) and B is the Lagrange form of VII Lemma 2.1(ii).
    Tested for n = 3 (Part I's formula) and n = 5 by quadrature.
(b) The rank structure: on the orthogonal complement of range(1 - P) (dim p_-), and of range(P)
    (dim p_+), K equals -B^{-1}/2, resp. +B^{-1}/2, so at most min(p_+, p_-) = k eigenvalues of K
    exceed ||B^{-1}||/2. Tested at heights y -> 0 near the free spectrum.
(c) Symmetric powers. L_1 = d, L_{j+1} = d L_j + j(N - j + 1) Q L_{j-1} gives L_{N+1} = Sym^N(d^2 + Q).
    For N = 2k (k = 1, 2, 3): L_{N+1} kills y^{N-j} z^j when y'' = -Q y, z'' = -Q z (exact, symbolic in a
    generic Q), has no d^N term and is formally skew (L^t = -L), so i L_{N+1} is of the form in VII.
(d) Example Q = 2 sech^2 x - 1: y = sech x, z = sech x (x/2 + sinh 2x / 4), W(y, z) = 1. The products
    y^{2k-j} z^j with j < k are in L^2 (exactly k of them), so 0 is an eigenvalue of i Sym^{2k} of
    multiplicity k; j = k is bounded and not L^2.
(e) Sharp 16. At E = 0, p = 0 the solution with jet e_3 is y^2/... with y'' + (q_1/4) y = 0, y(0) = 0,
    so m_13(0) = 0 iff the Dirichlet problem has a solution. Concentrating q_1 at the midpoint gives
    L int q_1 -> 16 from above (Lyapunov); the cubic monodromy confirms m_13 = m_23 = 0.
(f) Wigner-von Neumann type example through the symmetric square: psi = sin x / (1 + g^2), g = 2x - sin 2x,
    Q = -psi''/psi = 1 + 8 sin(2x)/x + O(x^-2); u = psi^2 is an L^2 solution at E = 0 for q_1 = 4Q, p = 0, so the
    o(log R) hypothesis of notes/ergodic-reading.md section 5 cannot be relaxed to O(log R).
"""

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

ok = True


def report(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (" " + info if info else ""))


# ---------- (a), (b): kernel formula for free i d^n ----------
def Bmat(n):
    B = np.zeros((n, n))
    for a in range(n):
        b = n - 1 - a
        B[b, a] = (-1) ** b
    return B


def formula_K(n, z):
    # solutions e^{mu x} of i u^(n) = z u: mu^n = -i z
    mus = np.roots([1] + [0] * (n - 1) + [1j * z])
    jets = np.array([[m**a for m in mus] for a in range(n)])
    plus = [i for i, m in enumerate(mus) if m.real < 0]   # decay at +infinity: N_+
    minus = [i for i, m in enumerate(mus) if m.real > 0]  # decay at -infinity: N_-
    W = jets[:, plus + minus]
    Pr = np.zeros((n, n))
    Pr[: len(plus), : len(plus)] = np.eye(len(plus))
    P = W @ Pr @ np.linalg.inv(W)
    Bi = np.linalg.inv(Bmat(n))
    X = (np.eye(n) - P) @ Bi
    K1 = (X + X.conj().T) / 2 - Bi / 2
    Y = P @ Bi
    K2 = -(Y + Y.conj().T) / 2 + Bi / 2
    return K1, K2, P, len(plus), len(minus)


def fourier_K(n, E, y):
    K = np.zeros((n, n), dtype=complex)
    sign = (-1)**((n+1)//2)
    xi0 = sign*np.sign(E) * abs(E) ** (1 / n)  # sigma(xi0) = E
    for a in range(n):
        for b in range(n):
            def f(xi, part, a=a, b=b):
                v = (1j * xi) ** a * np.conj((1j * xi) ** b) * y / ((sign*xi**n - E) ** 2 + y**2) / (2 * np.pi)
                return v.real if part == 0 else v.imag
            pts = [xi0 - 1, xi0, xi0 + 1]
            re = sum(quad(f, lo, hi, args=(0,), limit=400, epsabs=1e-13, epsrel=1e-13,
                          points=[xi0] if lo < xi0 < hi else None)[0]
                     for lo, hi in [(-np.inf, pts[0]), (pts[0], pts[2]), (pts[2], np.inf)])
            im = sum(quad(f, lo, hi, args=(1,), limit=400, epsabs=1e-13, epsrel=1e-13,
                          points=[xi0] if lo < xi0 < hi else None)[0]
                     for lo, hi in [(-np.inf, pts[0]), (pts[0], pts[2]), (pts[2], np.inf)])
            K[a, b] = re + 1j * im
    return K


for n, (E, y) in [(3, (0.7, 0.9)), (5, (0.7, 0.9)), (5, (-1.3, 0.4))]:
    K1, K2, P, dp, dm = formula_K(n, E + 1j * y)
    KF = fourier_K(n, E, y)
    err = np.abs(K1 - KF).max()
    report(f"(a) n={n} kernel formula vs Fourier at z={E}+{y}i", err < 1e-10, f"err={err:.1e}")
    report(f"(a) n={n} the two forms agree", np.abs(K1 - K2).max() < 1e-10)
    report(f"(a) n={n} dims N_+={dp}, N_-={dm}", {dp, dm} == {n // 2, n // 2 + 1})

for n in (3, 5, 7):
    k = n // 2
    Bi = np.linalg.inv(Bmat(n))
    worst = 0
    for E in (0.5, -2.0):
        for y in (1e-1, 1e-3, 1e-6):
            K1, _, P, dp, dm = formula_K(n, E + 1j * y)
            # complement of range(1-P): orthonormal basis of its orthogonal complement
            U, s, Vh = np.linalg.svd(np.eye(n) - P)
            Q1 = U[:, (s > 1e-9).sum():]
            Q2 = np.linalg.svd(P)[0][:, (np.linalg.svd(P)[1] > 1e-9).sum():]
            worst = max(worst, np.abs(Q1.conj().T @ (K1 + Bi / 2) @ Q1).max(),
                        np.abs(Q2.conj().T @ (K1 - Bi / 2) @ Q2).max())
            ev = np.linalg.eigvalsh(K1)
            big = (ev > np.abs(np.linalg.eigvalsh(Bi)).max() / 2 + 1e-9).sum()
            if big > k:
                worst = 1
    report(f"(b) n={n} compressions exact, at most k={k} large eigenvalues", worst < 1e-8)

# ---------- (c): symmetric powers ----------
x = sp.symbols("x")
Q = sp.Function("Q")(x)
f = sp.Function("f")(x)


def apply_ops(ops, g):
    # ops: list of coefficient lists c_0..c_d meaning sum c_i d^i
    return sum(c * sp.diff(g, x, i) for i, c in enumerate(ops))


def compose_d(ops):
    # d o L
    d = len(ops)
    new = [0] * (d + 1)
    for i, c in enumerate(ops):
        new[i] += sp.diff(c, x)
        new[i + 1] += c
    return new


def sym_power(N):
    L_prev, L = [sp.Integer(1)], [sp.Integer(0), sp.Integer(1)]
    for j in range(1, N + 1):
        dl = compose_d(L)
        lp = [j * (N - j + 1) * Q * c for c in L_prev] + [0] * (len(dl) - len(L_prev))
        L_prev, L = L, [sp.expand(a + b) for a, b in zip(dl, lp)]
    return L


Y, Y1, Z, Z1 = sp.symbols("Y Y1 Z Z1")
qs = sp.symbols("q0:12")


def D(expr):
    # derivative on polynomials in Y, Y1, Z, Z1, q_i with y'' = -Q y, z'' = -Q z
    r = sp.diff(expr, Y) * Y1 + sp.diff(expr, Y1) * (-qs[0] * Y) + sp.diff(expr, Z) * Z1 + sp.diff(expr, Z1) * (
        -qs[0] * Z)
    for i in range(11):
        r += sp.diff(expr, qs[i]) * qs[i + 1]
    return sp.expand(r)


def to_q(expr):
    return expr.subs({sp.diff(Q, x, i): qs[i] for i in range(11, 0, -1)}).subs(Q, qs[0])


for k in (1, 2, 3):
    N = 2 * k
    L = sym_power(N)
    Lq = [sp.expand(to_q(c)) for c in L]
    report(f"(c) Sym^{N}: order {N + 1}, monic, no d^{N} term", Lq[-1] == 1 and sp.simplify(Lq[-2]) == 0)
    allzero = True
    for j in range(N + 1):
        phi = Y ** (N - j) * Z**j
        derivs = [phi]
        for _ in range(N + 1):
            derivs.append(D(derivs[-1]))
        val = sp.expand(sum(c * d for c, d in zip(Lq, derivs)))
        allzero &= val == 0
    report(f"(c) Sym^{N} kills y^(N-j) z^j, j=0..{N}", allzero)
    # formal skewness: L^t g = sum (-1)^i (c_i g)^(i); check L^t + L = 0 on a generic f
    Lf = apply_ops(L, f)
    Ltf = sum((-1) ** i * sp.diff(c * f, x, i) for i, c in enumerate(L))
    report(f"(c) Sym^{N} formally skew", sp.simplify(sp.expand(Lf + Ltf)) == 0)

# ---------- (d): explicit bound state ----------
xs = sp.symbols("x", real=True)
Qe = 2 * sp.sech(xs) ** 2 - 1
ye = sp.sech(xs)
ze = sp.sech(xs) * (xs / 2 + sp.sinh(2 * xs) / 4)
report("(d) y, z solve y'' + Q y = 0", sp.simplify(sp.diff(ye, xs, 2) + Qe * ye) == 0
       and sp.simplify((sp.diff(ze, xs, 2) + Qe * ze).rewrite(sp.exp)) == 0)
report("(d) Wronskian 1", sp.simplify((ye * sp.diff(ze, xs) - sp.diff(ye, xs) * ze).rewrite(sp.exp)) == 1)
for k in (1, 2, 3):
    N = 2 * k
    L = sym_power(N)
    Qx = Qe.subs(xs, x)
    Le = [sp.lambdify(x, sp.sympify(c).subs(Q, Qx).doit()) for c in L]
    nl2 = 0
    for j in range(N + 1):
        phi = ye ** (N - j) * ze**j
        g = sp.lambdify(xs, phi)
        tail = [abs(g(t)) for t in (10.0, 20.0)]
        if tail[1] < 1e-3 * tail[0]:
            nl2 += 1
        # kernel at sample points
        dphi = [sp.lambdify(xs, sp.diff(phi, xs, i)) for i in range(N + 2)]
        res = max(abs(sum(Le[i](t) * dphi[i](t) for i in range(N + 2)))
                  / max(abs(Le[i](t) * dphi[i](t)) for i in range(N + 2))
                  for t in (-1.3, 0.2, 2.1))
        if res > 1e-10:
            report(f"(d) k={k} j={j} relative kernel residual", False, f"{res:.1e}")
    report(f"(d) k={k}: exactly {k} of the {N + 1} kernel products decay (L^2)", nl2 == k, f"found {nl2}")


# ---------- (e): sharp 16 ----------
def dirichlet_endpoint(c, eps):
    # y'' + (c phi_eps) y = 0 on [0,1], phi_eps a bump of integral 1 at 1/2
    def phi(t):
        s = (t - 0.5) / eps
        return np.where(abs(s) < 1, (1 - s**2) ** 2 * 15 / 16 / eps, 0.0)

    sol = solve_ivp(lambda t, u: [u[1], -c * phi(t) * u[0]], [0, 1], [0, 1], rtol=1e-11, atol=1e-13, max_step=eps / 20)
    return sol.y[0, -1], phi


vals = []
for eps in (0.2, 0.05, 0.0125):
    c = brentq(lambda c, eps=eps: dirichlet_endpoint(c, eps)[0], 1.0, 10.0)
    vals.append(4 * c)  # q_1 = 4 c phi, L = 1, so L int q_1 = 4c
report("(e) L int q_1 at the first Dirichlet zero decreases to 16", vals[0] > vals[1] > vals[2] > 16 and vals[2] < 16.2,
       "values " + ", ".join(f"{v:.4f}" for v in vals))
report("(e) constant q_1: 4 pi^2", abs(4 * brentq(lambda c: np.sin(np.sqrt(c)), 5, 15) - 4 * np.pi**2) < 1e-9)

# cubic monodromy at E = 0, p = 0 for the eps = 0.05 profile: m_13 = m_23 = 0
eps = 0.05
c = brentq(lambda c: dirichlet_endpoint(c, eps)[0], 1.0, 10.0)
_, phi = dirichlet_endpoint(c, eps)
h = 1e-6


def rhs(t, u):
    q1 = 4 * c * phi(t)
    dq1 = 4 * c * (phi(t + h) - phi(t - h)) / (2 * h)
    return [u[1], u[2], -q1 * u[1] - dq1 / 2 * u[0]]


sol = solve_ivp(rhs, [0, 1], [0, 0, 1], rtol=1e-11, atol=1e-13, max_step=eps / 40)
report("(e) cubic: jet e_3 returns with u(1) = u'(1) = 0", abs(sol.y[0, -1]) < 1e-6 and abs(sol.y[1, -1]) < 1e-5,
       f"u(1)={sol.y[0, -1]:.1e}, u'(1)={sol.y[1, -1]:.1e}")

# ---------- (f): Wigner-von Neumann through the symmetric square ----------
# psi = sin x / (1 + g^2), g = 2x - sin 2x, Q = -psi''/psi is smooth with Q = 1 + 8 sin(2x)/x + O(x^-2).
# u = psi^2 solves u''' + 4Q u' + 2Q' u = 0, i.e. H u = 0 for q_1 = 4Q, p = 0, on the background
# q_1 = 4 at E = 0 (modes 0, +-2: three propagating, diagonalizable), with int_1^R |delta q_1| ~ (64/pi) log R.
gx = 2 * x - sp.sin(2 * x)
psi = sp.sin(x) / (1 + gx**2)
Qw = sp.simplify(-sp.diff(psi, x, 2) / psi)
_, den = sp.fraction(sp.together(Qw))
denr = sp.lambdify(x, den / (1 + gx**2) ** 2)
report("(f) Q smooth: its denominator is (1+g^2)^2 >= 1",
       max(abs(denr(t) - 1) for t in (0.0, np.pi, 2.3, 7.7, 31.4)) < 1e-9)
u = psi**2
cubf = sp.lambdify(x, sp.diff(u, x, 3) + 4 * Qw * sp.diff(u, x) + 2 * sp.diff(Qw, x) * u)
uf = sp.lambdify(x, u)
res = max(abs(cubf(t)) for t in (0.3, 1.7, 5.2, 11.9))
report("(f) u = psi^2 solves the cubic with q_1 = 4Q at E = 0", res < 1e-10, f"res={res:.1e}")
qf = sp.lambdify(x, (Qw - 1) * x)
lead = max(abs(qf(t) - 8 * np.sin(2 * t)) for t in (400.3, 800.7, 1600.1))
report("(f) Q - 1 = 8 sin(2x)/x + O(x^-2)", lead < 0.2, f"max |x(Q-1) - 8 sin 2x| = {lead:.3f}")
l2 = quad(lambda t: uf(t) ** 2, 0, 200, limit=2000)[0] + quad(lambda t: uf(t) ** 2, 200, np.inf, limit=200)[0]
report("(f) u in L^2 (u ~ sin^2 x / (16 x^4))", np.isfinite(l2) and abs(uf(300.5)) <= 1 / (16 * 300**4))
# Split at all cusps of |sin(2t)| to avoid roundoff warnings.
zeros = np.arange(1, int(2000 / np.pi) + 1) * np.pi / 2
mean_abs = quad(lambda t: abs(8 * np.sin(2 * t)) / t, 1, 1e3, points=zeros, limit=5000)[0] / np.log(1e3)
report("(f) int_1^R |delta q_1| ~ (64/pi) log R, not o(log R)", abs(4 * mean_abs - 64 / np.pi) < 1.5,
       f"4*mean = {4 * mean_abs:.2f}, 64/pi = {64 / np.pi:.2f}")

if not ok:
    raise SystemExit("SOME FAIL")
print("ALL PASS")

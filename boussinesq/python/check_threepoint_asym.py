"""Check of Theorem II.5.3 and Proposition II.5.4: large three-point eigenvalues, simplicity, product formulas,
small coefficients.

For smooth 1-periodic q_1, p let D(lam, x) = m_12 (M^2)_13 - m_13 (M^2)_12 be the characteristic function of the
three-point problem u(x) = u(x+1) = u(x+2) = 0 (Lemma II.5.1). With nu = 2 pi / sqrt 3, N = nu n, the theorem says:
for |n| >= n_0 there is exactly one zero mu_n(x) of D(., x) near i N^3, it is simple, and
    mu_n = i zeta_n^3 + O(n^-K) for every K,  where  zeta - sum_{j = 1 mod 3} B_j zeta^-j + sum_{j = 2 mod 3} B_j
    zeta^-j = N,
B_j = <b_j> the averages over a period of the coefficients of the Riccati series chi = zeta + sum b_j zeta^-j of
Theorem II.5.2. So mu_n(x) - mu_n(y) = O(n^-K): the expansion does not depend on x. Explicitly
    mu_n = i N^3 - i <q_1> N - <p> + (<q_1 p> - <q_1><p>)/(3 N^2)
           - i (<q_1>^3/27 + <q_1^3>/27 - <q_1'^2>/36 + (<p^2> - <p>^2)/3) N^-3 + O(N^-4),
with no term in N^-1. The two zeros of the discriminant E_M near i N^3 are within O(n^-K) of mu_n; and
    D(lam, x) = lim_m prod_{|mu_j| < R_m} (mu_j - lam) / prod_{n=1}^m N^6,   D_0(lam) = prod_{n >= 1} (1 + lam^2 / N^6),
    E_M(lam) = 27 lim_m prod_{|eps_l| < R_m} (eps_l - lam) / prod_{n=1}^m N^12   (part (v)).

A. Exact (sympy): b_1, ..., b_5 from the Riccati recursion;
   b_4 + i p q_1/9 and b_5 - (p^2/9 + q_1^3/81 - q_1'^2/108) are x-derivatives of explicit differential polynomials (so
   B_4, B_5 are as stated); the inversion of the equation for zeta gives the coefficients of z_n = -i mu_n to N^-4, and
   the coefficient of N^-1 is identically zero.
B. Constant coefficients, 50 digits (mpmath): there the eigenvalues solve k_a - k_b = 2 pi i n exactly for two roots of
   k^3 + c k + q_0 = z; the series to N^-4 against these roots for n = 10, 40, -40, 160 (error times N^5 bounded). The
   coefficient of 1/N is zero; the term 4 p_0^2/(3 nu n) of (1.13) of Badanin and Korotyaev (arXiv:1903.07411,
   Theorem 1.1, their p = q_1/2, p_0 its mean) would be c^2/(3 N) here, and is printed for comparison.
   Also the free product: D_0 = prod_{i<j} sinh(s_ij)/s_ij, s_ij = (w^j - w^i) zeta / 2, equals prod (1 + lam^2/N^6)
   (exact identity of the factors, and numerically against Vand(e^{w^k zeta}) / (zeta^3 Vand(w^k))).
C. Numerical, three examples (two with q_0 = i p, p real, as in Theorem II.5.2, and one with q_0 real, the setting of
   Badanin and Korotyaev), several x, n = +-1, ..., +-14 (|mu| up to 1.5e5): each mu_n is found by a stable method (the
   plane {u(x) = 0} carried forward to x+1 and the plane {u(x+2) = 0} carried backward to x+1, renormalized by
   Gram-Schmidt every 1/10; mu_n is a zero of the first entry of their intersection line; 2D Newton), started at the
   free value. Tests: n = +-1 against the zeros of D from M^2 found in check_dirichlet_trace.py; R_{|n|-1} < |mu_n| <
   R_{|n|} (two zeros per annulus, so these are all of them by Theorem II.5.2(ii)); the error of the explicit series
   (to N^-4) and of i zeta_n^3 from B_1, ..., B_12 (computed on a grid by the recursion and FFT derivatives); the
   x-independence |mu_n(x) - mu_n(y)|; at lam = mu_n the two multipliers of equal size nearly coincide.
E. The zeros of E_M (x-independent): in each U_n, 0 < |n| <= 14,
   from the contour moments (on |zeta - t_n| = 1/2, spectral derivative) of h = (r_2 - r_3)^2/(r_2 r_3) for the two
   multipliers of equal size; r_2 + r_3 = tr A - 1/tau and r_2 r_3 = tau,
   with A = M^-1 (n > 0) or M (n < 0) and tau the dominant eigenvalue of the other, which is stable at large
   |lam|. Two zeros per U_n; their mean against mu_n; their splitting is below the noise floor (about 1e-6 in zeta, the
   square root of the error of h). The six zeros in |lam| < R_1 from the moments of log(E_M/E_0) and Newton's method
   (the four near +-i t_1^3 against the pairs from h). Then E_M = 27 lim prod (eps - lam)/prod t_n^12 at five lam, and
   E_0 = 27 lam^2 D_0^2.
D. The product formula at five lam with |lam| <= 60, where D from the monodromy over [x, x+2] is accurate: the
   product over |n| <= 14 of the computed mu_n, then the series for 14 < |n| <= 2e5, then the remainder
   -2 <q_1> / (nu^2 2e5) of the logarithm.
F. Proposition II.5.4 (q_1 = h Q, p = h P, first order in h). Exact (sympy):
   the first-order expansion of the three-point determinant in the free eigenbasis,
   rho (rho - rho_1)^2 (D23 + D33 - D22 - D32), and the third column 1/(3 k_j^2) of
   U^-1. Numerical: Q = cos 6 pi x + 3/10, P = (5/2) sin(6 pi x + 1) + 2/5 (an ellipse, not a segment), n = +-3,
   eight x, h = 0.2 and 0.05: mu_n(x) against (i) and the zeros of E_M against (ii);
   the errors fall by about 16 (order h^2). Fixed coefficients and large n (outside the proposition):
   q_1 with Fourier coefficients 2^-|k| (k != 0), p = 0, n = 2..9:
   the distance of the two zeros of E_M near mu_n divided by (2/sqrt 3) t_n |q_1^(n)| tends to 1, and divided by
   the distance from (1.15) of Badanin and Korotyaev (arXiv:1112.4973v1) it tends to 1/sqrt 3: their statement has lost
   the factor 1/sqrt 3 that the last lines of their proof of Theorem 1.1(iii) contain.

Run from python: python check_threepoint_asym.py   (about 60 s on 7 cores)
"""

import itertools
import math
from functools import cache

import julia_transfer as jt
import mpmath as mp
import numpy as np
import sympy as sp
from parallel import pmap
from scipy.integrate import solve_ivp

X = sp.Symbol("x")
TWO_PI = 2 * math.pi
NU = TWO_PI / math.sqrt(3)
EXAMPLES = {  # (q_1, p); q_0 = i p
    1: (2 * sp.cos(2 * sp.pi * X), sp.Rational(3, 2) * sp.sin(2 * sp.pi * X) + sp.Rational(7, 10)),
    2: (3 + 4 * sp.cos(2 * sp.pi * X) + sp.sin(4 * sp.pi * X),
        2 * sp.cos(2 * sp.pi * X) - sp.sin(4 * sp.pi * X) + sp.Rational(1, 2)),
    # q_0 = 0.6 sin + 0.4 cos 4 pi x + 0.3, real (Badanin-Korotyaev: p = 1 + cos, q = q_0)
    3: (2 + 2 * sp.cos(2 * sp.pi * X),
        -sp.I * (sp.Rational(3, 5) * sp.sin(2 * sp.pi * X) + sp.Rational(2, 5) * sp.cos(4 * sp.pi * X)
                 + sp.Rational(3, 10))),
}
CONFIGS = ((1, 0.3), (1, 0.71), (2, 0.15), (2, 0.55), (3, 0.2), (3, 0.6))
NS = [s * k for k in range(1, 15) for s in (1, -1)]
KNOWN = {(1, 0.3, 1): -0.13431 + 46.14709j, (1, 0.3, -1): 0.14564 - 48.10082j}  # check_dirichlet_trace.py, part F
_FUN: dict = {}


def radius(m: int) -> float:
    return NU**3 * (m + 0.5) ** 3


# ---------------------------------------------------------------- A: exact

def riccati_b(top: int) -> dict[int, sp.Expr]:
    """b_k of chi = zeta + sum b_k zeta^-k solving chi'' + 3 chi chi' + chi^3 + q chi + q'/2 + i p = zeta^3."""
    q, p, t, u = sp.Function("q")(X), sp.Function("p")(X), sp.Symbol("t"), sp.Symbol("u")
    b: dict[int, sp.Expr] = {}
    for k in range(1, top + 1):
        chi = 1 / t + sum(v * t**j for j, v in b.items()) + u * t**k
        res = sp.diff(chi, X, 2) + 3 * chi * sp.diff(chi, X) + chi**3 + q * chi + sp.diff(
            q, X) / 2 + sp.I * p - 1 / t**3
        c = sp.expand(sp.series(sp.expand(res), t, 0, k - 1).removeO().coeff(t, k - 2))
        b[k] = sp.expand(sp.solve(c, u)[0])
    return b


def z_series() -> dict[int, sp.Expr]:
    """Coefficients of z_n = zeta_n^3 in powers of N, by inverting the equation for zeta formally."""
    n_, t = sp.symbols("N t")
    bb = sp.symbols("B1:9")
    kk = 7
    al = sp.symbols(f"a1:{kk + 1}")
    zeta = n_ + sum(al[k - 1] * n_ ** (-k) for k in range(1, kk + 1))
    g = zeta - n_
    for j in range(1, 8):
        g += (-1 if j % 3 == 1 else 1 if j % 3 == 2 else 0) * bb[j - 1] * zeta ** (-j)
    ser = sp.series(g.subs(n_, 1 / t), t, 0, kk + 1).removeO()
    sol: dict = {}
    for k in range(1, kk + 1):
        sol[al[k - 1]] = sp.expand(sp.solve(sp.expand(ser.coeff(t, k)).subs(sol), al[k - 1])[0])
    z = sp.expand(sp.series((zeta**3).subs(sol).subs(n_, 1 / t), t, 0, 5).removeO())
    return {k: sp.factor(z.coeff(t, k)) for k in range(-3, 5)}  # key k: coefficient of N^(-k)


def part_a() -> None:
    b = riccati_b(5)
    q, p = sp.Function("q")(X), sp.Function("p")(X)
    assert sp.expand(b[1] + q / 3) == 0 and sp.expand(b[2] - sp.diff(q, X) / 6 + sp.I * p / 3) == 0
    d4 = -q**2 / 36 - 2 * sp.I * sp.diff(p, X) / 9
    assert sp.expand(b[4] + sp.I * p * q / 9 - sp.diff(d4, X)) == 0
    d5 = sp.I * p * q / 9 + 5 * q * sp.diff(q, X) / 54 + sp.I * sp.diff(p, X, 2) / 9 + sp.diff(q, X, 3) / 54
    assert sp.expand(b[5] - (p**2 / 9 + q**3 / 81 - sp.diff(q, X) ** 2 / 108) - sp.diff(d5, X)) == 0
    z = z_series()
    b1, b2, b4, b5 = sp.symbols("B1 B2 B4 B5")
    assert z[-3] == 1 and z[-2] == 0 and z[-1] == 3 * b1 and z[0] == -3 * b2 and z[1] == 0
    assert sp.expand(z[2] - 3 * (b1 * b2 + b4)) == 0 and sp.expand(z[3] - (b1**3 - 3 * b2**2 - 3 * b5)) == 0
    assert sp.expand(z[4] + 9 * b1 * (b1 * b2 + b4)) == 0
    # with B_1 = -<q_1>/3, B_2 = -i<p>/3, B_4 = -i<q_1 p>/9, B_5 = <p^2>/9 + <q_1^3>/81 - <q_1'^2>/108:
    mq, mp_, mqp, mp2, mq3, mqx2 = sp.symbols("mq mp mqp mp2 mq3 mqx2")
    sub = {b1: -mq / 3, b2: -sp.I * mp_ / 3, b4: -sp.I * mqp / 9, b5: mp2 / 9 + mq3 / 81 - mqx2 / 108}
    mu2 = sp.expand(sp.I * z[2].subs(sub))
    mu3 = sp.expand(sp.I * z[3].subs(sub))
    assert sp.expand(mu2 - (mqp - mq * mp_) / 3) == 0
    assert sp.expand(mu3 + sp.I * (mq**3 / 27 + mq3 / 27 - mqx2 / 36 + (mp2 - mp_**2) / 3)) == 0
    print("   A. b_1..b_5; b_4 + i p q_1/9 and b_5 - (p^2/9 + q_1^3/81 - q_1'^2/108) are exact derivatives; z_n = N^3 + 3B_1 N"
          " - 3B_2 + 3(B_1B_2 + B_4)N^-2 + (B_1^3 - 3B_2^2 - 3B_5)N^-3 - 9B_1(B_1B_2 + B_4)N^-4, no N^-1 term (exact): pass")


# ---------------------------------------------------------------- B: constant coefficients, free product

def part_b() -> None:
    mp.mp.dps = 50
    nu = 2 * mp.pi / mp.sqrt(3)
    w = mp.e ** (2j * mp.pi / 3)
    for c, q0 in ((mp.mpf(2), mp.mpf(0)), (mp.mpf(3), mp.mpf("0.7")), (mp.mpf(-1), mp.mpc(0, "1.3"))):
        # constant coefficients: chi is the root k(zeta) of k^3 + c k + q0 = zeta^3, so B_j = b_j are its coefficients
        def root(z, k0, c=c, q0=q0):
            k = k0
            for _ in range(200):
                k = k - (k**3 + c * k + q0 - z) / (3 * k**2 + c)
            return k
        bj = {1: -c / 3, 2: -q0 / 3, 4: -c * q0 / 9, 5: -q0**2 / 9 + c**3 / 81}  # B_4 = -i<q_1 p>/9 with i p = q0
        worst = 0
        for n in (10, 40, -40, 160):
            nn = nu * n

            def f(z, n=n):
                zz = mp.cbrt(z) if mp.re(z) > 0 else -mp.cbrt(-z)
                return root(z, w * zz) - root(z, w**2 * zz) - 2j * mp.pi * n
            z = mp.findroot(f, mp.mpc(nn**3 - c * nn + q0))
            b1, b2, b4, b5 = bj[1], bj[2], bj[4], bj[5]
            ser = (nn**3 + 3 * b1 * nn - 3 * b2 + 3 * (b1 * b2 + b4) / nn**2 + (b1**3 - 3 * b2**2 - 3 * b5) / nn**3
                   - 9 * b1 * (b1 * b2 + b4) / nn**4)
            worst = max(worst, float(abs(z - ser) * abs(nn) ** 5))
            if n == 40:
                lead = (z - (nn**3 - c * nn + q0)) * nn
                print(f"   B. c = {mp.nstr(c, 3)}, q_0 = {mp.nstr(q0, 3)}, n = 40: (z_n - N^3 + cN - q_0) N = {mp.nstr(lead, 6)}"
                      f" (Badanin-Korotyaev (1.13) would give c^2/3 = {mp.nstr(c**2 / 3, 6)})")
        print(f"      |z_n - series to N^-4| N^5 <= {worst:.3g} for n = 10, 40, -40, 160")
        assert worst < 50
    # free product: prod_k (1 - w^k s) = 1 - s^3, so prod over pairs of (1 + s_ij^2/(pi n)^2) = 1 + lam^2/N^6
    s, wq = sp.symbols("s w")
    assert sp.expand(sp.rem(sp.expand((1 - s) * (1 - wq * s) * (1 - wq**2 * s)), wq**2 + wq + 1, wq) - (1 - s**3)) == 0
    for lam in (7.0, 30j, -25 + 40j):
        zeta = complex(-1j * lam) ** (1 / 3)
        om = [np.exp(2j * math.pi * k / 3) for k in range(3)]
        e = [np.exp(o * zeta) for o in om]
        vd = (e[1] - e[0]) * (e[2] - e[0]) * (e[2] - e[1]) / (zeta**3 * (om[1] - om[0]) * (om[2] - om[0])
                                                              * (om[2] - om[1]))
        nn = NU * np.arange(1, 200001)
        prod = np.exp(np.sum(np.log1p(lam**2 / nn**6)))
        assert abs(vd / prod - 1) < 1e-12, (lam, vd, prod)
    print("      D_0 = prod (1 + lam^2/N^6) = Vand(e^{w^k zeta})/(zeta^3 Vand(w^k)) at three lam (1e-12): pass")


# ---------------------------------------------------------------- C: numerical eigenvalues

def funs(ex: int):
    if ex not in _FUN:
        q1, p = EXAMPLES[ex]
        _FUN[ex] = (sp.lambdify(X, q1, "math"), sp.lambdify(X, sp.diff(q1, X), "math"),
                    sp.lambdify(X, sp.I * p, "cmath"))
    return _FUN[ex]


def averages(ex: int, kmax: int = 12, m: int = 256) -> dict[int, complex]:
    """B_j = <b_j>, j <= kmax, by the Riccati recursion on a grid with FFT derivatives (the examples are trig
    polynomials)."""
    q1, p = EXAMPLES[ex]
    xs = np.arange(m) / m
    q = np.array([complex(sp.N(q1.subs(X, v))) for v in xs])
    q0 = np.array([complex(sp.N((sp.diff(q1, X) / 2 + sp.I * p).subs(X, v))) for v in xs])
    kf = 2j * math.pi * np.fft.fftfreq(m, 1 / m)

    def d(f):
        return np.fft.ifft(kf * np.fft.fft(f))

    b = {0: np.zeros(m, complex), -1: np.zeros(m, complex)}

    def coef(series_terms, k):  # coefficient of t^k in a product of series given as dicts
        return series_terms.get(k, np.zeros(m, complex))

    for k in range(1, kmax + 1):
        s = {j: b[j] for j in range(1, k)}
        s2: dict = {}
        for i, u in s.items():
            for j, v in s.items():
                s2[i + j] = s2.get(i + j, 0) + u * v
        s3: dict = {}
        for i, u in s2.items():
            for j, v in s.items():
                s3[i + j] = s3.get(i + j, 0) + u * v
        ssd: dict = {}
        for i, u in s.items():
            for j, v in s.items():
                ssd[i + j] = ssd.get(i + j, 0) + u * d(v)
        rhs = (d(d(b[k - 2])) + 3 * d(b[k - 1]) + 3 * coef(ssd, k - 2) + 3 * coef(s2, k - 1) + coef(s3, k - 2)
               + q * b[k - 2]
               + (q if k == 1 else 0) + (q0 if k == 2 else 0))
        b[k] = -rhs / 3
    return {k: complex(np.mean(b[k])) for k in range(1, kmax + 1)}


def zeta_n(n: int, bb: dict[int, complex]) -> complex:
    nn = NU * n
    z = complex(nn)
    for _ in range(50):
        g = z - nn + sum((-1 if j % 3 == 1 else 1 if j % 3 == 2 else 0) * v * z ** (-j) for j, v in bb.items())
        dg = 1 + sum((-1 if j % 3 == 1 else 1 if j % 3 == 2 else 0) * v * (-j) * z ** (-j - 1) for j, v in bb.items())
        z -= g / dg
    return z


def mu_series(n: int, bb: dict[int, complex]) -> complex:
    nn = NU * n
    b1, b2, b4, b5 = bb[1], bb[2], bb[4], bb[5]
    z = (nn**3 + 3 * b1 * nn - 3 * b2 + 3 * (b1 * b2 + b4) / nn**2 + (b1**3 - 3 * b2**2 - 3 * b5) / nn**3
         - 9 * b1 * (b1 * b2 + b4) / nn**4)
    return 1j * z


def _gs(f: np.ndarray) -> np.ndarray:
    a = f[:, 0] / np.linalg.norm(f[:, 0])
    c = f[:, 1] - np.vdot(a, f[:, 1]) * a
    return np.column_stack([a, c / np.linalg.norm(c)])


@cache
def equation(fns) -> jt.Trig:
    """The equation for the Julia backend. The key is the functions, since part F changes the examples."""
    fq1, fq1x, fq0 = fns
    return jt.periodic_fit(lambda s: (-0.5 * fq1x(s) - fq0(s), -fq1(s), 0.0))


def _plane(lam: complex, x0: float, x1: float, ex: int, nsub: int = 10) -> np.ndarray:
    fq1, fq1x, fq0 = funs(ex)
    z = -1j * lam

    def rhs(s, y):
        m = y.reshape(3, 2)
        return np.vstack([m[1], m[2], (z - 0.5 * fq1x(s) - fq0(s)) * m[0] - fq1(s) * m[1]]).ravel()

    f = np.array([[0, 0], [1, 0], [0, 1]], dtype=complex)
    xs = np.linspace(x0, x1, nsub + 1)
    if jt.ENABLED:
        for a, c in itertools.pairwise(xs):
            f = _gs(jt.step(equation(funs(ex)), lam, f, a, c, rtol=1e-13))
        return f
    for a, c in itertools.pairwise(xs):
        f = _gs(solve_ivp(rhs, (a, c), f.ravel(), method="DOP853", rtol=1e-13, atol=1e-16).y[:, -1].reshape(3, 2))
    return f


def three_point_f(lam: complex, x: float, ex: int) -> complex:
    f1, f2 = _plane(lam, x, x + 1, ex), _plane(lam, x + 2, x + 1, ex)
    d = np.cross(np.cross(f1[:, 0], f1[:, 1]), np.cross(f2[:, 0], f2[:, 1]))
    return d[0] / np.linalg.norm(d)


def transfer(lam: complex, x0: float, x1: float, ex: int) -> np.ndarray:
    if jt.ENABLED:
        return jt.step(equation(funs(ex)), lam, np.eye(3), x0, x1, rtol=1e-13)
    fq1, fq1x, fq0 = funs(ex)
    z = -1j * lam

    def rhs(s, y):
        m = y.reshape(3, 3)
        return np.vstack([m[1], m[2], (z - 0.5 * fq1x(s) - fq0(s)) * m[0] - fq1(s) * m[1]]).ravel()

    return solve_ivp(rhs, (x0, x1), np.eye(3, dtype=complex).ravel(), method="DOP853", rtol=1e-13,
                     atol=1e-16).y[:, -1].reshape(3, 3)


def job(item) -> np.ndarray:
    ex, x, n = item
    nn = NU * n
    lam = 1j * nn**3
    for _ in range(40):
        v = three_point_f(lam, x, ex)
        h = 1e-7 * max(1.0, abs(lam)) ** (2 / 3)
        jac = np.zeros((2, 2))
        for k, dl in enumerate((h, 1j * h)):
            dv = (three_point_f(lam + dl, x, ex) - v) / h
            jac[:, k] = [dv.real, dv.imag]
        st = np.linalg.solve(jac, [-v.real, -v.imag])
        lam += st[0] + 1j * st[1]
        if abs(st[0] + 1j * st[1]) < 1e-14 * max(1.0, abs(lam)):
            break
    # the two multipliers of equal size at lam: largest eigenvalues of M (n < 0) or of M^-1 (n > 0, backward)
    m = transfer(lam, x, x + 1, ex) if n < 0 else transfer(lam, x, x - 1, ex)
    ev = sorted(np.linalg.eigvals(m), key=abs)
    gap = abs(ev[2] / ev[1] - 1)
    return np.array([lam.real, lam.imag, gap, abs(three_point_f(lam, x, ex))])


def part_c(bbs: dict[int, dict[int, complex]]) -> dict:
    items = [(ex, x, n) for ex, x in CONFIGS for n in NS]
    res = pmap(job, items)
    mus = {it: complex(r[0], r[1]) for it, r in zip(items, res)}
    gaps = {it: r[2] for it, r in zip(items, res)}
    for (ex, x, n), v in KNOWN.items():
        assert abs(mus[(ex, x, n)] - v) < 2e-5, (n, mus[(ex, x, n)])
    for it, mu in mus.items():
        n = abs(it[2])
        assert radius(n - 1) < abs(mu) < radius(n), (it, mu)
    print("   C. n = +-1 agree with the zeros of D from M^2 (check_dirichlet_trace.py) to 1e-5 (their printed digits);"
          " every mu_n lies in R_{|n|-1} < |lam| < R_{|n|}: pass")
    print("      ex  x     |n|:   |mu - series to N^-4|  |mu - i zeta_n^3 (B_1..B_12)|  |mu_n(x) - mu_n(x')|  |rho/rho' - 1| at mu_n")
    for ex, x in CONFIGS:
        bb = bbs[ex]
        other = next(c for c in CONFIGS if c[0] == ex and c[1] != x)[1]
        for n in (2, 5, 9, 14):
            row = []
            for s in (1, -1):
                mu = mus[(ex, x, s * n)]
                row.append((abs(mu - mu_series(s * n, bb)), abs(mu - 1j * zeta_n(s * n, bb) ** 3),
                            abs(mu - mus[(ex, other, s * n)]), gaps[(ex, x, s * n)]))
            e1, e2, e3, e4 = (max(r[k] for r in row) for k in range(4))
            print(f"      {ex}  {x:<5} {n:>3}:   {e1:10.3e}              {e2:10.3e}                    {e3:10.3e}           {e4:9.2e}")
            if n == 14:
                nn = NU * n
                assert e1 * nn**5 < 500 and e2 / nn**3 < 2e-13 and e3 / nn**3 < 1e-12 and e4 < 1e-10, (
                    ex, x, e1, e2, e3, e4)
    return mus


# ---------------------------------------------------------------- D: product formula

def d_direct(lam: complex, x: float, ex: int) -> complex:
    m1 = transfer(lam, x, x + 1, ex)
    m2 = transfer(lam, x + 1, x + 2, ex) @ m1
    return m1[0, 1] * m2[0, 2] - m1[0, 2] * m2[0, 1]


def part_d(mus: dict, bbs: dict) -> None:
    worst = 0.0
    for ex, x in ((1, 0.3), (2, 0.15), (3, 0.6)):
        bb = bbs[ex]
        nmax, ntail = 14, 200000
        ns = np.arange(nmax + 1, ntail + 1)
        for lam in (7.0, 25j, -30 + 10j, 55 - 3j, -12 - 40j):
            lg = sum(np.log((mus[(ex, x, n)] - lam) * (mus[(ex, x, -n)] - lam) / (NU * n) ** 6)
                     for n in range(1, nmax + 1))
            mp_ = np.array([mu_series(int(n), bb) for n in ns[:2000]])
            mm_ = np.array([mu_series(-int(n), bb) for n in ns[:2000]])
            lg += np.sum(np.log((mp_ - lam) * (mm_ - lam) / (NU * ns[:2000]) ** 6))
            nn = NU * ns[2000:].astype(float)  # far tail: the series to N^0 is enough there
            a = (-bb[2] * 3 * 1j)  # the constant term of mu_n: -<p> = 3 i B_2
            up = 1j * (nn**3 + 3 * bb[1] * nn) + a - lam
            dn = -1j * (nn**3 + 3 * bb[1] * nn) + a - lam
            lg += np.sum(np.log(up * dn / nn**6))
            lg += 2 * 3 * bb[1] / (NU**2 * ntail)  # remainder of -2<q_1>/N^2 = 6 B_1 / N^2 beyond ntail
            prod = np.exp(lg)
            direct = d_direct(lam, x, ex)
            worst = max(worst, abs(prod / direct - 1))
    print(f"   D. D(lam, x) = lim prod (mu_j - lam)/prod N^6 at five lam, three examples: max relative difference {worst:.2e}")
    assert worst < 1e-7


# ---------------------------------------------------------------- E: zeros of E_M and its product formula

def e_direct(lam: complex, ex: int, x: float = 0.0) -> complex:
    """E_M = discriminant of rho^3 - t rho^2 + s rho - 1, t = tr M, s = tr M^-1 (backward); accurate for small |lam|."""
    t, s = np.trace(transfer(lam, x, x + 1, ex)), np.trace(transfer(lam, x, x - 1, ex))
    return t * t * s * s - 4 * s**3 - 4 * t**3 + 18 * t * s - 27


def pair_h(lam: complex, ex: int, n: int) -> complex:
    """h = (r_2 - r_3)^2 / (r_2 r_3) for the two multipliers of equal size near i t_n^3, computed stably:
    A = M^-1 (n > 0) or M (n < 0) has the pair as its two large eigenvalues, tau = the dominant eigenvalue of the other
    matrix = the product of the pair, and the pair sums to tr A - 1/tau."""
    m, mi = transfer(lam, 0.0, 1.0, ex), transfer(lam, 0.0, -1.0, ex)
    a, b = (mi, m) if n > 0 else (m, mi)
    tau = max(np.linalg.eigvals(b), key=abs)
    return ((np.trace(a) - 1 / tau) ** 2 - 4 * tau) / tau


KE, RE = 32, 0.5  # points on the circle |zeta - t_n| = RE


def job_h(item) -> np.ndarray:
    ex, n, k = item
    zeta = NU * n + RE * np.exp(2j * math.pi * k / KE)
    v = pair_h(1j * zeta**3, ex, n)
    return np.array([v.real, v.imag])


def pair_moments(hv: np.ndarray, n: int) -> tuple[int, list[complex]]:
    """Winding of h on the circle and the power sums sum zeta_k^p, p = 1..6,
    of its zeros inside (spectral derivative)."""
    th = 2 * math.pi * np.arange(KE) / KE
    ang = np.unwrap(np.angle(hv))
    wind = round((ang[-1] - ang[0] + (np.angle(hv[0]) - ang[-1] + math.pi) % (2 * math.pi) - math.pi) / (2 * math.pi))
    big_l = np.log(np.abs(hv)) + 1j * ang - 1j * wind * th
    dl = np.fft.ifft(1j * np.fft.fftfreq(KE, 1 / KE) * np.fft.fft(big_l))
    zeta = NU * n + RE * np.exp(1j * th)
    return wind, [np.mean(zeta**p * (wind + dl / 1j)) for p in range(1, 7)]


def job_e(item) -> np.ndarray:
    ex, lam = item
    v = e_direct(lam, ex)
    return np.array([v.real, v.imag])


def low_zeros(ex: int, npts: int = 256) -> list[complex]:
    """The six zeros of E_M in |lam| < R_1, from the moments of log(E_M / E_0) on |lam| = R_1 and Newton's method."""
    r = radius(1)
    th = 2 * math.pi * np.arange(npts) / npts
    lam = r * np.exp(1j * th)
    vals = np.array(pmap(job_e, [(ex, v) for v in lam]))
    e = vals[:, 0] + 1j * vals[:, 1]
    e0 = np.array([27 * v**2 * free_d(v) ** 2 for v in lam])
    ang = np.unwrap(np.angle(e / e0))
    assert abs(ang[-1] - ang[0]) < 1.0  # winding 0: as many zeros as E_0, which has six in the disc
    lg = np.log(np.abs(e / e0)) + 1j * ang
    a = NU**3
    zeros0 = [0, 0, 1j * a, 1j * a, -1j * a, -1j * a]
    s = [sum(z0**k for z0 in zeros0) - k * r**k * np.mean(np.exp(1j * k * th) * lg) for k in range(1, 7)]
    el = [1.0 + 0j]
    for k in range(1, 7):
        el.append(sum((-1) ** (i - 1) * el[k - i] * s[i - 1] for i in range(1, k + 1)) / k)
    roots = list(np.roots([(-1) ** k * el[k] for k in range(7)]))
    out = []
    for z in roots:
        for _ in range(30):
            h = 1e-6 * max(1.0, abs(z))
            dz = e_direct(z, ex) / ((e_direct(z + h, ex) - e_direct(z - h, ex)) / (2 * h))
            z -= dz
            if abs(dz) < 1e-12 * max(1.0, abs(z)):
                break
        out.append(z)
    return out


def free_d(lam: complex) -> complex:
    if abs(lam) < 1e-12:
        return 1.0
    zeta = (-1j * lam) ** (1 / 3)
    om = [np.exp(2j * math.pi * k / 3) for k in range(3)]
    rho = [np.exp(zeta * o) for o in om]
    return ((rho[1] - rho[0]) * (rho[2] - rho[0]) * (rho[2] - rho[1])) / (zeta**3 * (om[1] - om[0]) * (om[2] - om[0])
                                                                          * (om[2] - om[1]))


def part_e(mus: dict, bbs: dict) -> None:
    exs = (1, 2, 3)
    nlist = [s * k for k in range(1, 15) for s in (1, -1)]
    items = [(ex, n, k) for ex in exs for n in nlist for k in range(KE)]
    res = pmap(job_h, items)
    hvals = {}
    for (ex, n, k), r in zip(items, res):
        hvals.setdefault((ex, n), np.zeros(KE, complex))[k] = complex(r[0], r[1])
    print("   E. zeros of E_M in U_n from h = (r_2 - r_3)^2/(r_2 r_3) (two per U_n):")
    print("      ex  |n|:  |mean of the pair - mu_n(x)|  half-splitting of the pair in zeta (noise floor about 1e-6)")
    sym = {}  # (ex, n) -> (sum, product) of the pair in lam
    for ex in exs:
        x = next(c[1] for c in CONFIGS if c[0] == ex)
        for n in nlist:
            wind, mom = pair_moments(hvals[(ex, n)], n)
            assert wind == 2, (ex, n, wind)
            s1 = 1j * mom[2]  # lam = i zeta^3: sum of the pair = i sum zeta^3
            s2 = -mom[5]  # sum lam^2 = - sum zeta^6
            sym[(ex, n)] = (s1, (s1 * s1 - s2) / 2)
        for k in (1, 2, 5, 9, 14):
            row = []
            for n in (k, -k):
                s1, pr = sym[(ex, n)]
                half = np.sqrt(complex(s1 * s1 / 4 - pr))
                row.append((abs(s1 / 2 - mus[(ex, x, n)]), abs(half) / (3 * (NU * k) ** 2)))
            e1, e2 = max(r[0] for r in row), max(r[1] for r in row)
            print(f"      {ex}  {k:>3}:  {e1:10.3e}                    {e2:10.3e}")
            if k == 14:
                assert e1 / (NU * k) ** 3 < 1e-12 and e2 < 1e-5, (ex, k, e1, e2)
    # the six zeros in |lam| < R_1, and the product formula
    worst = 0.0
    for ex in exs:
        bb = bbs[ex]
        low = low_zeros(ex)
        near0 = sorted(low, key=abs)[:2]
        dev = 0.0
        for n in (1, -1):  # the other four are the pairs of U_{+-1}
            pair = sorted(low, key=lambda v: abs(v - 1j * (NU * n) ** 3))[:2]
            s1, pr = sym[(ex, n)]
            dev = max(dev, abs(sum(pair) - s1) / abs(s1), abs(pair[0] * pair[1] - pr) / abs(pr))
            assert dev < 1e-3, (ex, n, pair, s1)
        if ex == 1:
            print(f"      example 1: the two zeros of E_M near 0: {np.round(near0, 6).tolist()}")
        print(f"      example {ex}: the four other zeros in |lam| < R_1 (Newton on E_M) against the pairs from h in U_(+-1):"
              f" relative difference of sum and product {dev:.0e}")
        ntail = 200000
        ns = np.arange(15, ntail + 1)
        for lam in (7.0, 25j, -30 + 10j, 55 - 3j, -12 - 40j):
            lg = np.log(27 * np.prod([z - lam for z in low]) / (NU**12) + 0j)
            for n in nlist[2:]:
                s1, pr = sym[(ex, n)]
                lg += np.log((lam * lam - s1 * lam + pr) / (NU * abs(n)) ** 6)
            mp_ = np.array([mu_series(int(n), bb) for n in ns[:2000]])
            mm_ = np.array([mu_series(-int(n), bb) for n in ns[:2000]])
            lg += 2 * np.sum(np.log((mp_ - lam) * (mm_ - lam) / (NU * ns[:2000]) ** 6))
            nn = NU * ns[2000:].astype(float)
            a = -bb[2] * 3 * 1j
            up = 1j * (nn**3 + 3 * bb[1] * nn) + a - lam
            dn = -1j * (nn**3 + 3 * bb[1] * nn) + a - lam
            lg += 2 * np.sum(np.log(up * dn / nn**6))
            lg += 4 * 3 * bb[1] / (NU**2 * ntail)
            worst = max(worst, abs(np.exp(lg) / e_direct(lam, ex) - 1))
    free = max(abs(27 * lam**2 * free_d(lam) ** 2
                   / (27 * lam**2 * np.prod([(1 + lam**2 / (NU * k) ** 6) ** 2 for k in range(1, 200001)])) - 1)
               for lam in (7.0, 25j, -30 + 10j))
    print(f"      E_M(lam) = 27 lim prod_(|eps| < R_m) (eps - lam) / prod t_n^12 at five lam, three examples: max relative"
          f" difference {worst:.2e}; free: E_0 = 27 lam^2 D_0^2 = 27 lam^2 prod (1 + lam^2/t_n^6)^2 to {free:.0e}")
    assert worst < 1e-7 and free < 1e-9


# ---------------------------------------------------------------- F: small coefficients, the ellipse and its foci

def part_f_exact() -> None:
    """The first-order three-point determinant in the free eigenbasis: the separated mode drops out."""
    p1, p, e = sp.symbols("p1 p e")
    dl = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"d{i + 1}{j + 1}"))
    pm = sp.diag(p1, p, p)
    u = sp.Matrix([[1, 1, 1]])
    one = sp.eye(3)
    m = pm * (one + e * dl)
    rows = sp.Matrix.vstack(u, u * m, u * m * m)
    det1 = sp.expand(rows.det()).coeff(e, 1)
    y = dl[1, 2] + dl[2, 2] - dl[1, 1] - dl[2, 1]
    assert sp.expand(det1 - p * (p - p1) ** 2 * y) == 0
    # the third entry of the dual basis to the jets (1, k_l, k_l^2) is 1 / prod_{m != j}(k_j - k_m) = 1/(3 k_j^2)
    z = sp.Symbol("z")
    ks = [z * sp.exp(2 * sp.pi * sp.I * j / 3) for j in range(3)]
    vinv = sp.Matrix(3, 3, lambda i, j: ks[j] ** i).inv()
    assert all(sp.simplify(vinv[j, 2] - 1 / (3 * ks[j] ** 2)) == 0 for j in range(3))
    print("   F. exact: to first order the three-point determinant in the free eigenbasis at a resonance is"
          " p (p - p_1)^2 (D_23 + D_33 - D_22 - D_32); dual basis entry 1/(3 k_j^2): pass")


def fourier(f: sp.Expr, k: int) -> complex:
    return complex(sp.N(sp.integrate(f * sp.exp(-2 * sp.pi * sp.I * k * X), (X, 0, 1))))


def first_order(qq: sp.Expr, pp: sp.Expr, n: int, x: float) -> tuple[complex, complex, complex]:
    """Proposition II.5.4: mu_n(x) and the two zeros of E_M to first order (coefficients q_1 = qq, p = pp)."""
    t = NU * n
    w = np.exp(2j * math.pi / 3)
    a = t / 2 * fourier(qq, n) - 1j * fourier(pp, n)
    b = t / 2 * fourier(qq, -n) - 1j * fourier(pp, -n)
    c = 1j * t**3 - 1j * t * fourier(qq, 0) - fourier(pp, 0)
    th = 2 * math.pi * n * x
    mu = c + (w * a * np.exp(1j * th) - w * w * b * np.exp(-1j * th)) / math.sqrt(3)
    s = 2j * np.sqrt(a * b) / math.sqrt(3)
    return mu, c + s, c - s


def job_f(item) -> np.ndarray:
    eps, n, x = item
    q0, p0 = SMALL
    e = sp.Rational(str(eps))
    EXAMPLES[98] = (e * q0, e * p0)
    _FUN.pop(98, None)
    r = job((98, x, n))
    return r[:2]


def job_fh(item) -> np.ndarray:
    eps, n, k, which = item
    q0, p0 = SMALL if which == 98 else POISSON
    e = sp.Rational(str(eps))
    EXAMPLES[which] = (e * q0, e * p0)
    _FUN.pop(which, None)
    zeta = NU * n + RE * np.exp(2j * math.pi * k / KE)
    v = pair_h(1j * zeta**3, which, n)
    return np.array([v.real, v.imag])


SMALL = (sp.cos(6 * sp.pi * X) + sp.Rational(3, 10), sp.Rational(5, 2) * sp.sin(6 * sp.pi * X + 1) + sp.Rational(2, 5))
POISSON = (2 * (sp.cos(2 * sp.pi * X) / 2 - sp.Rational(1, 4)) / (sp.Rational(5, 4) - sp.cos(2 * sp.pi * X)),
           sp.Integer(0))


def pair_zeros(hv: np.ndarray, n: int) -> list[complex]:
    _, mom = pair_moments(hv, n)
    half = np.sqrt(complex(mom[1] / 2 - mom[0] ** 2 / 4))
    return [1j * (mom[0] / 2 + half) ** 3, 1j * (mom[0] / 2 - half) ** 3]


def part_f() -> None:
    part_f_exact()
    xs = [k / 12 for k in range(8)]
    errs = {}
    for eps in (0.2, 0.05):
        for n in (3, -3):
            res = pmap(job_f, [(eps, n, x) for x in xs])
            q0, p0 = SMALL
            e = sp.Rational(str(eps))
            e_mu = max(abs(complex(r[0], r[1]) - first_order(e * q0, e * p0, n, x)[0]) for r, x in zip(res, xs))
            hv = np.array(pmap(job_fh, [(eps, n, k, 98) for k in range(KE)]))
            zs = pair_zeros(hv[:, 0] + 1j * hv[:, 1], n)
            _, f1, f2 = first_order(e * q0, e * p0, n, 0.0)
            e_z = min(max(abs(zs[0] - f1), abs(zs[1] - f2)), max(abs(zs[0] - f2), abs(zs[1] - f1)))
            errs[(eps, n)] = (e_mu, e_z, abs(f1 - f2))
    print("      q_1 = eps (cos 6 pi x + 3/10), p = eps (5/2 sin(6 pi x + 1) + 2/5), n = +-3, x = 0, 1/12, ..., 7/12:")
    for (eps, n), (e_mu, e_z, gap) in errs.items():
        print(f"      eps = {eps:<5} n = {n:+d}: |mu_n(x) - first order| <= {e_mu:.2e}; zeros of E_M against the foci {e_z:.2e}"
              f" (distance of the zeros {gap:.3f})")
    for n in (3, -3):
        r_mu = errs[(0.2, n)][0] / errs[(0.05, n)][0]
        r_z = errs[(0.2, n)][1] / errs[(0.05, n)][1]
        print(f"      n = {n:+d}: error ratios for eps 0.2 / 0.05: {r_mu:.1f} and {r_z:.1f} (16 for O(eps^2))")
        assert 10 < r_mu < 25 and 10 < r_z < 25 and errs[(0.05, n)][0] < 1e-3 and errs[(0.05, n)][1] < 1e-3
    # large n, fixed coefficients: q_1 with Fourier coefficients 2^-|k| (k != 0), p = 0
    print("      q_1 with Fourier coefficients 2^-|k|, p = 0: distance of the two zeros of E_M near mu_n^0, against"
          " (2/sqrt3) t_n |q1hat_n| (first order) and 2 t_n |q1hat_n| (Badanin-Korotyaev, arXiv:1112.4973, (1.15)):")
    ns = list(range(2, 10))
    hv = np.array(pmap(job_fh, [(1.0, n, k, 97) for n in ns for k in range(KE)]))
    for i, n in enumerate(ns):
        h = hv[i * KE:(i + 1) * KE]
        zs = pair_zeros(h[:, 0] + 1j * h[:, 1], n)
        t, qn = NU * n, 0.5**n
        d = abs(zs[0] - zs[1])
        r1, r2 = d / (2 / math.sqrt(3) * t * qn), d / (2 * t * qn)
        print(f"        n = {n}: distance {d:.5e}, ratios {r1:.4f} and {r2:.4f}")
        assert 0.97 < r1 < 1.01 and 0.55 < r2 < 0.59


def main() -> None:
    print("Three-point eigenvalues: asymptotics, simplicity, product formula (Theorem II.5.3)")
    part_a()
    part_b()
    bbs = {ex: averages(ex) for ex in EXAMPLES}
    for ex, bb in bbs.items():
        q1, p = EXAMPLES[ex]
        mq = float(sp.integrate(q1, (X, 0, 1)))
        mpv = complex(sp.integrate(p, (X, 0, 1)))
        assert abs(bb[1] + mq / 3) < 1e-12 and abs(bb[2] + 1j * mpv / 3) < 1e-12
    mus = part_c(bbs)
    part_d(mus, bbs)
    part_e(mus, bbs)
    part_f()
    print("ALL PASS")


if __name__ == "__main__":
    main()

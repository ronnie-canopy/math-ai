"""Check of Theorem II.5.3: the large three-point eigenvalues, their simplicity, and the product formula for D.

For smooth 1-periodic q_1, p let D(lam, x) = m_12 (M^2)_13 - m_13 (M^2)_12 be the characteristic function of the
three-point problem u(x) = u(x+1) = u(x+2) = 0 (Lemma II.5.1). With nu = 2 pi / sqrt 3, N = nu n, the theorem says:
for |n| >= n_0 there is exactly one zero mu_n(x) of D(., x) near i N^3, it is simple, and
    mu_n = i zeta_n^3 + O(n^-K) for every K,  where  zeta - sum_{j = 1 mod 3} B_j zeta^-j + sum_{j = 2 mod 3} B_j zeta^-j = N,
B_j = <b_j> the averages over a period of the coefficients of the Riccati series chi = zeta + sum b_j zeta^-j of
Theorem II.5.2. So mu_n(x) - mu_n(y) = O(n^-K): the expansion does not depend on x. Explicitly
    mu_n = i N^3 - i <q_1> N - <p> + (<q_1 p> - <q_1><p>)/(3 N^2)
           - i (<q_1>^3/27 + <q_1^3>/27 - <q_1'^2>/36 + (<p^2> - <p>^2)/3) N^-3 + O(N^-4),
with no term in N^-1. The two zeros of the discriminant E_M near i N^3 are within O(n^-K) of mu_n; and
    D(lam, x) = lim_m prod_{|mu_j| < R_m} (mu_j - lam) / prod_{n=1}^m N^6,   D_0(lam) = prod_{n >= 1} (1 + lam^2 / N^6).

A. Exact (sympy): b_1, ..., b_5 from the Riccati recursion; b_4 + i p q_1/9 and b_5 - (p^2/9 + q_1^3/81 - q_1'^2/108) are
   x-derivatives of explicit differential polynomials (so B_4, B_5 are as stated); the inversion of the equation for zeta
   gives the coefficients of z_n = -i mu_n to N^-4, and the coefficient of N^-1 is identically zero.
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
D. The product formula at five lam with |lam| <= 60, where D from the monodromy over [x, x+2] is accurate: the
   product over |n| <= 14 of the computed mu_n, then the series for 14 < |n| <= 2e5, then the remainder
   -2 <q_1> / (nu^2 2e5) of the logarithm.

Run from spectral/checks: python check_threepoint_asym.py   (about 25 s on 7 cores)
"""

import itertools
import math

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
    2: (3 + 4 * sp.cos(2 * sp.pi * X) + sp.sin(4 * sp.pi * X), 2 * sp.cos(2 * sp.pi * X) - sp.sin(4 * sp.pi * X) + sp.Rational(1, 2)),
    3: (2 + 2 * sp.cos(2 * sp.pi * X),  # q_0 = 0.6 sin + 0.4 cos 4 pi x + 0.3, real (Badanin-Korotyaev: p = 1 + cos, q = q_0)
        -sp.I * (sp.Rational(3, 5) * sp.sin(2 * sp.pi * X) + sp.Rational(2, 5) * sp.cos(4 * sp.pi * X) + sp.Rational(3, 10))),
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
        res = sp.diff(chi, X, 2) + 3 * chi * sp.diff(chi, X) + chi**3 + q * chi + sp.diff(q, X) / 2 + sp.I * p - 1 / t**3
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
        vd = (e[1] - e[0]) * (e[2] - e[0]) * (e[2] - e[1]) / (zeta**3 * (om[1] - om[0]) * (om[2] - om[0]) * (om[2] - om[1]))
        nn = NU * np.arange(1, 200001)
        prod = np.exp(np.sum(np.log1p(lam**2 / nn**6)))
        assert abs(vd / prod - 1) < 1e-12, (lam, vd, prod)
    print("      D_0 = prod (1 + lam^2/N^6) = Vand(e^{w^k zeta})/(zeta^3 Vand(w^k)) at three lam (1e-12): pass")


# ---------------------------------------------------------------- C: numerical eigenvalues

def funs(ex: int):
    if ex not in _FUN:
        q1, p = EXAMPLES[ex]
        _FUN[ex] = (sp.lambdify(X, q1, "math"), sp.lambdify(X, sp.diff(q1, X), "math"), sp.lambdify(X, sp.I * p, "cmath"))
    return _FUN[ex]


def averages(ex: int, kmax: int = 12, m: int = 256) -> dict[int, complex]:
    """B_j = <b_j>, j <= kmax, by the Riccati recursion on a grid with FFT derivatives (the examples are trig polynomials)."""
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
        rhs = (d(d(b[k - 2])) + 3 * d(b[k - 1]) + 3 * coef(ssd, k - 2) + 3 * coef(s2, k - 1) + coef(s3, k - 2) + q * b[k - 2]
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


def _plane(lam: complex, x0: float, x1: float, ex: int, nsub: int = 10) -> np.ndarray:
    fq1, fq1x, fq0 = funs(ex)
    z = -1j * lam

    def rhs(s, y):
        m = y.reshape(3, 2)
        return np.vstack([m[1], m[2], (z - 0.5 * fq1x(s) - fq0(s)) * m[0] - fq1(s) * m[1]]).ravel()

    f = np.array([[0, 0], [1, 0], [0, 1]], dtype=complex)
    xs = np.linspace(x0, x1, nsub + 1)
    for a, c in itertools.pairwise(xs):
        f = _gs(solve_ivp(rhs, (a, c), f.ravel(), method="DOP853", rtol=1e-13, atol=1e-16).y[:, -1].reshape(3, 2))
    return f


def three_point_f(lam: complex, x: float, ex: int) -> complex:
    f1, f2 = _plane(lam, x, x + 1, ex), _plane(lam, x + 2, x + 1, ex)
    d = np.cross(np.cross(f1[:, 0], f1[:, 1]), np.cross(f2[:, 0], f2[:, 1]))
    return d[0] / np.linalg.norm(d)


def transfer(lam: complex, x0: float, x1: float, ex: int) -> np.ndarray:
    fq1, fq1x, fq0 = funs(ex)
    z = -1j * lam

    def rhs(s, y):
        m = y.reshape(3, 3)
        return np.vstack([m[1], m[2], (z - 0.5 * fq1x(s) - fq0(s)) * m[0] - fq1(s) * m[1]]).ravel()

    return solve_ivp(rhs, (x0, x1), np.eye(3, dtype=complex).ravel(), method="DOP853", rtol=1e-13, atol=1e-16).y[:, -1].reshape(3, 3)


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
                assert e1 * nn**5 < 500 and e2 / nn**3 < 2e-13 and e3 / nn**3 < 1e-12 and e4 < 1e-10, (ex, x, e1, e2, e3, e4)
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
            lg = sum(np.log((mus[(ex, x, n)] - lam) * (mus[(ex, x, -n)] - lam) / (NU * n) ** 6) for n in range(1, nmax + 1))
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
    part_d(part_c(bbs), bbs)
    print("ALL PASS")


if __name__ == "__main__":
    main()

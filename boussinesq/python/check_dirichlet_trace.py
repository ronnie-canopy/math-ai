"""Check of Lemma II.5.1 and Theorem II.5.2: three-point eigenvalues and trace formulas, periodic coefficients.

For smooth real 1-periodic q_1, p let M_x(lam) be the monodromy matrix on the jets at x, E_M its discriminant (in the
multiplier), N(lam, x) = det(m_13 M_x + m_12 m_23 - m_13 m_22) as in Proposition II.3.2, and
D(lam, x) = m_12 (M^2)_13 - m_13 (M^2)_12, the characteristic function of the three-point problem
u(x) = u(x+1) = u(x+2) = 0 (Badanin and Korotyaev, arXiv:1903.07411, (1.7); McKean 1981). The theorem says
    N(lam, x) = D(lam, x) conj D(conj lam, x),     D = Vand(rho) psi_1(x) psi_2(x) psi_3(x) / Wr(psi_1, psi_2, psi_3),
and on the circles |lam| = R_m = (2 pi / sqrt 3)^3 (m + 1/2)^3, uniformly in x,
    Phi_D = 27 lam^2 D^2 / E_M = exp(sum_n c_n(x) lam^-n) + O(|lam|^-K-1),   Re c_n = 3 d_{3n},
    E_M has 4m + 2 zeros eps in |lam| < R_m, D(., x) has 2m zeros mu (the set S(x)), N(., x) has 4m (S and conj S),
    sum eps^n - 2 sum_{S(x)} mu^n -> n c_n(x),    sum eps^n - sum nu^n -> 3 n d_{3n}(x),
with d_3 = -(2/3) p, d_6 of Lemma I.4.6, d_9 of Theorem I.4.7, c_1 = -2 p - (i/3) q_1'. By the argument principle and
an integration by parts, sum eps^n - sum nu^n inside the circle is exactly n R^n mean(e^{i n theta} log Phi) with
Phi = 27 lam^2 N / E_M, and likewise for Phi_D; so the tests are R^n mean(e^{i n theta} log Phi) = 3 d_{3n}(x) and
R^n mean(e^{i n theta} log Phi_D) = c_n(x).

A. Exact (sympy): constant coefficients, the special case with a closed form. There M = exp(A) for the companion
   matrix A of k^3 + q_1 k + q_0 - z, the eigenprojections of M are those of A, so N = -E_M / disc_k, and the eps
   that are not nu are the two roots of the discriminant disc_k of the cubic in k. Their power sums are
   3 n d_{3n} for n = 1, 2, 3 (as polynomial identities in q_1, p). Also the formal statement used in the proof: the
   sum over the three sheets of log(G/G_0) = sum_j d_j kappa^-j (kappa = -i zeta) is 3 sum d_{3n} lam^-n.
B. Exact: the polynomial identities of Lemma II.5.1(i) for a generic 3 x 3 matrix: N = -D D' with
   D' = m_13 (M^2)_23 - m_23 (M^2)_13, and, for det M = 1 and K = B M^-1 B^-1 (B of Lemma I.2.2, q_1 a symbol),
   K_21 (K^2)_31 - K_31 (K^2)_21 = -D'.
C. Exact: the formal series. chi = zeta + sum b_k zeta^-k solves the Riccati equation
   chi'' + 3 chi chi' + chi^3 + q_1 chi + q_1'/2 + i p = zeta^3 (jets of q_1, p as symbols); W = det(1; chi_j;
   chi_j^2 + chi_j') over chi_j = chi(w^j zeta); W / W_0 is a series in zeta^-3, and -2 log(W / W_0) gives c_1, c_2, c_3
   with Re c_n = 3 d_{3n} (exact) and c_1 = -2 p - (i/3) q_1'.
D. The separation used in the proof: the free multipliers e^{w^j zeta} have ratios e^w with |w| = sqrt 3 |zeta|,
   which is 2 pi (m + 1/2) on the circles; the minimum of |e^w - 1| there is printed (the proof needs only that it is
   positive).
E. Numerical, two nonconstant periodic pairs, three points x, circles m = 1..6 (R up to 13110): the moments of log Phi
   against 3 d_{3n}(x) and (m <= 3, see below) of log Phi_D against c_n(x), n = 1, 2, 3; max over the circle of
   |log Phi - 3 sum_{n<=3} d_{3n} lam^-n|; winding numbers of Phi, Phi_D and E_M / E_0 (all zero, so the counts are
   4m + 2, 2m and 4m). Trap: S = tr M^-1 and m_13 of M^-1 must come from a backward integration, not from M
   (cancellation of size e^{|zeta|}); see notes/numerical-traps.md. D computed from M^2 has the same trap and is used
   only for m <= 3, where |N - D conj D(conj lam)| / |N| <= 4e-10.
F. At R_1 the six zeros of E_M, the four of N and the two of D are recovered from the moments of log(E/E_0),
   log(N/N_0), log(D/D_0) (D_0^2 = E_0 / (27 lam^2)), polished by Newton's method; the zeros of N are those of D and
   their conjugates; the power sums agree with E.
G. At five lam off the circles: N = D conj D(conj lam), and D = Vand(rho) prod psi_k(x) / det(jets), from an
   eigendecomposition of M.

Run from python: python check_dirichlet_trace.py   (about 1 minute on 7 cores)
"""

import math

import numpy as np
import sympy as sp
from parallel import pmap
from scipy.integrate import solve_ivp

X = sp.Symbol("x")
EXAMPLES = {
    1: (2 * sp.cos(2 * sp.pi * X), sp.Rational(3, 2) * sp.sin(2 * sp.pi * X) + sp.Rational(7, 10)),
    2: (3 + 4 * sp.cos(2 * sp.pi * X) + sp.sin(4 * sp.pi * X),
        2 * sp.cos(2 * sp.pi * X) - sp.sin(4 * sp.pi * X) + sp.Rational(1, 2)),
}
CONFIGS = ((1, 0.3), (1, 0.71), (2, 0.15))
MS = (1, 2, 3, 4, 5, 6)
NPTS = 512
MD = 3  # D from M^2 loses digits beyond R_3 (|N - D D#| / |N| grows to 7e-5 at R_6): moments of Phi_D up to m = 3
_FUN: dict = {}


def radius(m: int) -> float:
    return (2 * math.pi / math.sqrt(3)) ** 3 * (m + 0.5) ** 3


def trace_d(q1: sp.Expr, p: sp.Expr) -> dict[int, sp.Expr]:
    """d_3, d_6, d_9 (Corollary I.4.3(iv), Lemma I.4.6, Theorem I.4.7), as in check_sheets.py."""
    q = [sp.diff(q1, X, k) for k in range(5)]
    pp = [sp.diff(p, X, k) for k in range(7)]
    d6 = (108 * pp[0] ** 2 + 16 * q[0] ** 3 + 60 * q[0] * q[2] + 45 * q[1] ** 2 + 12 * q[4]) / 324
    d9 = -(36 * pp[0] ** 3 + 16 * pp[0] * q[0] ** 3 + 60 * pp[0] * q[0] * q[2] + 45 * pp[0] * q[1] ** 2
           + 12 * pp[0] * q[4] + 80 * pp[1] * q[0] * q[1] + 28 * pp[1] * q[3] + 36 * pp[2] * q[0] ** 2
           + 52 * pp[2] * q[2] + 48 * pp[3] * q[1] + 24 * pp[4] * q[0] + 4 * pp[6]) / 162
    return {1: -sp.Rational(2, 3) * pp[0], 2: d6, 3: d9}


def part_a() -> None:
    q1, p, z, lam = sp.symbols("q1 p z lam")
    d = trace_d(q1 + 0 * X, p + 0 * X)
    k = sp.Symbol("k")
    disc = sp.discriminant(k**3 + q1 * k + sp.I * p - z, k)
    roots = sp.solve(sp.expand(disc.subs(z, -sp.I * lam)), lam)
    assert len(roots) == 2
    for n in (1, 2, 3):
        assert sp.simplify(sum(r**n for r in roots) - 3 * n * d[n]) == 0
    # formal product over the sheets, with generic d_j: log(G_j/G_0j) = sum_j d_j (i t_j)^j, t_j = 1/(w^j zeta)
    t = sp.Symbol("t")
    ds = sp.symbols("d2:10")
    tot = 0
    for j in range(3):
        tj = t * ((-1 - sp.sqrt(3) * sp.I) / 2) ** j  # t = 1/zeta, w^-1 = conj w
        tot += sum(ds[i - 2] * (sp.I * tj) ** i for i in range(2, 10))
    tot = sp.expand(tot)
    poly = sp.Poly(tot, t)
    for (e,), c in poly.terms():
        c = sp.expand(c)
        if e % 3:
            assert c == 0, (e, c)
        else:  # zeta^-3 = i/lam: coefficient of lam^-(e/3) must be 3 d_e
            assert sp.simplify(c * sp.I ** (e // 3) - 3 * ds[e - 2]) == 0
    print("   A. constant coefficients: the two zeros of disc_k have power sums 3 n d_{3n}, n = 1, 2, 3 (exact);"
          " the sum over the three sheets of log(G/G_0) is 3 sum d_{3n} lam^-n (exact): pass")


def part_b() -> None:
    m = sp.Matrix(3, 3, sp.symbols("m11 m12 m13 m21 m22 m23 m31 m32 m33"))
    q = sp.Symbol("q")
    m2 = m * m
    dd = m[0, 1] * m2[0, 2] - m[0, 2] * m2[0, 1]
    dp = m[0, 2] * m2[1, 2] - m[1, 2] * m2[0, 2]
    nn = (m[0, 2] * m + (m[0, 1] * m[1, 2] - m[0, 2] * m[1, 1]) * sp.eye(3)).det()
    assert sp.expand(nn + dd * dp) == 0
    b = sp.Matrix([[q, 0, 1], [0, -1, 0], [1, 0, 0]])
    k = b * m.adjugate() * b.inv()  # = det(M) B M^-1 B^-1
    k2 = k * k
    assert sp.expand(k[1, 0] * k2[2, 0] - k[2, 0] * k2[1, 0] + m.det() * dp) == 0
    print("   B. N = -D D' for every 3 x 3 matrix, and K_21 (K^2)_31 - K_31 (K^2)_21 = -D' for K = B M^-1 B^-1,"
          " det M = 1 (exact): pass")


JQ = sp.symbols("q0:14")  # jets of q_1
JP = sp.symbols("p0:14")  # jets of p


def formal_c() -> dict[int, sp.Expr]:
    """c_1, c_2, c_3: -2 log(W/W_0) = sum c_n lam^-n for the formal Riccati series (t = 1/zeta, t^3 = i/lam)."""
    nj, top, nmax = 14, 13, 10
    w = sp.Symbol("w")  # omega, reduced mod w^2 + w + 1

    def dx(e):
        e = sp.expand(e)
        return sp.expand(sum(sp.diff(e, JQ[i]) * JQ[i + 1] + sp.diff(e, JP[i]) * JP[i + 1] for i in range(nj - 1)))

    def red(e):
        e = sp.expand(e)
        return sp.expand(sp.rem(sp.Poly(e, w), sp.Poly(w**2 + w + 1, w)).as_expr()) if e.has(w) else e

    def mul(a, b, cut):
        out = {}
        for i, u in a.items():
            for j, v in b.items():
                if i + j <= cut:
                    out[i + j] = out.get(i + j, 0) + u * v
        return {i: sp.expand(v) for i, v in out.items()}

    def add(*ss):
        out = {}
        for s_ in ss:
            for i, v in s_.items():
                out[i] = out.get(i, 0) + v
        return {i: sp.expand(v) for i, v in out.items()}

    def dser(a):
        return {i: dx(v) for i, v in a.items()}

    b = {}
    for kk in range(1, top + 1):  # chi = 1/t + sum b_k t^k; b_k from the coefficient of t^(k-2)
        chi = {-1: sp.Integer(1), **b}
        res = add(dser(dser(chi)), {i: 3 * v for i, v in mul(chi, dser(chi), top).items()},
                  mul(mul(chi, chi, top), chi, top), {i: JQ[0] * v for i, v in chi.items()},
                  {0: JQ[1] / 2 + sp.I * JP[0]}, {-3: -1})
        b[kk] = sp.expand(-res.get(kk - 2, 0) / 3)
    assert sp.expand(b[1] + JQ[0] / 3) == 0
    cols = []
    for j in range(3):  # chi_j = chi(w^j zeta) = w^j / t + sum b_k w^(2jk) t^k; rows scaled by t and t^2
        chi = {-1: w**j, **{kk: b[kk] * w ** (2 * j * kk) for kk in range(1, top + 1)}}
        r2 = {i + 1: red(v) for i, v in chi.items() if i + 1 <= nmax}
        r3 = {i + 2: red(v) for i, v in add(mul(chi, chi, nmax - 2), dser(chi)).items() if i + 2 <= nmax}
        cols.append((r2, r3))

    def m(a, b_):
        return {i: red(v) for i, v in mul(a, b_, nmax).items()}

    (a2, a3), (b2, b3), (c2, c3) = cols
    det = add(m(b2, c3), {i: -v for i, v in m(c2, b3).items()}, {i: -v for i, v in m(a2, c3).items()},
              m(c2, a3), m(a2, b3), {i: -v for i, v in m(b2, a3).items()})
    det = {i: red(v) for i, v in det.items()}
    v0 = det[0]
    v0c = red(v0.subs(w, w**2))
    nrm = red(v0 * v0c)
    assert not nrm.has(w)
    r = {i: sp.expand(red(v * v0c) / nrm) for i, v in det.items()}
    assert all(r.get(i, 0) == 0 for i in range(1, nmax + 1) if i % 3)  # a series in zeta^-3
    u = {i: v for i, v in r.items() if i > 0}
    lg, pw = {}, {0: sp.Integer(1)}
    for n in range(1, nmax + 1):
        pw = mul(pw, u, nmax)
        for i, v in pw.items():
            lg[i] = lg.get(i, 0) + sp.Rational((-1) ** (n + 1), n) * v
    return {n: sp.expand(-2 * lg.get(3 * n, 0) * sp.I**n) for n in (1, 2, 3)}


def real_part(e: sp.Expr) -> sp.Expr:
    return sp.expand((e + sp.conjugate(e).subs({sp.conjugate(s_): s_ for s_ in JQ + JP})) / 2)


def part_c() -> dict[int, sp.Expr]:
    c = formal_c()
    q1, p = sp.Function("q1")(X), sp.Function("p")(X)
    sub = {**{JQ[i]: sp.diff(q1, X, i) for i in range(14)}, **{JP[i]: sp.diff(p, X, i) for i in range(14)}}
    d = trace_d(q1, p)
    for n in (1, 2, 3):
        assert sp.expand(real_part(c[n]).subs(sub) - d[n] * 3) == 0
    assert sp.expand(c[1] + 2 * JP[0] + sp.I * JQ[1] / 3) == 0
    im2 = sp.expand((c[2] - real_part(c[2])) / sp.I)
    assert sp.expand(im2 - (3 * JP[0] * JQ[1] + 2 * JP[1] * JQ[0] + 2 * JP[3]) / 9) == 0
    print("   C. formal series: W/W_0 is a series in zeta^-3; Re c_n = 3 d_{3n} for n = 1, 2, 3; c_1 = -2p - (i/3) q_1';"
          " Im c_2 = (3 p q_1' + 2 p' q_1 + 2 p'''')/9 (exact): pass".replace("''''", "'''"))
    return c


def c_values(c: dict[int, sp.Expr], ex: int, x0: float) -> dict[int, complex]:
    q1, p = EXAMPLES[ex]
    sub = {**{JQ[i]: sp.diff(q1, X, i).subs(X, x0) for i in range(14)},
           **{JP[i]: sp.diff(p, X, i).subs(X, x0) for i in range(14)}}
    return {n: complex(sp.N(v.subs(sub), 20)) for n, v in c.items()}


def part_d() -> None:
    worst = []
    for m in range(1, 41):
        r = 2 * math.pi * (m + 0.5)
        th = np.linspace(0, 2 * math.pi, 20001)
        w = r * np.exp(1j * th)
        worst.append(np.abs(np.expm1(w)).min())
    print(f"   D. min |e^w - 1| on |w| = 2 pi (m + 1/2), m = 1..40: {min(worst):.4f} (smallest at m = {int(np.argmin(worst)) + 1});"
          " the multipliers of the free operator are separated on the circles")
    assert min(worst) > 0.9


def _init_funs(ex: int):
    if ex not in _FUN:
        q1, p = EXAMPLES[ex]
        _FUN[ex] = (sp.lambdify(X, q1, "math"), sp.lambdify(X, sp.diff(q1, X), "math"), sp.lambdify(X, p, "math"))
    return _FUN[ex]


def transfer(lam: complex, x0: float, x1: float, ex: int) -> np.ndarray:
    fq1, fq1x, fp = _init_funs(ex)
    z = -1j * lam

    def rhs(x, y):
        m = y.reshape(3, 3)
        top = (z - 0.5 * fq1x(x) - 1j * fp(x)) * m[0] - fq1(x) * m[1]
        return np.vstack([m[1], m[2], top]).ravel()

    sol = solve_ivp(rhs, (x0, x1), np.eye(3, dtype=complex).ravel(), method="DOP853", rtol=1e-13, atol=1e-15)
    return sol.y[:, -1].reshape(3, 3)


def e_n_d(lam: complex, x0: float, ex: int) -> tuple[complex, complex, complex]:
    """E_M(lam), N(lam, x0) and D(lam, x0). S = tr M^-1 and (M^-1)_13 come from a backward integration."""
    m = transfer(lam, x0, x0 + 1, ex)
    mi = transfer(lam, x0, x0 - 1, ex)  # = M_{x0}^{-1} by periodicity
    t, s, a, b = np.trace(m), np.trace(mi), m[0, 2], mi[0, 2]
    e = t * t * s * s - 4 * s**3 - 4 * t**3 + 18 * t * s - 27
    n = b**3 + t * a * b * b + s * a * a * b + a**3
    row2 = m[0] @ m
    d = m[0, 1] * row2[2] - m[0, 2] * row2[1]
    return e, n, d


def free_e(lam: complex) -> complex:
    return free_d(lam) ** 2 * 27 * lam**2


def free_d(lam: complex) -> complex:
    """D of the free operator: Vand(e^{w^k zeta}) / (zeta^3 Vand(1, w, w^2)) (Lemma II.5.1(ii) with psi_k(x) = 1)."""
    zeta = (-1j * lam) ** (1 / 3)
    om = [np.exp(2j * math.pi * k / 3) for k in range(3)]
    rho = [np.exp(zeta * o) for o in om]

    def vand(v):
        return (v[1] - v[0]) * (v[2] - v[0]) * (v[2] - v[1])

    return vand(rho) / (zeta**3 * vand(om))


def job(item) -> np.ndarray:
    ex, x0, r, th = item
    e, n, d = e_n_d(r * np.exp(1j * th), x0, ex)
    return np.array([e.real, e.imag, n.real, n.imag, d.real, d.imag])


def unwrapped_log(v: np.ndarray) -> tuple[np.ndarray, int]:
    ang = np.unwrap(np.angle(v))
    wind = round((ang[-1] + (np.angle(v[0]) - ang[-1] + math.pi) % (2 * math.pi) - math.pi - ang[0]) / (2 * math.pi))
    lg = np.log(np.abs(v)) + 1j * ang
    return lg - 2j * math.pi * round(lg.imag.mean() / (2 * math.pi)), wind


def moments(lg: np.ndarray, r: float, th: np.ndarray) -> list[complex]:
    return [r**k * np.mean(np.exp(1j * k * th) * lg) for k in (1, 2, 3)]


def main() -> None:
    print("Three-point eigenvalues and trace formulas, periodic coefficients (Lemma II.5.1, Theorem II.5.2)")
    part_a()
    part_b()
    c = part_c()
    part_d()
    th = 2 * math.pi * np.arange(NPTS) / NPTS
    conj_idx = (-np.arange(NPTS)) % NPTS  # theta -> -theta
    items = [(ex, x0, radius(m), t) for ex, x0 in CONFIGS for m in MS for t in th]
    out = pmap(job, items).reshape(len(CONFIGS), len(MS), NPTS, 6)
    print("   E. moments R^n mean(e^{in theta} log Phi) against 3 d_{3n}(x), and of log Phi_D against c_n(x) (m <= 3)")
    keep = {}
    for ci, (ex, x0) in enumerate(CONFIGS):
        q1, p = EXAMPLES[ex]
        d = {n: complex(sp.N(3 * v.subs(X, x0), 15)) for n, v in trace_d(q1, p).items()}
        cv = c_values(c, ex, x0)
        print(f"      example {ex}, x = {x0}: 3 d_3 = {d[1].real:.8f}, 3 d_6 = {d[2].real:.6f}, 3 d_9 = {d[3].real:.4f};"
              f" c_1 = {cv[1]:.8f}, c_2 = {cv[2]:.6f}, c_3 = {cv[3]:.4f}")
        errs, errs_d = [], []
        for mi, m in enumerate(MS):
            r = radius(m)
            lam = r * np.exp(1j * th)
            e, n, dd = (out[ci, mi, :, 2 * k] + 1j * out[ci, mi, :, 2 * k + 1] for k in range(3))
            fact = np.abs(n - dd * np.conj(dd[conj_idx])).max() / np.abs(n).max()
            lphi, wphi = unwrapped_log(27 * lam**2 * n / e)
            lphd, wphd = unwrapped_log(27 * lam**2 * dd**2 / e)
            _, wrat = unwrapped_log(e / np.array([free_e(v) for v in lam]))
            mom, momd = moments(lphi, r, th), moments(lphd, r, th)
            asym = np.abs(lphi - sum(d[k] * lam ** -k for k in (1, 2, 3))).max()
            errs.append([abs(mom[k - 1] - d[k]) / max(1.0, abs(d[k])) for k in (1, 2, 3)])
            if m <= MD:
                errs_d.append([abs(momd[k - 1] - cv[k]) / max(1.0, abs(cv[k])) for k in (1, 2, 3)])
            keep[(ci, m)] = (lam, e, n, dd)
            print(f"      m = {m}, R = {r:7.1f}: windings Phi {wphi}, Phi_D {wphd}, E/E_0 {wrat}; |N - D D#|/|N| {fact:.0e};"
                  f" Phi: {mom[0].real:+.8f} ({abs(mom[0].imag):.0e}i), {mom[1].real:+.6f}, {mom[2].real:+.4f};"
                  + (f" Phi_D: {momd[0]:.8f}, {momd[1]:.5f};" if m <= MD else "")
                  + f" max asym {asym:.1e}")
            assert wphi == 0 and wrat == 0 and (wphd == 0 or m > MD)
            assert fact < 1e-9 or m > MD
        errs, errs_d = np.array(errs), np.array(errs_d)
        print(f"      relative errors, Phi, m = 1..6: n=1 {errs[:, 0].round(10).tolist()},"
              f" n=2 {errs[:, 1].round(8).tolist()}, n=3 {errs[:, 2].round(6).tolist()}")
        print(f"      relative errors, Phi_D, m = 1..{MD}: n=1 {errs_d[:, 0].round(10).tolist()},"
              f" n=2 {errs_d[:, 1].round(8).tolist()}, n=3 {errs_d[:, 2].round(6).tolist()}")
        assert errs[-1, 0] < 1e-8 and errs[-1, 1] < 1e-6 and errs[-1, 2] < 1e-4
        assert errs[-1, 0] < errs[0, 0] or errs[0, 0] < 1e-8
        if ex == 1:  # example 2 has larger coefficients and is not yet in the asymptotic regime at R_3
            assert errs_d[-1, 0] < 1e-6 and errs_d[-1, 1] < 1e-4 and errs_d[-1, 2] < 1e-3
        assert errs_d[-1, 0] < errs_d[0, 0] / 100
    part_f(keep)
    part_g()
    print("ALL PASS")


def roots_from_moments(lam, ratio, zeros0, count):
    """Zeros of f inside the circle from log(f/f_0) and the zeros of f_0 (power sums, Newton's identities)."""
    lg, wind = unwrapped_log(ratio)
    assert wind == 0
    r = abs(lam[0])
    th = np.angle(lam)
    s = [sum(z0**k for z0 in zeros0) - k * r**k * np.mean(np.exp(1j * k * th) * lg) for k in range(1, count + 1)]
    e = [1.0 + 0j]
    for k in range(1, count + 1):  # Newton's identities
        e.append(sum((-1) ** (i - 1) * e[k - i] * s[i - 1] for i in range(1, k + 1)) / k)
    coeffs = [(-1) ** k * e[k] for k in range(count + 1)]
    return np.roots(coeffs)


def newton(f, z, steps=30):
    for _ in range(steps):
        h = 1e-6 * max(1.0, abs(z))
        dz = f(z) / ((f(z + h) - f(z - h)) / (2 * h))
        z -= dz
        if abs(dz) < 1e-13 * max(1.0, abs(z)):
            break
    return z


def part_f(keep) -> None:
    ci, m = 0, 1
    ex, x0 = CONFIGS[ci]
    lam, e, n, dd = keep[(ci, m)]
    a = (2 * math.pi / math.sqrt(3)) ** 3
    e0 = np.array([free_e(v) for v in lam])
    d0 = np.array([free_d(v) for v in lam])
    eps = roots_from_moments(lam, e / e0, [0, 0, 1j * a, 1j * a, -1j * a, -1j * a], 6)
    nus = roots_from_moments(lam, n * 27 * lam**2 / e0, [1j * a, 1j * a, -1j * a, -1j * a], 4)
    mus = roots_from_moments(lam, dd / d0, [1j * a, -1j * a], 2)
    eps = [newton(lambda v: e_n_d(v, x0, ex)[0], v) for v in eps]
    nus = [newton(lambda v: e_n_d(v, x0, ex)[1], v) for v in nus]
    mus = [newton(lambda v: e_n_d(v, x0, ex)[2], v) for v in mus]
    res_e = max(abs(e_n_d(v, x0, ex)[0]) / abs(free_e(v) if abs(v) > 1 else 1) for v in eps)
    p = EXAMPLES[ex][1]
    target = float(sp.N(-2 * p.subs(X, x0)))
    s1 = sum(eps) - sum(nus)
    mus_and_conj = sorted(mus + [np.conj(v) for v in mus], key=lambda v: (round(v.imag, 3), v.real))
    gap = max(abs(u - v) for u, v in zip(mus_and_conj, sorted(nus, key=lambda v: (round(v.imag, 3), v.real))))
    print(f"   F. example {ex}, x = {x0}, R_1: zeros of E_M {np.round(eps, 5).tolist()}")
    print(f"      zeros of N {np.round(nus, 5).tolist()}; zeros of D {np.round(mus, 5).tolist()} (with conjugates = zeros of N"
          f" to {gap:.0e}); residual of E_M {res_e:.0e}; sum eps - sum nu = {s1.real:+.8f} ({abs(s1.imag):.0e}i), 3 d_3 = {target:+.8f}")
    assert all(abs(v) < radius(m) for v in eps + nus + mus) and gap < 1e-8


def part_g() -> None:
    worst_n, worst_v = 0.0, 0.0
    for lam in (3 + 2j, -5 + 7j, 20 - 4j, 0.5, -12 - 30j):
        ex, x0 = 1, 0.3
        _, n, d = e_n_d(lam, x0, ex)
        dc = np.conj(e_n_d(np.conj(lam), x0, ex)[2])
        worst_n = max(worst_n, abs(n - d * dc) / abs(n))
        mono = transfer(lam, x0, x0 + 1, ex)
        rho, u = np.linalg.eig(mono)
        vand = (rho[1] - rho[0]) * (rho[2] - rho[0]) * (rho[2] - rho[1])
        worst_v = max(worst_v, abs(d - vand * np.prod(u[0]) / np.linalg.det(u)) / abs(d))
    print(f"   G. five lam: |N - D conj D(conj lam)|/|N| <= {worst_n:.0e}; |D - Vand(rho) prod psi_k(x)/det(jets)|/|D| <= {worst_v:.0e}")
    assert worst_n < 1e-10 and worst_v < 1e-8


if __name__ == "__main__":
    main()

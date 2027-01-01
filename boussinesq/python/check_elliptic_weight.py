"""notes/elliptic-weight.md: the multiplier form of an elliptic potential from one polynomial H in one variable.

W(X; a) = [sigma(a - D)/sigma(a)] exp(zeta(a) D) H(X), D = d/dX, deg H = N = number of poles in Krichever's count.
(A) Exact: W_n of check_halphen_modular.py has this form, n = 4, 5, 7 (N = 5, 8, 16), with unique H_n.
(B) Exact: the same for the Lame equation y'' = (n(n+1) wp + B) y, n = 1..6, N = n(n+1)/2. For n = 2, 3,
    4 the form is (2.13), (2.14) of Chen, Kuo and Lin, arXiv:2105.04734, with Z = -X.
(C) Numerical: det(X - p + phi(x_i - x_j; a)) has this form for random points and momenta,
with the same H for different a.
(D) At X = -Z_{r,s} the form is a quotient of theta series (tested numerically). Exact:
    its order at the cusp for the Lame equation, from the first terms, agrees with their Theorem 1.1:
    a_n phi(N) + b_n phi(N/2). Same for Halphen's operator.
(E) L_3 with two poles, q_1 = 3 (k - wp(x-s) - wp(x+s)), q_0 = b (wp(x-s) - wp(x+s)), b^2 = 9 (wp(2s) - k). Exact:
    no logarithms, and the energy 4 X^3 + 6 k X - 2 wp'(a) on the curve X^2 = wp(a) - k. Numerical: the solution itself.
(F) Numerical, independent: for a rectangular lattice, x on R + tau/2, s real and b imaginary,
    H = i L_3 is self-adjoint with real smooth q_1, p; its Floquet multipliers, integrated directly at real energies,
    are those of the three points of the curve.
(G) Exact: with X = iY the curve is a real cubic in Y; its discriminant is a cubic in E^2. Numerical:
    the number of multipliers of modulus one, integrated directly,
    is three where the discriminant is positive and one elsewhere, on both sides of every edge.
"""
from itertools import permutations

import mpmath as m
import numpy as np
import sympy as sp
from check_halphen_modular import P, Q, X, equations, g2, g3, h, lam, wp_coeffs
from scipy.integrate import solve_ivp

CUBE = 4 * P ** 3 - g2 * P - g3


def reduced(expr):
    """Normal form: at most the first power of Q = wp'(a)."""
    return sp.expand(sum(co * CUBE ** (k // 2) * Q ** (k % 2) for (k,), co in sp.Poly(sp.expand(expr), Q).terms()))


def exponential(top):
    """Taylor coefficients in t of sigma(a-t)/sigma(a) exp(zeta(a) t)."""
    d = [P, Q]
    while len(d) < top + 1:
        d.append(sp.expand(sp.diff(d[-1], P) * Q + sp.diff(d[-1], Q) * (6 * P ** 2 - g2 / 2)))
    e = [0, 0] + [-sp.Integer(-1) ** k * d[k - 2] / sp.factorial(k) for k in range(2, top + 1)]
    f = [sp.Integer(1)]
    for i in range(1, top + 1):
        f.append(sp.expand(sum(k * e[k] * f[i - k] for k in range(1, i + 1)) / sp.Integer(i)))
    return f


def generator(form, sub=None):
    """The polynomial H with form = T H; None if there is none, asserts uniqueness."""
    top = sp.degree(form, X)
    first, weight = (h, 2) if sub is not None else (g2, 4)
    names, trial = [], X ** top
    for k in range(1, top + 1):
        for i in range(k // weight + 1):
            if (k - i * weight) % 6 == 0:
                names.append(sp.Symbol(f"c{len(names)}"))
                trial += names[-1] * first ** i * g3 ** ((k - i * weight) // 6) * X ** (top - k)
    f = exponential(top)
    diff = reduced(sum(f[k] * sp.diff(trial, X, k) for k in range(top + 1)) - form)
    if sub is not None:
        diff = sp.expand(reduced(diff.subs(g2, sub)).subs(g2, sub))
    if not names:
        return trial if diff == 0 else None
    sol = sp.solve(sp.Poly(diff, X, P, Q, g3, first).coeffs(), names, dict=True)
    if not sol or len(sol) != 1 or len(sol[0]) != len(names):
        return None
    return sp.expand(trial.subs(sol[0]))


def halphen(n, sub):
    pair = [sp.expand(e.subs(g2, sub)) if sub is not None else e for e in equations(n, h if sub is not None else 0)]
    w = sp.Poly(sp.resultant(*pair, lam), X)
    return sp.expand(w.as_expr() / w.LC())


def lame(n):
    """Eliminate B from the two matching conditions, as in check_halphen_modular.equations."""
    top = n + 5
    c = {k: v.subs(sp.Symbol("unused"), 0) for k, v in wp_coeffs(top, 4 * P ** 3 - g2 * P - Q ** 2).items()}
    b = [sp.Integer(1)]                                              # y = x^(-n) (1 + b_1 x + ...)
    for i in range(1, n + 2):
        r = i - n
        rhs = (lam * b[i - 2] if i >= 2 else 0) + n * (n + 1) * sum(c[k] * b[i - 2 * k] for k in c if i >= 2 * k)
        ind = r * (r - 1) - n * (n + 1)
        assert ind != 0
        b.append(sp.expand(rhs / sp.Integer(ind)))
    d = [P, Q]
    while len(d) < top:
        d.append(sp.expand(sp.diff(d[-1], P) * Q + sp.diff(d[-1], Q) * (6 * P ** 2 - g2 / 2)))
    e = [sp.Integer(0), X] + [-sp.Integer(-1) ** k * d[k - 2] / sp.factorial(k) for k in range(2, top)]
    for k, v in c.items():
        if 2 * k < top:
            e[2 * k] += v / (2 * k * (2 * k - 1))
    f = [sp.Integer(1)]
    for i in range(1, top):
        f.append(sp.expand(sum(k * e[k] * f[i - k] for k in range(1, i + 1)) / sp.Integer(i)))

    def coef(j, p):
        return f[p + j + 1] * sp.ff(p + j, j) if p + j + 1 >= 0 else 0

    big = [sp.Integer(0)] * n
    for q in range(n - 1, -1, -1):
        big[q] = sp.expand((b[n - 1 - q] - sum(big[j] * coef(j, -q - 1) for j in range(q + 1, n))) / coef(q, -q - 1))
    pair = [sp.expand(sum(big[j] * coef(j, p) for j in range(n)) - b[n + p]) for p in (0, 1)]
    if n == 1:
        return sp.expand(pair[0] / pair[0].coeff(X))
    w = sp.Poly(sp.resultant(*pair, lam), X)
    return sp.expand(w.as_expr() / w.LC())


def part_ab():
    halph = {4: generator(halphen(4, h ** 2 / 12), h ** 2 / 12), 5: generator(halphen(5, None)),
             7: generator(halphen(7, 49 * h ** 2 / 2700), 49 * h ** 2 / 2700)}
    print("(A) H for Halphen's operator exists and is unique, n = 4, 5, 7:", all(v is not None for v in halph.values()))
    print("    H_4 =", halph[4], "\n    H_5 =", halph[5])
    forms = {n: lame(n) for n in range(1, 7)}
    lam_h = {n: generator(v) for n, v in forms.items()}
    z = -X
    known = {2: -(z ** 3 - 3 * P * z - Q),
             3: z ** 6 - 15 * P * z ** 4 - 20 * Q * z ** 3 + (sp.Rational(27, 4) * g2 - 45 * P ** 2) * z ** 2
             - 12 * P * Q * z - sp.Rational(5, 4) * Q ** 2,
             4: z ** 10 - 45 * P * z ** 8 - 120 * Q * z ** 7 + (sp.Rational(399, 4) * g2 - 630 * P ** 2) * z ** 6
             - 504 * P * Q * z ** 5
             - sp.Rational(15, 4) * (280 * P ** 3 - 49 * g2 * P - 115 * g3) * z ** 4
             + 15 * (11 * g2 - 24 * P ** 2) * Q * z ** 3
             - sp.Rational(9, 4) * (140 * P ** 4 - 245 * g2 * P ** 2 + 190 * g3 * P + 21 * g2 ** 2) * z ** 2
             - (40 * P ** 3 - 163 * g2 * P + 125 * g3) * Q * z + sp.Rational(3, 4) * (25 * g2 - 3 * P ** 2) * Q ** 2}
    print("    equal to the published forms for n = 2, 3, 4:", [reduced(forms[n] - v) == 0 for n, v in known.items()])
    assert all(reduced(forms[n] - v) == 0 for n, v in known.items())
    print("(B) H for the Lame equation exists and is unique, n = 1..6:", all(v is not None for v in lam_h.values()))
    for n, v in lam_h.items():
        print(f"    n = {n}:", v)
    return halph, lam_h


# numerical elliptic functions on Z + tau Z
TAU = 0.13 + 0.92j
KS = range(1, 60)


def series(tau=TAU):
    q = m.exp(2j * m.pi * tau)
    return [q ** k / (1 - q ** k) for k in KS]


def sigma(z, tau=TAU):
    eta = m.pi ** 2 / 3 * (1 - 24 * sum(k * v for k, v in zip(KS, series(tau))))
    q = m.exp(1j * m.pi * tau)
    return m.exp(eta * z * z / 2) * m.jtheta(1, m.pi * z, q) / (m.pi * m.jtheta(1, 0, q, 1))


def part_c():
    m.mp.dps = 40
    pts, mom = [m.mpc(0), m.mpc("0.21", "0.13"), m.mpc("-0.32", "0.27"),
                m.mpc("0.4", "0.11")], [m.mpf("0.7"), m.mpc("-0.3", "0.8"), m.mpf("1.9"), m.mpf("-1.1")]
    size, found = len(pts), []
    for a in (m.mpc("0.31", "0.22"), m.mpc("-0.17", "0.41")):
        # here with zeta(a) t left out: use the variable X + zeta(a)
        taylor = m.taylor(lambda t, a=a: sigma(a - t) / sigma(a), 0, size)
        z = -taylor[1]
        point = [m.mpf(k) for k in range(size + 1)]
        values = []
        for k in point:
            mat = m.matrix(size, size)
            for i in range(size):
                for j in range(size):
                    u = pts[i] - pts[j]
                    mat[i, j] = k - z - mom[i] if i == j else sigma(a - u) / (sigma(a) * sigma(u))
            values.append(m.det(mat))
        van = m.matrix(size + 1, size + 1)
        for i in range(size + 1):
            # sigma(a-D)/sigma(a) applied to k^j
            for j in range(size + 1):
                van[i, j] = sum(m.binomial(j, l) * m.factorial(l) * taylor[l] * point[i] ** (j - l)
                                for l in range(j + 1))
        found.append(m.lu_solve(van, m.matrix(values)))
    gap = max(abs(found[0][j] - found[1][j]) for j in range(size + 1))
    ok = gap < 1e-20 and abs(found[0][size] - 1) < 1e-20
    print(f"(C) determinant for four random points: the coefficients of H for two values of a differ by {m.nstr(gap, 2)}")
    return ok


def cusp_order(poly, half, terms, sign=1, *, leading=False):
    """Order in q of W(-Z_{r,s}) at i infinity for s = 0 (half = False) or s = 1/2, generic r,
    from exact theta series in units pi = 1."""
    # q = t^2, y^2 = exp(2 pi i r); X = -2 pi i nu, scaled by pi
    t, y = sp.symbols("t y")
    top = terms + 1

    def cut(expr):
        p = sp.Poly(sp.expand(expr), t)
        return sum(co * t ** k for (k,), co in p.terms() if k < top)

    def eis(power, factor):
        return sp.Integer(1) + factor * sum(sp.divisor_sigma(k, power) * t ** (2 * k) for k in range(1, top // 2 + 1))

    e2, e4, e6 = eis(1, -24), eis(3, 240), eis(5, -504)
    root = sp.series(sp.sqrt(sp.sympify(e4)), t, 0, top).removeO()
    values = {g2: sp.Rational(4, 3) * e4, g3: sp.Rational(8, 27) * e6}
    if h in poly.free_symbols:
        values[h] = sign * (4 if HALPHEN_N == 4 else sp.Rational(60, 7)) * root
    full = sp.Integer(0)                                              # exp(eta_1 D^2/2) H
    der, k = poly, 0
    while der != 0:
        full += (e2 / 3) ** k / 2 ** k / sp.factorial(k) * der
        der, k = sp.diff(der, X, 2), k + 1
    full = {j: cut(sp.expand(full).coeff(X, j).subs(values)) for j in range(sp.degree(poly, X) + 1)}
    total, start = 0, (sp.Integer(0) if half else sp.Rational(1, 4))
    for i in range(-7, 8):
        nu = sp.Integer(i) if half else sp.Rational(2 * i + 1, 2)
        power = nu ** 2 - start                                       # q^(nu^2/2) = t^(nu^2)
        if power < top:
            total += sp.Integer(-1) ** i * t ** power * y ** int(2 * nu) * sum(co * (-2 * sp.I * nu) ** j
                                                                               for j, co in full.items())
    total = sp.Poly(sp.expand(sp.expand(total) * y ** 15), t)
    orders = [k for (k,), co in total.terms() if k < top and sp.expand(co) != 0]
    if leading:
        assert orders and top <= 49  # first omitted negative index has exponent at least 56
        denominator = 1 if half else y - 1 / y
        return min(orders), sp.cancel(total.coeff_monomial(t ** min(orders)) / (y ** 15 * denominator))
    return sp.Rational(min(orders), 2) if orders else None


HALPHEN_N = 4


def part_d(halph, lam_h):
    global HALPHEN_N
    # W(-Z_{r,s}) = sum of K(-2 pi i nu) (-1)^m q^(nu^2/2) e^(2 pi i nu r) over nu = m + 1/2 + s,
    # divided by the same sum with K = 1
    m.mp.dps, r, s = 30, m.mpf("0.23"), m.mpf("0.41")
    la = series()
    eta, ks = m.pi ** 2 / 3 * (1 - 24 * sum(k * v for k, v in zip(KS, la))), list(KS)
    a = r + s * TAU
    za = eta * a + m.pi * m.cot(m.pi * a) + 4 * m.pi * sum(v * m.sin(2 * m.pi * k * a) for k, v in zip(ks, la))
    pa = -eta + (m.pi / m.sin(m.pi * a)) ** 2 - 8 * m.pi ** 2 * sum(k * v * m.cos(2 * m.pi * k * a)
                                                                    for k, v in zip(ks, la))
    qa = -2 * m.pi ** 3 * m.cos(m.pi * a) / m.sin(m.pi * a) ** 3 + 16 * m.pi ** 3 * sum(
        k * k * v * m.sin(2 * m.pi * k * a) for k, v in zip(ks, la))
    inv = {g2: 4 * m.pi ** 4 / 3 * (1 + 240 * sum(k ** 3 * v for k, v in zip(ks, la))),
           g3: 8 * m.pi ** 6 / 27 * (1 - 504 * sum(k ** 5 * v for k, v in zip(ks, la)))}
    hecke = za - r * eta - s * (TAU * eta - 2j * m.pi)
    direct = sp.lambdify((X, P, Q, g2, g3), halphen(5, None), "mpmath")(-hecke, pa, qa, inv[g2], inv[g3])
    heat = sum(sp.diff(halph[5], X, 2 * k) * sp.Symbol("e") ** k / 2 ** k / sp.factorial(k) for k in range(5))
    kernel = sp.lambdify((X, sp.Symbol("e"), g2, g3), heat, "mpmath")
    top = bottom = m.mpf(0)
    for i in range(-14, 14):
        nu = i + m.mpf(1) / 2 + s
        weight = (-1) ** i * m.exp(1j * m.pi * TAU * nu ** 2 + 2j * m.pi * nu * r)
        top, bottom = top + weight * kernel(-2j * m.pi * nu, eta, inv[g2], inv[g3]), bottom + weight
    gap = abs(top / bottom / direct - 1)
    print(f"(D) W_5(-Z) against the quotient of theta series: relative difference {m.nstr(gap, 2)}")
    ok = gap < 1e-20
    for n, poly in lam_h.items():
        a_n, b_n = (n // 2) * (n // 2 + 1) // 2, ((n + 1) // 2) ** 2
        zero, mid = cusp_order(poly, False, 2 * a_n + 1), cusp_order(poly, True, b_n + 1)
        # phi(N) points with s = 0 and 2 phi(N/2) points with s = 1/2
        ok = ok and zero == a_n and 2 * mid == b_n
        print(f"(D) Lame n = {n}: orders at s = 0 and 1/2 are {zero}, {mid}; Chen-Kuo-Lin a_n = {a_n}, b_n/2 = {sp.Rational(b_n, 2)}")
    for n, poly in halph.items():
        HALPHEN_N = n
        signs = (1, -1) if n != 5 else (1,)
        res = [(cusp_order(poly, False, 2, s), cusp_order(poly, True, 4, s)) for s in signs]
        print(f"    Halphen n = {n}: {res}")
        ok = ok and res == {4: [(0, sp.Rational(3, 2)), (0, sp.Rational(1, 2))], 5: [(0, 0)], 7: [(0, 0), (0, 0)]}[n]
    return ok


def part_e():
    # exact Frobenius condition at x = s: other pole at distance u = 2s, wp(u) = p0, wp'(u) = p1, ...
    b, c, p0, p1, x = sp.symbols("b c p0 p1 x")
    p2 = 6 * p0 ** 2 - g2 / 2
    top = 7
    near = 1 / x ** 2 + g2 * x ** 2 / 20
    far = p0 + p1 * x + p2 * x ** 2 / 2 + 2 * p0 * p1 * x ** 3
    results = []
    for sg in (1, -1):                                                # the pole at -s is the mirror image with b -> -b
        fr = far.subs(p1, sg * p1)
        q1 = sp.expand(c - 3 * near - 3 * fr)
        q0 = sp.expand(sg * b * (near - fr))
        co = [sp.Integer(1)] + list(sp.symbols("d1:7"))
        y = sum(v * x ** (i - 1) for i, v in enumerate(co))
        res = sp.expand((sp.diff(y, x, 3) + q1 * sp.diff(y, x) + (sp.diff(q1, x) / 2 + q0 - lam) * y) * x ** 4)
        sol, free = {}, []
        for i in range(1, top):
            eq = sp.expand(res.coeff(x, i).subs(sol))
            ind = eq.coeff(co[i]) if i < len(co) else 0
            if ind == 0:
                free.append(sp.factor(eq))
            else:
                sol[co[i]] = sp.expand(sp.solve(eq, co[i])[0])
                sol = {k: sp.expand(v.subs(sol)) for k, v in sol.items()}
        results.append((sol[co[1]], free))
    print("(E) x^0 coefficient at the two poles:", [r[0] for r in results], "; obstructions:", [r[1] for r in results])
    good = 3 * p0 - b ** 2 / 3
    exact = all(sp.expand(z.subs(c, good)) == 0 for r in results
                for z in r[1]) and [r[0] for r in results] == [-b / 3, b / 3]

    # energy from the coefficient of 1/x at x = s; slope = (wp'(a) + wp'(2s))/(2 (wp(a) - wp(2s))),
    # phi'(2s)/phi(2s) = X - slope
    slope, r = sp.Symbol("slope"), -(X + b / 3)
    d2, d3 = (X ** 2 - P) / 2 + r * (X - slope), (X ** 3 - 3 * P * X
                                                  + Q) / 6 + r * (X ** 2 - 2 * X * slope + P + 2 * p0) / 2
    value = sp.Poly(sp.expand(-3 * d3 + b * d2 - b * p0 + 3 * p1 / 2), slope)
    split = value.coeff_monomial(1) - 3 * (Q + p1) / 2 if sp.expand(value.coeff_monomial(slope)
                                                                    + 3 * (X ** 2 - b ** 2 / 9)) == 0 else 0
    target = 4 * X ** 3 + 6 * (p0 - b ** 2 / 9) * X - 2 * Q
    energy_ok = value.degree() == 1 and sp.rem(sp.expand(split - target), X ** 2 - P + p0 - b ** 2 / 9, X) == 0
    print("    energy 4 X^3 + 6 k X - 2 wp'(a), exact:", energy_ok)
    exact = exact and energy_ok
    m.mp.dps = 25
    tau, s0, bv, a = TAU, 0.17 + 0.11j, 0.8 + 0.3j, 0.29 + 0.37j
    q = np.exp(2j * np.pi * tau)
    ks = np.arange(1, 40)
    la = q ** ks / (1 - q ** ks)
    eta = np.pi ** 2 / 3 * (1 - 24 * (ks * la).sum())

    def wp(z):
        z = z - np.round(z.imag / tau.imag) * tau
        return (-eta + (np.pi / np.sin(np.pi * z)) ** 2 - 8 * np.pi ** 2 * (ks * la * np.cos(2 * np.pi * ks * z)).sum(),
                -2 * np.pi ** 3 * np.cos(np.pi * z) / np.sin(np.pi * z) ** 3
                + 16 * np.pi ** 3 * (ks ** 2 * la * np.sin(2 * np.pi * ks * z)).sum())

    cv = 3 * wp(2 * s0)[0] - bv ** 2 / 3
    za = eta * a + np.pi / np.tan(np.pi * a) + 4 * np.pi * (la * np.sin(2 * np.pi * ks * a)).sum()
    worst = 0.0
    for sgn in (1, -1):
        big = sgn * np.sqrt(wp(a)[0] - wp(2 * s0)[0] + bv ** 2 / 9)

        def phi(z, big=big):
            return complex(m.exp((za + big) * z) * sigma(a - z, tau) / (sigma(a, tau) * sigma(z, tau)))

        ratio = -(big + bv / 3) / phi(2 * s0)                           # c_2/c_1 from the first pole
        base = 0.05 + 0.45j

        def psi(z, phi=phi, ratio=ratio):
            return phi(z - s0) + ratio * phi(z + s0)

        def coeffs(z):
            (u, du), (v, dv) = wp(z - s0), wp(z + s0)
            return cv - 3 * u - 3 * v, -1.5 * (du + dv) + bv * (u - v)

        # energy from the equation at one point, then the equation at other points
        def energy(z, psi=psi):
            step, ring = 0.02, np.exp(2j * np.pi * np.arange(32) / 32)
            val = np.array([psi(z + step * w) for w in ring])
            t = [np.mean(val * ring ** (-k)) * float(m.factorial(k)) / step ** k for k in (0, 1, 3)]
            one, zero = coeffs(z)
            return (t[2] + one * t[1] + zero * t[0]) / t[0]

        lams = np.array([energy(base + dz) for dz in (0, 0.1, 0.23 + 0.1j)])
        kap = wp(2 * s0)[0] - bv ** 2 / 9
        worst = max(worst, abs(lams - (4 * big ** 3 + 6 * kap * big - 2 * wp(a)[1])).max() / abs(lams[0]))
    print(f"    psi solves the equation with energy 4 X^3 + 6 k X - 2 wp'(a), X^2 = wp(a) - k, relative error {worst:.1e}")
    return exact and worst < 1e-7


def part_f():
    m.mp.dps, tau, s0 = 30, 1.1j, 0.21
    la, ks = np.array([complex(v) for v in series(tau)]).real, np.arange(1, 60)
    eta = np.pi ** 2 / 3 * (1 - 24 * (ks * la).sum())

    def wp(z):
        z = z - np.round(z.imag / tau.imag) * tau
        return (-eta + (np.pi / np.sin(np.pi * z)) ** 2 - 8 * np.pi ** 2 * (ks * la * np.cos(2 * np.pi * ks * z)).sum(),
                -2 * np.pi ** 3 * np.cos(np.pi * z) / np.sin(np.pi * z) ** 3
                + 16 * np.pi ** 3 * (ks ** 2 * la * np.sin(2 * np.pi * ks * z)).sum())

    def zeta(z):
        k = np.round(z.imag / tau.imag)
        z = z - k * tau
        return eta * z + np.pi / np.tan(np.pi * z) + 4 * np.pi * (la * np.sin(2 * np.pi * ks
                                                                              * z)).sum() + k * (tau * eta - 2j * np.pi)

    g2v = 4 * np.pi ** 4 / 3 * (1 + 240 * (ks ** 3 * la).sum())
    g3v = 8 * np.pi ** 6 / 27 * (1 - 504 * (ks ** 5 * la).sum())
    kap = wp(complex(2 * s0))[0].real + 4.0                           # b^2 = -36, b = 6i
    beta, worst, reality = 6.0, 0.0, 0.0
    for energy in (-90.0, -7.0, 3.0, 40.0, 300.0):                    # H = i L_3, so L_3 psi = -i energy psi
        def rhs(t, y, energy=energy):
            y = y.reshape(3, 3)
            (u, du), (v, dv) = wp(t + tau / 2 - s0), wp(t + tau / 2 + s0)
            one, zero = 3 * (kap - u - v), -1.5 * (du + dv) + 1j * beta * (u - v)
            return np.array([y[1], y[2], (-1j * energy - zero) * y[0] - one * y[1]]).ravel()

        (u, _), (v, _) = wp(0.137 + tau / 2 - s0), wp(0.137 + tau / 2 + s0)
        reality = max(reality, abs(np.imag(u)), abs(np.imag(v)))
        mono = solve_ivp(rhs, (0, 1), np.eye(3, dtype=complex).ravel(), method="DOP853", rtol=1e-11,
                         atol=1e-11).y[:, -1].reshape(3, 3)
        eig = np.linalg.eigvals(mono)
        predicted = []
        lv = -1j * energy
        for big in np.roots([8 * lv, 12 * kap ** 2 - 4 * g2v, 12 * kap * lv,
                             -lv ** 2 + 4 * (4 * kap ** 3 - g2v * kap - g3v)]):
            pv, dv = big ** 2 + kap, (4 * big ** 3 + 6 * kap * big - lv) / 2
            # solve wp(a) = pv by Newton steps from several starts
            a = 0.31 + 0.2j
            for start in (0.31 + 0.2j, 0.1 + 0.1j, 0.05 + 0.4j, 0.45 + 0.05j, 0.45 + 0.5j, 0.02 + 0.03j):
                a = start
                for _ in range(60):
                    f, d = wp(a)
                    step = (f - pv) / d
                    a -= step * 0.1 / max(0.1, abs(step))
                if abs(wp(a)[0] - pv) < 1e-8 * max(1, abs(pv)):
                    break
            a = a if abs(wp(a)[1] - dv) < abs(wp(a)[1] + dv) else -a
            mult = np.exp(zeta(a) + big - eta * a)
            predicted.append(mult)
        worst = max(worst, min(max(abs(actual - target) / max(1, abs(target))
                                   for actual, target in zip(order, predicted)) for order in permutations(eig)))
    print(f"(F) self-adjoint example: Floquet multipliers at five real energies against the curve, largest difference {worst:.1e}")
    return worst < 1e-6 and reality < 1e-10


def part_g():
    y, en, e = sp.symbols("Y E e")
    first, last = 12 * X ** 2 - 4 * g2, 4 * (4 * X ** 3 - g2 * X - g3)  # X stands for the constant k
    disc = (-1728 * e ** 3 + 6912 * (3 * X ** 3 + g2 * X + 2 * g3) * e ** 2
            - 256 * (g2 ** 3 - 18 * g2 ** 2 * X ** 2 + 108 * g2 * g3 * X - 27 * g2 * X ** 4 + 108 * g3 ** 2
                     - 540 * g3 * X ** 3 + 324 * X ** 6) * e
            + 4 * first ** 3 * last)
    exact = sp.expand(sp.discriminant(8 * en * y ** 3 + first * y ** 2 - 12 * X * en * y - en ** 2 - last, y)
                      - disc.subs(e, en ** 2)) == 0
    tau, ks = 1.1j, np.arange(1, 60)
    la = np.array([complex(v) for v in series(tau)]).real
    eta = np.pi ** 2 / 3 * (1 - 24 * (ks * la).sum())
    inv = {g2: 4 * np.pi ** 4 / 3 * (1 + 240 * (ks ** 3 * la).sum()),
           g3: 8 * np.pi ** 6 / 27 * (1 - 504 * (ks ** 5 * la).sum())}

    def wp(z):
        z = z - np.round(z.imag / tau.imag) * tau
        return (-eta + (np.pi / np.sin(np.pi * z)) ** 2 - 8 * np.pi ** 2 * (ks * la * np.cos(2 * np.pi * ks * z)).sum(),
                -2 * np.pi ** 3 * np.cos(np.pi * z) / np.sin(np.pi * z) ** 3
                + 16 * np.pi ** 3 * (ks ** 2 * la * np.sin(2 * np.pi * ks * z)).sum())

    ok, report = exact, []
    for kap, s0, shift, bands in ((14.7, 0.21, tau / 2, 3), (7.0, 0.25, tau / 2, 2), (-6.8, 0.25j, 0.0, 1),
                                  (-10.9, 0.2j, 0.0, 0)):
        b = np.sqrt(9 * (wp(complex(2 * s0))[0] - kap) + 0j)
        if shift:
            assert abs(b.real) < 1e-11 and abs(b.imag) > 1e-8
        else:
            assert abs(b.imag) < 1e-11 and abs(b.real) > 1e-8
        value = sp.lambdify(e, disc.subs({X: kap, **inv}))
        edges = [np.sqrt(z.real) for z in np.roots([float(v) for v in sp.Poly(disc.subs({X: kap, **inv}), e).all_coeffs(
            )]) if abs(z.imag) < 1e-6 and z.real > 0]
        energies = [1.0, 500.0] + [sg * z * f for z in edges for f in (0.97, 1.03) for sg in (1, -1)]
        for energy in energies:
            def rhs(x, u, energy=energy, kap=kap, s0=s0, shift=shift, b=b):
                u = u.reshape(3, 3)
                (v, dv), (w, dw) = wp(x + shift - s0), wp(x + shift + s0)
                return np.array([u[1], u[2], (-1j * energy + 1.5 * (dv + dw) - b * (v - w)) * u[0]
                                 - 3 * (kap - v - w) * u[1]]).ravel()

            mono = solve_ivp(rhs, (0, 1), np.eye(3, dtype=complex).ravel(), method="DOP853", rtol=1e-10,
                             atol=1e-10).y[:, -1].reshape(3, 3)
            ok = ok and (abs(abs(np.linalg.eigvals(mono)) - 1) < 1e-6).sum() == (3 if value(energy ** 2) > 0 else 1)
        report.append((kap, [round(float(z), 3) for z in sorted(edges)]))
        ok = ok and len(edges) == bands                                 # 2 len(edges) edges +-E, two for each band
    print("(G) discriminant exact:", exact, "; multiplicity three against the discriminant:", ok, "; edges E > 0:",
          report)
    return ok


if __name__ == "__main__":
    halph_h, lame_h = part_ab()
    good = [all(v is not None for v in (*halph_h.values(), *lame_h.values())), part_c(), part_d(halph_h, lame_h),
            part_e(), part_f(), part_g()]
    print("ALL PASS" if all(good) else f"FAIL {good}")
    raise SystemExit(0 if all(good) else 1)

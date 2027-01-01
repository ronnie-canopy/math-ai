"""notes/halphen-modular.md: multipliers of Halphen's operator L = d^3 + (h - (n^2-1) wp) d - (n^2-1)/2 wp' and modular
forms.

(A) Exact: both resonances of L psi = lam psi at x = 0 are free of logarithms for n = 2, for n = 5,
    for n = 4 if h^2 = 12 g_2 and for n = 7 if h^2 = 2700 g_2/49 (the values of Unterkofler, 2001, (3.8)).
(B) Exact: the ansatz psi = sum C_j phi^(j), phi = e^(cx) sigma(a-x)/(sigma(a) sigma(x)), c = zeta(a) + X,
    leaves two weighted homogeneous equations of weights n-1 and n+1 in lam (weight 3) and X;
    the resultant W_n has weight and X-degree (n^2-1)/3.
(C) Exact: values of W_4, W_5, W_7 at the cusp with X = -Z_{r,s}, 0 <= s < 1; for n = 5,
7 no zero (exact root counts on [0, 1]).
(D) Exact: the product of W_5 over the points of order N = 2, 3 is a form in g_2,
    g_3 of weight 8 Psi(N) with 2 Psi(N)/3 zeros, none at the cusp; for N = 2 the only zero is j = 432/169.
(E) Numerical: the monodromy of L along 1 and tau, integrated directly for n = 4, 5,
has the predicted common eigenvector.
(F) Numerical, independent of (B): for n = 5 on the lattice with j = 432/169 both monodromies have a common eigenvector
    with multipliers +-1 at the predicted energies +-lam, and on a neighbouring lattice at no energy nearby.
"""
import mpmath as m
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

X, P, Q, g2, g3, lam, h, s = sp.symbols("X P Q g2 g3 lam h s")
PI = sp.pi


def wp_coeffs(top, g3v):
    c = {2: g2 / 20, 3: g3v / 28}
    for k in range(4, top):
        c[k] = sp.expand(sp.Rational(3, (2 * k + 1) * (k - 3)) * sum(c[i] * c[k - i] for i in range(2, k - 1)))
    return c


def local(n, shift, last, g3v):
    """Coefficients b_i of x^(1-n+i), and the obstructions at the exponents 1 and 1+n."""
    al, beta = n * n - 1, sp.Symbol("beta")
    c, b, obstruction = wp_coeffs(n + 6, g3v), [sp.Integer(1)], []
    for i in range(1, last + 1):
        r = 1 - n + i
        rhs = lam * b[i - 3] if i >= 3 else sp.Integer(0)
        if i >= 2:
            rhs -= shift * (r - 2) * b[i - 2]
        for k in c:
            if i >= 2 * k:
                rhs += al * c[k] * (r - 2 * k + k - 1) * b[i - 2 * k]
        rhs, ind = sp.expand(rhs), (r - 1) * (r - 1 - n) * (r - 1 + n)
        if ind == 0:
            obstruction.append(rhs)
            b.append(beta if r == 1 else sp.Integer(0))
        else:
            b.append(sp.expand(rhs / ind))
    return b, obstruction, beta


def equations(n, shift=0):
    size, g3v = n + 6, 4 * P ** 3 - g2 * P - Q ** 2
    c = wp_coeffs(size, g3v)
    d = [P, Q]
    while len(d) < size:
        d.append(sp.expand(sp.diff(d[-1], P) * Q + sp.diff(d[-1], Q) * (6 * P ** 2 - g2 / 2)))
    e = [sp.Integer(0), X] + [-sp.Integer(-1) ** k * d[k - 2] / sp.factorial(k) for k in range(2, size)]
    for k in c:
        if 2 * k < size:
            e[2 * k] += c[k] / (2 * k * (2 * k - 1))
    f = [sp.Integer(1)]
    for i in range(1, size):
        f.append(sp.expand(sum(k * e[k] * f[i - k] for k in range(1, i + 1)) / sp.Integer(i)))
    b, _, beta = local(n, shift, n + 1, g3v)

    def coef(j, p):
        return f[p + j + 1] * sp.ff(p + j, j) if p + j + 1 >= 0 else 0

    big = [sp.Integer(0)] * (n - 1)
    for q in range(n - 2, -1, -1):
        big[q] = sp.expand((b[n - 2 - q]
                            - sum(big[j] * coef(j, -q - 1) for j in range(q + 1, n - 1))) / coef(q, -q - 1))
    at = [sp.expand(sum(big[j] * coef(j, p) for j in range(n - 1))) for p in range(3)]
    return sp.expand(at[0] - b[n - 1]), sp.expand(at[2] - b[n + 1].subs(beta, at[1]))


def weighted(expr):
    w = {X: 1, P: 2, Q: 3, g2: 4, lam: 3, h: 2}
    poly = sp.Poly(expr, *w)
    return {sum(a * b for a, b in zip(mon, w.values())) for mon in poly.monoms()}


def eliminate(n, shift=0):
    e1, e2 = equations(n, shift)
    if shift != 0:
        e1, e2 = (sp.expand(e.subs(g2, h ** 2 / 12)) for e in (e1, e2))
    r = sp.Poly(sp.resultant(e1, e2, lam), X)
    r = sp.Poly(sp.expand(r.as_expr() / r.LC()), X)
    assert weighted(e1) == {n - 1} and weighted(e2) == {n + 1}
    assert weighted(r.as_expr()) == {(n * n - 1) // 3} and r.degree() == (n * n - 1) // 3
    return e1, r


def part_a():
    logs = {n: local(n, 0, 2 * n, g3)[1] for n in (2, 4, 5, 7)}
    shifted = [sp.expand(z.subs(g2, h ** 2 / 12)) for z in local(4, h, 8, g3)[1]]
    shifted += [sp.expand(z.subs(g2, 49 * h ** 2 / 2700)) for z in local(7, h, 14, g3)[1]]
    ok = all(z == 0 for z in logs[2] + logs[5] + shifted) and logs[4][0] != 0 and sp.expand(logs[7][0].subs(g2, 0)) == 0
    print("(A) no logarithms for n = 2, 5 and for n = 4 with h^2 = 12 g_2, n = 7 with h^2 = 2700 g_2/49:", ok,
          "; n = 7 obstruction", logs[7][0])
    return ok


def part_c(w4, w5):
    trig = {X: -2 * PI * sp.I * (s - sp.Rational(1, 2)), P: -PI ** 2 / 3, Q: 0}
    five = sp.factor(sp.expand(w5.as_expr().subs(trig | {g2: 4 * PI ** 4 / 3})) / PI ** 8)
    c = sp.Symbol("c")
    zero = sp.expand(w5.as_expr().subs({X: -PI * c, P: -PI ** 2 / 3 + PI ** 2 * (1 + c ** 2),
                                        Q: -2 * PI ** 3 * c * (1 + c ** 2), g2: 4 * PI ** 4 / 3}))
    ok = sp.Poly(sp.numer(sp.together(five)), s).count_roots(0, 1) == 0 and zero == -sp.Rational(
        1792, 81) * PI ** 8 and five.subs(s, 0) == -sp.Rational(1792, 81)
    print("(C) n = 5, value at the cusp / pi^8:", five)
    four = [sp.factor(sp.expand(w4.as_expr().subs(trig | {h: q * PI ** 2})) / PI ** 5) for q in (4, -4)]
    print("    n = 4, h = 4 pi^2 and -4 pi^2:", four)
    e7 = [sp.expand(e.subs(g2, 49 * h ** 2 / 2700)) for e in equations(7, h)]
    result7 = sp.resultant(*e7, lam)
    assert weighted(result7) == {16} and sp.degree(result7, X) == 16
    zero_sub = {X: -PI * c, P: -PI ** 2 / 3 + PI ** 2 * (1 + c ** 2), Q: -2 * PI ** 3 * c * (1 + c ** 2)}
    for sign in (1, -1):
        at = {h: sign * sp.Rational(60, 7) * PI ** 2}
        inner, edge = (sp.expand(sp.resultant(*[sp.expand(e.subs(sub | at)) for e in e7], lam) / PI ** 16)
                       for sub in (trig, zero_sub))
        count = sp.Poly(sp.numer(sp.together(inner)), s).count_roots(0, 1)
        ok = ok and count == 0 and edge.is_number and edge != 0
        print(f"    n = 7, h = {60 * sign}/7 pi^2: zeros in [0, 1]: {count}; for s = 0 independent of r and nonzero: {edge.is_number and edge != 0}")
    return ok


def part_d(w5):
    j, ok = sp.Symbol("j"), True
    half = sp.expand(w5.as_expr().subs({X: 0, Q: 0}))
    norm2 = sp.resultant(half, 4 * P ** 3 - g2 * P - g3, P)
    x3 = (6 * P ** 2 - g2 / 2) / (6 * Q)                              # Z = -wp''/(6 wp') at the points of order three
    num = sp.expand(sp.numer(sp.together(w5.as_expr().subs(X, x3))))
    even = sp.Poly(num, Q)
    cube = 4 * P ** 3 - g2 * P - g3
    assert all(mon[0] % 2 == 0 for mon in even.monoms())
    num = sp.expand(sum(co * cube ** (mon[0] // 2) for mon, co in even.terms()))
    psi3 = 3 * P ** 4 - sp.Rational(3, 2) * g2 * P ** 2 - 3 * g3 * P - g2 ** 2 / 16
    norm3 = sp.cancel(sp.resultant(num, psi3, P) / sp.resultant(cube, psi3, P) ** 4)   # one factor for each pair +-a
    expected = g2 ** 2 * (121 * g2 ** 3 + 108 * g3 ** 2) * (2209 * g2 ** 3 - 324 * g3 ** 2)
    ratio = sp.cancel(norm3 / expected)
    assert ratio.is_number and ratio != 0
    for order, norm, weight, psi in ((2, norm2, 24, 3), (3, norm3, 32, 8)):
        norm = sp.factor(norm)
        assert sp.denom(sp.together(norm)).is_number
        poly = sp.Poly(sp.expand(norm), g2, g3)
        good = {4 * a + 6 * b for a, b in poly.monoms()} == {weight}
        cusp = sp.simplify(poly.as_expr().subs({g2: 3, g3: 1}))          # discriminant g2^3 - 27 g3^2 = 0
        t = sp.factor(sp.expand(poly.as_expr().subs(g3 ** 2, (g2 ** 3 - 1728 * g2 ** 3 / j)
                                                    / 27))) if order == 2 else None
        ok = ok and good and cusp != 0
        copies = 1 if order == 2 else 2
        print(f"(D) N = {order}: weight {copies * weight} = 8*{psi}, zeros {sp.Rational(copies * weight, 12)} = 2*{psi}/3, cusp value {'nonzero' if cusp != 0 else 0}")
        print("    norm:", norm)
        ok = ok and copies * weight == 8 * psi
        if order == 2:
            ok = ok and sp.solve(sp.numer(sp.together(t)), j) == [sp.Rational(432, 169)]
    return ok


def part_e(eqs):
    ok = True
    tau, r, q = 0.13 + 0.92j, 0.23, 0.41
    nome = np.exp(2j * np.pi * tau)
    ks = np.arange(1, 40)
    lamb = nome ** ks / (1 - nome ** ks)
    eta = np.pi ** 2 / 3 * (1 - 24 * (ks * lamb).sum())

    def reduce(u):                                                # the Fourier series converge for |Im u| < Im tau
        return u - np.round(u.imag / tau.imag) * tau

    def wp(u):
        u = reduce(u)
        return -eta + (np.pi / np.sin(np.pi * u)) ** 2 - 8 * np.pi ** 2 * (ks * lamb * np.cos(2 * np.pi * ks * u)).sum()

    def dwp(u):
        u = reduce(u)
        return -2 * np.pi ** 3 * np.cos(np.pi * u) / np.sin(np.pi * u) ** 3 + 16 * np.pi ** 3 * (
            ks ** 2 * lamb * np.sin(2 * np.pi * ks * u)).sum()

    a = r + q * tau
    za = eta * a + np.pi / np.tan(np.pi * a) + 4 * np.pi * (lamb * np.sin(2 * np.pi * ks * a)).sum()
    g2v = 4 * np.pi ** 4 / 3 * (1 + 240 * (ks ** 3 * lamb).sum())
    for n, (e1, w) in eqs.items():
        hv = np.sqrt(12 * g2v + 0j) if n == 4 else 0.0
        vals = {P: wp(a), Q: dwp(a), g2: g2v, h: hv}
        poly = sp.Poly(w.as_expr().subs(vals), X)
        worst = 0.0
        for root in np.array(m.polyroots([m.mpmathify(complex(z)) for z in poly.all_coeffs()], maxsteps=300,
                                         extraprec=100), complex)[:3]:
            energy = complex(sp.solve(e1.subs(vals).subs(X, root), lam)[0])
            vecs = []
            for period, second in ((1, eta), (tau, tau * eta - 2j * np.pi)):
                start = 0.31 + 0.37 * tau

                def rhs(t, y, n=n, hv=hv, energy=energy, period=period, start=start):
                    u, y = start + t * period, y.reshape(3, 3)
                    al = n * n - 1
                    third = energy * y[0] + al / 2 * dwp(u) * y[0] - (hv - al * wp(u)) * y[1]
                    return (period * np.array([y[1], y[2], third])).ravel()

                sol = solve_ivp(rhs, (0, 1), np.eye(3, dtype=complex).ravel(), method="DOP853", rtol=1e-11, atol=1e-11)
                mono = sol.y[:, -1].reshape(3, 3)
                target = np.exp((za + root) * period - second * a)
                _, sv, vh = np.linalg.svd(mono - target * np.eye(3))
                worst = max(worst, sv[-1] / sv[0])
                vecs.append(vh[-1].conj())
            worst = max(worst, 1 - abs(np.vdot(*vecs)))
        print(f"(E) n = {n}: relative defect of the predicted common multipliers {worst:.1e}")
        ok = ok and worst < 1e-6
    return ok


def part_f():
    """n = 5 at a point of order two: X = 0, wp(a)^2 = -g_2, lam^2 from the second equation."""
    second = sp.expand(equations(5)[1].subs({X: 0, Q: 0, g2: -P ** 2}))
    square = sp.solve(second.subs(lam, sp.sqrt(sp.Symbol("t"))), sp.Symbol("t"))
    assert len(square) == 1
    print("(F) energy at order two: lam^2 =", square[0])
    ks = np.arange(1, 40)

    def eisenstein(tau):
        nome = np.exp(2j * np.pi * tau)
        lamb = nome ** ks / (1 - nome ** ks)
        return 4 * np.pi ** 4 / 3 * (1 + 240 * (ks ** 3 * lamb).sum()), 8 * np.pi ** 6 / 27 * (
            1 - 504 * (ks ** 5 * lamb).sum())

    def jay(tau):
        a, b = eisenstein(tau)
        return 1728 * a ** 3 / (a ** 3 - 27 * b ** 2)

    lo, hi = np.pi / 2, 2 * np.pi / 3                                # j falls from 1728 to 0 along the unit circle
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if jay(np.exp(1j * mid)).real > 432 / 169 else (lo, mid)

    def defect(tau, energy, signs):
        a, b = eisenstein(tau)
        point = 0.31 + 0.37 * tau

        def wp(x):
            nome, y = np.exp(2j * np.pi * tau), x - np.round(x.imag / tau.imag) * tau
            lamb = nome ** ks / (1 - nome ** ks)
            base = -np.pi ** 2 / 3 * (1 - 24 * (ks * lamb).sum()) + (np.pi / np.sin(np.pi * y)) ** 2
            deriv = -2 * np.pi ** 3 * np.cos(np.pi * y) / np.sin(np.pi * y) ** 3 + 16 * np.pi ** 3 * (
                ks ** 2 * lamb * np.sin(2 * np.pi * ks * y)).sum()
            return base - 8 * np.pi ** 2 * (ks * lamb * np.cos(2 * np.pi * ks * y)).sum(), deriv

        assert abs(wp(point)[1] ** 2 - 4 * wp(point)[0] ** 3 + a * wp(point)[0] + b) < 1e-7 * abs(b)
        rows = []
        for period, sign in zip((1, tau), signs):
            def rhs(t, y, period=period):
                p, d = wp(point + t * period)
                y = y.reshape(3, 3)
                return (period * np.array([y[1], y[2], energy * y[0] + 12 * d * y[0] + 24 * p * y[1]])).ravel()

            mono = solve_ivp(rhs, (0, 1), np.eye(3, dtype=complex).ravel(), method="DOP853", rtol=1e-11,
                             atol=1e-11).y[:, -1].reshape(3, 3)
            rows.append((mono - sign * np.eye(3)) / np.linalg.norm(mono))
        return np.linalg.svd(np.vstack(rows))[1][-1]

    tau, best = np.exp(1j * (lo + hi) / 2), []
    a, b = eisenstein(tau)
    level = -b / (5 * a)                                             # the root of 4 x^3 - g_2 x - g_3 with x^2 = -g_2
    energy = np.sqrt(complex(square[0].subs(P, level)))
    pairs = ((1, -1), (-1, 1), (-1, -1))
    for sign in (1, -1):
        best.append(min(defect(tau, sign * energy, pair) for pair in pairs))
    other = min(defect(tau + 0.03, energy * f, pair) for pair in pairs for f in (0.98, 1, 1.02))
    print(f"    j = {jay(tau).real:.6f}, energy {energy:.6f}: defect {max(best):.1e}; neighbouring lattice {other:.1e}")
    return max(best) < 1e-11 and other > 1e6 * max(best)


if __name__ == "__main__":
    first = part_a()
    e2, w2 = eliminate(2)[0], X
    e4, w4 = eliminate(4, h)
    e5, w5 = eliminate(5)
    print("(B) weights n-1, n+1 and (n^2-1)/3 confirmed for n = 4, 5; n = 2 gives X = 0:",
          sp.expand(e2 / e2.coeff(X)) == X)
    print("    W_4 =", sp.collect(w4.as_expr(), X))
    print("    W_5 =", sp.collect(w5.as_expr(), X))
    good = [first, sp.expand(e2 / e2.coeff(X)) == X, part_c(w4, w5), part_d(w5), part_e({4: (e4, w4), 5: (e5, w5)}),
            part_f()]
    print("ALL PASS" if all(good) else f"FAIL {good}")
    raise SystemExit(0 if all(good) else 1)

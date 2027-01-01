"""Ball arithmetic check of the explicit starting dimensions in Theorem 6 of polya-low-eigenvalues.tex.

For each pair (C, D) every quantity below is monotone in d, so one evaluation at d = D
covers all d >= D. The check is  r_up < r_low  in the notation of Section 8.
"""
from fractions import Fraction as Q

from flint import acb, arb, ctx

ctx.prec = 120
if not __debug__:
    raise RuntimeError("Run this certificate without -O or PYTHONOPTIMIZE")
CASES = [(Q(7, 4), 820), (Q(2), 1050), (Q(5, 2), 1750), (Q(3), 4000),
         (Q(7, 2), 22000), (Q(15, 4), 700000)]


def a(x):
    x = Q(x)
    return arb(x.numerator) / x.denominator


pi, e = arb.pi(), arb(1).exp()
W, T, S = a(Q(14, 5)), a(Q(13, 5)), a(Q(5, 9))
K, M, J0 = a(Q(339, 100)), a(Q(494, 125) * Q(6, 5)), a(Q(-309971, 39375))
M0 = 19 * T.exp() / 162


def up(x):
    """An exact number not smaller than any point of the ball x."""
    return arb(x.upper())


def low(x):
    return arb(x.lower())


def integral(f, lo, hi):
    return acb.integral(lambda z, _: f(z), acb(a(lo)), acb(a(hi)), rel_tol=arb(2) ** -60,
                        abs_tol=arb(2) ** -60).real


# M1 bounds x S(x) / t^2 for 0 < x < w.
M1 = a(Q(215, 100))
for i in range(4000):
    t = a(Q(2 * i + 1, 8000)) + arb(0, Q(1, 8000).__float__() * 1.001)
    assert W * (1 - t) * (4 * t**8 - a(Q(29, 20)) * t**2 + a(Q(14, 5)) * t + a(Q(361, 1000))) < M1


# Lower bounds for the first thirty zeros of Ai(-x), isolated in order by Arb.
ZEROS = [low(-arb.airy_ai_zero(n)) for n in range(1, 31)]
assert ZEROS[0] > 2 and all(x < y for x, y in zip(ZEROS, ZEROS[1:]))


def roots():
    """Bracket the zero of chi and the zero of 1 - s y - chi in (0, T)."""
    def chi(y):
        return 1 - (y - T).exp() - S * (T - y)

    def rest(y):
        return (y - T).exp() + S * T - 2 * S * y
    out = []
    for f, lo, hi in ((chi, Q(1, 2), Q(5, 2)), (rest, Q(0), Q(13, 5))):
        s = 1 if f(a(hi)) > 0 else -1
        assert s * f(a(hi)) > 0 and s * f(a(lo)) < 0
        for _ in range(40):
            mid = (lo + hi) / 2
            if s * f(a(mid)) > 0:
                hi = mid
            else:
                lo = mid
        assert s * f(a(hi)) > 0 and s * f(a(lo)) < 0 and hi - lo < Q(1, 10**11)
        out.append((lo + hi) / 2)
    return out


Y0, Y1 = roots()
PAD = a(Q(1, 10**8))       # covers |y - root| < 1e-11 and the tail y < -80


def moments(p):
    """Upper bounds for the six weighted integrals and for E1."""
    lam = 1 - 1 / p

    def absc(z, sgn):
        return sgn * (1 - (z - T).exp() - S * (T - z))

    def split(f_neg, f_pos):
        return up(integral(lambda z: f_neg(z, absc(z, -1)) * (lam * z).exp(), -80, 0)
                  + integral(lambda z: f_pos(z, absc(z, -1)) * z.exp(), 0, Y0)
                  + integral(lambda z: f_pos(z, absc(z, 1)) * z.exp(), Y0, Q(13, 5)) + PAD)
    d_neg, d_pos = (lambda z: 2 * (z * z - z)), (lambda z: z * z + z)
    out = {
        "a1": split(lambda z, c: d_neg(z) * c, lambda z, c: d_pos(z) * c),
        "a2": split(lambda z, c: d_neg(z) * c * c, lambda z, c: d_pos(z) * c * c),
        "b0": split(lambda z, c: c, lambda z, c: c),
        "b1": split(lambda z, c: -z * c, lambda z, c: z * c),
        "c2": split(lambda z, c: c * c, lambda z, c: c * c),
        "d2": split(lambda z, c: -z * c * c, lambda z, c: z * c * c)}

    def g(z):
        return -z * ((z - T).exp() + S * T - 2 * S * z)
    out["E1"] = up(integral(lambda z: g(z) * (lam * z).exp(), -80, 0)
                   + integral(lambda z: g(z) * z.exp(), Y1, Q(13, 5)) + PAD)
    return out


def limit_norm(gamma):
    """Upper bound for N(gamma), dropping erf beyond the angle 31/20."""
    def f(z):
        c = z.cos()
        return c * c * (4 + 5 * c * c) / (1 + 8 * c * c) * (acb(gamma) / c).erf()
    return up(32 * T.exp() / (81 * pi) * (19 * pi / 64 - integral(f, 0, Q(31, 20))))


def norm_bound(p, gamma, mom, b0):
    d, s = 2 * p, S
    h, k = (1 + T / p).sqrt(), (1 + 1 / p).sqrt()
    r2 = arb(2).sqrt()
    c = [(mom["a2"] + s * mom["a1"] + mom["d2"]) / p,
         (2 * s * mom["b1"] / pi.sqrt() + s * mom["b1"] * r2 * h + h * mom["c2"] / r2) / p,
         s * mom["b0"] / p.sqrt() + (s * mom["a1"] + s * mom["b1"] * k + s * mom["b0"] * h * h) / p,
         s * mom["b0"] * h * k / (r2 * p)]
    sin = 2 * gamma / b0
    assert sin < 1
    theta, cos = sin.asin(), (1 - sin * sin).sqrt()
    ell = ((1 + cos) / sin).log()
    ints = [pi / 2 - theta, 2 * gamma * ell, 4 * gamma**2 * cos / sin,
            4 * gamma**3 * (cos / sin**2 + ell)]
    main = limit_norm(gamma) + 2 * theta / pi * (M0 * (-b0 * b0 / 4).exp()
                                                 + sum(x * b0**i for i, x in enumerate(c)))
    main += 2 / pi * sum(x * y for x, y in zip(c, ints))
    return up((4 / (d + 2)).exp() * main + 4 * ((4 / d).exp() - 1) * M0)


def trace_bound(d, beta):
    """U_d(beta) of Proposition 'explicit' with J = len(ZEROS) - 1."""
    eta, c, J = 1 - 1 / (d - 2)**2, beta.root(3), len(ZEROS) - 1

    def g(s):
        assert s < (d - 2) / 2
        return ((d / 2).log() * s + ((d - 1) / 2 - s).lgamma() - ((d - 1) / 2).lgamma()).exp() * (
            1 + (2 * beta * (d - 1 - 2 * s) / (pi * (d - 2 - 2 * s))).sqrt() / d)
    sig = c * eta / 4
    th = 1 / (2 * (pi * sig).sqrt())
    top = ZEROS[J]
    ee = c * eta * top / 2
    E = 2 * (pi * beta).sqrt() * (-beta / 6 + 3 * beta / (2 * d) + beta / (4 * d * d)
                                  + beta / (12 * (1 - beta / (6 * d)))).exp()
    head = sum((-c * eta * x).exp() * g(2 * c * eta * x / 3) for x in ZEROS[:J])
    third = arb(1) / 3
    rest = (-3 * c * eta * top / 4).exp() * (
        g(ee) + th * g(ee + third) + g(ee + 2 * third) / sig + th * g(ee + 1) / sig)
    return up(E * (head + rest))


def riesz_bound(d, C):
    p = d / 2
    G = up(((pi * d).log() / d + 1 / (3 * d * d)).exp())
    best = None
    for j in range(8, 60):
        om = 1 - arb(j) / 10 / d.sqrt()
        om = arb(om.mid())
        q = p + 3
        gap = 1 - om - 1 / q
        if not (om > a(Q(1, 2)) and gap > 0):
            continue
        tail = (-q * (om - 1 - om.log())).exp() / ((2 * pi * q).sqrt() * gap)
        if not tail < a(Q(1, 2)):
            continue
        beta = low(om * e * e / (2 * a(C) * G * G * (1 + W / p)))
        val = up(2 * W.exp() / W**2 * (1 + W / p)**2 / ((1 + 1 / p) * (1 + 2 / p))
                 * trace_bound(d, beta) / (1 - tail))
        if best is None or val < best:
            best = val
    return best, G


def margin(C, D):
    d = arb(D)
    p = d / 2
    r_up, G = riesz_bound(d, C)
    gamma = low(e / (4 * (2 * a(C)).sqrt()) / G)
    mom = moments(p)
    N = None
    for b0 in (2, 3, 4, 5, 6, 7):
        v = norm_bound(p, gamma, mom, arb(b0))
        if N is None or v < N:
            N = v
    r_low = low(1 - (J0 + M * M * N / 4 + 2 * M * mom["E1"] / p + 4 * M1 * r_up / p) / K)
    return r_low, r_up, N


if __name__ == "__main__":
    for C, D in CASES:
        r_low, r_up, N = margin(C, D)
        assert r_up < r_low, (C, D, r_up, r_low)
        print(f"C = {C}, d >= {D}: r <= {float(r_up):.6f} < {float(r_low):.6f} <= r, norm bound {float(N):.5f}")
    print("PASS")

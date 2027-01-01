"""Ball arithmetic check of the explicit starting dimensions in Theorem 6 of polya-low-eigenvalues.tex.

For each pair (C, D) every quantity below is monotone in d, so one evaluation at d = D
covers all d >= D. The check is  r_up < r_low  in the notation of Section 8.
"""
from fractions import Fraction as Q
from math import comb

from flint import acb, arb, ctx

ctx.prec = 120
if not __debug__:
    raise RuntimeError("Run this certificate without -O or PYTHONOPTIMIZE")
CASES = [(Q(3, 2), 160), (Q(7, 4), 200), (Q(2), 250), (Q(5, 2), 420),
         (Q(3), 850), (Q(7, 2), 3700), (Q(15, 4), 67000), (Q(19, 5), 5200000)]


def a(x):
    x = Q(x)
    return arb(x.numerator) / x.denominator


pi, e = arb.pi(), arb(1).exp()
W, T, S = a(Q(14, 5)), a(Q(13, 5)), a(Q(5, 9))
K, M, J0 = a(Q(847, 250)), a(Q(494, 125) * Q(6, 5)), a(Q(-309971, 39375))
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
M1 = a(Q(43, 20))
# Exact degree-nine Bernstein coefficients for 5000 (M1 - x S(x) / t^2).
s_poly = [361, 2800, -1450, 0, 0, 0, 0, 0, 4000]
poly = [10750 - 14*s_poly[0]] + [14*(u-v) for u, v in zip(s_poly, s_poly[1:]+[0])]
for index, threshold in enumerate([167, 116, 2633]):
    left = Q(index, 3)
    for j in range(10):
        coefficient = sum(poly[k]*comb(k, i)*left**(k-i)*Q(1, 3)**i *
                          Q(comb(j, i), comb(9, i))
                          for k in range(10) for i in range(min(j, k)+1))
        assert coefficient > threshold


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
        out.append(a(lo).union(a(hi)))
    return out


Y0, Y1 = roots()


def moments(p):
    """Integrate the polynomial-exponential pieces, including the infinite tail."""
    lam = 1 - 1 / p

    def moment(rate, n, left, right):
        # Integral of y^n exp(rate*y). None means minus infinity.
        def primitive(x):
            if x is None:
                return arb(0)
            poly = 1 / rate
            for j in range(1, n + 1):
                poly = (x**j - j * poly) / rate
            return poly * (rate * x).exp()
        return primitive(right) - primitive(left)

    def chi(n, rate, left, right):
        return ((1 - S*T) * moment(rate, n, left, right)
                + S * moment(rate, n+1, left, right)
                - (-T).exp() * moment(rate+1, n, left, right))

    def absolute(n):
        # chi is negative below Y0 and positive from Y0 to T.
        return (-(-1)**n * chi(n, lam, None, 0)
                - chi(n, arb(1), 0, Y0) + chi(n, arb(1), Y0, T))

    def correction(rate, left, right):
        # -y (1 - s*y - chi) on the two intervals where it is positive.
        return (2*S * moment(rate, 2, left, right)
                - S*T * moment(rate, 1, left, right)
                - (-T).exp() * moment(rate+1, 1, left, right))

    return {"a1": up(absolute(2)/2), "b0": up(absolute(0)), "b1": up(absolute(1)),
            "E1": up(correction(lam, None, 0) + correction(arb(1), Y1, T))}


def limit_norm(gamma):
    """Upper bound for N(gamma), dropping erf beyond the angle 31/20."""
    def f(z):
        c = z.cos()
        return c * c * (4 + 5 * c * c) / (1 + 8 * c * c) * (acb(gamma) / c).erf()
    return up(32 * T.exp() / (81 * pi) * (19 * pi / 64 - integral(f, 0, Q(31, 20))))


def norm_bound(p, gamma, mom, b0):
    d, s = 2 * p, S
    h = (1 + T / p).sqrt()
    c = [((s/e) * mom["a1"]) / p,
         2 * s * mom["b1"] / (pi.sqrt() * p),
         s * mom["b0"] * (1 / arb(2).sqrt() + h**2) / p,
         s * mom["b0"] * (a(Q(1, 2)) + h / p) / (pi.sqrt() * p)]
    sin = 2 * gamma / b0
    assert sin < 1
    theta, cos = sin.asin(), (1 - sin * sin).sqrt()
    ell = ((1 + cos) / sin).log()
    ints = [pi / 2 - theta, 2 * gamma * ell, 4 * gamma**2 * cos / sin,
            4 * gamma**3 * (cos / sin**2 + ell)]
    main = limit_norm(gamma) + 2 * theta / pi * (M0 * (-b0 * b0 / 4).exp()
                                                 + sum(x * b0**i for i, x in enumerate(c)))
    main += 2 / pi * sum(x * y for x, y in zip(c, ints))
    return up(main + 3 * M0 / d)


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
    # (1 + w/p)^(p+2) < e^w (1 + 1/p)(1 + 2/p) for p >= 80
    assert d >= 160 and 2 * W - 3 - W**2 / (2 * (1 + W / 80)) + arb(5) / 160 < 0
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
        val = up(2 * W.exp() / W**2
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
    # Bounds printed in the manuscript, rounded outwards.
    upper = ['1.3048', '1.3762', '1.4390', '1.5371', '1.6092', '1.6517', '1.65611', '1.652809']
    lower = ['1.3158', '1.3973', '1.4549', '1.5445', '1.6109', '1.6526', '1.65625', '1.652817']
    assert (1 - S)**2 < S/e
    for (C, D), hi, lo in zip(CASES, upper, lower, strict=True):
        r_low, r_up, N = margin(C, D)
        assert r_up < a(hi) < a(lo) < r_low, (C, D, r_up, r_low)
        print(f"C = {C}, d >= {D}: r <= {float(r_up):.6f} < {float(r_low):.6f} <= r, norm bound {float(N):.5f}")
    print("PASS")

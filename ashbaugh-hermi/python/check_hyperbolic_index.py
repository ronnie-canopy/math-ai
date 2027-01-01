#!/usr/bin/env python3
"""Certified radial inequalities for tex/every-index.tex, "Every index in hyperbolic three-space", 0 < R <= 12.

Checks, in ball arithmetic (python-flint), that with c = omega*(delta*sinh(R)^2 - 2)/3 the scaled function R^2 X_c
is positive on 0 <= r <= R, that R^2 X_1 is positive there too, and that the two exterior conditions hold.
The boxes cover R = 0, where everything is the Euclidean limit.
The draft has a proof by hand for every R in that section, so this part is an independent check.
The hand proof in the hyperbolic plane uses only the levels at eleven radii from this file (level_table).
The flow certificate below 6 and the test from 6 to 12 check the plane inequality independently of that proof.
The lemma behind the flow certificate is recorded in notes/literature-review-dec29.md, eighteenth reading.
The four-space certificate covers 3 <= R <= 10 by radial log derivatives. Run with --four alone for that part.
Run with --quick for the level table and a comparison of the formulas with direct values.
"""
import sys
import time
from fractions import Fraction as Q
from functools import lru_cache
from multiprocessing import Pool

from flint import acb, arb, ctx, fmpq

if not __debug__:
    raise RuntimeError("Run the check with assertions enabled.")

ctx.prec = 80
PI = arb.pi()
# (left end, right end, width of the R boxes, omega)
RANGES = [(Q(0), Q(1, 2), Q(1, 100), Q(97, 100)), (Q(1, 2), Q(3, 2), Q(1, 50), Q(9, 10)),
          (Q(3, 2), Q(3), Q(1, 50), Q(4, 5)),
          (Q(3), Q(5), Q(1, 50), Q(1, 2)), (Q(5), Q(12), Q(1, 50), Q(1, 3))]
N = 40                                                                        # terms kept in the two sums


def ball(q):
    return arb(fmpq(Q(q).numerator, Q(q).denominator))


def hull(a, b):
    return a.union(b)


def low(x):
    return x.lower()


def high(x):
    return x.upper()


def tanhc(z):
    return arb(1) if z == 0 else z.tanh() / z                        # tanh z / z, decreasing


# (r coth r - 1)/r^2 at z = r^2, decreasing
def coth_part(z):
    if z == 0:
        return arb(1) / 3
    r = z.sqrt()
    return (r * r.coth() - 1) / z


# (1 - r^2/sinh^2 r)/r^2 at z = r^2, decreasing
def sinh_part(z):
    if z == 0:
        return arb(1) / 3
    r = z.sqrt()
    return (1 - z / r.sinh() ** 2) / z


def cot_sum(u):                                                               # sum_{n>=2} 1/(n^2-u), increasing
    if u == 0:
        return PI * PI / 6 - 1
    if u == 1:
        return arb(3) / 4
    u = ball(u)
    r = u.sqrt()
    return (1 - PI * r * (PI * r).cot()) / (2 * u) - 1 / (1 - u)


class Radius:
    """All quantities that depend on R only, for R in [Ra, Rb]."""

    def __init__(self, Ra, Rb, omega):
        ra, rb = ball(Ra), ball(Rb)
        R = hull(ra, rb)
        self.zero, self.ra, self.rb, self.R, self.omega = Ra == 0, ra, rb, R, ball(omega)
        t = hull(tanhc(ra), tanhc(rb))
        x = hull(PI, 3 * PI / 2)              # x = kR solves x = pi + atan(x t)
        for _ in range(60):
            x = PI + (x * t).atan()
        self.gap = x * x - PI * PI                                            # R^2 delta
        shc = hull(arb(1) if Ra == 0 else ra.sinh() / ra, rb.sinh() / rb)
        shc2 = shc * shc
        self.c = self.omega * (self.gap * shc2 - 2) / 3
        self.real, self.imag = [], []
        for n in range(2, N + 1):
            y = hull(n * PI / x, (n + arb(1) / 2) * PI / x)
            for _ in range(25):                                               # each step keeps an enclosure of the root
                y = (n * PI + (x * y * hull(tanhc(low(ra * low(y))), tanhc(high(rb * high(y))))).atan()) / x
            self.real.append((arb(n * n), y * y))
        for j in range(1, N + 1):
            e = hull(j * PI, (j + arb(1) / 2) * PI)
            for _ in range(25):                                               # each step keeps an enclosure of the root
                top = tanhc(low(low(x) * low(e) / rb))
                bottom = arb(0) if Ra == 0 else tanhc(high(high(x) * high(e) / ra))
                e = j * PI + (e * hull(bottom, top)).atan()
            self.imag.append(((j * PI) ** 2, e * e))
        self.tail = (2 * (high(x) / PI) ** 4 / (arb(81) / 100) / (3 * arb(N) ** 3),
                     2 * rb ** 4 / PI ** 4 / (3 * arb(N) ** 3))
        k = hull(arb(1) if Ra == 0 else ra * ra.coth(), rb * rb.coth())
        th = 2 / self.c   # k = R coth R
        self.exterior = bool(self.c > 1 and self.gap - th * (PI ** 2 + k ** 2) - (1 + self.c / 2 - 1 / self.c) / shc2
                             > 0
                             and self.gap - th * (PI ** 2 + ((7 * k - 3 * R) / 4) ** 2) > 0)

    def sums(self, u):
        """The two increasing/decreasing parts of H at an exact u."""
        u = ball(u)
        R2 = self.R ** 2
        a = b = arb(0)
        for n2, y2 in self.real:
            a += 1 / ((y2 - 1) * (y2 - u)) - 1 / ((n2 - 1) * (n2 - u))
        for j2, e2 in self.imag:
            b += (e2 - j2) * (e2 + j2 + R2 * (1 + u)) / ((j2 + R2) * (j2 + R2 * u) * (e2 + R2) * (e2 + R2 * u))
        return 2 * a + hull(arb(0), self.tail[0]), 2 * R2 * R2 * b + hull(arb(0), self.tail[1])

    def positive(self, ua, ub, sa, sb):
        """True if R^2 X_1 > 0 and R^2 X_c > 0 are certified for u = (r/R)^2 in [ua, ub]."""
        u = hull(ball(ua), ball(ub))
        v = 1 - u
        H = hull(sa[0], sb[0]) - hull(sa[1], sb[1])
        tau = 1 + u * H
        za = low(self.ra ** 2 * ball(ua)) if ua else arb(0)
        zb = high(self.rb ** 2 * ball(ub))
        R2 = self.R ** 2
        c2 = R2 * hull(coth_part(za), coth_part(zb))
        s2 = R2 * hull(sinh_part(za), sinh_part(zb))
        rest = 8 * tau + (8 * hull(cot_sum(ua), cot_sum(ub)) + 2 * c2) * v * tau + 2 * (1 - v * H - s2) - self.gap
        square = s2 - 1 - v + v * v * H * (2 + u * H)                         # ((rq)^2 - r^2/sinh^2 r)/u
        if not square + rest > 0:
            return False
        if square > 0 or self.c * square + rest > 0:
            return True              # c > 1
        if ua < Q(1, 5):
            return False
        ta, tb = ball(ua).sqrt(), ball(ub).sqrt()                             # combine the exponentials in c and sinh

        def ratio(R, t):
            return 1 / t ** 2 if R == 0 else (R.sinh() / (R * t).sinh()) ** 2

        def inv(R, t):
            return 1 / t ** 2 if R == 0 else (R / (R * t).sinh()) ** 2
        loss = self.omega / 3 * (self.gap * hull(ratio(self.ra, tb), ratio(self.rb, ta))
                                 - 2 * hull(inv(self.ra, ta), inv(self.rb, tb)))
        root = low(v) * low(tau) if low(v) > 0 and low(tau) > 0 else arb(0)
        return bool(low(self.c) * root * root / high(u) - loss + rest > 0)


def run(job):
    Ra, Rb, omega, depth = job
    box = Radius(Ra, Rb, omega)
    count = 0
    ok = box.exterior
    cache = {}
    stack = [(Q(i, 16), Q(i + 1, 16)) for i in range(16)] if ok else []
    while stack:
        ua, ub = stack.pop()
        count += 1
        for w in (ua, ub):
            if w not in cache:
                cache[w] = box.sums(w)
        if box.positive(ua, ub, cache[ua], cache[ub]):
            continue
        if ub - ua < Q(1, 1000):
            ok = False
            break
        m = (ua + ub) / 2
        stack += [(ua, m), (m, ub)]
    if ok:
        return 1, count, []
    if depth == 0:
        return 1, 0, [(float(Ra), float(Rb))]
    m = (Ra + Rb) / 2
    p, q = (run((l, r, omega, depth - 1)) for l, r in ((Ra, m), (m, Rb)))
    return p[0] + q[0], p[1] + q[1], p[2] + q[2]


def compare():
    """Independent check of the product formula and of X_c against the definitions, in mpmath."""
    import mpmath as mp
    mp.mp.dps = 50
    worst = 0
    for R, omega in ((Q(1, 10), Q(97, 100)), (Q(2), Q(4, 5)), (Q(12), Q(1, 3))):
        box = Radius(R, R, omega)
        r0 = mp.mpf(R.numerator) / R.denominator
        a = mp.pi / r0
        k = mp.findroot(lambda x: mp.sin(x) - x / r0 * mp.tanh(r0) * mp.cos(x),
                        (mp.pi + mp.mpf(10) ** -9, 1.49999 * mp.pi), solver='anderson', tol=1e-60) / r0
        for u in (Q(1, 100), Q(1, 2), Q(24, 25)):
            p, m = box.sums(u)
            H = p - m
            v = 1 - ball(u)
            value = v * (1 + ball(u) * H)
            r = r0 * mp.sqrt(mp.mpf(u.numerator) / u.denominator)

            def f1(r):
                return mp.log((mp.coth(r) * mp.sin(k * r) - k * mp.cos(k * r)) / mp.sin(a * r))
            worst = max(worst, abs(float(value.mid()) - float(r * mp.diff(f1, r))))
            assert value.rad() < 1e-2
    print('product formula against the definition, largest difference', '%.1e' % worst)
    return worst < 1e-2


# ---------------------------------------------------------------- hyperbolic plane
def bisect(f, a, b, n):                                                       # certified signs f(a) > 0 > f(b)
    assert f(ball(a)) > 0 and f(ball(b)) < 0
    for _ in range(n):
        m = (a + b) / 2
        v = f(ball(m))
        if v > 0:
            a = m
        elif v < 0:
            b = m
        else:
            break
    return a, b


AL = hull(*map(ball, bisect(lambda z: z.bessel_j(0), Q(24, 10), Q(25, 10), 40)))   # first zeros of J_0 and J_1
BE = hull(*map(ball, bisect(lambda z: z.bessel_j(1), Q(38, 10), Q(39, 10), 40)))
assert AL ** 2 > ball(Q(5783185, 10 ** 6)) and AL ** 2 < ball(Q(5783186, 10 ** 6))
assert BE ** 2 > ball(Q(14681970, 10 ** 6)) and BE ** 2 < ball(Q(14681971, 10 ** 6))


def regular(R, lam, n):
    """The regular radial solution of degree n = 0, 1 at level lam, at radius R and up to a positive factor."""
    z = acb(-((ball(R) / 2).sinh() ** 2))
    ia = acb(ball(Q(1, 4)) - lam).sqrt()
    h = acb(ball(Q(2 * n + 1, 2)))
    return z.hypgeom_2f1(h + ia, h - ia, acb(1 + n)).real


LEVELS = {}


def levels(R):
    """Enclosures of R^2 lambda_1 and R^2 lambda_2 at an exact radius. The brackets are proved in the draft."""
    if R == 0:
        return AL ** 2, BE ** 2
    if R not in LEVELS:
        R2 = R * R
        e = Q(1, 1000)
        old = ctx.prec
        ctx.prec = 110
        ends = ((Q(5783185, 10 ** 6) + R2 / 4 - e, Q(5783186, 10 ** 6) + R2 / 3 + e),
                (Q(14681970, 10 ** 6) - e, Q(14681971, 10 ** 6) + R2 / 4 + e))
        out = [bisect(lambda x: regular(R, x / ball(R2), n), l, u, 36) for n, (l, u) in enumerate(ends)]
        ctx.prec = old
        LEVELS[R] = tuple(hull(ball(a), ball(b)) for a, b in out)
    return LEVELS[R]


def level_table():
    """The levels in the table for the hand proof in the plane up to radius 6, correct within .0006."""
    from check_spherical_ppw import PLANE_ROWS
    for line in PLANE_ROWS.strip().splitlines():
        R, first, gap = map(Q, line.split()[:3])
        a, b = levels(R)
        e = ball(Q(6, 10 ** 4))
        assert abs(a - ball(first)) < e and abs(b - a - ball(gap)) < e
    print('plane: level table of the hand proof certified')
    return True


def sinhc(R, f):
    return ball(f) if R == 0 else (ball(R) * ball(f)).sinh() / ball(R)   # sinh(Rf)/R, increasing in both


def tail(R):
    return arb(1) if R == 0 else 2 * ball(R) / ((2 * ball(R)).exp() - 1)     # R (coth R - 1), decreasing


# -W'/W for the unit disk, over f, increasing
def flat(f):
    if f not in FLAT:
        FLAT[f] = high(AL * (ball(f) * AL).bessel_j(1) / (ball(f) * (ball(f) * AL).bessel_j(0)))
    return FLAT[f]


FLAT = {}


def flow(X, c, cd, g, l, d, m):
    """V and its derivative along the flow, divided by tau and tau^2, in scaled variables with g = 1/tau."""
    P = d * X + m
    E = P / (2 * X + (4 * X * X + m * g * g * P).sqrt())
    e = E * g
    k = 4 * E - d
    h = 2 * E - d
    G = l * g * g - 2 * c * g + X
    g2 = g * g
    v = 2 * (c + e) * k * g + 2 * m * E * h * g2 + 4 * X * (k / m + h) + 4 * E * G
    ed = -X * (8 * E * c * g + 4 * E * G - 2 * d * c * g) / (2 * m * E * g2 + 4 * X)
    Z = E * G + ed
    w = (2 * (cd + ed) * k * g2 + 8 * (c + e) * Z * g + 2 * m * (ed * h * g2 + 2 * E * g2 * Z)
         + 4 * (2 * X * c * g + X * G) * (k / m + h)
         + 4 * X * (4 / m + 2) * Z + 4 * (ed * G + E * (-2 * cd * g2 - 2 * c * G * g + 2 * X * c * g + 2 * X * G)))
    return v, w


def plane(job):
    """One radius interval. Below 6 the sign change of V,
    from 6 on the bound s q >= 1 up to R - 1/4 and the last quarter."""
    Ra, Rb, depth = job
    la, lb = levels(Ra), levels(Rb)
    l1, l2 = hull(la[0], lb[0]), hull(la[1], lb[1])
    d = l2 - l1
    R = hull(ball(Ra), ball(Rb))
    R2 = R * R
    c = max(Q(201, 100), Q(round(2200 * float((l1 / d).mid())), 1000))
    cc = ball(c)
    m = cc - 1
    th = 2 / cc
    SR = hull(1 / sinhc(Ra, 1) ** 2, 1 / sinhc(Rb, 1) ** 2)
    K = hull(tail(Ra), tail(Rb))
    good = d - th * l1 - (1 + cc / 2) * SR > 0 and d - th * l1 - th * K * (R + K) > 0
    good = good and d - (1 + 3 * cc) * SR > 0 and (cc + 3) * l1 - (cc + 1) * d > 0
    if good and Ra >= 6:
        a = (l1 / R2 - ball(Q(1, 4))).sqrt()
        D = d / R2
        rho = l1 / d
        r0 = low((2 * rho - 1).acosh())
        n = 40
        end = ball(Rb - Q(1, 4))
        good = good and low(D) * r0.sinh() ** 2 > 1

        def J(x):
            return (x / 2 - (2 * a * x).sin() / (4 * a)) / (a * x).sin() ** 2   # increasing in x
        for i in range(n):
            left = low(r0 + (end - r0) * i / n)
            right = high(r0 + (end - r0) * (i + 1) / n)
            far = ball(Rb) - left
            # supremum of sin^2(ay)/sin^2(ax), 0 <= y <= x
            s2 = 1 if a * far < arb.pi() / 2 else 1 / (a * far).sin() ** 2
            good = good and left.sinh() * (low(D) * J(ball(Ra) - right) - (left.coth() - 1) * s2) > 1
        last = ball(Ra - Q(1, 4))
        q2 = last.sinh() ** 2
        u = 1 - (a * a + 1 / (4 * q2)) / 32 - last.coth() / 8
        good = good and (D * q2 - 1) * u / 3 > cc and D * R.sinh() ** 2 - 1 > 2 * cc
        return (1, n, []) if good else split(job)
    if not good:
        return split(job)
    count = 0
    stack = [(Q(i, 10), Q(i + 1, 10), Q(0), Q(1)) for i in range(10)]
    while stack:
        fa, fb, ga, gb = stack.pop()
        count += 1
        if count > 60000:
            return split(job)
        X = hull(sinhc(Ra, fa) ** 2, sinhc(Rb, fb) ** 2)
        C = hull((ball(Ra) * ball(fa)).cosh(), (ball(Rb) * ball(fb)).cosh())
        p = low(l1) / 2                                                       # the two bounds for tau, times R^2
        # tanh(Rf) increases and tanh(Rf)/R decreases in R
        t0, t1 = (ball(Ra) * ball(fa)).tanh(), (ball(Rb) * ball(fa)).tanh() / ball(Rb)
        lower = p * (1 + (t0 ** 2 + p * t1 ** 2) / 4)
        gmax = high(C) / low(lower)
        gmin = 1 / (flat(fb) + ball(Rb) ** 2 / 6) if fb < 1 else arb(0)
        v, w = flow(X, C, R2 * X, gmin + (gmax - gmin) * hull(ball(ga), ball(gb)), l1, d, m)
        if v > 0 or v < 0 or w < 0:
            continue
        if fb - fa < Q(1, 2 ** 24):
            return split(job)
        if 8 * (fb - fa) > gb - ga:
            f = (fa + fb) / 2
            stack += [(fa, f, ga, gb), (f, fb, ga, gb)]
        else:
            g = (ga + gb) / 2
            stack += [(fa, fb, ga, g), (fa, fb, g, gb)]
    return 1, count, []


def split(job):
    Ra, Rb, depth = job
    if depth == 0:
        return 1, 0, [(float(Ra), float(Rb))]
    m = (Ra + Rb) / 2
    p, q = plane((Ra, m, depth - 1)), plane((m, Rb, depth - 1))
    return p[0] + q[0], p[1] + q[1], p[2] + q[2]


def compare_plane():
    """Independent check: the levels, the flow, s q > e (that is X_c > 0) and the sign change of V,
    from Legendre functions in mpmath."""
    import mpmath as mp
    mp.mp.dps = 30
    worst = 0
    for R in (Q(1, 2), Q(2), Q(5)):
        l1, l2 = (mp.mpf(float(x.mid())) / (R.numerator / mp.mpf(R.denominator)) ** 2 for x in levels(R))
        r0 = mp.mpf(R.numerator) / R.denominator

        def P(l, n, r):
            return mp.legenp(mp.mpf(-1) / 2 + 1j * mp.sqrt(l - mp.mpf(1) / 4), -n, mp.cosh(r), type=3).real
        d = l2 - l1
        c = max(mp.mpf('2.01'), mp.mpf('2.2') * l1 / d)
        m = c - 1
        last = None
        for i in range(1, 20):
            r = r0 * i / 20
            h = r0 / 1000

            def at(r):
                T = -mp.diff(lambda x: mp.log(P(l1, 0, x)), r)
                q = mp.diff(lambda x: mp.log(P(l2, 1, x)), r) + T
                s = mp.sinh(r)
                x = s * s
                tau = T / s
                e = (d * x + m) / (2 * x * tau + mp.sqrt(4 * x * x * tau ** 2 + m * (d * x + m)))
                k = 4 * tau * e - d
                H = 2 * tau * e - d
                V = 2 * (mp.cosh(r) + e) * k + 2 * m * e * H + 4 * x * tau * (k / m + H) + 4 * e * (
                    l1 - 2 * mp.cosh(r) * tau + x * tau ** 2)
                return V, tau, s * q - e
            V, tau, gap = at(r)
            assert gap > 0
            dV = mp.sinh(r) * (at(r + h)[0] - at(r - h)[0]) / (2 * h)
            z = ball(R) ** 2
            x = mp.sinh(r) ** 2

            def f(y):
                return arb(mp.nstr(y, 25))
            v, w = flow(f(x) / z, f(mp.cosh(r)), f(x), 1 / (f(tau) * z), f(l1) * z, f(d) * z, f(m))
            t = f(tau) * z
            worst = max(worst, abs(float((v * t / z).mid()) / float(V) - 1),
                        abs(float((w * t * t / z).mid()) / float(dV) - 1) if abs(dV) > .01 else 0)
            assert last is None or not last < 0 < V
            last = V
    print('plane: flow formulas against the radial equations, largest relative difference', '%.1e' % worst)
    return worst < 1e-2


# ---------------------------------------------------------------- hyperbolic four-space
def hyper4(r, k, n, deriv=False):
    z = acb(-((r / 2).sinh() ** 2))
    u = arb(3) / 2 + n
    a = acb(u, k)
    b = acb(u, -k)
    f = z.hypgeom_2f1(a, b, acb(2 + n)).real
    if not deriv:
        return f
    assert f > 0
    return (
        u * r.coth()
        - r.sinh()
        / 2
        * (u * u + k * k)
        / (2 + n)
        * z.hypgeom_2f1(a + 1, b + 1, acb(3 + n)).real
        / f
    )


@lru_cache(None)
def four_frequency(R, n):
    # The second scaled frequency is at least 2 pi in either radial equation.
    r = ball(R)
    lo, hi = bisect(lambda x: hyper4(r, x / r, n), Q(3), Q(53, 10), 36)
    assert hi - lo < Q(1, 10**10)
    return hull(ball(lo), ball(hi))


@lru_cache(None)
def four_slope(R, t, n):
    r = ball(R)
    v = r * hyper4(r * ball(t), four_frequency(R, n) / r, n, True)
    assert v.is_finite(), (R, t, n)
    return v


def four_cell(l, h):
    L, H = ball(l), ball(h)
    R = hull(L, H)
    a, b = [hull(four_frequency(l, j), four_frequency(h, j)) for j in range(2)]
    gap = (b * b - a * a) / (R * R)
    lam = arb(9) / 4 + (a / R) ** 2
    c = ball(Q(13, 5)) * lam / gap
    theta = 2 / c
    if not (
        gap > 0
        and c > 3
        and lam - 2 > gap * (1 + ball(Q(1, 2)).cosh())
        and gap * (L - ball(Q(3, 20))).sinh() ** 2 > 3 * (c + 1)
        and gap
        > theta * (lam + 9 * L.coth() * (L.coth() - 1)) + (3 + c / 2) / L.sinh() ** 2
        and (a / L) ** 2 < 2
    ):
        return None
    count = 0

    # U and V are decreasing in both scaled distance and ball radius.
    def test(x, y, level):
        nonlocal count
        X, Y = ball(x), ball(y)
        t = hull(X, Y)
        if H * Y <= ball(Q(1, 2)) or H * (1 - X) <= ball(Q(3, 20)):
            return True
        if x == 0 or y == 1:
            return split(x, y, level)
        r = t * R
        C = R * r.coth()
        S = (R / r.sinh()) ** 2
        U = hull(four_slope(h, y, 0), four_slope(l, x, 0))
        V = hull(four_slope(h, y, 1), four_slope(l, x, 1))
        # Second derivative enclosure, linear interpolation of the difference
        u1 = 3 * S / 4 - a * a - U * U
        v1 = 15 * S / 4 - b * b - V * V
        second = -6 * C * S - 2 * V * v1 + 2 * U * u1
        lo = (
            min(low(four_slope(h, i, 1) - four_slope(l, i, 0)) for i in [x, y])
            - abs(second).upper() * (Y - X) ** 2 / 8
        )
        if lo > 0 and (
            lo**2 > S
            or (
                (c + 1) * lo**2 - (c - 3) * S + (2 * C - 4 * U) * lo > b * b - a * a
                and (c + 1) * lo + C - 2 * U > 0
            )
        ):
            count += 1
            return True
        return split(x, y, level)

    def split(x, y, level):
        if level >= 12:
            return False
        mid = (x + y) / 2
        return test(x, mid, level + 1) and test(mid, y, level + 1)

    if test(Q(0), Q(1), 0):
        return count
    return None


def four_interval(arg):
    l, h, depth = arg
    n = four_cell(l, h)
    if n is not None:
        return 1, n
    assert depth < 13, (l, h, depth)
    m = (l + h) / 2
    u, v = four_interval((l, m, depth + 1))
    a, b = four_interval((m, h, depth + 1))
    return u + a, v + b


def verify_four():
    # Negative control. The second exterior inequality fails at 2 for this c.
    assert four_cell(Q(2), Q(2)) is None
    assert four_frequency(Q(10), 1) < ball(Q(359, 100))
    results = [four_interval((Q(j, 8), Q(j + 1, 8), 0)) for j in range(24, 80)]
    radii, interior = map(sum, zip(*results))
    print(
        "four-space, 3 <= R <= 10:",
        radii,
        "radius boxes,",
        interior,
        "interior boxes certified",
    )
    four_slope.cache_clear()
    four_frequency.cache_clear()


if __name__ == '__main__':
    if "--four" in sys.argv:
        verify_four()
        sys.exit(0)
    start = time.time()
    good = compare()
    good = compare_plane() and level_table() and good
    if '--quick' not in sys.argv:
        verify_four()
        jobs = [(a + i * h, a + (i + 1) * h, w, 6) for a, b, h, w in RANGES for i in range(int((b - a) / h))]
        with Pool(8) as pool:
            res = pool.map(run, jobs[::-1], chunksize=1)
        bad = sum((r[2] for r in res), [])
        print('space, 0 < R <= 12:', sum(r[0] for r in res), 'radius boxes,', sum(r[1] for r in res),
              'inner boxes, failures', bad[:5])
        good = good and not bad
        jobs = [(a + i * h, a + (i + 1) * h, 5) for a, b, h in ((Q(0), Q(6), Q(1, 40)), (Q(6), Q(12), Q(1, 20)))
                for i in range(int((b - a) / h))]
        with Pool(8) as pool:
            res = pool.map(plane, jobs, chunksize=1)
        for low_radius, high_radius in ((0, 6), (6, 12)):
            group = [result for (a, b, _), result in zip(jobs, res) if low_radius <= a and b <= high_radius]
            assert group and sum(b-a for a, b, _ in jobs if low_radius <= a and b
                                 <= high_radius) == high_radius-low_radius
            bad = sum((r[2] for r in group), [])
            print(f'plane, {low_radius} < R <= {high_radius}:', sum(r[0] for r in group), 'radius boxes,',
                  sum(r[1] for r in group), 'inner boxes, failures', bad[:5])
            good = good and not bad
    print('PASS' if good else 'FAIL', round(time.time() - start, 1), 's')
    sys.exit(not good)

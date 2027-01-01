#!/usr/bin/env python3
"""Certified radial inequalities in hyperbolic six-space for ball radii 0 < R <= 6.5 (ball arithmetic, python-flint).

Supports the twenty-fourth reading in notes/literature-review-dec29.md, which has the reduction and the hand argument
for R >= 4d. Theorem 4.2 of tex/every-index.tex improves this to R >= 6.5 in dimension six.
Use --through-24 to repeat the earlier overlap. With the argument 5 it repeats dimension five for 0 < R <= 20,
independently of check_hyperbolic_five.py. Here N = d-1, RHO = N/2, POT = RHO(RHO-1).
near():     r/R <= cut. A polynomial barrier for w = r q gives X_c > 0, c = ETA alpha_0, and the bound with K0.
right():    the rest of the ball for R <= 1/2, by a second barrier.
exact():    the rest for 1/2 <= R <= 5, and c = 27 lambda_1/(10 delta) for 5 <= R <= 6.5,
by exact logarithmic derivatives.
low():      degrees one, and two to c, where the constant exterior weight fails. Uses P_1 >= 1 + k1 x + k2 x^2.
exterior(): the weight xi + eps (1 - s_R^2 S) outside the ball.
layer():    one weight V for all degrees n > c and R <= 5.
Floating point only proposes polynomials. Five controls with wrong constants must fail. About 65 seconds on eight cores.
"""
import sys
import time
from fractions import Fraction as Q
from functools import lru_cache
from multiprocessing import Pool

import numpy as np
from flint import acb, arb, ctx, fmpq
from scipy.integrate import solve_ivp

if not __debug__:
    raise RuntimeError("Run the check with assertions enabled.")

ctx.prec = 90
N = 4 if '5' in sys.argv[1:] else 5
RHO = Q(N, 2)
POT = RHO * (RHO - 1)
WL = Q(1, 2)
SPLIT, POLY = 2, Q(1, 2)
ETA, K0, Y1, BIG, KAP = Q(63, 100), Q(9, 10), Q(11, 5), Q(27, 10), (Q(7, 20), Q(3, 5))


def ball(q):
    q = Q(q)
    return arb(fmpq(q.numerator, q.denominator))


def hull(a, b):
    return a.union(b)


def plus(z):
    return z if z > 0 else arb(0) if z < 0 else hull(arb(0), z)           # contains the positive part


def mid(z):
    return float(z.mid())


def bisect(f, a, b, n):                                                            # certified signs f(a) < 0 < f(b)
    assert f(ball(a)) < 0 and f(ball(b)) > 0
    for _ in range(n):
        m = (a + b) / 2
        v = f(ball(m))
        if v < 0:
            a = m
        elif v > 0:
            b = m
        else:
            break
    return hull(ball(a), ball(b))


JR = {4: (Q(45, 10), Q(58, 10)), 5: (Q(514, 100), Q(639, 100))}[N]     # above j_{rho-1/2}, j_{rho+1/2}


def waves(R, k, t):
    """w_0, w_0', w_1 = rho C w_0 - w_0', w_1' in units of R at r = Rt, where w_n'' = ((rho+n)(rho+n-1) S - k^2) w_n."""
    if R == 0:
        z = k * t
        nu = ball(RHO - Q(1, 2))
        h = z.sqrt()
        a, b = h * z.bessel_j(nu), h * z.bessel_j(nu + 1)
        C, S = 1 / t, 1 / t ** 2
        w, d = a, k * (ball(RHO) / z * a - b)
    elif N == 4:
        r = ball(R) * t
        C, S = ball(R) * r.coth(), (ball(R) / r.sinh()) ** 2
        s, c = (k * t).sin(), (k * t).cos()
        w, d = C * s - k * c, k * k * s + C * k * c - S * s
    else:
        r = ball(R) * t
        C, S = ball(R) * r.coth(), (ball(R) / r.sinh()) ** 2
        z = acb(-(r / 2).sinh() ** 2)
        p, q, c = acb(ball(RHO), k / ball(R)), acb(ball(RHO), -k / ball(R)), acb(ball(RHO + Q(1, 2)))
        w = z.hypgeom_2f1(p, q, c).real
        d = ball(RHO) * C * w - ball(R) * r.sinh() / 2 * (p * q / c * z.hypgeom_2f1(p + 1, q + 1, c + 1)).real
    return w, d, ball(RHO) * C * w - d, ball(RHO) * C * d - ((ball(POT) + ball(RHO)) * S - k * k) * w


@lru_cache(None)
def levels(R):
    """R^2 a^2, R^2 b^2. The sign of w_n(R) goes from + to - at the first and third zeros in k only,
    and the third is above 3 pi."""
    def f0(k):
        return -waves(R, k, arb(1))[0]

    def f1(k):
        return -waves(R, k, arb(1))[2]
    return bisect(f0, Q(3142, 1000), JR[0], 50) ** 2, bisect(f1, Q(3142, 1000), JR[1], 50) ** 2


def sig(p):                                                                        # (1 - p/sinh^2 sqrt p)/p, decreasing
    if p == 0:
        return arb(1) / 3
    r = p.sqrt()
    return (1 - p / r.sinh() ** 2) / p


def sig1(p):                                                                       # -sigma', decreasing
    if p == 0:
        return arb(1) / 15
    r = p.sqrt()
    return 1 / p ** 2 - r.coth() / (r * r.sinh() ** 2)


def sig2(p):
    return arb(1) / 15 if p == 0 else (arb(1) / 3 - sig(p)) / p           # decreasing


# (sqrt p coth sqrt p - 1)/p, decreasing
def coth2(p):
    if p == 0:
        return arb(1) / 3
    r = p.sqrt()
    return (r * r.coth() - 1) / p


def shrink(R):
    return arb(1) if R == 0 else (ball(R) / ball(R).sinh()) ** 2        # R^2/sinh^2 R, decreasing


def horner(c, x):
    v = arb(0)
    for a in c[::-1]:
        v = v * x + a
    return v


def derivative(c):
    return [i * c[i] for i in range(1, len(c))]


def poly(c, x):
    m = x.mid()
    return horner(c, m) + horner(derivative(c), x) * (x - m)   # centred form


def fit(x, y, n):
    t = np.polynomial.chebyshev.Chebyshev.fit(x, y, n).convert(kind=np.polynomial.Polynomial).coef
    return [Q(float(c)).limit_denominator(10 ** 9) for c in t]


def cover(test, start, depth):
    """Subdivide until test holds on every interval. Returns success and the number of tests."""
    stack, count = [(a, b, 0) for a, b in start], 0
    while stack:
        a, b, k = stack.pop()
        count += 1
        if test(a, b):
            continue
        if k > depth:
            return False, count
        m = (a + b) / 2
        stack += [(a, m, k + 1), (m, b, k + 1)]
    return True, count


def grid(a, b, n):
    return [(a + (b - a) * i / n, a + (b - a) * (i + 1) / n) for i in range(n)]


# E uses the positive zeros of J_{(N-1)/2}. Its coefficients are positive and E(1) = (N+1)/4.
E0, E1, F0, F1, F2 = map(Q, {4: ('1.0190', '.1647', '1.0191', '.1648', '.0663'),
                             5: ('1.1978', '.2076', '1.1979', '.2077', '.0946')}[N])


def under(x):
    return ball(E0) + ball(E1) * x


def over(x):
    return ball(F0) + ball(F1) * x + ball(F2) * x * x


def constants():
    j2 = levels(Q(0))[0]
    e0, e1 = j2 / (2 * (N + 1)) - 1, j2 * j2 / (2 * (N + 1) ** 2 * (N + 3)) - 1
    return ball(E0) < e0 < ball(F0) and ball(E1) < e1 < ball(F1) and ball(Q(N + 1, 4)) - e0 - e1 < ball(F2)


def barriers(y0, y1, D0, D1, nu, B0, u0=0, u1=0, m=.01):
    """Floating point: H = 1 - x g from the left with residual m, H = (1-x) h from the right with residual -m."""
    def fs(p):
        r = np.sqrt(np.maximum(p, 1e-3))
        return np.where(p < 1e-3, 1 / 3 - p / 15, (1 - p / np.sinh(r) ** 2) / np.maximum(p, 1e-3))

    def right(x, H):
        return [((1 - H[0]) * (N + H[0]) / x - N * y0 * fs(x * y0) + (
            4 / (1 - x) + 4 * (float(F0) + float(F1) * x + float(F2) * x * x) + 2 * nu / (N + 1)) * H[0] - D1 + m) / 2]

    def left(x, H):
        return [((1 - H[0]) * (N + H[0]) / x - N * y1 * fs(x * y1)
                 + (4 / (1 - x) + 4 * (float(E0) + float(E1) * x) + 2 * max(0, u0 - u1 * x)) * H[0] - D0 - m) / 2]
    h1 = (D1 - N * B0 - m) / 6
    b = (D0 + m + N * y1 / 3 - 4 - 4 * float(E0) - 2 * u0) / (N + 3)
    s = solve_ivp(right, (1 - 1e-4, .12), [h1 * 1e-4], rtol=1e-10, atol=1e-13, dense_output=True)
    t = solve_ivp(left, (1e-5, .42), [1 - b * 1e-5], rtol=1e-10, atol=1e-13, dense_output=True)
    xr = .6075 - .3875 * np.cos(np.pi * (np.arange(80) + .5) / 80)
    xl = .21 - .205 * np.cos(np.pi * (np.arange(60) + .5) / 60)
    return (fit(np.append(xr, [1.] * 3), np.append(s.sol(xr)[0] / (1 - xr), [h1] * 3), 10),
            fit(xl, (1 - t.sol(xl)[0]) / xl, 8))


class Row:
    """Enclosures valid for all radii in [R0, R1]."""

    def __init__(self, R0, R1, order=ETA):
        self.R0, self.R1 = R0, R1
        (self.a0, self.b0), (self.a1, self.b1) = levels(R0), levels(R1)
        self.y0, self.y1, self.B0, self.B1 = ball(R0 * R0), ball(R1 * R1), shrink(R0), shrink(R1)
        self.Dlo, self.Dhi = (self.b1 - self.a0).lower(), (self.b0 - self.a1).upper()     # R^2 delta
        self.nu = (self.a1 - levels(Q(0))[0] + ball(POT) * self.y1 / 3).upper()
        self.eta = ball(order)
        self.al = arb(((self.Dlo / self.B0 - N) / 2).lower())                      # lower bound for alpha_0
        self.c = self.eta * (self.Dhi / self.B1 - N) / 2
        self.A = self.eta * (self.Dhi - N * self.B1) / 2   # upper bounds, c and c R^2/s_R^2
        self.u0 = arb((self.a0 - levels(Q(0))[0] + ball(POT) * self.y0 / 3).lower()) / (N + 1)
        self.u1 = ball(POT) * self.y1 ** 2 / (15 * (N + 3))   # u >= u0 - u1 x
        self.cut = Q(1, 2) if R1 <= SPLIT else Q(1, 4)
        self.slope = ball(K0) * (self.Dhi - N * self.B1) / 3

    def polynomials(self):
        h, g = barriers(mid(self.y0), mid(self.y1), mid(self.Dhi), mid(self.Dlo), max(0, mid(self.nu)), mid(self.B0),
                        max(0, mid(self.u0)), mid(self.u1))
        self.h, self.g = [ball(v) for v in h], [ball(v) for v in g]

    # bounds for sigma at y0, y1 and (rC-1)/x at y0
    def curvature(self, a, b):
        def f(y, F):
            return hull(F(ball(a) * y), F(ball(b) * y))
        return f(self.y0, sig), f(self.y1, sig), self.y0 * f(self.y0, coth2)

    def near(self):
        dg = derivative(self.g)
        cmin = self.eta * self.al

        def test(a, b):
            x = hull(ball(a), ball(b))
            G = poly(self.g, x)
            H = 1 - x * G
            dH = -G - x * poly(dg, x)
            s0, s1, ct = self.curvature(a, b)
            pole = 1 / (1 - x)
            Y = G * (N + H) - N * self.y1 * s1 + (4 * pole + 4 * under(x)
                                                  + 2 * plus(self.u0 - self.u1 * x)) * H - 2 * dH - self.Dhi
            X = -plus(self.c * (G * (1 + H) - self.y0 * s0)) + G * (N - (N - 2) * H) - N * self.y1 * s1 + (
                8 * pole + 8 * under(x) + 2 * ct + 4 * plus(self.u0 - self.u1 * x)) * H - self.Dhi
            t = hull(ball(a).sqrt() if a else arb(0), ball(b).sqrt())
            rising = 2 * (cmin + N - 2) * H - (2 * N - 2) + x * (8 * pole + 8 * under(x) + 2 * ct)
            return Y > 0 and X > 0 and H - self.slope * t * (1 - t) > 0 and rising > 0
        return cover(test, grid(Q(0), self.cut ** 2, 16), 9)

    def right(self):
        dh = derivative(self.h)
        cmin = self.eta * self.al

        def test(a, b):
            x = hull(ball(a), ball(b))
            G = poly(self.h, x)
            H = (1 - x) * G
            dH = -G + (1 - x) * poly(dh, x)
            s0, s1, ct = self.curvature(a, b)
            t = x.sqrt()
            Y = (1 - H) * (N + H) / x - N * self.y0 * s0 + 4 * G + (4 * over(x)
                                                                    + 2 * self.nu / (N + 1)) * H - 2 * dH - self.Dlo
            base = (1 - H) * (N - (N - 2) * H) / x - N * self.y1 * s1 + 8 * G + (
                8 * under(x) + 2 * ct + 4 * plus(self.u0 - self.u1 * x)) * H - self.Dhi
            X = base - plus(self.c * ((1 - H * H) / x - self.y0 * s0)) > 0 or base - plus(
                self.A * ((1 - x * self.y1 * s1) / self.B1 - H * H / self.B0) / x) > 0
            rising = 2 * (cmin + N - 2) * H - (2 * N - 2) + (ball(8 * a / (1 - a)) if a < 1
                                                             else arb(0)) + ball(8 * a * E0) > 0
            return Y < 0 and X and G * (1 + t) - self.slope * t > 0 and rising
        return cover(test, grid(Q(1, 4), Q(1), 16), 9)

    def exterior(self, n, xi):
        """Outside weight s_R V = xi + eps (1 - g), g = s_R^2 S, so s_R^2 V' >= 2 eps g^(3/2). n is a number,
        or None for the minimum over all real n >= 0."""
        al = self.al
        least = ball(n * (n + N - 1)) - n * al if n is not None else -(al - N + 1) ** 2 / 4
        far = al * (al + ball(RHO)) - self.a0 / self.B1
        near = least + ball(POT) - ball(RHO) * al
        for eps in [Q(i, 8) for i in range(17)]:
            e = ball(eps)
            ok = cover(lambda a, b: (lambda g: far + near * g + 2 * e * ball(a) * ball(a).sqrt()
                                     - (xi + e * (1 - g)) ** 2 > 0)(hull(ball(a), ball(b))), grid(Q(0), Q(1), 16), 6)[0]
            if ok:
                return True
        return False

    def outside(self):
        """All degrees with xi = 0, and whether xi = rho cosh R works in all degrees."""
        return self.exterior(None, arb(0)), self.exterior(None, ball(RHO) * ball(self.R1).cosh())

    def profile(self, x, y):
        """On [x, y] in r/R: C, S, and R w_0'/w_0, R w_1'/w_1, and a lower bound for R q, all scaled."""
        R = hull(ball(self.R0), ball(self.R1))
        t = hull(ball(x), ball(y))
        C = R * (t * R).coth()
        S = (R / (t * R).sinh()) ** 2
        a2, b2 = hull(self.a0, self.a1), hull(self.b0, self.b1)
        U, V = hull(slope(self.R1, y, 0), slope(self.R0, x, 0)), hull(slope(self.R1, y, 1), slope(self.R0, x, 1))
        second = -2 * N * C * S - 2 * V * (ball(POT + N) * S - b2 - V * V) + 2 * U * (ball(POT) * S - a2 - U * U)
        return C, S, U, V, arb((arb(min((slope(self.R1, i, 1) - slope(self.R0, i, 0)).lower() for i in (x, y)))
                                - abs(second).upper() * (ball(y) - ball(x)) ** 2 / 8).lower())

    def low(self, kappa):
        k1, k2 = map(ball, kappa)
        w = ball(WL if self.R1 <= Q(2, 5) else Q(7, 20) if self.R1 <= Q(3, 5) else Q(1, 5))
        WQ = mid(w)

        # the residual at H = 1 - w x increases, so r q <= 1 - w x and W >= x exp(w(1-x))
        def profile(a, b):
            x = hull(ball(a), ball(b))
            curve = self.y0 ** 2 * N * sig1(ball(b) * self.y1) - self.y1 ** 2 * ball(POT) * sig2(ball(a) * self.y0)
            return -w * w + 4 * (1 - w) / (1 - ball(a)) ** 2 + 4 * ball(E1) * (1 - w * x) - 4 * w * over(
                x) - 2 * w * plus(self.nu) / (N + 1) + curve > 0 if a < 1 else False
        if not cover(profile, grid(Q(0), Q(1), 16), 9)[0]:
            return False

        def order(a, b):                                                           # P_1 >= rho = 1 + k1 x + k2 x^2
            x = hull(ball(a), ball(b))
            s0, s1, ct = self.curvature(a, b)
            k, dk = k1 + k2 * x, k1 + 2 * k2 * x
            rho = 1 + k * x
            if b <= Q(1, 4):
                G = poly(self.g, x)
                H = 1 - x * G
                square, pole, lin = x * G * G, 8 * H / (1 - x), G
            else:
                G = poly(self.h, x)
                H = (1 - x) * G
                square, pole, lin = (1 - H) ** 2 / x, 8 * G, (1 - H) / x
            rest = 8 * under(x) + 2 * ct + 4 * plus(self.u0 - self.u1 * x) - 2 * dk / rho
            value = (N - 1) * square - (N - 1) * self.y1 * s1 - k * (
                1 - x * self.y0 * s0) - N * k * H * H / rho + pole + rest * H - self.Dhi
            return value > 0 and -2 * (N - 1) * lin - 2 * N * k * H / rho + (ball(8 / (1 - a)) if a < 1
                                                                             else ball(99)) + rest > 0

        # the same in r/R from the exact derivatives
        def direct(a, b):
            end = min(self.R0 / 64, Q(1, 100))
            # q <= 1.01 delta (R-r) and (4T - (2N-2)C) q >= 4 (delta - NS)/3
            if ball(self.R1) * (1 - ball(a)) <= ball(end):
                e = ball(self.R0 - end)
                S = 1 / e.sinh() ** 2
                gap = self.Dhi / ball(self.R0) ** 2
                low = self.Dlo / ball(self.R1) ** 2
                rho = 1 + k1 + k2
                return low / 3 - (ball(Q(N, 3)) + rho) * S - ball(Q(101, 100)) * gap * ball(end) * 2 * (
                    k1 + 2 * k2) / ball(self.R0) > 0 and gap * ball(end) ** 2 < ball(Q(1, 200))
            if b == 1:
                return False
            C, S, U, V, q = self.profile(a, b)
            t = hull(ball(a), ball(b))
            x = t * t
            rho = 1 + (k1 + k2 * x) * x
            d = 2 * t * (k1 + 2 * k2 * x) / rho
            return q > 0 and (N / rho - 1) * q * q + (N - rho) * S + (
                2 * C - 4 * U) * q - d * q - self.Dhi > 0 and 2 * (N / rho - 1) * q + 2 * C - 4 * U - d > 0
        if self.R1 <= POLY:
            ok = cover(order, grid(Q(0), Q(1), 16), 9)[0]
        else:
            ok = cover(order, grid(Q(0), self.cut ** 2, 16), 9)[0] and cover(direct, grid(self.cut, Q(1), 16), 12)[0]
        if not ok:
            return False
        for n, gain in ((1, 1), (2, 0)):                                           # r w'/w >= n + RHO - x mu(x)
            q, p, A, Y, al = ball(n * (n + N - 1) + POT), 2 * n + N + 1, mid(self.a0), mid(self.y1), mid(self.al) * gain

            def fs(v):
                return 1 / 3 - v / 15 if v < 1e-3 else (1 - v / np.sinh(np.sqrt(v)) ** 2) / v
            qf = mid(q)

            def rhs(x, u):
                return [(-p * u[0] + u[0] ** 2 * x + qf * Y * fs(x * Y) + A - al * (
                    float(kappa[0]) + float(kappa[1]) * x) * x * (1 + WQ * (1 - x)) * (1 - x * Y / 3) + .05) / (2 * x)]
            s = solve_ivp(rhs, (1e-4, 1), [(A + qf * Y / 3 + .05) / p], rtol=1e-10, atol=1e-12, method='Radau',
                          dense_output=True)
            xs = .5 - .499 * np.cos(np.pi * (np.arange(50) + .5) / 50)
            M = [ball(v) for v in fit(xs, s.sol(xs)[0], 14)]
            dM = derivative(M)

            def riccati(a, b):
                x = hull(ball(a), ball(b))
                m = poly(M, x)
                s1 = self.curvature(a, b)[1]
                return p * m + 2 * x * poly(dM, x) - x * m * m - q * self.y1 * s1 - self.a0 + gain * self.al * (
                    k1 + k2 * x) * x * (1 + w * (1 - x)) * (1 - x * self.y1 / 3) > 0
            if not cover(riccati, grid(Q(0), Q(1), 16), 9)[0]:
                return False
            # -s_R w'/w at R is at most xi
            xi = plus(horner(M, arb(1)) - ball(n + RHO)) * ball(self.R1).sinh() / ball(self.R1)
            if not self.exterior(1 if n == 1 else None, xi):
                return False
        return True


@lru_cache(None)
# R w_n'/w_n at r = Rt, decreasing in t and R
def slope(R, t, n):
    w = waves(R, levels(R)[n].sqrt(), ball(t))
    return w[2 * n + 1] / w[2 * n]


def exact(z, big):
    """X_c > 0 or s q >= 1 for r >= R/2, with the bound for K0 (big False).
    The same on the whole ball with c = BIG lambda_1/delta (big True)."""
    R0, R1 = z.R0, z.R1
    L, H = ball(R0), ball(R1)
    R = hull(L, H)
    a2, D = hull(z.a0, z.a1), hull(z.Dlo, z.Dhi)
    gap, end = D / R ** 2, Q(3, 20) if big else min(R0 / 64, Q(1, 100))
    e = L - ball(end)
    if not (a2 * ball(end)**2 / L**2 < 1 and 2 * a2 / L ** 2 * ball(end) < H.coth() and ball(POT) / e.sinh() ** 2
            < a2 / H ** 2):
        return False, 0
    if big:
        lam = ball(RHO ** 2) + a2 / R ** 2
        c = ball(BIG) * lam / gap
        k = L.coth()
        tau = (arb(1) / 4).tanh() ** 2
        if not (c > N and gap * L.sinh() ** 2 > N + 2 * c and gap - 2 * lam / c
                > 2 * N * N * k * (k - 1) / c + (N + c / 2) / L.sinh() ** 2
                and 4 * lam / (N + 1 + (N - 1) * tau) - (N - 1) > gap * (1 + (arb(1) / 2).cosh())
                and gap * e.sinh() ** 2 > 3 * c + N):
            return False, 0
    else:
        c = z.eta * hull(z.al, (z.Dhi / z.B1 - N) / 2)
        q = (L.sinh() / e.sinh()) ** 2          # decreases in R
        if not (z.al * (2 / q - 3 * z.eta) > N * (1 - 1 / q) and 2 * z.al * (1 - ball(K0)) > N * (q - 1)):
            return False, 0

    def test(x, y):
        X, Y = ball(x), ball(y)
        if H * (1 - X) <= ball(end) or (big and H * Y <= ball(Q(1, 2))):
            return True
        if x == 0 or y == 1:
            return False
        C, S, U, V, q = z.profile(x, y)
        good = q > 0 and (q ** 2 > S or ((c + N - 2) * q ** 2 - (c - N) * S + (2 * C - 4 * U) * q > D
                                         and (c + N - 2) * q + C - 2 * U > 0))
        return bool(good and (big or q > z.slope * (1 - X)))
    return cover(test, grid(Q(0), Q(1), 32) if big else grid(z.cut, Q(1), 16 if z.cut == Q(1, 2) else 24), 12)


def weight():
    """Fixed rational quintic, constant from 11/5 onwards."""
    return [Q(i, 1000) for i in (0, 609, 11, -178, 78, -12)]


def layer(job):
    R0, R1, order, W = job
    z = Row(R0, R1)
    B0, B1 = z.B0, z.B1
    W = [ball(v) for v in W]
    dW = derivative(W)
    V1 = horner(W, ball(Y1))
    count = 0
    al = hull(z.al, (z.Dhi / B1 - N) / 2)
    B = hull(B0, B1)
    a2 = hull(z.a1 / B0, z.a0 / B1)          # alpha_0 and a^2 s_R^2
    eta, k0, cosh = ball(order), ball(K0), hull(ball(R0).cosh(), ball(R1).cosh())
    c = eta * al
    cc = c * (c + N - 1)
    root = cc.sqrt()

    # contains a lower bound for M, None outside the ball
    def potential(y, m):
        sm = m.sqrt() if m.lower() > 0 else hull(arb(0), m.upper().sqrt())
        up, lo = 1 - y * sm / (root * B.sqrt()), 1 - cosh * y * sm / root          # lo <= sinh r/sinh R <= up
        if up.upper() <= 0:
            return None
        ah = eta + (1 - m) * k0 * y * y / 3
        br = 1 + ball(POT) * m / cc - plus(1 / ah - ((N - 1) / al + ah) * al * al * m / cc)
        if br > 0:
            return br / up.upper() ** 2 - a2 * m / cc
        return hull(br / lo ** 2, br) - a2 * m / cc if lo > 0 else arb(-99)

    stack = [(p + (q - p) * i / 8, p + (q - p) * (i + 1) / 8, Q(j, 8), Q(j + 1, 8), 0, s)
             for s, p, q in ((0, Q(0), Y1), (1, Y1, Q(8))) for i in range(8) for j in range(8)]
    while stack:
        a, b, p, q, k, s = stack.pop()
        count += 1
        y, m = hull(ball(a), ball(b)), hull(ball(p), ball(q))
        M = potential(y, m)
        if M is None or (M - V1 * V1 if s else poly(dW, y) - poly(W, y) ** 2 + M) > 0:
            continue
        if k > 18:
            return False, count
        if k % 2 == 0:
            h = (a + b) / 2
            stack += [(a, h, p, q, k + 1, s), (h, b, p, q, k + 1, s)]
        else:
            h = (p + q) / 2
            stack += [(a, b, p, h, k + 1, s), (a, b, h, q, k + 1, s)]
    # y >= 8, where 64 mu <= c_c R^2/s_R^2
    for j in range(64):
        m = hull(ball(Q(j, 64)), ball(Q(j + 1, 64)))
        if ball(Q(j, 64)) > cc * B / 64:
            break
        if not 1 - plus(1 / (eta + (1 - m) * k0 * ball(Q(64, 3))) - m / eta) - a2 * m / cc - V1 * V1 > 0:
            return False, count
    return True, count


def row(job):
    """All tests except the layer on one radius interval."""
    R0, R1, order, kappa = job
    z = Row(R0, R1, order)
    if R0 >= 5:
        return exact(z, True)
    zero, full = z.outside()
    assert z.eta * z.al > 2
    z.polynomials()
    one = z.near()
    two = z.right() if R1 <= POLY else exact(z, False)
    return bool(zero and one[0] and two[0] and (full or z.low(kappa))), one[1] + two[1]


if __name__ == '__main__':
    start = time.time()
    good = bool(constants())
    W = weight()
    assert W[0] == 0
    top = 20 if N == 4 else (24 if "--through-24" in sys.argv else Q(13, 2))

    def steps(a, b, h):
        return [(a + i * h, a + (i + 1) * h) for i in range(int((b - a) / h))]
    small = steps(Q(0), Q(2, 5), Q(1, 100)) + steps(Q(2, 5), POLY, Q(1, 200))
    middle = steps(POLY, Q(5), Q(1, 200))
    large = steps(Q(5), Q(top), Q(1, 64))
    wide = steps(Q(0), Q(5), Q(1, 20))
    with Pool(8) as pool:
        def run(rows, k=8):
            return pool.map_async(row, [(a, b, ETA, KAP) for a, b in rows], chunksize=k)
        jobs = [('degrees up to c, 0 < R <= 1/2', run(small)), ('degrees up to c, 1/2 <= R <= 5', run(middle)),
                (f'all degrees, 5 <= R <= {top}', run(large)),
                ('degrees above c, 0 < R <= 5', pool.map_async(layer, [(a, b, ETA, W) for a, b in wide], chunksize=1))]
        for name, res in jobs:
            res = res.get()
            ok = all(r[0] for r in res)
            good = good and ok
            print(name + ':', len(res), 'radius intervals,', sum(r[1] for r in res), 'boxes,',
                  'PASS' if ok else 'FAIL', [i for i, r in enumerate(res) if not r[0]][:12] if not ok else '',
                  round(time.time() - start), 's', flush=True)
        a, b = Q(0), Q(1, 100)
        bad = pool.map_async(row, [(a, b, Q(17, 25), KAP), (Q(2), Q(401, 200), Q(17, 25), KAP),
                                   (a, b, ETA, (Q(1, 2), Q(1, 2))), (a, b, ETA, (Q(0), Q(0)))])
        worse = pool.map_async(layer, [(a, Q(1, 20), Q(11, 20), W)])
        controls = not any(r[0] for r in bad.get() + worse.get())
        good = good and controls
        print('five controls with wrong constants fail as they should:', controls)
    print('PASS' if good else 'FAIL', round(time.time() - start, 1), 's')
    sys.exit(not good)

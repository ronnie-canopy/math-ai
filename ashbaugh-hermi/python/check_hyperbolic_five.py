#!/usr/bin/env python3
"""H5 interval checks for 1 <= R <= 10, Section 4 of every-index.tex.

The explicit tests below one and the higher angular degrees are in check_spherical_ppw.py.
For 1 <= R <= 4, near() checks the radial barrier for x <= 1/4. exterior() checks the
radius conditions for the new square completion. exact() checks the rest of the ball and
all radii from 4 to 10 with elementary solutions. Floating point only proposes polynomials.
--through-20 extends the overlap with the large-radius proof.
--previous repeats Claude's earlier route with the original theta and the later explicit
quintic, including right(), low(), layer() and five controls (see the twenty-third reading).
"""
import sys
import time
from fractions import Fraction as Q
from functools import lru_cache
from multiprocessing import Pool

import numpy as np
from flint import arb, ctx, fmpq
from scipy.integrate import solve_ivp

if not __debug__:
    raise RuntimeError("Run the check with assertions enabled.")

ctx.prec = 90
ETA, K0, Y1, BIG, KAP = Q(63, 100), Q(92, 100), Q(11, 5), Q(27, 10), (Q(2, 5), Q(2, 5))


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


def waves(k, t, C, S):
    """w_0 = C sin kt - k cos kt, w_0', w_1 = 2C w_0 - w_0', w_1' in units of R,
    where w_n'' = ((n+1)(n+2) S - k^2) w_n."""
    s, c = (k * t).sin(), (k * t).cos()
    w = C * s - k * c
    d = k * k * s + C * k * c - S * s
    # w_1' = -2S w_0 + 2C w_0' - (2S - k^2) w_0
    return w, d, 2 * C * w - d, 2 * C * d - (4 * S - k * k) * w


@lru_cache(None)
def levels(R):
    """R^2 a^2, R^2 b^2 with lambda_1 = a^2 + 4, lambda_2 = b^2 + 4.
    The second levels are at least 4 pi^2 > 36 since S > 0."""
    C, S = (arb(1), arb(1)) if R == 0 else (ball(R) * ball(R).coth(), (ball(R) / ball(R).sinh()) ** 2)

    def f0(k):
        return -waves(k, arb(1), C, S)[0]

    def f1(k):
        return -waves(k, arb(1), C, S)[2]
    return bisect(f0, Q(3142, 1000), Q(45, 10), 60) ** 2, bisect(f1, Q(3142, 1000), Q(58, 10), 60) ** 2


def sig(p):                                                                        # (1 - p/sinh^2 sqrt p)/p, decreasing
    if p == 0:
        return arb(1) / 3
    r = p.sqrt()
    return (1 - p / r.sinh() ** 2) / p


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


# E(x) = sum_{k>=2} j^2/(j_k^2 - j^2 x), tan j_k = j_k. Its series has positive coefficients and E(1) = 5/4.
E0, E1, F0, F1, F2 = map(Q, ('1.0190', '.1647', '1.0191', '.1648', '.0663'))


def under(x):
    return ball(E0) + ball(E1) * x


def over(x):
    return ball(F0) + ball(F1) * x + ball(F2) * x * x


def constants():
    j2 = levels(Q(0))[0]
    e0, e1 = j2 / 10 - 1, j2 * j2 / 350 - 1
    return ball(E0) < e0 < ball(F0) and ball(E1) < e1 < ball(F1) and ball(Q(5, 4)) - e0 - e1 < ball(F2)


def barriers(y0, y1, D0, D1, nu, B0, m=.01):
    """Floating point: H = 1 - x g from the left with residual m, H = (1-x) h from the right with residual -m."""
    def fs(p):
        r = np.sqrt(np.maximum(p, 1e-3))
        return np.where(p < 1e-3, 1 / 3 - p / 15, (1 - p / np.sinh(r) ** 2) / np.maximum(p, 1e-3))

    def right(x, H):
        return [((1 - H[0]) * (4 + H[0]) / x - 4 * y0 * fs(x * y0)
                 + (4 / (1 - x) + 4 * (1.0191 + .1648 * x + .0663 * x * x) + .4 * nu) * H[0] - D1 + m) / 2]

    def left(x, H):
        return [((1 - H[0]) * (4 + H[0]) / x - 4 * y1 * fs(x * y1) + (4 / (1 - x) + 4 * (1.019 + .1647 * x)) * H[0]
                 - D0 - m) / 2]
    h1 = (D1 - 4 * B0 - m) / 6
    b = (D0 + m + 4 * y1 / 3 - 4 - 4 * 1.019) / 7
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
        self.nu = (self.a1 - levels(Q(0))[0] + 2 * self.y1 / 3).upper()
        self.eta = ball(order)
        self.al = arb(((self.Dlo / self.B0 - 4) / 2).lower())                      # lower bound for alpha_0
        self.c = self.eta * (self.Dhi / self.B1 - 4) / 2
        self.A = self.eta * (self.Dhi - 4 * self.B1) / 2   # upper bounds, c and c R^2/s_R^2
        self.slope = ball(K0) * (self.Dhi - 4 * self.B1) / 3

    def polynomials(self):
        h, g = barriers(mid(self.y0), mid(self.y1), mid(self.Dhi), mid(self.Dlo), max(0, mid(self.nu)), mid(self.B0))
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
            Y = G * (4 + H) - 4 * self.y1 * s1 + (4 * pole + 4 * under(x)) * H - 2 * dH - self.Dhi
            X = -plus(self.c * (G * (1 + H) - self.y0 * s0)) + G * (4 - 2 * H) - 4 * self.y1 * s1 + (
                8 * pole + 8 * under(x) + 2 * ct) * H - self.Dhi
            t = hull(ball(a).sqrt() if a else arb(0), ball(b).sqrt())
            rising = 2 * (cmin + 2) * H - 6 + x * (8 * pole + 8 * under(x) + 2 * ct)
            return Y > 0 and X > 0 and H - self.slope * t * (1 - t) > 0 and rising > 0
        return cover(test, grid(Q(0), Q(1, 4), 16), 9)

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
            Y = (1 - H) * (4 + H) / x - 4 * self.y0 * s0 + 4 * G + (4 * over(x)
                                                                    + 2 * self.nu / 5) * H - 2 * dH - self.Dlo
            base = (1 - H) * (4 - 2 * H) / x - 4 * self.y1 * s1 + 8 * G + (8 * under(x) + 2 * ct) * H - self.Dhi
            X = base - plus(self.c * ((1 - H * H) / x - self.y0 * s0)) > 0 or base - plus(
                self.A * ((1 - x * self.y1 * s1) / self.B1 - H * H / self.B0) / x) > 0
            rising = 2 * (cmin + 2) * H - 6 + (ball(8 * a / (1 - a)) if a < 1 else arb(0)) + ball(8 * a * E0) > 0
            return Y < 0 and X and G * (1 + t) - self.slope * t > 0 and rising
        return cover(test, grid(Q(1, 4), Q(1), 16), 9)

    def exterior(self):
        """Lower bounds on the two endpoint margins and the inputs to angular concavity."""
        k, v = ball(K0), ball(Q(4, 5))
        L = self.al
        c = self.eta * L
        cc = c * (c + 3)
        xi = 2 * ball(self.R1) * ball(self.R1).coth()
        # Both quadratics increase with A.  B=R^2/sinh^2(R) decreases, xi increases.
        edge = (k * L**2 + 2 - (k * L - 3)**2 / 4) * self.B1 - self.a0 - xi**2 + 2*v
        far = k * L * (L+2) * self.B1 - self.a0 - (xi+v)**2 - v
        return bool(L > 3 and edge > 0 and far > 0 and
                    self.a0 < self.B1 * (2 + ball(Q(23, 20)) * cc) and
                    4 * ball(self.R1).cosh()**2 < cc)

    def outside(self):
        """alpha^2 + min(n^2 + 3n - n alpha) + 2 - a^2 s_R^2 > 0 for all real n,
        and whether the constant weight 2 coth R works in all degrees."""
        base = self.al ** 2 - (self.al - 3) ** 2 / 4 + 2 - self.a0 / self.B1
        return bool(base > 0 and self.al > 3), bool(base - 4 - 4 * self.y1 / self.B1 > 0)

    def low(self, kappa):
        if self.R1 > 1:
            return False                                           # used for r q <= 1, hence W >= x
        k1, k2 = map(ball, kappa)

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
            rest = 8 * under(x) + 2 * ct - 2 * dk / rho
            value = 3 * square - 3 * self.y1 * s1 - k * (1 - x * self.y0
                                                         * s0) - 4 * k * H * H / rho + pole + rest * H - self.Dhi
            return value > 0 and -6 * lin - 8 * k * H / rho + (ball(8 / (1 - a)) if a < 1 else ball(99)) + rest > 0
        ok, count = cover(order, grid(Q(0), Q(1), 16), 9)
        if not ok:
            return False
        for n, gain in ((1, 1), (2, 0)):                                           # r w'/w >= n + 2 - x mu(x)
            q, p, A, Y, al = n * (n + 3) + 2, 2 * n + 5, mid(self.a0), mid(self.y1), mid(self.al) * gain

            def fs(v):
                return 1 / 3 - v / 15 if v < 1e-3 else (1 - v / np.sinh(np.sqrt(v)) ** 2) / v

            def rhs(x, u):
                return [(-p * u[0] + u[0] ** 2 * x + q * Y * fs(x * Y) + A
                         - al * (float(kappa[0]) + float(kappa[1]) * x) * x * (1 - x * Y / 3) + .05) / (2 * x)]
            s = solve_ivp(rhs, (1e-4, 1), [(A + q * Y / 3 + .05) / p], rtol=1e-10, atol=1e-12, method='Radau',
                          dense_output=True)
            xs = .5 - .499 * np.cos(np.pi * (np.arange(50) + .5) / 50)
            M = [ball(v) for v in fit(xs, s.sol(xs)[0], 6)]
            dM = derivative(M)

            def riccati(a, b):
                x = hull(ball(a), ball(b))
                m = poly(M, x)
                s1 = self.curvature(a, b)[1]
                return p * m + 2 * x * poly(dM, x) - x * m * m - q * self.y1 * s1 - self.a0 + gain * self.al * (
                    k1 + k2 * x) * x * (1 - x * self.y1 / 3) > 0
            if not cover(riccati, grid(Q(0), Q(1), 16), 9)[0]:
                return False
            xi = plus(horner(M, arb(1)) - (n + 2))                                 # -R w'/w at R is at most xi
            # n^2 + 3n - n alpha for n = 1, or real n >= 2
            least = 4 - self.al if n == 1 else 10 - 2 * self.al if self.al < 7 else -(self.al - 3) ** 2 / 4
            if n == 2 and not (self.Dhi / self.B1 - 4) / 2 < 7:
                least = arb(min((10 - 2 * self.al).lower(), (-(self.al - 3) ** 2 / 4).lower()))
            if not self.al ** 2 + least + 2 - (self.a0 + xi * xi) / self.B1 > 0:
                return False
        return True


@lru_cache(None)
# R w_n'/w_n at r = Rt, decreasing in t and R
def slope(R, t, n):
    r = ball(R) * ball(t)
    w = waves(levels(R)[n].sqrt(), ball(t), ball(R) * r.coth(), (ball(R) / r.sinh()) ** 2)
    return w[2 * n + 1] / w[2 * n]


def exact(z, big):
    """X_c > 0 or s q >= 1 for r >= R/2, with the bound for K0 (big False).
    The same on the whole ball with c = BIG lambda_1/delta (big True)."""
    R0, R1 = z.R0, z.R1
    L, H = ball(R0), ball(R1)
    R = hull(L, H)
    a2, b2, D = hull(z.a0, z.a1), hull(z.b0, z.b1), hull(z.Dlo, z.Dhi)
    gap, end = D / R ** 2, Q(3, 20) if big else Q(1, 100)
    e = L - ball(end)
    if not (a2 / L ** 2 * ball(end) < ball(Q(1, 2)) and 2 / e.sinh() ** 2 < a2 / H ** 2):
        return False, 0
    if big:
        lam = 4 + a2 / R ** 2
        c = ball(BIG) * lam / gap
        k = L.coth()
        tau = (arb(1) / 4).tanh() ** 2
        if not (c > 4 and gap * L.sinh() ** 2 > 4 + 2 * c and gap - 2 * lam / c
                > 32 * k * (k - 1) / c + (4 + c / 2) / L.sinh() ** 2
                and 4 * lam / (5 + 3 * tau) - 3 > gap * (1 + (arb(1) / 2).cosh()) and gap * e.sinh() ** 2 > 3 * c + 4):
            return False, 0
    else:
        c = z.eta * hull(z.al, (z.Dhi / z.B1 - 4) / 2)
        q = (L.sinh() / e.sinh()) ** 2          # decreases in R
        if not (z.al * (2 / q - 3 * z.eta) > 4 * (1 - 1 / q) and 2 * z.al * (1 - ball(K0)) > 4 * (q - 1)):
            return False, 0

    def test(x, y):
        X, Y = ball(x), ball(y)
        if H * (1 - X) <= ball(end) or (big and H * Y <= ball(Q(1, 2))):
            return True
        if x == 0 or y == 1:
            return False
        t = hull(X, Y)
        C = R * (t * R).coth()
        S = (R / (t * R).sinh()) ** 2
        U, V = hull(slope(R1, y, 0), slope(R0, x, 0)), hull(slope(R1, y, 1), slope(R0, x, 1))
        second = -8 * C * S - 2 * V * (6 * S - b2 - V * V) + 2 * U * (2 * S - a2 - U * U)
        # lower bound for R q
        q = arb((arb(min((slope(R1, i, 1) - slope(R0, i, 0)).lower() for i in (x, y)))
                 - abs(second).upper() * (Y - X) ** 2 / 8).lower())
        good = q > 0 and (q ** 2 > S or ((c + 2) * q ** 2 - (c - 4) * S + (2 * C - 4 * U) * q > D
                                         and (c + 2) * q + C - 2 * U > 0))
        return bool(good and (big or q > z.slope * (1 - X)))
    return cover(test, grid(Q(0), Q(1), 32) if big else grid(Q(1, 2), Q(1), 16), 12)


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
    al = hull(z.al, (z.Dhi / B1 - 4) / 2)
    B = hull(B0, B1)
    a2 = hull(z.a1 / B0, z.a0 / B1)          # alpha_0 and a^2 s_R^2
    eta, k0, cosh = ball(order), ball(K0), hull(ball(R0).cosh(), ball(R1).cosh())
    c = eta * al
    cc = c * (c + 3)
    root = cc.sqrt()

    # contains a lower bound for M, None outside the ball
    def potential(y, m):
        sm = m.sqrt() if m.lower() > 0 else hull(arb(0), m.upper().sqrt())
        up, lo = 1 - y * sm / (root * B.sqrt()), 1 - cosh * y * sm / root          # lo <= sinh r/sinh R <= up
        if up.upper() <= 0:
            return None
        ah = eta + (1 - m) * k0 * y * y / 3
        br = 1 + 2 * m / cc - plus(1 / ah - (3 / al + ah) * al * al * m / cc)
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
    R0, R1, order, kappa, previous = job
    z = Row(R0, R1, order)
    if R0 >= 4:
        return exact(z, True)
    assert z.eta * z.al > 2
    z.polynomials()
    one = z.near()
    two = z.right() if R1 <= 1 else exact(z, False)
    if previous:
        zero, full = z.outside()
        outside = zero and (z.low(kappa) if R1 <= 1 else full)
    else:
        assert R0 >= 1
        outside = z.exterior()
    return bool(one[0] and two[0] and outside), one[1]+two[1]


if __name__ == '__main__':
    start = time.time()
    good = bool(constants())
    previous = '--previous' in sys.argv
    limit = 20 if '--through-20' in sys.argv else 10
    middle = grid(Q(1), Q(4), 300)
    large = grid(Q(4), Q(limit), 64*(limit-4))
    with Pool(8) as pool:
        def run(rows):
            return pool.map_async(row, [(a, b, ETA, KAP, previous) for a, b in rows], chunksize=4)

        jobs = [('1 <= R <= 4', run(middle)), (f'4 <= R <= {limit}', run(large))]
        bad = [(Q(2), Q(201, 100), Q(17, 25), KAP, previous)]
        if previous:
            W = weight()
            assert W[0] == 0
            small = grid(Q(0), Q(2, 5), 20) + grid(Q(2, 5), Q(1), 60)
            jobs.append(('previous 0 < R <= 1', run(small)))
            jobs.append(('previous high degrees', pool.map_async(
                layer, [(a, b, ETA, W) for a, b in grid(Q(0), Q(4), 80)], chunksize=1)))
            bad.extend([(Q(0), Q(1, 50), order, kappa, True)
                        for order, kappa in [(Q(17, 25), KAP), (ETA, (Q(2, 5), Q(1))),
                                             (ETA, (Q(1, 10), Q(0)))]])
            worse = pool.map_async(layer, [(Q(0), Q(1, 20), Q(11, 20), W)])
        rejected = pool.map_async(row, bad)
        for name, res in jobs:
            results = res.get()
            failures = [i for i, (ok, _) in enumerate(results) if not ok]
            good = good and not failures
            print(name, len(results), 'radius intervals,', sum(r[1] for r in results),
                  'boxes,', 'FAIL ' + str(failures[:8]) if failures else 'PASS')
        negative = rejected.get() + (worse.get() if previous else [])
        controls = not any(r[0] for r in negative)
        good = good and controls
        print(len(negative), 'negative controls rejected:', controls)
    print('PASS' if good else 'FAIL', round(time.time() - start, 1), 's')
    sys.exit(not good)

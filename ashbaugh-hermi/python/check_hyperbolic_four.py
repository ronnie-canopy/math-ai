#!/usr/bin/env python3
"""Certified radial inequalities in hyperbolic four-space for ball radii 0 < R <= 5 (ball arithmetic, python-flint).

See Section 4 of tex/every-index.tex and Claude's twenty-first reading in notes/literature-review-dec29.md.
row(): polynomial barriers H for w = r q, giving X_c >= 0 for c = ETA A and the bound for -log W,
       plus the three radius bounds in (9.9). Fits propose polynomials. Ball arithmetic certifies every sign.
The hand argument for the higher degrees uses the rational tests in check_spherical_ppw.py.
With --old-layer, also check the earlier interior estimate (smaller theta and a quartic weight).
"""
import sys
import time
from fractions import Fraction as Q
from multiprocessing import Pool

import numpy as np
from flint import acb, arb, ctx, fmpq
from scipy.integrate import solve_ivp

if not __debug__:
    raise RuntimeError("Run the check with assertions enabled.")

ctx.prec = 70
ETA, K0, Y1 = Q(63, 100), Q(92, 100), Q(11, 5)


def ball(q):
    q = Q(q)
    return arb(fmpq(q.numerator, q.denominator))


def hull(a, b):
    return a.union(b)


def plus(z):
    return z if z > 0 else arb(0) if z < 0 else hull(arb(0), z)          # contains the positive part


def bisect(f, a, b, n):                                                            # certified signs f(a) > 0 > f(b)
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


A2 = hull(*map(ball, bisect(lambda z: z.bessel_j(1), Q(38, 10), Q(39, 10), 40))) ** 2   # j_{1,1}^2 and j_{2,1}^2
B2 = hull(*map(ball, bisect(lambda z: z.bessel_j(2), Q(51, 10), Q(52, 10), 40))) ** 2


# regular mode over sinh^n, up to a factor
def regular(R, lam, n):
    z = acb(-((ball(R) / 2).sinh() ** 2))
    h = acb(ball(Q(2 * n + 3, 2)))
    ia = acb(ball(Q(9, 4)) - lam).sqrt()
    return z.hypgeom_2f1(h + ia, h - ia, acb(2 + n)).real


def levels(R):
    """R^2 a^2 and R^2 b^2, where lambda_1 = a^2 + 9/4 and lambda_2 = b^2 + 9/4. Both decrease in R.
    Brackets: the potentials 3/4 U and 15/4 U have 1/t^2 - R^2/3 <= U <= 1/t^2.
    For R <= 5 they exclude the next radial level."""
    if R == 0:
        return A2, B2
    old = ctx.prec
    ctx.prec = 130
    out = []
    for n, (l, u) in enumerate(((A2 - ball(R * R / 4), A2), (B2 - ball(5 * R * R / 4), B2))):
        lo = max((Q(1, 100), Q(987, 100))[n], Q(int(1000 * float(l.mid())) - 2, 1000))
        hi = Q(int(1000 * float(u.mid())) + 2, 1000)
        assert 0 < lo < hi < 39
        a, b = bisect(lambda x: regular(R, x / ball(R * R) + ball(Q(9, 4)), n), lo, hi, 34)
        out.append(hull(ball(a), ball(b)))
    ctx.prec = old
    return tuple(out)


def sig(p):                                                                        # (1 - p/sinh^2 sqrt p)/p, decreasing
    if p == 0:
        return arb(1) / 3
    r = p.sqrt()
    return (1 - p / r.sinh() ** 2) / p


def coth1(p):                                                                      # sqrt p coth sqrt p - 1, increasing
    if p == 0:
        return arb(0)
    r = p.sqrt()
    return r * r.coth() - 1


def coth2(p):
    return arb(1) / 3 if p == 0 else coth1(p) / p                        # decreasing


def shrink(R):
    return arb(1) if R == 0 else ball(R) ** 2 / ball(R).sinh() ** 2     # R^2/sinh^2 R, decreasing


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


# Bounds for E(x) = sum_{k>=2} A2/(j_{1,k}^2 - A2 x). Its series has positive coefficients and E(1) = 1.
E0, E1, F0, F1, F2 = map(Q, ('.8352', '.1227', '.8353', '.1228', '.0422'))


def under(x):
    return ball(E0) + ball(E1) * x


def over(x):
    return ball(F0) + ball(F1) * x + ball(F2) * x * x


def constants():
    e0, e1 = A2 / 8 - 1, A2 * A2 / 192 - 1
    return ball(E0) < e0 < ball(F0) and ball(E1) < e1 < ball(F1) and 1 - e0 - e1 < ball(F2)


def barriers(y0, y1, D0, D1, nu, B0, m=.01):
    """Floating point: H = 1 - x g from the left with residual m, H = (1-x) h from the right with residual -m."""
    def fs(p):
        r = np.sqrt(np.maximum(p, 1e-3))
        return np.where(p < 1e-3, 1 / 3 - p / 15, (1 - p / np.sinh(r) ** 2) / np.maximum(p, 1e-3))

    def right(x, H):
        return [((1 - H[0]) * (3 + H[0]) / x - 3 * y0 * fs(x * y0)
                 + (4 / (1 - x) + 4 * (.8353 + .1228 * x + .0422 * x * x) + nu / 2) * H[0] - D1 + m) / 2]

    def left(x, H):
        return [((1 - H[0]) * (3 + H[0]) / x - 3 * y1 * fs(x * y1) + (4 / (1 - x) + 4 * (.8352 + .1227 * x)) * H[0]
                 - D0 - m) / 2]
    h1 = (D1 - 3 * B0 - m) / 6
    b = (D0 + m + y1 - 4 - 4 * .8352) / 6
    s = solve_ivp(right, (1 - 1e-4, .12), [h1 * 1e-4], rtol=1e-10, atol=1e-13, dense_output=True)
    t = solve_ivp(left, (1e-5, .42), [1 - b * 1e-5], rtol=1e-10, atol=1e-13, dense_output=True)
    xr = .6075 - .3875 * np.cos(np.pi * (np.arange(80) + .5) / 80)
    xl = .21 - .205 * np.cos(np.pi * (np.arange(60) + .5) / 60)
    return (fit(np.append(xr, [1.] * 3), np.append(s.sol(xr)[0] / (1 - xr), [h1] * 3), 10),
            fit(xl, (1 - t.sol(xl)[0]) / xl, 8))


def row(job):
    R0, R1, order = job
    (a0, b0), (a1, b1) = levels(R0), levels(R1)
    y0, y1 = ball(R0 * R0), ball(R1 * R1)
    Dlo, Dhi, nu = (b1 - a0).lower(), (b0 - a1).upper(), (a1 - A2 + y1 / 4).upper()
    B0, B1, eta = shrink(R0), shrink(R1), ball(order)
    # upper bounds for c and c R^2/sinh^2 R
    c, A = eta * (Dhi / B1 - 3) / 2, eta * (Dhi - 3 * B1) / 2
    cmin = eta * (Dlo / B0 - 3) / 2
    assert cmin > 2

    def f(z):
        return float(z.mid())
    h, g = barriers(f(y0), f(y1), f(Dhi), f(Dlo), max(0, f(nu)), f(B0))
    h, g = [ball(v) for v in h], [ball(v) for v in g]
    dh, dg = derivative(h), derivative(g)
    slope = ball(K0) * (Dhi - 3 * B1) / 3
    count = 0

    def left(a, b):
        x = hull(ball(a), ball(b))
        G = poly(g, x)
        H = 1 - x * G
        dH = -G - x * poly(dg, x)
        inv = 1 / (1 - x)
        s1 = hull(sig(ball(a) * y1), sig(ball(b) * y1))
        s0 = hull(sig(ball(a) * y0), sig(ball(b) * y0))
        Y = G * (3 + H) - 3 * y1 * s1 + (4 * inv + 4 * under(x)) * H - 2 * dH - Dhi
        ct = y0 * hull(coth2(ball(a) * y0), coth2(ball(b) * y0))
        X = -plus(c * (G * (1 + H) - y0 * s0)) + G * (3 - H) - 3 * y1 * s1 + (8 * inv + 8 * under(x) + 2 * ct) * H - Dhi
        t = hull(ball(a).sqrt() if a else arb(0), ball(b).sqrt())
        # X at the barrier suffices only on the increasing branch of the quadratic.
        rising = 2 * (cmin + 1) * H - 4 + x * (8 * inv + 8 * under(x) + 2 * ct)
        return Y > 0 and X > 0 and H - slope * t * (1 - t) > 0 and rising > 0

    def right(a, b):
        x = hull(ball(a), ball(b))
        G = poly(h, x)
        H = (1 - x) * G
        dH = -G + (1 - x) * poly(dh, x)
        s1 = hull(sig(ball(a) * y1), sig(ball(b) * y1))
        s0 = hull(sig(ball(a) * y0), sig(ball(b) * y0))
        Y = (1 - H) * (3 + H) / x - 3 * y0 * s0 + 4 * G + (4 * over(x) + nu / 2) * H - 2 * dH - Dlo
        ct = y0 * hull(coth2(ball(a) * y0), coth2(ball(b) * y0))
        base = (1 - H) * (3 - H) / x - 3 * y1 * s1 + 8 * G + (8 * under(x) + 2 * ct) * H - Dhi
        X = base - plus(c * ((1 - H * H) / x - y0 * s0)) > 0 or base - plus(A * ((1 - x * y1 * s1) / B1
                                                                                 - H * H / B0) / x) > 0
        t = x.sqrt()
        # Even at x=1/4 we have 8x/(1-x)+8x E(x)>4.
        rising = 8 * a / (1-a) + 8 * a * E0 > 4
        return Y < 0 and X and G * (1 + t) - slope * t > 0 and rising

    for test, p, q in ((left, Q(0), Q(1, 4)), (right, Q(1, 4), Q(1))):
        stack = [(p + (q - p) * i / 16, p + (q - p) * (i + 1) / 16, 0) for i in range(16)]
        while stack:
            a, b, k = stack.pop()
            count += 1
            if test(a, b):
                continue
            if k > 9:
                return False, count
            m = (a + b) / 2
            stack += [(a, m, k + 1), (m, b, k + 1)]
    # A >= al.  k A^2 - (k A - 2)^2/4 is increasing, k = K0.
    al = (Dlo / B0 - 3) / 2
    k = ball(K0)
    cc = cmin * (cmin + 2)
    exterior = k * al**2 - (k * al - 2)**2 / 4 - ball(Q(3, 2)) - (a0 + 9 * y1 / 4) / B1
    return bool(exterior > 0 and a0 < ball(Q(23, 20)) * B1 * cc and
                4 * ball(R1).cosh()**2 < cc), count


def weight():
    """One rational quartic up to 11/5, then its endpoint value."""
    return [Q(0), Q(62, 100), -Q(47, 1000), -Q(9, 100), Q(228, 10000)]


def layer(job):
    R0, R1, order, W = job
    (a0, b0), (a1, b1) = levels(R0), levels(R1)
    B0, B1 = shrink(R0), shrink(R1)
    W = [ball(v) for v in W]
    dW = derivative(W)
    V1 = horner(W, ball(Y1))
    count = 0
    al = hull(((b1 - a0) / B0 - 3) / 2, ((b0 - a1) / B1 - 3) / 2)
    B = hull(B0, B1)
    a2 = hull(a1 / B0, a0 / B1)   # alpha_0 and a^2 sinh^2 R
    eta, k0, cosh = ball(order), ball(K0), hull(ball(R0).cosh(), ball(R1).cosh())
    c = eta * al
    cc = c * (c + 2)
    root = cc.sqrt()

    # contains a lower bound for M, None outside the ball
    def potential(y, m):
        sm = m.sqrt() if m.lower() > 0 else hull(arb(0), m.upper().sqrt())
        up, lo = 1 - y * sm / (root * B.sqrt()), 1 - cosh * y * sm / root          # lo <= sinh r/sinh R <= up
        if up.upper() <= 0:
            return None
        ah = eta + (1 - m) * k0 * y * y / 3
        br = 1 + 3 * m / (4 * cc) - plus(1 / ah - (2 / al + ah) * al * al * m / cc)
        if br > 0:
            return br / up.upper() ** 2 - a2 * m / cc
        return hull(br / lo ** 2, br) - a2 * m / cc if lo > 0 else arb(-99)

    stack = [(p + (q - p) * i / 8, p + (q - p) * (i + 1) / 8, Q(j, 8), Q(j + 1, 8), 0, z)
             for z, p, q in ((0, Q(0), Y1), (1, Y1, Q(8))) for i in range(8) for j in range(8)]
    while stack:
        a, b, p, q, k, z = stack.pop()
        count += 1
        y, m = hull(ball(a), ball(b)), hull(ball(p), ball(q))
        M = potential(y, m)
        if M is None or (M - V1 * V1 if z else poly(dW, y) - poly(W, y) ** 2 + M) > 0:
            continue
        if k > 18:
            return False, count
        if k % 2 == 0:
            h = (a + b) / 2
            stack += [(a, h, p, q, k + 1, z), (h, b, p, q, k + 1, z)]
        else:
            h = (p + q) / 2
            stack += [(a, b, p, h, k + 1, z), (a, b, h, q, k + 1, z)]
    # y >= 8, where 64 mu <= c_c R^2/sinh^2 R
    for j in range(64):
        m = hull(ball(Q(j, 64)), ball(Q(j + 1, 64)))
        if ball(Q(j, 64)) > cc * B / 64:
            break
        if not 1 - plus(1 / (eta + (1 - m) * k0 * ball(Q(64, 3))) - m / eta) - a2 * m / cc - V1 * V1 > 0:
            return False, count
    return True, count


if __name__ == '__main__':
    start = time.time()
    good = constants()
    rows = [(Q(i, 50), Q(i + 1, 50)) for i in range(50)] + [(Q(i, 100), Q(i + 1, 100)) for i in range(100, 500)]
    with Pool(8) as pool:
        one = pool.map_async(row, [(a, b, ETA) for a, b in rows], chunksize=1)
        bad1 = pool.map_async(row, [(a, b, Q(17, 25)) for a, b in rows[::90]])
        tests = [('radial barriers and radius bounds', one)]
        controls = [bad1]
        if '--old-layer' in sys.argv:
            W = weight()
            wide = [(Q(i, 20), Q(i + 1, 20)) for i in range(100)]
            tests.append(('optional earlier interior estimate', pool.map_async(
                layer, [(a, b, ETA, W) for a, b in wide], chunksize=1)))
            controls.append(pool.map_async(layer, [(a, b, Q(11, 20), W) for a, b in wide[::30]]))
        for name, task in tests:
            res = task.get()
            ok = all(r[0] for r in res)
            good = good and ok
            print(name + ', 0 < R <= 5:', len(res), 'radius intervals,', sum(r[1] for r in res), 'boxes,',
                  'PASS' if ok else 'FAIL')
        for order, task in zip(('.68', '.55'), controls):
            ok = not any(r[0] for r in task.get())
            good = good and ok
            print('controls with order', order, 'fail as they should:', ok)
    print('PASS' if good else 'FAIL', round(time.time() - start, 1), 's')
    sys.exit(not good)

"""Ball arithmetic check of the sharp uniform shift (pi e/6) d V^(-2/d), last section of berezin-volume-shift.tex. Needs python-flint, scipy.

Put V = 1, p = d/2, n = p+1, m = p+2, beta = pi e/6, S(z) = R_1(z)/(L_1 z^n). Claim: S(z) <= (1 - beta d/z)^n for z > lambda_1.
  High: S(z) <= 1 - d/sqrt((d+1)^2 + 48 z R^2/(d+2)), R the radius of the unit-volume ball      (Goel, Theorem 1.1, d >= 2)
  Low:  S(z) <= (1+1/n)^n T(t) / (2 P(Y >= t z m/n)) for every t > 0, Y gamma of shape m+1, T(t) = (4 pi t)^p Z_ball(t).
Three bounds for T, with tau = t/R^2, y = pi e t, nu = l+p-1, alpha_k the zeros of Ai(-x):
  O: (sqrt(4 pi t) exp(v^2/(2y)) / (2 sinh v))^d for every v > 0                                        (heat paper)
  D: the sum over l, k with j_(nu,k) >= nu + alpha_k (nu/2)^(1/3) (Qu-Wong, nu > 0) and
     j_(nu,k)^2 >= nu^2 + pi^2 (k-1/4)^2 (McCann, nu >= 0). Used for d < SUM. For d <= 12 the first zeros are
     enclosed by sign changes instead.
  E: the closed form in Lemma "explicit" of berezin-volume-shift.tex, with 1.3 for w >= 1.9 and with the constant C of the paragraph
     after the lemma for 3/(2c) <= w < 1.9, c the certified lower bound of alpha_1. Used for d >= SUM.
For fixed t both right sides increase with z, and so does (1 - beta d/z)^n. On [z0, z1] it suffices to compare the bound at
z1 with the target at z0. Beyond the last cell z D(z) >= beta d n finishes by Bernoulli's inequality.
Start: lambda_1 >= max(pi e d/2, 4 p sqrt(p+1)/R^2), from the heat paper and from sum j^(-4) = 1/(16 p^2 (p+1)).
Floating point only proposes z1, t, v, f. Every inequality that is used is decided by arb.
Usage: certify_shift.py [FIRST LAST]      default 2 999
"""
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from math import ceil, e, exp, inf, lgamma, log, log1p, pi, sinh, sqrt, tanh
import numpy as np
from flint import arb, ctx, fmpq
from scipy.optimize import brentq
from scipy.special import ai_zeros, gammaincc, jv, logsumexp

if not __debug__:
    raise RuntimeError("Run this certificate without -O or PYTHONOPTIMIZE")
ctx.prec = 120
SUM, K = 45, 40
PI, EE = arb.pi(), arb(1).exp()
BETA = PI * EE / 6
beta = pi * e / 6
AI = -ai_zeros(K)[0]


def q(x):
    return fmpq(round(x * 2**40), 2**40)


@lru_cache(None)
def airy():
    """Lower bounds of the first K zeros of Ai(-x), certified as the first K by the count of sign changes below."""
    low = [fmpq(int(a * 10**9) - 1, 10**9) for a in AI]
    high = [x + fmpq(3, 10**9) for x in low]
    for a, b in zip(low, high):
        assert (-arb(a)).airy_ai() * (-arb(b)).airy_ai() < 0
    # No zero is missed: Ai(-x) and Ai'(-x) have no common zero and Ai'' = x Ai, so by Sturm comparison on (a, b)
    # with Ai(-x)'' = -x Ai(-x), consecutive zeros are at least pi/sqrt(b) apart.
    edges = [fmpq(0)] + high
    for a, b in zip(edges, low):
        if a > 0:
            assert arb(b - a) < 2 * PI / arb(b + 1).sqrt()
    assert low[0] < 3 and (-arb(low[0])).airy_ai() > 0
    x = fmpq(0)
    while x < low[0]:                       # Ai(-x) >= Ai(-x0) - |x - x0| max|Ai'| on small steps
        s = min(x + fmpq(1, 50), low[0])
        assert (-(arb((x + s) / 2) + arb(0, 1) * arb((s - x) / 2))).airy_ai() > 0 or low[0] - x < fmpq(1, 10)
        x = s
    return low


def binom_mult(d, l):
    if d == 2:
        return 1 if l == 0 else 2
    a = 2 * l + d - 2
    for j in range(1, d - 2):
        a = a * (l + j) // 1
    f = 1
    for j in range(2, d - 1):
        f *= j
    assert a % f == 0
    return a // f


def enclosed(nu, lower):
    """Lower bounds of the first zeros of J_nu, certified. lower is a lower bound of the first zero.
    Gaps between zeros are at least 3 (Sturm: u = sqrt(x) J has u'' = -(1 + (1/4-nu^2)/x^2) u, and x > 2).
    Between neighbouring brackets the signs agree, so a missed zero would come in a pair and force a gap of 9."""
    f = float(nu.p) / float(nu.q)
    x = np.arange(max(f, .5), f + 45, .05)
    y = jv(f, x)
    out, before = [], None
    for i in np.nonzero(y[:-1] * y[1:] < 0)[0][:12]:
        root = brentq(lambda t: jv(f, t), x[i], x[i + 1])
        a, b = q(root - 1e-7), q(root + 1e-7)
        sa, sb = arb(a).bessel_j(arb(nu)), arb(b).bessel_j(arb(nu))
        assert (sa > 0 and sb < 0) if len(out) % 2 == 0 else (sa < 0 and sb > 0)
        assert arb(a) < lower + 3 if before is None else b - before < 9
        out.append(arb(a))
        before = a
    return out


@lru_cache(4)
def table(d):
    """Lower bounds for the squared zeros, as floats and as arb."""
    L = 40 + 3 * d
    low = airy()
    rows, F, M = [], [], []
    for l in range(L):
        nu = fmpq(2 * l + d - 2, 2)
        mu = binom_mult(d, l)
        row = []
        sharp = []
        for k in range(1, K + 1):
            b = PI**2 * arb(fmpq(4 * k - 1, 4))**2 + arb(nu * nu)
            if nu > 0:
                a = (arb(nu) + arb(low[k - 1]) * arb(nu / 2).root(3))**2
                b = a if a > b else b
            if k == 1 and d <= 12 and l < 30:
                sharp = enclosed(nu, b.sqrt())
            if k <= len(sharp):
                b = sharp[k - 1]**2
            row.append(b)
            F.append(float(b))
            M.append(log(mu))
        rows.append((mu, nu, row))
    return rows, np.array(F), np.array(M)


def fE(t, d, R2, f):
    tau = t / R2
    X = f * d / 2 / tau
    aw = AI[0] * 2**(2 / 3) * tau * X**(2 / 3)
    if aw < 1.5:
        return inf
    big = log(1.3) if aw >= 1.901 * AI[0] else 1.5 - log(2 * sqrt(pi)) - 1.5 * log(1.5 / AI[0])
    s, r = 2 / 3 * aw, (d - 2) * (d - 3) * (d - 4) / 24 / X
    a = d - 2 + 2 * r - 2 * s
    if a <= 0:
        return inf
    I = -log(2) - (a + 1) / 2 * log(tau) + lgamma((a + 1) / 2)
    J = a / 2 * (log(a / (2 * tau)) - 1)
    return d / 2 * log(4 * pi * t) + log(2) - lgamma(d - 1) + big - aw - r + (s - r) * log(X) + max(I, J) + log1p(exp(-abs(I - J)))


def fO(t, d):
    y = pi * e * t
    v = brentq(lambda u: u * tanh(u) - y, 1e-9, y + 2)
    return d * (.5 * log(4 * pi * t) + v * v / (2 * y) - log(2 * sinh(v))), v


def propose(d, z, R2):
    """Best of the bounds at z as (log bound, kind, t, parameter)."""
    best = (log1p(-d / sqrt((d + 1)**2 + 48 * z * R2 / (d + 2))), "G", 0., 0.)
    n = d / 2 + 1
    a = min(beta * d / z, .5)
    grid = list(np.linspace(max(.1, 1 - 3 / sqrt(n)), 1 + 3 / sqrt(n), 13)) + [x / (1 - a) for x in (.95, 1, 1.05)]
    for r in grid:
        P = gammaincc(n + 2, r * (n + 1))
        if P < 1e-250:
            continue
        t = r * n / z
        c = n * log(1 + 1 / n) - log(2 * P)
        w, v = fO(t, d)
        best = min(best, (c + w, "O", t, v))
        if d < SUM:
            rows, F, M = table(d)
            if t / R2 * (len(rows) + d / 2)**2 < d / 2 + 4 * sqrt(d) + 20:      # the float sum would be cut off
                continue
            best = min(best, (c + d / 2 * log(4 * pi * t) + logsumexp(M - F * t / R2), "D", t, 0.))
        else:
            f = min((.8, .85, .9, .95, 1., 1.05, 1.1), key=lambda f: fE(t, d, R2, f))
            best = min(best, (c + fE(t, d, R2, f), "E", t, f))
    return best


def bound_E(d, t, R2, f):
    al = arb(airy()[0])
    tau = arb(t) / R2
    X = arb(f) * d / 2 / tau
    aw = al * (4 * tau**3 * X**2).root(3)
    if aw > fmpq(19, 10) * (al + fmpq(1, 10**8)):
        big = arb(fmpq(13, 10))
    else:
        assert aw > fmpq(3, 2)
        big = arb(fmpq(3, 2)).exp() / (2 * PI.sqrt() * (arb(fmpq(3, 2)) / al)**arb(fmpq(3, 2)))
    s = 2 * aw / 3
    r = arb((d - 2) * (d - 3) * (d - 4)) / 24 / X
    a = d - 2 + 2 * r - 2 * s
    assert a > 0
    total = ((a + 1) / 2).lgamma() - (a + 1) / 2 * tau.log() - arb(2).log()
    top = a / 2 * ((a / (2 * tau)).log() - 1)
    pre = arb(d) / 2 * (4 * PI * t).log() + arb(2).log() - arb(d - 1).lgamma() + big.log() - aw - r + (s - r) * X.log()
    return (pre + total).exp() + (pre + top).exp()


def bound_D(d, t, R2):
    rows = table(d)[0]
    tau = arb(t) / R2
    g = (-tau * PI**2 * arb(fmpq(4 * K + 3, 4))**2).exp()
    tail_k = g / (1 - (-tau * PI**2 * 2 * arb(fmpq(4 * K + 3, 4))).exp())
    full_k = sum(((-tau * PI**2 * arb(fmpq(4 * k - 1, 4))**2).exp() for k in range(1, K + 1)), arb(0)) + tail_k
    total = arb(0)
    for mu, nu, row in rows:
        total += mu * (sum(((-tau * b).exp() for b in row), arb(0)) + (-tau * arb(nu * nu)).exp() * tail_k)
    L = len(rows)
    nu = fmpq(2 * L + d - 2, 2)
    first = binom_mult(d, L) * (-tau * arb(nu * nu)).exp()
    ratio = arb(fmpq(binom_mult(d, L + 1), binom_mult(d, L))) * (-tau * arb(2 * nu + 1)).exp()     # decreases with l
    assert ratio < 1
    total += full_k * first / (1 - ratio)
    return (4 * PI * t)**(arb(d) / 2) * total


def dimension(d):
    p, n, m = fmpq(d, 2), fmpq(d + 2, 2), fmpq(d + 4, 2)
    R2 = arb(p + 1).gamma()**arb(fmpq(2, d)) / PI
    fR2 = exp(2 / d * lgamma(1 + d / 2)) / pi
    z0 = q(max(pi * e * d / 2, 2 * d * sqrt(d / 2 + 1) / fR2) * (1 - 1e-6))
    assert arb(z0) < PI * EE * d / 2 or arb(z0) < 4 * arb(p) * arb(p + 1).sqrt() / R2
    count = {"G": 0, "O": 0, "D": 0, "E": 0}
    slack = inf
    while not arb(z0) * d / (arb((d + 1)**2) + 48 * arb(z0) * R2 / (d + 2)).sqrt() > BETA * d * arb(n):
        f0 = float(z0.p) / float(z0.q)
        aim = lambda z: (d / 2 + 1) * log1p(-beta * d / z)
        goal = aim(f0)
        slack = min(slack, (goal - propose(d, f0, fR2)[0]) * 1.)
        a, b = 0., .5
        for _ in range(9):
            c = (a + b) / 2
            a, b = (c, b) if propose(d, f0 * (1 + c), fR2)[0] < goal - 1e-6 else (a, c)
        assert a > 0, str((d, f0, propose(d, f0, fR2), goal))
        z1 = q(f0 * (1 + a))
        assert z1 > z0 and arb(z0) > BETA * d
        _, kind, t, extra = propose(d, float(z1.p) / float(z1.q), fR2)
        if kind == "G":
            bound = 1 - d / (arb((d + 1)**2) + 48 * arb(z1) * R2 / (d + 2)).sqrt()
        else:
            t = arb(q(t))
            assert t > 0
            if kind == "O":
                v = arb(q(extra))
                T = ((4 * PI * t).sqrt() * (v * v / (2 * PI * EE * t)).exp() / (2 * v.sinh()))**d
            else:
                T = bound_D(d, t, R2) if kind == "D" else bound_E(d, t, R2, q(extra))
            P = (t * arb(z1 * m / n)).gamma_upper(arb(m + 1), regularized=1)
            assert P > 0
            bound = arb(1 + 1 / n)**arb(n) / 2 * T / P
        assert bound < (1 - BETA * d / arb(z0))**arb(n), str((d, f0, kind))
        count[kind] += 1
        z0 = z1
    return d, count, slack


def airy_sum():
    """sum_k exp(-alpha_k w) <= 1.3 exp(-alpha w1) (w/w1)^(-alpha w1) for all w > 0 and w1 >= 19/10, alpha = alpha_1.
    The right side at fixed w < w1 increases with w1, so w1 = 19/10 is the worst case.
    For w >= 9/10 compare with exp(-alpha w). For w < 9/10 use sum <= 1/(2 sqrt(pi) w^(3/2)) (Golden-Thompson)."""
    low = airy()
    w = arb(fmpq(9, 10))
    al = arb(low[0]) + arb(0, 3e-9)
    total = sum(((al - a) * w).exp() for a in map(arb, low[1:])) + 1
    half = w / 2
    total += (al * w).exp() * (-arb(low[-1]) * half).exp() / (2 * PI.sqrt() * half**arb(fmpq(3, 2)))
    assert total < fmpq(13, 10)
    power = al * fmpq(19, 10)
    assert power > fmpq(3, 2)
    assert 1 / (2 * PI.sqrt() * w**arb(fmpq(3, 2))) < arb(fmpq(13, 10)) * (-power + power * (fmpq(19, 10) / w).log()).exp()


def large():
    """The arithmetic of the argument for d >= 1000 in berezin-volume-shift.tex, with u = pi e d t."""
    f = lambda a, b=1: arb(fmpq(a, b))
    al = arb(airy()[0])
    d = f(1000)
    eps = ((PI * d).log() / d + 1 / (3 * d * d)).exp()
    # u <= 4
    c1, c2 = (1 + 1 / d)**2, 12 * eps * (1 + 4 / (6 * (d / 2 + 1)))
    high = lambda u: 1 / (c1 + c2 / u).sqrt()
    assert 4 * (c1 + c2 / 2) < 36
    grid = [f(2), f(14, 5), f(67, 20), f(37, 10), f(39, 10), f(4)]
    for a, b in zip(grid, grid[1:]):
        assert 1 - (-b / 6).exp() < high(a)
    # needed gain at b = a sqrt(m) <= sqrt(2) U/6, U = u/sqrt(d)
    base = 1 - f(2).log() + (2 * PI).log() / 2 + f(1, 2) - f(3, 2).log() + 1 / (12 * (d / 2 + 2))
    slope = f(2).sqrt() / 6
    need = lambda U: base + ((slope * U + ((slope * U)**2 + 4).sqrt()) / 2).log()
    # u >= 14 sqrt(d)
    y = f(3, 2) * (1 + 2 / d)
    assert f(9, 400) - f(1, 20) + (1 + 3 * y / 10)**2 / 180 < -f(1, 65)
    assert f(196, 65) > need(f(14)) and f(28, 65) > f(1, 14)
    # 4 <= u <= 14 sqrt(d)
    shrink = ((1 - 1 / d)**2 / eps).root(3)
    assert 2 * shrink > f(19, 10)
    gain = lambda u: shrink * al * (2 * u).root(3) - f(13, 10).log() - (8 * PI * u).log() / 2
    root = d.sqrt()
    for low, U in ((f(4), f(1)), (root, f(5)), (5 * root, f(14))):
        assert shrink * al * (2 * low).root(3) / 3 > f(1, 2)             # gain increases from here on
        s = 2 * (al + fmpq(1, 10**8)) / 3 * (2 * U * root).root(3)
        N = (d - 1) / 2
        for gamma in (U * U / 36 * d / (d - 1), s * s / (2 * (N - s)) + s / (N - s)):
            loss = U * (f(901, 100) + (PI * d).log()) / (6 * root) + gamma + f(6, 5) * (U * root).sqrt() / d
            assert gain(low) - loss > need(U)
        loss = float(loss) + max(0, float(U * U / 36 * d / (d - 1) - gamma))
        print("  d >= 1000, u up to %2d sqrt(d): gain %.2f, losses %.2f, needed %.2f" % tuple(map(float, (U, gain(low), loss, need(U)))))


if __name__ == "__main__":
    began = time.time()
    airy_sum()
    large()
    a, b = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (2, 999)
    todo = sorted(range(a, b + 1), key=lambda d: (d >= SUM, -d))
    with ProcessPoolExecutor(5) as pool:
        rows = list(pool.map(dimension, todo, chunksize=2))
    assert sorted(r[0] for r in rows) == list(range(a, b + 1))
    total = {k: sum(r[1][k] for r in rows) for k in "GODE"}
    worst = min(rows, key=lambda r: r[2])
    print(f"PASS d = {a},...,{b}: {sum(total.values())} cells {total}, least slack in the exponent about {worst[2]:.3f}"
          f" at d = {worst[0]}, {time.time() - began:.0f} s")

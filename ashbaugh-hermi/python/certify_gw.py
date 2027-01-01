"""Interval certificate for a numerical comparison in Geisinger and Weidl, arXiv:0909.1266, p. 19.

Claim: for every dimension 2 <= d <= 633 and every t > 0 their bound (42) lies below the
Harrell-Hermi expression (6) at volume one. For d = 634 a time is certified where it does not.
Equation numbers follow the arXiv version. In the journal (42) is (4.7) and (6) is (1.6).
Assumes their Corollary 9. The analytic steps are in notes/lean-heat.md.

python certify_gw.py            all dimensions, in parallel
python certify_gw.py 2 100 633  selected dimensions
"""
import sys
from concurrent.futures import ProcessPoolExecutor

from flint import arb, ctx

if not __debug__:
    raise SystemExit("run without -O")
ctx.prec = 100
PI = arb.pi()


def Q(a, x):
    return x.gamma_upper(a, regularized=1)


def hull(a, b):
    return a.union(b)


def first_zero(nu):
    """Enclose j_{nu,1} by a certified sign change below the second zero.

    For nu >= 1/2 consecutive zeros differ by at least pi, and j_{nu,1} > nu + 1.8557 nu^(1/3)
    (Qu and Wong, Trans. Amer. Math. Soc. 351 (1999), 2833-2859). For nu = 0, J_0 > 0 on [0, 2]
    from 1 - x^2/4, and zeros beyond 2 differ by more than 3 by Sturm comparison.
    """
    ctx.prec = 200 + 4 * int(float(nu.mid()))     # the series for J loses digits at large order

    def f(x):
        return x.bessel_j(nu)
    if bool(nu > 0):
        low = nu + arb("1.8557") * nu ** (arb(1) / 3)
        second = low + PI
    else:
        low, second = arb(2), arb(5)
    a = arb(low.mid())
    assert bool(f(a) > 0)
    b = a
    while not bool(f(b) < 0):
        b = arb((b + arb("0.05")).mid())
        assert bool(b < second)
    for _ in range(80):
        m = arb(((a + b) / 2).mid())
        if bool(f(m) > 0):
            a = m
        elif bool(f(m) < 0):
            b = m
        else:
            break
    ctx.prec = 100
    return hull(a, b)


def constants(d):
    sg = {2: arb(5) / 2, 3: arb(2)}.get(d, arb(3) / 2)
    D = arb(d)
    lg = (D / 2 + 1).lgamma()
    lh = ((D + 1) / 2).lgamma()
    lam = PI * first_zero(D / 2 - 1) ** 2 / (2 * lg / D).exp()
    b = sg + (D + 1) / 2
    B = (arb(1) / 2).gamma() * (b.lgamma() - (b + arb(1) / 2).lgamma()).exp()
    c1 = B / 2 * ((D - 1) / D * lg - lh).exp()
    c2 = PI ** 2 * (D - 1) * B / (96 * (2 * sg + D - 1)) * ((D - 3) / D * lg - lh).exp()
    return sg + D / 2 + 1, lam, c1, c2     # alpha; the other orders are alpha - 1/2, alpha - 3/2


def certify(d):
    al, lam, c1, c2 = constants(d)
    half = arb(1) / 2

    def r(x):
        return (4 * PI * x / lam).sqrt()
    # 1. 0 < x <= x0: Q <= 1, 1 - exp(-t) <= t, and R >= r (c1 Q(x0) - c2 r^2)
    x0 = arb(1) / 64
    while not bool(c1 * Q(al - half, x0) - c2 * r(x0) ** 2 > r(x0) / (4 * PI)):
        x0 /= 2
        assert bool(x0 > arb("1e-12"))
    # 2. x >= X: tail bound for Q, decreasing after division by exp(-x / lam)
    X = arb((al * 5 / 4 + 4).mid())
    while True:
        dec = X * (1 - 1 / lam) - (al - 1)
        if bool(dec > 0):
            g = X / lam - X + (al - 1) * X.log() - al.lgamma() - (1 - (al - 1) / X).log()
            if bool(g < 0):
                break
        X += 1
    # 3. the compact range, by monotonicity on subintervals
    n, low = 0, None
    n0 = 64
    pts = [arb((x0 + (X - x0) * k / n0).mid()) for k in range(n0 + 1)]
    pts[0], pts[-1] = x0, X
    stack = list(zip(pts, pts[1:]))
    while stack:
        a, b = stack.pop()
        n += 1
        left = (-b / lam).exp()
        R = c1 * r(a) * Q(al - half, b) - c2 * r(b) ** 3 * Q(al - 3 * half, a)
        gap = left - Q(al, a) + (R if bool(R > 0) else 0)
        if bool(gap > 0):
            low = min(low, float(gap.mid())) if low is not None else float(gap.mid())
            continue
        if not bool(b - a > arb("1e-7")):
            return d, False, n, float(a.mid() / lam.mid())
        m = arb(((a + b) / 2).mid())
        stack += [(a, m), (m, b)]
    return d, True, n, low


def fails(d, t):
    """Certify that (42) exceeds (6) at one time."""
    al, lam, c1, c2 = constants(d)
    t = arb(t)
    x = lam * t
    r = (4 * PI * t).sqrt()
    h = arb(1) / 2
    R = c1 * r * Q(al - h, x) - c2 * r ** 3 * Q(al - 3 * h, x)
    assert bool(R > 0)
    return bool(Q(al, x) - R > (-t).exp())


if __name__ == "__main__":
    dims = [int(a) for a in sys.argv[1:]] or list(range(2, 634))
    with ProcessPoolExecutor(8) as ex:
        out = list(ex.map(certify, sorted(dims, reverse=True), chunksize=4))
    bad = [o for o in out if not o[1]]
    print("dimensions", min(dims), "to", max(dims), "count", len(out), "failures", bad[:5])
    print("intervals", sum(o[2] for o in out), "largest case", max(out, key=lambda o: o[2]))
    assert not bad
    if not sys.argv[1:]:
        assert fails(634, "0.0924177")
        print("d = 634 certified to fail at t = 0.0924177")
    print("PASS")

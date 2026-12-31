"""Exact-radius certificate. See notes/zeta-radius.md. Run with python-flint."""

import math

from check_zeta_collision import certify, disk, jet
from check_zeta_inverse import pole
from flint import acb, acb_poly, arb, ctx, fmpq

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 110
N = 128
X = acb_poly(pole(1, N).reversion().coeffs())
Xp = X.derivative()
R = arb(".94")
eps = arb(".00004")


def arc(r, i, n):
    c = r * acb(fmpq(2 * i + 1, 2 * n)).exp_pi_i()
    h = r * arb.pi() / (2 * n)
    return c, h, disk(c, h)


def cover(fn, n):
    stack = [(i, n) for i in range(n)]
    total = 0
    mx = 0
    while stack:
        i, m = stack.pop()
        if fn(i, m):
            total += 1
            mx = max(mx, m)
        else:
            assert m < 2**21, (i, m)
            stack.extend([(2 * i, 2 * m), (2 * i + 1, 2 * m)])
    print(fn.__name__, total, mx, flush=True)


def checkx(i, n):
    c, h, Z = arc(R, i, n)
    W = disk(X(c), h * (abs(Xp(c)) + h * 25) + eps)
    return abs(W) < arb("1.36") and jet(Z - 1, W)[3].real < -arb("0.5")


J = 18
z = acb_poly([0, 1])
t = acb_poly([1])
f = acb_poly([1])
for j in range(J - 1, -1, -1):
    c = max(1, j) if j >= 4 else 1
    t = t * (z + j) * fmpq(1, c)
    f = t - X * f * fmpq(1, (j + 1) * c)
den = math.prod(1 - R / j for j in range(4, J))

assert sum(abs(v) * R**i for i, v in enumerate(f.coeffs())) / den < arb(".000011")
assert sum(abs(v) * R**i for i, v in enumerate(Xp.derivative().coeffs())) < 25
cover(checkx, 1024)
a, b, U = certify()
assert abs(X(U) - b) < eps


def shift(k, w):
    e = disk(0, arb({4: ".1", 5: ".005", 6: ".00018"}[k]))
    for _ in range({4: 12, 5: 4, 6: 3}[k]):
        t = acb(1)
        r = acb(1)
        for j in range(1, k):
            t *= w / (j * (k - j - e))
            r += t
        # e*r = w*t/k * hyper
        e = t * w / k * (-w).hypgeom([1], [k + 1, 1 + e]) / r
    return e


def values(r, i, n):
    c, h, z = arc(r, i, n)
    w = disk(X(c), h * (abs(Xp(c)) + h * 25) + eps)
    if not abs(w) < arb("1.36"):
        return None
    L = w - z
    D = 1 + 6 * w - 6 * z - 2 * z * z  # 2T-S^2 with S=-5+w-z and T=13-2w+2z-z^2
    for k in (4, 5, 6):
        e = shift(k, w)
        L -= e
        D += (4 * k - 10) * e - 2 * e * e
    L = disk(L, arb(".000006"))
    D = disk(D, arb(".00012")) - L * L
    return z, L, D


def ratio(i, n):
    out = values(R, i, n)
    if out is None:
        return False
    z, L, D = out
    q = (1 - z / U) * (1 - z / U.conjugate())
    return abs(L) < arb(".69") and abs(D / q - 1) < arb(".85")


def bound(i, n):
    out = values(abs(U), i, n)
    if out is None:
        return False
    _z, _L, D = out
    return abs(D) < arb(".2") or abs(D.sqrt() - 1) < arb("1.12")


cover(ratio, 512)
cover(bound, 512)
print("global checks passed")

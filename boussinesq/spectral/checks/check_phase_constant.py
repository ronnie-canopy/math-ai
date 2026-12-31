"""Sharp phase bound 9 theta^2 <= 4 (log B + B(A-1)) for the scalar semigroup of IX.6.3 (notes/phase-constant.md).

A. Exact: chain rule for the barrier phi = beta + D - 9 theta^2/4 - h/2, h = d^2/(1+d)^2, d = max(beta-D, 0).
B. Ball arithmetic: G(beta, D) > 0 for beta, D >= 0, 0 < beta + D <= 5, where
   G = Q (D + e^beta - cos(2 sqrt w)) - 3 w/p,  w = beta + D - h/2,  Q = 1 + h'/2,  p = 1 - h'/2 + D Q.
   Near zero a lower bound for p G/u^2, u = beta + D, is used that is regular at u = 0.
C. Sharpness: along theta = c e^{3s} the ratio (log B + B(A-1))/theta(0)^2 tends to 9/4.
"""
from itertools import pairwise

import numpy as np
import sympy as sp
from flint import arb, ctx

ctx.prec = 80


def hull(lo, hi):
    return arb((lo + hi) / 2, (hi - lo) / 2)


def exact():
    b, D, t, v, a = sp.symbols("beta D theta v a", positive=True)
    k = sp.Rational(1, 2)
    d = b - D
    h = d**2 / (1 + d)**2
    hp = 2 * d / (1 + d)**3
    bs = sp.Rational(3, 4) * v**2
    # a = A - 1, a_s = a + 1 - e^{-beta} cos 3 theta, D = e^beta a
    ds = (bs * sp.exp(b) * a + sp.exp(b) * (a + 1 - sp.exp(-b) * sp.cos(3 * t))).subs(a, D * sp.exp(-b))
    phi = b + D - sp.Rational(9, 4) * t**2 - k * h
    phis = sp.diff(phi, b) * bs + sp.diff(phi, D) * ds + sp.diff(phi, t) * v
    Q, P = 1 + k * hp, 1 - k * hp
    p = P + D * Q
    square = sp.Rational(3, 4) * p * (v - 3 * t / p)**2
    rest = Q * (D + sp.exp(b) - sp.cos(3 * t)) - sp.Rational(27, 4) * t**2 / p
    assert sp.simplify(phis - square - rest) == 0
    y = sp.symbols("y")
    assert sp.series(sp.cos(y), y, 0, 6).removeO() == 1 - y**2 / 2 + y**4 / 24


def near(u0, u1, a0, a1):
    """Lower bound of p G/u^2 with beta = a u, D = (1-a) u, from e^x >= 1+x+x^2/2 and cos y <= 1-y^2/2+y^4/24."""
    u, a = hull(u0, u1), hull(a0, a1)
    m = hull(max(2 * a0 - 1, 0.0), max(2 * a1 - 1, 0.0))
    d = u * m
    h = m * m / (1 + d)**2 / 2            # h/(2 u^2)
    q = m / (1 + d)**3                    # h'/(2 u)
    Q = 1 + u * q
    return h + a * a / 2 - arb(2) / 3 + ((1 - a) * Q * Q - u * q * q) * (3 - 2 * h * u + u * a * a / 2 - 2 * u / 3)


def direct(b0, b1, D0, D1):
    b, D = hull(b0, b1), hull(D0, D1)
    d = hull(max(b0 - D1, 0.0), max(b1 - D0, 0.0))
    h = d * d / (1 + d)**2 / 2
    q = d / (1 + d)**3
    Q, w = 1 + q, b + D - h
    return Q * (D + b.exp() - (2 * w.sqrt()).cos()) - 3 * w / (1 - q + D * Q)


def certify(f, box, skip=lambda *_: False):
    stack, n = [box], 0
    while stack:
        x0, x1, y0, y1 = stack.pop()
        if skip(x0, x1, y0, y1):
            continue
        n += 1
        if f(x0, x1, y0, y1) > 0:
            continue
        assert x1 - x0 > 1e-5 and n < 400000, (x0, x1, y0, y1)
        xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
        stack += [(x0, xm, y0, ym), (xm, x1, y0, ym), (x0, xm, ym, y1), (xm, x1, ym, y1)]
    return n


def ratio(c):
    s = np.linspace(-8, 0, 400001)
    th, be = c * np.exp(3 * s), 9 / 8 * c * c * np.exp(6 * s)     # beta_s = (3/4) theta_s^2
    g = np.exp(-s) * (1 - np.exp(-be) * np.cos(3 * th))
    cost = np.sum(g[1:] + g[:-1]) / 2 * (s[1] - s[0])
    return (be[-1] + np.exp(be[-1]) * cost) / c**2


if __name__ == "__main__":
    exact()
    print("A. barrier identity exact")
    n1 = certify(near, (0.0, 0.125, 0.0, 1.0))
    n2 = certify(direct, (0.0, 5.0, 0.0, 5.0), lambda b0, b1, D0, D1: b1 + D1 <= 0.125 or b0 + D0 >= 5)
    print(f"B. certified on {n1} + {n2} boxes")
    r = [ratio(c) for c in (.2, .1, .05)]
    print("C. ratios", r)
    assert all(3.9 < (x - 2.25) / (y - 2.25) < 4.1 for x, y in pairwise(r))
    print("PASS")

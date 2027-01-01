"""Independent quadrature of Section 8 and an Arb test of the improved kernel error."""

from math import asin, erf, erfc, exp, inf, log, pi, sin, sqrt, tan

import certify_commutator as co
import certify_dimension_v1 as cd
from certify_dimension_v1 import (
    J0,
    M0,
    M1,
    K,
    M,
    Q,
    S,
    W,
    a,
    e,
    limit_norm,
    low,
    moments,
    riesz_bound,
    up,
)
from flint import arb
from scipy.integrate import quad
from scipy.optimize import brentq
from sympy import Poly
from sympy import Rational as R

T, s = 2.6, 5 / 9


def recompute(C, d):
    p = d / 2
    gamma = exp(1) / (4 * sqrt(2 * C) * exp((1 / 3 / d + log(pi * d)) / d))

    def chi(y):
        return 1 - exp(y - T) - s * (T - y)
    breaks = [
        -inf,
        0,
        brentq(chi, 0, 2.5),
        brentq(lambda y: 1 - s * y - chi(y), 0, T),
        T,
    ]

    def moment(j):
        def f(y):
            W = exp(y - y / p if y < 0 else y)
            Y = W * (1 + (y < 0)) * (y * y + abs(y))
            c = abs(chi(y))
            return [
                Y * c,
                Y * c * c,
                W * c,
                W * abs(y) * c,
                W * c * c,
                W * abs(y) * c * c,
                W * max(0, -y * (1 - s * y - chi(y))),
            ][j]

        return sum(
            quad(f, l, r, epsabs=1e-11, epsrel=1e-12)[0]
            for l, r in zip(breaks, breaks[1:])
        )

    A, B, U, V, L, H, E = map(moment, range(7))
    mom = cd.moments(arb(p))
    for x, y in zip([A, B, U, V, L, H, E], mom.values()):
        assert abs(float(y) - x - 1e-8) < 2e-10

    def kernel(t):
        z = 0.5 - 1j * t
        return exp(T) * abs((4 * z - 5) / (9 * z * z * (z + 1))) ** 2 / pi

    def error(b):
        h = sqrt(1 + T / p)
        return (
            (B + A * s * (b * b + 1)) / p
            + s * (U * b * b / sqrt(p) + 2 * b * V / (sqrt(pi) * p))
            + (
                H
                + b * h * L / sqrt(2)
                + (V + b * h * U / sqrt(2))
                * (s * b * b * sqrt(1 + 1 / p) + sqrt(2) * s * b * h)
            )
            / p
        )

    M = quad(kernel, 0, inf)[0]
    N = quad(
        lambda t: kernel(t) * erfc(2 * gamma * abs(0.5 - 1j * t)), 0, inf, epsabs=1e-12
    )[0]
    N += quad(
        lambda t: kernel(t) * erf(2 * gamma * abs(0.5 - 1j * t)), tan(1.55) / 2, inf
    )[0]
    direct = 1e6
    for b in range(2, 8):
        theta = asin(2 * gamma / b)
        extra = (
            theta * (M * exp(-b * b / 4) + error(b))
            + quad(lambda u: error(2 * gamma / sin(u)), theta, pi / 2)[0]
        )
        direct = min(
            direct, exp(4 / (d + 2)) * (N + 2 * extra / pi) + 4 * (exp(4 / d) - 1) * M
        )
    lower, upper, norm = cd.margin(C, d)
    assert abs(direct - float(norm)) < 1e-7
    print(
        C,
        d,
        "independent norm",
        round(direct, 8),
        "r gap",
        round(float(lower - upper), 7),
    )


def verify_pair():
    co.pair()
    c = R(3843, 1000)
    assert c - co.c == R(3, 1000) and 0 < c < 4
    assert 2 * c - 2 * co.kappa * co.q * co.s < 2 * co.K / co.W
    assert 4 * (co.S0 - (4 - c / 2)) == R(3, 500)
    t = co.t
    original = Poly.from_list(
        [
            24566,
            -147780,
            46701,
            1069233,
            -1369350,
            -1267830,
            1876500,
            112500,
            112500,
            -200000,
            882000,
            -882000,
        ][::-1],
        t,
    )
    revised = original.as_expr() - 157500 * co.W * (1 - t) * (c - co.c) / 2
    assert revised.subs(t, 0) > 0 and Poly(revised, t).count_roots(0, 1) == 0
    co.positive(revised, [R(i, 10) for i in range(11)])
    # Check the logarithmic bound after multiplication by p at its worst endpoint.
    w = co.W
    assert 2 * w - 3 - w * w / (2 * (1 + w / 285)) + R(5, 570) < 0


def norm_bound(p, gamma, mom, b0):
    d, s = 2 * p, S
    h, k = (1 + cd.T / p).sqrt(), (1 + 1 / p).sqrt()
    r2 = arb(2).sqrt()
    c = [
        (mom["a2"] + s * mom["a1"] + mom["d2"]) / p,
        (2 * s * mom["b1"] / cd.pi.sqrt() + s * mom["b1"] * r2 * h + h * mom["c2"] / r2)
        / p,
        s * mom["b0"] / (r2 * p)
        + (s * mom["a1"] + s * mom["b1"] * k + s * mom["b0"] * h * h) / p,
        s * mom["b0"] * (h * k / r2 + 1 / (2 * cd.pi.sqrt())) / p,
    ]
    sin = 2 * gamma / b0
    assert sin < 1
    theta, cos = sin.asin(), (1 - sin * sin).sqrt()
    ell = ((1 + cos) / sin).log()
    ints = [
        cd.pi / 2 - theta,
        2 * gamma * ell,
        4 * gamma**2 * cos / sin,
        4 * gamma**3 * (cos / sin**2 + ell),
    ]
    main = limit_norm(gamma) + 2 * theta / cd.pi * (
        M0 * (-b0 * b0 / 4).exp() + sum(x * b0**i for i, x in enumerate(c))
    )
    main += 2 / cd.pi * sum(x * y for x, y in zip(c, ints))
    return up((4 / (d + 2)).exp() * main + 4 * ((4 / d).exp() - 1) * M0)


def margin(C, D, revise_pair):
    d = arb(D)
    p = d / 2
    r_up, G = riesz_bound(d, C)
    r_up = r_up * (1 + 1 / p) * (1 + 2 / p) / (1 + W / p) ** 2
    gamma = low(e / (4 * (2 * a(C)).sqrt()) / G)
    mom = moments(p)
    N = None
    for b0 in (2, 3, 4, 5, 6, 7):
        v = norm_bound(p, gamma, mom, arb(b0))
        if N is None or v < N:
            N = v
    r_low = low(
        1
        - (
            J0
            - (a(Q(3, 500)) if revise_pair else 0)
            + M * M * N / 4
            + 2 * M * mom["E1"] / p
            + 4 * M1 * r_up / p
        )
        / K
    )
    return r_low, r_up, N


if __name__ == "__main__":
    verify_pair()
    for C, d in cd.CASES:
        recompute(C, d)
    for revise_pair in (False, True):
        print("Revised pair", revise_pair)
        for (C, _), D in zip(
            cd.CASES,
            [570, 700, 1120, 2200, 8100, 90000 if revise_pair else 105000],
            strict=True,
        ):
            r, v, N = margin(C, D, revise_pair)
            assert v < r, (C, D, v, r)
            print(C, D, float(v), float(r), float(r - v), float(N))

"""Exclusions for signed affine trace formulas in the three unresolved rows."""

from itertools import pairwise

from check_ball_zeta import value
from check_zeta_inverse import pole, table
from check_zeta_universal import positive
from flint import arb, ctx
from flint import fmpq as Q
from flint import fmpq_poly as P


def traces(d):
    return {
        s: sum(
            arb(Q(v.numerator, v.denominator)) * (arb(j).zeta() if j else 1)
            for j, v in value(d, s).items()
        )
        for s in range(2, 11)
    }


def plane(B):
    T = traces(2)
    for n in (31, 35):
        c = {s: 4**s * v for s, v in B[n].items()}
        k = 7
        assert sorted(s for s, v in c.items() if v < 0) == ([2, 16] if n == 31 else [2])
        for m in (Q(0), Q(1000, 5796 if n == 31 else 5798)):
            loss = -c[2] * (T[2] - m * m)
            gain = arb(0)
            for s, v in c.items():
                if s == 2:
                    continue
                if v < 0:
                    loss -= v * T[10] ** (arb(s) / 10)
                elif s >= k + 2:
                    low = T[s] if s <= 10 else T[10] * (T[10] / T[9]) ** (s - 10)
                    gain += v * (low - T[k] * m ** (s - k))
            print(n, m, (gain - loss).str(6))
            assert gain > loss


def space(B):
    T = traces(3)
    c = {s: -(4**s) * v for s, v in B[75].items()}
    assert c[2] < 0 and all(c[s] > 0 for s in range(3, 76))
    ball = sum(
        c[s] * (T[s] if s <= 10 else T[10] * (T[10] / T[9]) ** (s - 10)) for s in c
    )
    print("ball", ball.str(7))
    assert ball > arb(".026")
    l = Q(987, 100)
    assert (l / arb.pi() ** 2) ** 3 < 4 * Q(63, 100) ** 3
    x = P([0, 1])
    g = P([0, 0] + [Q((c[s] * 10**10 / l**s).ceil(), 10**10) for s in range(2, 76)])
    weights = [(Q(16, 5), Q(435, 10000)), (Q(5), Q(117, 10000)), (Q(10), Q(69, 10000))]
    edges = [Q(0), Q(1, 10), Q(1, 5), Q(5, 16), Q(63, 100), Q(77, 100)]
    for a, b in pairwise(edges):
        poly = x * x * (Q(26, 1000) * int(a >= Q(63, 100)) - g)
        for z, w in weights:
            poly += w * (
                -(x**4)
                if b <= 1 / z
                else (18 * x * x * (1 / z**2) - 40 * x * (1 / z**3) + 21 * (1 / z**4))
            )
        if not a:
            assert all(poly[j] == 0 for j in range(4))
            poly = P(poly.coeffs()[4:])
        print(positive(poly, a, b))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ctx.prec = 192
    N = 75
    roots = [pole(k, N) for k in range(1, N // 2 + 1)]
    plane(table(2, 35, roots))
    space(table(3, N, roots))

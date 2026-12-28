"""Section 5 with standard-library arithmetic and the Rayleigh partial fractions."""

from fractions import Fraction as Q
from itertools import pairwise
from math import comb, factorial, floor

from check_ball_zeta import value


def shift(q, a):
    return [
        sum(comb(i, j) * q[i] * a ** (i - j) for i in range(j, len(q)))
        for j in range(len(q))
    ]


def lower(q, a, b):
    z = shift(q, a)
    n = len(z) - 1
    return min(
        sum(comb(n - i, j - i) * z[i] * (b - a) ** i for i in range(j + 1))
        for j in range(n + 1)
    )


def verify(d, c, C, ends):
    N = 2 * len(c) + 2
    e = 2 if d == 2 else 8
    b = Q(8) if d == 2 else Q(8, 3)
    assert lower([C] + [b * v for v in c], Q(411, 250), Q(329, 200)) > 0
    rows = {s: value(d, s) for s in range(2, N + 1)}
    p = {1: Q(1)}
    P = {}
    for k in range(1, N // 2 + 1):
        if k > 1:
            p[k] = 2 * sum(p[i] * p[k - i] for i in range(1, k)) / (2 * k + 1)
        w = [Q(0)] * (N + 1)
        for j in range(2 * k, 1, -1):
            target = (1 if d == 2 else -1) * int(j == 2 * k) / p[k]
            w[j] = (
                target - sum(w[s] * rows[s].get(j, 0) for s in range(j + 1, 2 * k + 1))
            ) / rows[j][j]
        P[k] = [w[i] / factorial(i - 1) for i in range(2, N + 1)]
    assert P[1][0] == b
    for u, edges in ends:
        q = [
            floor(
                e**i
                * (
                    sum(v * (u * P[k - 1][i] - P[k][i]) for k, v in enumerate(c, 2))
                    - C * (i == 0)
                    - Q(1, factorial(i + 1))
                )
            )
            for i in range(N - 1)
        ]
        # edges in sixteenths of the scaled variable
        tests = [lower(q, Q(a, 16), Q(b, 16)) for a, b in pairwise(edges)]
        tests.append(min(shift(q, 1)))
        print(d, u, min(tests), tests[-1])
        assert min(tests) > 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify(
        2,
        [-7, 7, -10, 6, -2],
        138,
        [(Q(5, 4), [0, 8, 16]), (Q(329, 200), [0, 4, 8, 16])],
    )
    verify(
        3,
        [-4349, 7197, -9787, 10000, -7771, 4440, -1786, 455, -57],
        6650,
        [(Q(411, 250), [0, 2, 4, 8, 16]), (Q(16, 9), [0, 2, 3, 4, 6, 8, 12, 16])],
    )

"""Exact quadratic certificates. See notes/zeta-quadratic.md."""

from math import factorial

from check_ball_zeta import value
from check_zeta_inverse import pole, table
from check_zeta_universal import positive
from flint import fmpq as Q
from flint import fmpq_poly as P

CASES = {
    2: ([-7, 7, -10, 6, -2], Q(5, 4), Q(329, 200)),
    3: (
        [-4349, 7197, -9787, 10000, -7771, 4440, -1786, 455, -57],
        Q(411, 250),
        Q(16, 9),
    ),
}


def verify(d):
    weights, L, H = CASES[d]
    N = 2 * len(weights) + 2
    B = table(d, N, [pole(k, N) for k in range(1, N // 2 + 1)])
    rows = {s: value(d, s) for s in range(2, N + 1)}
    for m in range(2, N + 1):
        for j in range(2, m + 1):
            total = Q(0)
            for s in range(j, m + 1):
                v = rows[s].get(j, 0)
                total += B[m][s] * 4**s * Q(v.numerator, v.denominator)
            assert total == (1 if d == 2 else 2**m - 1) * int(j == m)
    x = P([0, 1])
    b = 8 if d == 2 else Q(8, 3)
    zlo = Q(411, 250)
    zhi = Q(329, 200)
    heat = {}
    for k in range(1, N // 2 + 1):
        m = 2 * k
        p = abs(Q.bernoulli(m)) * 24**k / (2 * factorial(m))
        heat[k] = P(
            [
                (1 if d == 2 else Q(-1, 2**m - 1))
                * 4**i
                * B[m][i]
                / (factorial(i - 1) * p)
                for i in range(2, m + 1)
            ]
        )
    assert heat[1][0] == b
    r = sum(c * b * x ** (k - 1) for k, c in enumerate(weights, 2))
    C = 138 if d == 2 else 6650
    assert r(zhi) > -C
    print(positive(r + C, zlo, zhi))
    for u in [L, H]:
        f = sum(c * (u * heat[k - 1] - heat[k]) for k, c in enumerate(weights, 2))
        f -= C + sum(x**i / factorial(i + 1) for i in range(N - 1))
        assert f.degree() == N - 2
        end = 1
        while not all(v > 0 for v in f(x + end).coeffs()):
            end += 1
            assert end <= 50
        print(d, u, positive(f, Q(0), Q(end)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    partial = sum(Q(1, j * j) for j in range(1, 201))
    assert Q(411, 250) < partial + Q(1, 201) < partial + Q(1, 200) < Q(329, 200)
    for d in CASES:
        verify(d)

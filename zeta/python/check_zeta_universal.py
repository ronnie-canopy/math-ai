"""Exact rational heat certificates for notes/zeta-universal.md."""

from math import factorial

from check_ball_zeta import value
from check_zeta_inverse import pole, table
from flint import fmpq as Q
from flint import fmpq_poly as Poly

CASES = {
    2: ([-10, 18, -20, 13, -4], 30, Q(5, 4), Q(329, 200)),
    3: (
        [-4491, 11031, -20105, 27919, -29413, 22856, -12410, 4220, -681],
        2877,
        Q(411, 250),
        Q(16, 9),
    ),
}


def positive(p, left, right, depth=0):
    """Prove strict positivity using the substitution (left+right*x)/(1+x)."""
    x = Poly([0, 1])
    n = p.degree()
    q = sum(p[i] * (left + right * x) ** i * (1 + x) ** (n - i) for i in range(n + 1))
    if all(q[i] > 0 for i in range(n + 1)):
        return [left, right]
    assert depth < 15, (left, right, p(left), p(right))
    mid = (left + right) / 2
    return positive(p, left, mid, depth + 1)[:-1] + positive(p, mid, right, depth + 1)


def verify(d):
    c, C, L, H = CASES[d]
    N = 2 * len(c) + 2
    B = table(d, N, [pole(k, N) for k in range(1, N // 2 + 1)])
    # Check the inverse against separate Rayleigh partial fractions.
    rows = {i: value(d, i) for i in range(2, N + 1)}
    for m in range(2, N + 1):
        for j in range(2, m + 1):
            total = Q(0)
            for i in range(j, m + 1):
                r = rows[i].get(j, 0)
                total += B[m][i] * 4**i * Q(r.numerator, r.denominator)
            assert total == (1 if d == 2 else 2**m - 1) * int(j == m)
    x = Poly([0, 1])
    f, g = Poly([-C]), Poly([C])
    for k, w in enumerate(c, 2):
        m = 2 * k
        p = abs(Q.bernoulli(m)) * 24**k / (2 * factorial(m))
        f += w * Poly(
            [
                (-1 if d == 2 else Q(1, 2**m - 1)) * 4**i * B[m][i] / factorial(i - 1)
                for i in range(2, m + 1)
            ]
        )
        g += w * p * (8 if d == 2 else Q(8, 3)) * k * x ** (k - 1)
    print(d, "slope", positive(g, L, H))
    assert f.degree() == N - 2
    end = 1
    while not all(v > 0 for v in f(x + end).coeffs()):
        end += 1
        assert end <= 50
    print(d, "heat", positive(f, Q(0), Q(end)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    partial = sum(Q(1, i * i) for i in range(1, 201))
    assert Q(411, 250) < partial + Q(1, 201) < partial + Q(1, 200) < Q(329, 200)
    for d in CASES:
        verify(d)

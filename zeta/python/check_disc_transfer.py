"""Disc trace table by roots in Bessel order. Run with python-flint."""

import sys
from math import factorial

from flint import ctx
from flint import fmpq as Q
from flint import fmpq_series as S


def table(N):
    ctx.cap = N + 1
    one = S([1])
    z = S([0, 1])
    terms = [(-z) ** k / factorial(k) for k in range(N + 1)]
    roots = []
    for k in range(1, N + 1):
        delta = S([0])
        prec = k
        while prec <= N:
            p = one
            dp = S([0])
            for j in range(1, N + 1):
                h = delta + (j - k)
                dp = p + h * dp
                p = h * p + terms[j]
            delta -= p / dp
            prec *= 2
        assert all(delta[i] == 0 for i in range(k))
        assert delta[k] == Q(1, factorial(k) * factorial(k - 1))
        roots.append(delta)
    cols = [S([0]) for _ in range(N + 1)]
    for k, r in enumerate(roots, 1):
        power = one
        for j in range(1, N // k + 1):
            power = power * r
            principal = power / j
            cols[0] -= principal * (
                sum(Q(1, i**j) for i in range(1, k)) + Q(1, 2 * k**j)
            )
            cols[j] += principal
    assert all(cols[1][n] == 0 for n in range(2, N + 1))
    inv = {}
    for n in range(2, N + 1):
        row = {i: n * cols[i][n] for i in range(n + 1)}
        assert row[n] == 1
        if n <= 14:
            from check_ball_zeta import value

            ref = value(2, n)
            for i, v in row.items():
                y = ref.get(i, 0)
                assert v == Q(y.numerator, y.denominator) * 4**n / 2, (n, i)
        b = [-row[0], Q(0)] + [Q(0)] * (n - 2) + [Q(1)]
        for j in range(2, n):
            for i, v in enumerate(inv[j]):
                b[i] -= row[j] * v
        inv[n] = b
    return inv


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    b = table(N)
    pos, rescued = [], []
    for n, row in b.items():
        if n % 2 == 0:
            continue
        neg = [j for j, v in enumerate(row) if v < 0 and j >= 2]
        if not neg:
            pos.append(n)
        elif len(neg) == 1 and 2 < neg[0] < n:
            j = neg[0]
            if row[j] ** 2 * j < 4 * (j - 1) * row[j - 1] * row[j + 1]:
                rescued.append(n)
    print("Nonnegative trace coefficients at odd orders:", pos)
    print("Additional nonnegative heat polynomials:", rescued)
    if N >= 61:
        assert [i for i in pos if i <= 61] == list(range(3, 30, 2)) + [33, 39, 41, 47]
        assert [i for i in rescued if i <= 61] == [37, 43, 51, 55, 57, 61]
    print("PASS")

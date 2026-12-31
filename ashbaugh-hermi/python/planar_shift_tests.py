"""Exact rational certificate for the third eigenvalue of an annular sector."""

from fractions import Fraction as F
from math import ceil
from collections import Counter


def below(a, b, x, m, T, N):
    # upper bound for number below T by inertia of a comparison matrix
    v = max(F(0), m * m * x * x - (1 - a) ** 2 / 4)
    coeff = []
    for j in range(1, N + 1):
        r = b + (1 - b) * F(j, N)
        q = T - v / r**2
        if q >= 9 * N * N:
            return N + 3
        coeff.append(ceil(q / (1 - q / (9 * N * N)) * 100))
    d0, d1 = 0, 1
    count = 0
    for left, right in zip(coeff, coeff[1:]):
        d = (1200 * N * N - 2 * (left + right)) * d1 - (600 * N * N + left) ** 2 * d0
        if not d:
            return N + 3
        count += int((d < 0) != (d1 < 0))
        d0, d1 = d1, d
    return count


def verify(N, C):
    if type(C) is not F:
        raise TypeError("Use a rational coefficient")
    cells = Counter()
    todo = [(F(0), F(1), F(i), F(i + 1), 0) for i in range(48)]
    while todo:
        a, b, x, y, depth = todo.pop()
        if y < (1 - b) / 2:
            continue
        l = max(x, (1 - b) / 2)

        def trial(f):
            A = 1 - f * (1 - a)
            B = 1 - f * (1 - b)
            return (
                7
                * ((4 * B * B + 2 * B + 4) / (f * f) + y * y - (1 - b) ** 2 / 4)
                / (2 * A * A + 3 * A + 2)
            )

        U = min(trial(f) for f in [F(1), F(1, 2), F(1, 4)])
        U = min(
            U, 10 + (y * y - (1 - b) ** 2 / 4) * (min(10, F(5, 2) / a) if a else 10)
        )
        T = 24 * y / (1 + a) + C * U

        def test(m):
            return below(a, b, l, m, T, N)

        u = test(1)
        if u <= 2 and test(3) == 0 and (u <= 1 or test(2) == 0):
            cells[depth] += 1
            continue
        if depth == 18:
            raise ArithmeticError((a, b, x, y))
        h = (a + b) / 2
        k = (x + y) / 2
        if y - x > (1 + x) * (b - a):
            todo.extend((a, b, s, t, depth + 1) for s, t in [(x, k), (k, y)])
        else:
            todo.extend((l, r, x, y, depth + 1) for l, r in [(a, h), (h, b)])
    print("pass", N, C, cells, sum(cells.values()))


if __name__ == "__main__":
    verify(64, F(1, 2))

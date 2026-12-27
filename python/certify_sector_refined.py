"""Exact rational certificate for the third eigenvalue of an annular sector."""

from collections import Counter
from fractions import Fraction as F


def below(a, b, x, m, T, N):
    # upper bound for number below T by inertia of a comparison matrix
    v = max(F(0), m * m * x * x - (1 - a) ** 2 / 4)
    # r midpoint M/D, endpoint offsets +/- H/D. q = T - tangent(V).
    D = 2 * N * b.denominator
    H = b.denominator - b.numerator
    F0 = 2 * N * b.numerator
    scale = 10000
    energy = 12 * N * N * scale
    d0, d1 = 0, 1
    count = 0
    previous = off = 0
    for j in range(N):
        M = F0 + (2 * j + 1) * H
        den = v.denominator * M**3
        common = den * T.denominator
        offset = v.numerator * D**2 * T.denominator
        q = T.numerator * den - offset * M
        L, R = q - offset * 2 * H, q + offset * 2 * H
        if M < 3 * H:  # monotonicity on the first cell avoids a negative tangent
            den = v.denominator * (M + H) ** 2
            common = den * T.denominator
            L = R = T.numerator * den - offset
        limit = 9 * N * N * common
        if R >= limit:
            return N + 3
        left = -((-scale * 9 * N * N * L) // (limit - L))
        right = -((-scale * 9 * N * N * R) // (limit - R))
        if j:
            diag = 2 * energy - previous - 3 * left - right
            d = diag * d1 - off**2 * d0
            if not d:
                return N + 3
            count += int((d < 0) != (d1 < 0))
            d0, d1 = d1, d
        previous = left + 3 * right
        off = energy + left + right
    return count


def verify(N, C):
    if type(C) is not F:
        raise TypeError("Use a rational coefficient")
    cells = Counter()
    todo = [(F(0), F(1), F(i), F(i + 1), 0) for i in range(54)]
    while todo:
        a, b, x, y, depth = todo.pop()
        if y < (1 - b) / 2:
            continue
        l = max(x, (1 - b) / 2)

        def trial(f, a=a, b=b, y=y):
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
        if a and y < 4:
            weights = [196043, 2037866, 3658646, 2037866, 196043]
            W = (
                sum(w / (a + (1 - a) * i / 4) ** 2 for i, w in enumerate(weights))
                / 8126464
            )
            U = min(U, F(306, 31) + (y * y - (1 - b) ** 2 / 4) * W)
        T = 24 * y / (1 + a) + C * U

        def test(m, a=a, b=b, l=l, T=T):
            return below(a, b, l, m, T, N)

        u = test(1)
        if u <= 2 and test(3) == 0 and (u <= 1 or test(2) == 0):
            cells[depth] += 1
            continue
        if depth == 34:
            raise ArithmeticError((a, b, x, y))
        h = (a + b) / 2
        k = (x + y) / 2
        if y - x > (1 + x) * (b - a):
            todo.extend((a, b, s, t, depth + 1) for s, t in [(x, k), (k, y)])
        else:
            todo.extend((l, r, x, y, depth + 1) for l, r in [(a, h), (h, b)])
    print("pass", N, C, cells, sum(cells.values()))


if __name__ == "__main__":
    verify(64, F(11, 20))

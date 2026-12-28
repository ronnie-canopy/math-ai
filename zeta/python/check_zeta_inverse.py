"""Exact moving-pole calculation for notes/zeta-inverse.md. Requires python-flint."""

import sys
from math import factorial

from check_ball_zeta import mult_poly, value
from flint import ctx
from flint import fmpq as Q
from flint import fmpq_series as S


def pole(k, N):
    # Solve the cleared hypergeometric series by Newton iteration.
    # Its derivative in e has nonzero constant, and e starts in degree k.
    e = S([])
    order = k
    while order <= N:
        ctx.cap = min(N + 1, 2 * order)
        e = S(e.coeffs())
        w = S([0, 1])
        f, g = S([1]), S([])
        for i in range(ctx.cap - 1, k, -1):
            a = w / i / (e + i - k)
            g = a * (f / (e + i - k) - g)
            f = 1 - a * f
        p, dp = S([1]), S([])
        for i in range(k - 1, -1, -1):
            dp = dp * (e + i + 1 - k) + p
            p = p * (e + i + 1 - k)
            f = p - w * f / (i + 1)
            g = dp - w * g / (i + 1)
        e = e - f / g
        order *= 2
    assert e.valuation() == k and e[k] == Q(1, factorial(k) * factorial(k - 1))
    return e


def table(d, N, roots):
    first = d // 2 + 1
    shift = int(d >= 6 and d % 2 == 0)
    start = first - shift
    A = {s: {} for s in range(first, N + 1)}
    for k, e in enumerate(roots, 1):
        if k * start > N:
            break
        m = S([])
        for c in reversed(mult_poly(d)):
            m = m * (e - k) + Q(c.numerator, c.denominator)
        col = S([0, 1]) * S(e.derivative().coeffs()) * m * e ** (start - 1)
        for j in range(start, N // k + 1):
            for s in range(max(first, j * k), N + 1):
                A[s][j] = A[s].get(j, Q(0)) + col[s]
            col *= e
    B = {}
    for s, row in A.items():
        n = s - shift
        if s <= 10:
            ref = value(d, s)
            for j, v in row.items():
                c = ref.get(j, 0)
                assert v * (2**j - 1 if d % 2 else 1) == 4**s * Q(
                    c.numerator, c.denominator
                )
        b = {s: Q(1)}
        for j in range(start, n):
            for i, v in B[j].items():
                b[i] = b.get(i, Q(0)) - row[j] * v
        B[n] = {i: v / row[n] for i, v in b.items()}
    return B


def rayleigh_three(N):
    """Independent Laurent recurrence in dimension three, only the second column."""
    A = {s: [Q(0)] * (s + 1) for s in range(2, N + 1)}
    for k in range(1, N // 2 + 1):
        ctx.cap = N // k + 1
        x = S([0, 1])
        R = {1: S([1]) if k == 1 else 1 / (1 - k + x)}
        for s in range(2, N + 1):
            h = s // k
            z = S([])
            for i in range(1, s // 2 + 1):
                u = R[i] * R[s - i] * (1 if 2 * i == s else 2)
                if s != k and h - i // k - (s - i) // k:
                    u *= x
                z += u
            R[s] = z if s == k else z / (s - k + x)
            v = 2 * (x - k) * R[s]
            for j in range(2, h + 1):
                A[s][j] += v[h - j]
    b = {}
    for n, row in A.items():
        b[n] = (int(n == 2) - sum(row[j] * b[j] for j in range(2, n))) / row[n]
    return b


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 68
    roots = [pole(k, N) for k in range(1, N // 2 + 1)]
    for d in range(2, 8):
        B = table(d, N, roots)
        if d == 3:
            b = rayleigh_three(min(N, 67))
            assert all(B[n][2] == v for n, v in b.items())
            ctx.cap = N + 1
            if N >= 67:
                assert b[67] > 0 and B[67][67] < 0
                c = 16 * b[67] / (2**67 - 1)
                assert 1873 < c * 10**22 < 1874
                print("d=3 coefficient of Tr L^-2 at n=67", int(c.p) / int(c.q))
        bad = {
            n: sorted(i for i, v in row.items() if v * row[max(row)] <= 0)
            for n, row in B.items()
            if n % 2
        }
        if N >= 68 and d == 3:
            assert [(n, I) for n, I in bad.items() if n <= 67 and I] == [(67, [2])]
        if d >= 4:
            assert all(not I for n, I in bad.items() if n <= 119)
        print(
            d,
            "through",
            max(bad),
            "failures",
            [(n, I) for n, I in bad.items() if I][:6],
            flush=True,
        )

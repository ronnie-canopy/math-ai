"""Independent arithmetic and interval checks for the Legendre trace draft."""

from fractions import Fraction as Q
from math import comb, factorial, lcm

from flint import arb, ctx


def evaluate(n, r, window):
    N = n + len(window) - 1
    c = [
        (-1) ** j
        * sum(w * comb(n + i, j) * comb(n + i + j, j) for i, w in enumerate(window))
        for j in range(N + 1)
    ]
    d = lcm(*range(1, N + 1))
    h = [Q(0)]
    g = [Q(0)]
    for j in range(1, N + 1):
        h.append(h[-1] + Q(1, j ** (r + 2)))
        g.append(g[-1] + Q(1, j ** (r + 1)))
    a = (r + 1) * sum(x * x for x in c)
    b = -(r + 1) * sum(c[j] ** 2 * h[j] for j in range(N + 1))
    b += 2 * sum(
        c[i] * c[j] * (g[j] - g[i]) / (j - i) for j in range(N + 1) for i in range(j)
    )
    assert (d ** (r + 2) * b).denominator == 1
    value = factorial(r) * (a * arb(r + 2).zeta() + arb(b.numerator) / b.denominator)
    assert value > 0
    if r == 1:
        assert value < 2 * arb(3).zeta() * (arb(2).sqrt() - 1) ** (4 * n)
    return value


def main():
    ctx.prec = 2400
    for n in [1, 2, 5, 10, 20, 40]:
        evaluate(n, 1, [1])
    for window in ([1], [1, -1], [1, -2, 1]):
        q = len(window) - 1
        for n in (20, 50, 100, 200):
            x = evaluate(n, 3, window)
            y = evaluate(n, 5, window)
            ratio = x * n ** (4 + 2 * q) / (24 * factorial(q + 1) ** 2 * arb(n).log())
            ratio5 = (
                y
                * n ** (4 + 2 * q)
                / (1280 * factorial(q + 1) ** 2 * arb(n).log() ** 3)
            )
            print(q, n, ratio.str(7), ratio5.str(7))
            if q == 0:
                H = sum(1 / arb(j) for j in range(1, n)) + sum(
                    1 / arb(j) for j in range(1, n + 2)
                )
                first = 12 * H / (n * (n + 1)) ** 2
                assert abs(x - first) < 1000 * arb(n).log() / n**8


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()

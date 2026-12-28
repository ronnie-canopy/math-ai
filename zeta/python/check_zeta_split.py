"""Rigorous enclosures for Claude's two-ball test."""

from check_ball_zeta import value
from check_zeta_inverse import pole, table
from flint import arb, ctx
from flint import fmpq as Q


def run(d, N, indices):
    ctx.prec = 192
    B = table(d, N, [pole(k, N) for k in range(1, N // 2 + 1)])
    T = {}
    for s in range(d // 2 + 1, 11):
        T[s] = sum(
            arb(Q(v.numerator, v.denominator)) * (arb(j).zeta() if j else 1)
            for j, v in value(d, s).items()
        )
        assert T[s] > 0
    for s in range(11, N + 1):
        lo = T[10] * (T[10] / T[9]) ** (s - 10)
        hi = T[10] ** (arb(s) / 10)
        T[s] = lo.union(hi)
    for n in indices:
        g = arb(0)
        for s, v in B[n].items():
            factor = arb(2) ** (1 - arb(2 * s) / d) - 1
            t = T[s]
            g += factor * v * 4**s * t
        if d % 2:
            g /= 2**n - 1
        print(d, n, g.str(8), flush=True)
        if d == 2 or n == 75:
            assert g < 0 if d == 2 else g > 0
            suffix = arb(0)
            for s in sorted(B[n], reverse=True):
                suffix += (1 if d == 2 else -1) * B[n][s] * 4**s * T[s]
                assert suffix > 0, (d, n, s, suffix)
            print("All signed suffix sums positive", flush=True)
        else:
            assert g < 0 if d == 3 else g > 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    run(2, 35, [31, 35])
    run(3, 95, [67, 71, 75, 81, 85, 89, 95])
    run(4, 135, [135])

"""Exact tests for notes/zeta-four.md. Use --full for the dimension-four counterexample."""

import sys
from fractions import Fraction as F

from check_ball_zeta import value
from check_zeta_inverse import pole, table


def positive(n, sign):
    """Represent sign*zeta(n) by a rational constant and positive traces."""
    residual = {n: F(sign)}
    terms = {}
    for j in range(n, 1, -1):
        c = residual.get(j, 0)
        if not c:
            continue
        d = 2 if c > 0 else 3
        row = value(d, j)
        weight = c / row[j]
        assert weight > 0
        terms[d, j] = weight
        for k, a in row.items():
            residual[k] = residual.get(k, 0) - weight * a
    constant = residual.get(0, F(0))
    assert not any(v for k, v in residual.items() if k)
    for k in [0, *range(2, n + 1)]:
        total = (constant if k == 0 else 0) + sum(
            w * value(d, j).get(k, 0) for (d, j), w in terms.items()
        )
        assert total == (sign if k == n else 0)
    return constant, terms


def four():
    N = 135
    B = table(4, N, [pole(k, N) for k in range(1, N // 3 + 1)])
    assert all(all(v > 0 for v in B[n].values()) for n in range(3, 135, 2))
    assert all(B[135][i] > 0 for i in range(4, 136))
    v = B[135][3]
    assert -431239 < 1000 * v < -431238
    print(
        "First odd failure in dimension four at 135, coefficient of 64 Z4(3)",
        int(v.p) / int(v.q),
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for n in range(2, 11):
        for sign in (1, -1):
            c, t = positive(n, sign)
            if n == 4:
                print(sign, c, t)
    print("Both signs verified through 10")
    if "--full" in sys.argv:
        four()

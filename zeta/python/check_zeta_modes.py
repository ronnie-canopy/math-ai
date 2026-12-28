"""Exact rational inequalities used in the all-mode test."""

from check_zeta_inverse import pole, table
from flint import fmpq as Q

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    B = table(2, 35, [pole(k, 35) for k in range(1, 18)])
    for n, s in [(31, 24), (35, 27)]:
        c = {i: 4**i * v for i, v in B[n].items()}
        assert sorted(i for i, v in c.items() if v < 0) == ([2, 16] if n == 31 else [2])
        assert c[2] > -Q(11, 10) and c.get(16, 0) > -258
        assert c[s] * s > 6**s
        assert Q(36 * s, 8 * 2 ** (s - 2)) < Q(1, 1000)
        assert Q(11, 10) * 2 / 20 + Q(258 * 16, 20 * 4**14) < Q(111, 1000)
        print(n, s, "PASS")

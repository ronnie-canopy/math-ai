"""Two equal balls beat the ball for the uncorrected linear zeta formulas.

Claude, for notes/zeta-two-balls.md.  Ball traces T_s(B_d) are summed directly from the
Rayleigh recurrence over angular orders (no formal inversion).  Trace coefficients of the
formal formula zeta(n) = C_n + sum_s c_s T_s come from the moving-pole table of
check_zeta_inverse.py: c_s = 4^s B_{ns}/h_n.  For two disjoint balls of half volume,
T_s(D) = 2^{1-2s/d} T_s(B), so  F_n(D) - zeta(n) = -sum_s c_s (1 - 2^{1-2s/d}) T_s(B).

Quick run (about 5 s): d=3, rows 67 and 71.  --full adds d=3 through 95 and d=4 row 135
(about a minute)."""
import sys
from math import comb

import mpmath as mp
from check_zeta_inverse import pole, table

mp.mp.dps = 50


def ball_traces(d, N):
    nu0 = mp.mpf(d) / 2 - 1

    def mult(l):
        return comb(l + d - 1, d - 1) - (comb(l + d - 3, d - 1) if l >= 2 else 0)
    cache = {}

    def sig(l):
        if l not in cache:
            nu = nu0 + l
            s = [None, 1 / (4 * (nu + 1))]
            for n in range(2, N + 1):
                s.append(sum(s[k] * s[n - k] for k in range(1, n)) / (nu + n))
            cache[l] = s
        return cache[l]

    return {n: mp.nsum(lambda l: mult(int(l)) * sig(int(l))[n], [0, mp.inf])
            for n in range(d // 2 + 1, N + 1)}


def gap(d, n, B, T):
    """F_n(two equal balls) - zeta(n)."""
    h = 2**n - 1 if d % 2 else 1
    tot = 0
    for s, v in B[n].items():
        c = mp.mpf(int((4**s * v).p)) / int((4**s * v).q) / h
        tot += c * (2 ** (1 - mp.mpf(2 * s) / d) - 1) * T[s]
    return tot


def run(d, N, rows, expect):
    T = ball_traces(d, N)
    if d == 3:   # calibration against the closed form T_2(B_3) = 2/3 - pi^2/16
        assert abs(T[2] - (mp.mpf(2) / 3 - mp.pi**2 / 16)) < mp.mpf(10) ** -40
    B = table(d, N, [pole(k, N) for k in range(1, N // 2 + 1)])
    for n in rows:
        g = gap(d, n, B, T)
        bad = [s for s, v in B[n].items() if (v > 0) != (B[n][max(B[n])] > 0)]
        kind = 'minimum' if d % 2 else 'maximum'
        print('d=%d n=%d  wrong-sign traces %s  F_n(two balls) - zeta(n) = %s' % (d, n, bad, mp.nstr(g, 6)))
        if n in expect:
            # odd d: formula claims a minimum, so a negative gap refutes it; even d: a maximum
            assert (g < 0) if d % 2 else (g > 0), (d, n)
            assert abs(g) > expect[n], (d, n)
            print('    ball does not give the %s' % kind)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    full = '--full' in sys.argv
    if not full:
        run(3, 71, [65, 67, 69, 71], {67: 4.0e-22, 71: 7.0e-23})
    else:
        run(3, 95, [67, 71, 75, 81, 85, 89, 95],
            {67: 4.0e-22, 71: 7.0e-23, 81: 2.0e-25, 85: 1e-27, 89: 1e-28, 95: 2.0e-29})
        run(4, 135, [133, 135], {135: 5.0})
    print('two-ball check passed')

"""Fragmentation, wasted area and two balls: where the uncorrected linear zeta formulas fail.

Claude, for notes/zeta-three-tests.md.  a_s = (oriented coefficient of T_s in F_n) * T_s(B),
oriented so that the formula claims a maximum.  Ball traces from the Rayleigh recurrence,
coefficients from the moving-pole table.  About 30 s.

Asserts
 1. refined high-mode law  l*(delta_s(l) - (l+1) s T_s) / (s T_{s-1}/2) -> -1  (within 3% at l=80)
 2. plane n=63: fragmentation test sum a_s < 0; least winning number of equal discs is 5
 3. plane n=77: two equal discs win;  plane n=31, 71, 89: all suffix sums positive
 4. plane n=113: second variation negative at l=2 and l=10 (the disc is not a local maximum)
 5. space n=67: dilation sum negative (a tiny detached ball wins); space n=75 dilation positive"""
import mpmath as mp

from check_zeta_inverse import pole, table
from check_zeta_second_variation import c2x
from check_zeta_two_balls import ball_traces

mp.mp.dps = 40


def oriented(d, N, rows):
    T = ball_traces(d, N)
    B = table(d, N, [pole(k, N) for k in range(1, N // 2 + 1)])
    sgn = -1 if d == 3 else 1
    return T, B, {n: {s: sgn * mp.mpf(int((4**s * v).p)) / int((4**s * v).q) * T[s]
                      for s, v in B[n].items()} for n in rows}


def equal_pieces(a, d, r):
    return sum(x * (1 - mp.mpf(r) ** (1 - mp.mpf(2 * s) / d)) for s, x in a.items())


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    # 1
    T = {s: float(v) for s, v in ball_traces(2, 8).items()}
    for l in (40, 80):
        dl = -c2x(l, 2 * l + 40, 8)
        r = [l * (dl[s] - (l + 1) * s * T[s]) / (s * T[s - 1] / 2) for s in (3, 6, 8)]
        print('l=%d  normalised 1/l correction (s=3,6,8):' % l, ' '.join('%.4f' % x for x in r))
    assert all(abs(x + 1) < 0.03 for x in r)
    # 2-4 plane
    T2, B2, A = oriented(2, 113, (31, 63, 71, 77, 89, 113))
    dust63 = sum(A[63].values())
    wins = [r for r in range(2, 8) if equal_pieces(A[63], 2, r) < 0]
    print('plane n=63: fragmentation sum %s, equal discs that win among 2..7: %s' % (mp.nstr(dust63, 6), wins))
    assert dust63 < 0 and wins and wins[0] == 5
    two77 = equal_pieces(A[77], 2, 2)
    print('plane n=77: two equal discs deficit %s' % mp.nstr(two77, 6))
    assert two77 < 0
    for n in (31, 71, 89):
        ss = sorted(A[n])
        assert all(sum(A[n][t] for t in ss if t >= j) > 0 for j in ss), n
    print('plane n=31, 71, 89: every suffix sum positive (no union of discs wins)')
    c113 = {s: float(4**s * v) for s, v in B2[113].items()}
    for l in (2, 10):
        dl = -c2x(l, 60, 113)
        sv = sum(c * dl[s] for s, c in c113.items())
        print('plane n=113, mode l=%d: second variation %+.4e' % (l, sv))
        assert sv < 0
    # 5 space
    _, _, A3 = oriented(3, 75, (67, 75))
    D67 = sum(s * x for s, x in A3[67].items())
    D75 = sum(s * x for s, x in A3[75].items())
    print('space: dilation sum n=67 %s, n=75 %s' % (mp.nstr(D67, 6), mp.nstr(D75, 6)))
    assert D67 < 0 < D75
    print('three-tests check passed')

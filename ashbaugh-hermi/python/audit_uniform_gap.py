"""Codex. All uniform rank atoms on the 13-point ternary plane."""
from itertools import combinations

from audit_projective_parity import lines


def pop(x):
    return bin(x).count('1')


def check():
    cuts = [a ^ b for a, b in combinations(lines, 2)]
    assert len(cuts) == 78 and all(pop(c) == 6 for c in cuts)
    for i, j in combinations(range(13), 2):
        assert sum(((c >> i) ^ (c >> j)) & 1 for c in cuts) == 42
    count = 0
    tight = []
    for T in range(1, 1 << 13):
        t = pop(T)
        for r in range(1, t):
            gap4 = sum(min(r, pop(T & L)) for L in lines)-4*r
            info = sum(min(r, t-r, pop(T & c), pop(T & (8191 ^ c))) for c in cuts)
            assert info <= 22*gap4
            count += 1
            if info == 22*gap4:
                tight.append((T, r))
    assert sorted(tight) == sorted((L, 3) for L in lines)
    print('PASS', count, 'nonmodular atoms. Tight only for rank three on the 13 lines.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check()

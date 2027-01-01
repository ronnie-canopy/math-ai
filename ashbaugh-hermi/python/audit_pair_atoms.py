"""Integer checks of the directed-cut and uniform-rank pair games."""
from itertools import product


def count(x):
    return bin(x).count('1')


def run():
    n = 6
    V = (1<<n)-1
    for T, U in product(range(1, V+1), repeat=2):
        t, u = count(T), count(U)
        if T == U and t == 1:
            continue

        def atom(S):
            return int(bool(T&S) and bool(U & (V^S)))
        for S in range(V+1):
            h = atom(S)
            if min(t, u) == 1:
                assert h+atom(V^S) <= 1
                continue
            i, j = count(T&S), count(U&S)
            left = (i*(t-1)+i*(t-i))*u*(u-1)
            right = (j*(u-1)-j*(u-j))*t*(t-1)
            assert left-right <= h*t*(t-1)*u*(u-1)
    for m in range(2, 13):
        for k in range(1, m):
            r = min(k, m-k)
            for S in range(1<<m):
                cost = sum(bool(S & (3<<(2*i))) for i in range(r))
                cost += count((S>>(2*r)) & ((1<<(k-r))-1))
                assert cost <= min(count(S), k)
                if S == (1<<m)-1:
                    assert cost == k
    print('PASS: directed atoms on six sites, uniform ranks through twelve sites')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    run()

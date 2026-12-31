"""Exact one-domain certificates via the even zeta identities."""

from math import factorial

from check_zeta_inverse import pole, table
from flint import fmpq as Q


def heat_ok(a):
    # Allocate disjoint triples for AM-GM.
    used = set()
    for j, v in a.items():
        if v >= 0:
            continue
        if j == 2 or j == max(a) or j - 1 in used or j + 1 in used:
            return False
        if (
            min(a[j - 1], a[j + 1]) <= 0
            or j * v * v > 4 * (j - 1) * a[j - 1] * a[j + 1]
        ):
            return False
        used.update((j - 1, j, j + 1))
    return True


def corr(d, m, B):
    """Lower bound on the ball deficit of the vanishing correction."""
    k = m // 2
    p = abs(Q.bernoulli(m)) * 24**k / (2 * factorial(m))
    z = Q(41, 25)
    u = Q(5, 4) if d == 2 else z
    L = sum(u**i * z ** (k - 1 - i) for i in range(k))
    a = {i: (-1 if d == 2 else Q(1, 2**m - 1)) * 4**i * v for i, v in B[m].items()}
    a[2] += p * L * (8 if d == 2 else Q(8, 3))
    return a


def verify(B, d, n, m, c):
    row = B[n]
    a = {i: (1 if d == 2 else -1) * 4**i * v for i, v in row.items()}
    if m:
        assert m < n and m % 2 == 0 and c > 0
        g = corr(d, m, B)
        a = {i: v + c * g.get(i, 0) for i, v in a.items()}
    return heat_ok(a)


choices = {
    (2, 31): (4, Q(1, 12)),
    (2, 35): (4, Q(1, 10)),
    (3, 67): (4, Q(12)),
    (3, 71): (4, Q(18)),
    (3, 75): (4, Q(12)),
    (3, 81): (6, Q(18)),
    (3, 85): (8, Q(34)),
    (3, 89): (8, Q(27)),
    (3, 95): (8, Q(20)),
}

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for d, N in ((2, 43), (3, 97)):
        roots = [pole(k, N) for k in range(1, N // 2 + 1)]
        B = table(d, N, roots)
        for n in range(3, N + 1, 2):
            m, c = choices.get((d, n), (0, 0))
            assert verify(B, d, n, m, c), (d, n)
        print(d, "verified all odd orders 3 through", N)

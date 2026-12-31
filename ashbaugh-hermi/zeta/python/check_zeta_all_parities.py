"""Exact rational and modular tests for notes/zeta-all-parities.md."""

import itertools

from check_zeta_pole import calc


def power(m):
    q = 1
    while 3 * q <= 2 * m - 1:
        q *= 3
    return q


def rational(n):
    for m, (_, _, b) in enumerate(calc(n), 1):
        if m == 1:
            assert b == 0
            continue
        unit = (-1) ** m * power(m) * b / m
        assert unit.denominator % 3 and (unit.numerator - unit.denominator) % 3 == 0, m
    print("Original rational recurrence through", n)


def modular(n):
    # Compute Q * e_j/j with a single common Q. Leave every denominator
    # in the convolution until its factors of three have been removed.
    Q = power(n)
    mod = 9 * Q
    s, c = [1], [1]
    prefactor = 1
    values = []
    central = 1
    product = 1
    for j in range(1, n + 1):
        central = central * (4 * j - 2) // j
        product = product * (6 * j - 5) * (6 * j - 1) % mod
        s.append(central * product * pow(-16, -j, mod) % mod)
        c.append(-sum(a * b for a, b in zip(s[1:], reversed(c))) % mod)
        if j >= 2:
            prefactor = prefactor * pow((3 * j - 4) * (3 * j - 5), -1, mod) % mod
        total = 0
        for i in range(j + 1):
            den = 1 - 2 * i
            num = Q
            while den % 3 == 0:
                den //= 3
                num //= 3
            total += num * pow(den, -1, mod) * c[i] * c[j - i]
        values.append((-1) ** j * prefactor * total % mod)
    # Forward differences give Q * B_m/m without dividing modulo 3 by m.
    for m in range(1, n + 1):
        if m == 1:
            assert values[0] == 0
        else:
            factor = Q // power(m)
            assert ((-1) ** m * values[0] - factor) % (3 * factor) == 0, m
        values = [(y - x) % mod for x, y in itertools.pairwise(values)]
    print("Common-denominator modular recurrence through", n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rational(140)
    modular(1200)
    print("PASS")

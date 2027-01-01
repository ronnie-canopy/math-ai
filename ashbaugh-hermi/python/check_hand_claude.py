"""Exact checks of notes/hand-checks.md, written from the statements alone. Standard library only."""
from fractions import Fraction as F
from math import comb, factorial, isqrt

PI = F("3.1415"), F("3.1416")


def root(q, up):
    n = 10**12
    r = isqrt(int(q * n * n))
    return F(r + (1 if up else 0), n)


def neg_exp(x, up):
    """Bound exp(-x) by an alternating Taylor sum at x/4, fourth power."""
    y = F(x) / 4
    assert 0 <= y < 2
    s = sum((-y)**k / factorial(k) for k in range(9 if up else 10))
    assert s > 0
    return s**4


def disc_and_ball():
    # J_0 > 0 up to r^2 = 23/4
    z = F(23, 16)
    j = sum((-z)**k / factorial(k)**2 for k in range(6))
    assert j > F(3, 1000) and -1 + z / 2 + z**3 / 144 < 0
    # spectra
    assert 5 * PI[0]**2 / 4 > 12 and 4 * PI[1]**2 / 3 < F("13.16")

    def m(n):
        return F(1, n + 1)                       # integral of r^n on (0, 1)
    assert 4 * m(3) / (m(1) - 2 * m(3) + m(5)) == 6
    assert 10 * (m(4) - m(6)) / (m(4) - 2 * m(6) + m(8)) == F(45, 2)
    # bridge bound at u = 1/20 and the first mode
    bridge = 1 - root(F("0.15") * PI[0], False) + F("0.1") + F("0.314") * F("0.3") * root(F("0.3"), True) + F("0.009")
    assert bridge < F("0.48") and F("0.6") * neg_exp(F("0.9"), False) > F("0.24")
    # values at t = 3/20
    t = F(3, 20)
    a1 = 12 * t * neg_exp(F("17.25") * t, True)
    a2 = F("4.8") * t * neg_exp(36 * (t - F(1, 20)), True)
    b = F(3, 4) * root(PI[0], False) * F("0.8") * root(F("0.8"), False) * (
        neg_exp(F("13.16") * t, False) + 3 * neg_exp(30 * t, False))
    assert a1 < F("0.136") and a2 < F("0.020") and b > F("0.163") and a1 + a2 < b
    # decay rates for larger times
    assert neg_exp(F("16.84") * t, True) < F(1, 10)
    assert F("13.16") + 3 * F("16.84") / 13 < F("17.25")
    print("disc and ball: J_0 value", float(j), "bridge", float(bridge), "A", float(a1 + a2), "B", float(b))


def polynomial():
    def mul(p, q):
        r = [F(0)] * (len(p) + len(q) - 1)
        for i, x in enumerate(p):
            for k, y in enumerate(q):
                r[i + k] += x * y
        return r

    p = mul([F(14, 5), -F(14, 5)], [F("0.361"), F("2.8"), -F("1.45"), 0, 0, 0, 0, 0, F(4)])
    table = {(F(0), F(2, 5)): [1011, 1315, 1565, 1766, 1920, 2031, 2101, 2134, 2133, 2103],
             (F(2, 5), F(1)): [2103, 2059, 1951, 1796, 1617, 1444, 1315, 1239, 1067, 1]}
    for (a, b), bounds in table.items():
        c = []
        for j in range(10):                          # Bernstein coefficients through a shifted power basis
            q = [sum(p[k] * comb(k, i) * a**(k - i) for k in range(i, 10)) * (b - a)**i for i in range(10)]
            c.append(1000 * sum(F(comb(j, i), comb(9, i)) * q[i] for i in range(j + 1)))
        assert all(x <= y for x, y in zip(c, bounds))
        assert all(y - x <= 1 for x, y in zip(c, bounds)), [float(x) for x in c]

    def value(x):
        return sum(z * x**i for i, z in enumerate(p))
    top = max(value(F(i, 2000)) for i in range(2001))
    assert top < F("2.134") < F(43, 20)
    print("polynomial: sampled maximum", float(top), "bound 2.134")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    disc_and_ball()
    polynomial()
    print("ALL PASS")

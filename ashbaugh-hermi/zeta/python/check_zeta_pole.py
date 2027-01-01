"""Zeta pole correction. Optional numerical test: 1000 1/2 1 1/3."""

from fractions import Fraction as F
from math import comb, factorial


def calc(n):
    s, c, e = [F(1)], [F(1)], [F(0)]
    for j in range(1, n + 1):
        s.append(-s[-1] * F((6 * j - 5) * (6 * j - 3) * (6 * j - 1), 24 * j))
        c.append(-sum(s[k] * c[j - k] for k in range(1, j + 1)))
        h = sum(c[k] * c[j - k] / (3 - 6 * k) for k in range(j + 1))
        e.append((-3) ** j * h * factorial(j) / factorial(3 * j - 3))
        B = sum((-1) ** (j - i) * comb(j, i) * e[i] for i in range(j + 1))
        yield h, e[j], B


def arithmetic(limit=100):
    from math import isqrt

    from check_zeta_congruence import constants

    prev = F(1)
    roots = []

    def square(q):
        return q >= 0 and all(isqrt(x) ** 2 == x for x in (q.numerator, q.denominator))

    for m, (d, _) in enumerate(constants(limit), 1):
        g = m * (1 + prev / d)
        b = 6 * g - 4
        c = (24 + 18 * m) * g / 5 - F(9 * m * (m + 4), 5)
        disc = b * b - 4 * c
        if square(disc) and (b < 0 or c < 0):
            roots.append(m)
        for a in range(9):
            err = (b + 1) * a + c - F(12, 5)
            assert err.denominator % 3 and err.numerator % 9 == 0
        prev = d
    B = [v for _, _, v in calc(limit)]
    assert B[:3] == [0, F(-295, 48), F(-815, 128)]
    assert all(B[1:])
    print("Positive rational H roots at shifts", roots, "through", limit)
    print("First pole differences", B[:3], flush=True)


def asymptotic():
    # The independent checker runs its own two-term tests on import.
    import check_zeta_phase_claude as z

    mp = z.mp
    for a in z.AS:
        P = z.columns(a)
        A = mp.mpf(int(a.p)) / int(a.q)
        r = A + mp.mpf(1) / 2
        b = 3 * r
        for m, (_, _, B) in enumerate(calc(3), 1):
            dm = mp.mpf(int(z.Dm[m].p)) / int(z.Dm[m].q)
            prev = mp.mpf(int(z.Dm[m - 1].p)) / int(z.Dm[m - 1].q)
            NN = b + 3 * m
            H = (
                A * A
                - 4 * A
                - mp.mpf(9 * m * (m + 4)) / 5
                + m * (6 * A + mp.mpf(24 + 18 * m) / 5) * (1 + prev / dm)
            )
            for par in [0, 1]:
                pts = []
                for f in [0.27, 0.34, 0.42, 0.52, 0.63, 0.74, 0.86, 0.98]:
                    n = int(z.N * f) // 4 * 4 + par
                    amp = (
                        3
                        * mp.sqrt(2)
                        / 4
                        * mp.pi ** (2 - b)
                        * (9 * mp.pi**2 / 8) ** (r - 1 + m)
                        * dm
                        / factorial(m)
                    )
                    amp *= (
                        mp.gamma(n + NN)
                        / mp.gamma(NN)
                        / mp.pi ** (n + 3 * m)
                        / mp.mpf(n) ** 1.5
                    )
                    phi = mp.pi * (mp.mpf(1) / 4 - (NN + n) / 2)
                    t = (1 + (mp.mpf(15) / 8 - 3 * NN / 2) / n) * mp.cos(
                        phi
                    ) - mp.pi * H / n * mp.sin(phi)
                    pts.append((n, (z.real(P[m][n]) / amp - t) * n * mp.sqrt(n)))
                lim = sum(
                    v
                    * mp.fprod(
                        mp.sqrt(n) / (mp.sqrt(n) - mp.sqrt(k)) for k, _ in pts if k != n
                    )
                    for n, v in pts
                )
                want = (
                    -8
                    * mp.sqrt(2)
                    * mp.pi
                    * (A + m)
                    * B.numerator
                    / B.denominator
                    / dm
                    * mp.cos(phi - 3 * mp.pi / 4)
                )
                print(a, m, par, float(lim), float(want))
                assert abs(lim - want) < mp.mpf(".15") + mp.mpf(".001") * abs(want)


if __name__ == "__main__":
    import sys

    if not __debug__:
        raise RuntimeError("Enable assertions")
    arithmetic()
    if len(sys.argv) > 1:
        if int(sys.argv[1]) < 1000:
            raise ValueError("Use order 1000 or greater for extrapolation")
        asymptotic()
    print("PASS")

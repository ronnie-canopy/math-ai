"""Ball arithmetic for the numbers in Section 4 of berezin-volume-shift.tex. Needs python-flint, scipy.

V = 1, p = d/2, n = p+1, m = p+2, beta = pi e/6, R the radius of the ball. Every printed decimal is checked.
  small()   d = 2,...,10: one or two energies.
  middle()  d = 11,...,44: the table with six rows. No loop over dimensions or energies is needed.
  large()   d >= 45: all quantities at d = 45.
  airy_sum() in certify_shift.py: the constant 1.3 in the first lemma.
certify_shift.py is an independent computation with intervals in z for d = 11,...,119.
"""
from flint import arb, ctx, fmpq
from certify_shift import airy, airy_sum

if not __debug__:
    raise RuntimeError("Run this certificate without -O or PYTHONOPTIMIZE")
ctx.prec = 140
PI, EE = arb.pi(), arb(1).exp()
BETA = PI * EE / 6
f = lambda a, b=1: arb(fmpq(a, b))


def data(d):
    n = f(d + 2, 2)
    R2 = n.gamma()**f(2, d) / PI
    y = lambda z: (1 - BETA * d / z)**n
    G = lambda z: d * d * y(z) * (d + 2) / (12 * z * R2 * (1 - y(z))**2)
    return n, R2, y, G


def small():
    slack = [178, 244, 289, 309, 302, 265, 197, 96, 5]
    gain = [1620, 1600, 1500, 1390, 1280, 1180, 1090, 1010, 918]
    for d in range(2, 11):
        n, R2, y, G = data(d)
        lam = (4 * d**3 * n * (n + 1)).root(3) / R2
        z1 = f(70 * d, 9) if d < 10 else f(769, 10)
        assert z1 > BETA * d and n * lam - (n - 1) * z1 - BETA * d > f(slack[d - 2], 10)
        assert G(z1) > f(gain[d - 2], 1000)
    x = 12 * f(82) * R2 / (d + 2)           # d = 10
    assert G(f(82)) > f(1009, 1000) and f(679, 10) < x < f(681, 10)
    r7, r6 = 14 + f(681, 10) / 16, 12 + f(679, 10) / f(1826, 100)
    assert r7 < f(1826, 100) and r6 > f(1571, 100)
    assert 10 / f(1571, 100) + f(681, 10) / f(1571, 100)**2 < f(913, 1000)
    print("d = 2,...,10: passed")


ROWS = """
11 18 6   10   .070 26 5.29 .17 5.393 5.294 .122 .166 .074 .041
19 44 5.5 10   .072 26 4.75 .19 5.269 4.765 .075 .119 .130 .101
15 23 10  14   .042 32 3.52 .37 3.741 3.538 .088 .109 .128 .118
24 44 10  14   .042 32 3.05 .37 3.511 3.065 .068 .088 .449 .447
24 44 14  18   .030 36 1.31 .50 1.787 1.321 .058 .070 .191 .197
33 44 18  23.5 .023 40 -.93 .62 -.677 -.916 .049 .059 .379 .406"""


def middle():
    c, B = f(1855, 1000), f(1424, 1000)
    assert BETA < B and f(2).root(3) * c < arb(airy()[0])
    M = lambda d: ((PI * d).log() / d + 1 / (3 * d * d)).exp() / (2 * PI * EE)
    F = lambda v: (v + c * v.root(3))**2
    dF = lambda v: 2 * (v + c * v.root(3)) * (1 + c / (3 * v.root(3)**2))
    # part (a) of the lemma, x <= 1.55 and x >= 1.55
    x = f(155, 100)
    assert 4 * c * f(11).root(3) / (9 * x.root(3)**2) * f(3, 4) > 1 and (3 * c / 4)**3 / 27 < f(1, 4)
    v = x - f(1, 11)
    assert (2 * v + 8 * c / 3 * v.root(3) / f(44).root(3)**2) / M(f(11)) > 40
    # part (b), convexity and first eigenvalues, with the low energies
    assert 4 * f(9, 2).root(3)**2 > c
    for a, b, low, w in ((11, 18, f(57, 10), f(6)), (19, 44, f(537, 100), f(11, 2))):
        for d in (f(a), f(b)):
            assert F(d / 2 - 1) / (d * d * M(d)) > low
            assert (d / 2 + 1) * low > d / 2 * w + B
    # part (c)
    assert PI * (2 * (f(537, 100) / M(f(11))).sqrt() + PI / (44 * M(f(11)))) > 53
    for row in ROWS.split("\n")[1:]:
        a, b, l, u, t, S, A, h, *printed = map(arb, row.split())
        P = []
        for d in (a, b):
            v = d / 2 - 1 + h * d
            P.append(F(v) / (d * d * M(d)) - S * h - M(d) / 4 * (dF(v) / (d * M(d)) - S)**2)
        assert P[0] > A and P[1] > A
        q = (-t * S).exp()
        C = ((1 - q * q) / (1 - (-53 * t).exp())).log()
        H = t * A + (1 - q).log() - (4 * PI * t).log() / 2
        eta = t * u * b / (b / 2 + 1)
        assert t * l * b / (b / 2 + 1) < 1 < eta
        I = eta - 1 - eta.log()
        W = (2 * PI).log() / 2 - arb(2).log() + 1 / (12 * (a / 2 + 2)) + (1 - 1 / eta) * (b / 2 + 2).sqrt() / 2
        lower = lambda d: d * H - C - 1 + (d / 2 + 1) * (1 - B / l).log()
        upper = lambda d: d * H - C - 1 + (d / 2 + 1) * (1 - B / u).log() - W - (d / 2 + 2) * I
        values = P + [lower(a + 1) - lower(a), upper(a + 1) - upper(a), lower(a), upper(a)]
        assert all(p > x for p, x in zip(values, printed, strict=True)) and min(map(float, printed[2:])) > 0
    for d, w in ((14, f(10)), (23, f(14)), (32, f(18)), (44, f(47, 2))):
        d = f(d)
        assert 48 * w * M(d) / (d + 2) * (-(d + 2) / 4 * (1 - B / w).log()).sinh()**2 < f(992, 1000)
    print("d = 11,...,44: six rows passed")


def large():
    d, alpha = f(45), arb(airy()[0])
    E = ((PI * d).log() / d + 1 / (3 * d * d)).exp()
    u1, U2 = f(17, 2), f(13)
    # Step 1
    assert 12 * E * (1 + u1 / (6 * (d / 2 + 1))) * (u1 / 12).sinh()**2 < f(845, 100)
    # Step 2. asinh is concave: tangent at 3/2
    assert 1 - f(2).log() + (2 * PI).log() / 2 + f(1, 2) - f(3, 2).log() + 1 / (12 * (d / 2 + 2)) < f(1325, 1000)
    root = f(13, 4).sqrt()
    assert f(1325, 1000) + f(3, 2).asinh() - f(3, 2) / root < f(169, 100) and f(2).sqrt() / 12 / root < f(655, 10000)
    # Step 3
    y = f(3, 2) + 3 / d
    assert f(9, 400) - f(1, 20) + (1 + 3 * y / 10)**2 / 180 < -f(1549, 100000)
    assert f(1549, 100000) * U2**2 > f(261, 100) and f(169, 100) + f(655, 10000) * U2 < f(255, 100)
    assert 2 * f(1549, 100000) * U2 > f(655, 10000)
    # Step 4
    shrink = ((1 - 1 / d)**2 / E).root(3)
    assert alpha * shrink > f(222, 100) and alpha < f(234, 100) and shrink * (2 * u1).root(3) > f(19, 10)
    ell = (f(901, 100) + (PI * d).log()) / d
    assert ell < f(32, 100) and 1 / (3 * d) < f(1, 100)
    k = f(156, 100) * f(2).root(3)          # max over u of k u^(1/3) - 0.68 u/6
    assert 2 * k / 3 * (2 * k / f(68, 100)).sqrt() < f(32, 10)
    assert d / 2 - 1 - f(32, 10) > 18 and (f(32, 10)**2 + f(64, 10)) / (d - 1 - f(64, 10)) < f(45, 100)
    for u, least in ((u1, f(2, 100)), (U2 * d.sqrt(), f(1, 10))):
        h = u / 6 - f(148, 100) * (2 * u).root(3)
        assert h < 0 or h > 0
        for J in (f(45, 100), h * h / (d - 1) if h > 0 else arb(0)):
            gap = (f(222, 100) * (2 * u).root(3) - f(13, 10).log() - (8 * PI * u).log() / 2 - u * ell / 6
                   - f(6, 5) * u.sqrt() / d - J - f(169, 100) - f(655, 10000) * u / d.sqrt())
            assert gap > least
    # derivatives in log d at u = 13 sqrt(d)
    assert f(222, 100) * (26 * d.sqrt()).root(3) / 6 - f(1, 4) > f(18, 10)
    assert d / (d - 1) * f(13, 6)**2 / 6 < f(81, 100)
    print("d >= 45: passed")


if __name__ == "__main__":
    airy_sum()
    small()
    middle()
    large()
    print("PASS")

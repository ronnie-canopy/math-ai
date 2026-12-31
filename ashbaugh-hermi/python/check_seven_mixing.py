"""Dimension seven, index four. Run with assertions enabled and python-flint."""

import check_seven_range as heat
from flint import arb as A

if not __debug__:
    raise RuntimeError("Enable assertions")
pi = A.pi()
p = A(7) / 2
f = A(84389) / 100000
B = A(10287) / 10000
rho = A(9) / 10
W = 4 - rho - 3 * B
mass = A(22) / 100
c = A(28) / 100
D = (1 - c) ** 3 / 6
a = A(273) / 1000
b = A(289) / 1000


def first():
    heat.R = 24
    (lo, hi), terms = heat.spectrum7()
    volume = pi**p / (p + 1).gamma()
    M = hi + p / (p + 1) * (2 * pi) ** 2 / volume ** (2 / p) * (4 ** (1 / p) - 1)
    assert lo / M > f and f * 2 ** (1 / p) > B and 4 - 3 * B < A(914) / 1000
    x = A(732) / 100
    t = x / M
    trace = (
        sum(mu * (-t * v).exp() for mu, v in terms)
        + (-3 * t * heat.R**2 / 4).exp() * volume / (pi * t) ** p
    )
    u = 2 / p
    s = 1 + u
    G = (s * x).gamma_upper(p + 3) * x ** (-p) * s ** (-p - 2) / 2
    V = G - (-s * x).exp() * x * x / 2
    F = (-x).exp() - (-s * x).exp() * (1 + x * u + (x * u) ** 2 / 2) + u * u * G
    y = (4 - rho) / 3
    gap = (
        4 * F
        + (-rho * x).exp()
        + 3 * (-y * x).exp()
        - 4 * (-x).exp()
        + V * (1 - rho) ** 2 * 4 / 3
        - trace
    )
    assert V > 0 and y < s and gap > 0
    print("Heat margin", float(gap))


def mixing():
    t = A(1) / 2
    alpha = ((1 - mass).sqrt() - t * mass.sqrt()) ** 2 / (1 + t * t)
    h = p / (p + 1)
    upper = (4 - 2 * B - rho + t * t * rho) / (1 + t * t)
    gap = f * (alpha**h + (1 - alpha) ** h) ** (1 / h) - upper
    assert 0 < alpha and alpha < A(1) / 2 and gap > 0 and upper < B
    print("Mixing margin", float(gap))


def even():
    n = 200
    m = 80
    step = pi / (2 * n)
    ds = 2 * c / m
    nodes = [-c + (j + A(1) / 2) * ds for j in range(m)]

    def avg(s, t, u):
        h = c - s * t
        assert h > 0
        v = (1 - s * s).sqrt() * u
        if not v > h:
            return A(0)
        z = h / v
        assert z < 1
        return (
            (v * v / 2 + h * h) * z.acos() - 3 * h * (v * v - h * h).sqrt() / 2
        ) / pi

    gaps = []
    curvature = 2 * c / D + 4 * b
    for i in range(n + 1):
        t, u = (step * i).cos(), (step * i).sin()
        S = c / D * (sum(avg(s, t, u) for s in nodes) / m - 2 * ds**2 / 24)
        gap = S + 2 * (a + b * t * t) - 1 - curvature * step**2 / 8
        gaps.append(float(gap))
        assert gap > 0, (i, gap)
    print("Strip minimum margin", min(gaps))


def finish():
    def moment(j):
        return sum(
            h * (1 - c ** (i + j + 1)) / (i + j + 1)
            for i, h in enumerate([c * c, -2 * c, A(1)])
        ) / (2 * D)

    d1 = 3 * moment(1) ** 2
    d3 = 7 * ((5 * moment(3) - 3 * moment(1)) / 2) ** 2
    total = (1 - c) ** 5 / (20 * D**2)
    rem = total - d1 - d3
    assert rem > 0
    V = rem + d3 * ((1 - c * c) * (1 - 5 * c * c)) ** 2
    slope = d1 * (1 - c * c) ** 2 / (3 * (B - A(914) / 1000))
    L = (1 + c / 2) / (1 - c)
    loss = p * W / (2 * B) * ((A(1) / 5).sqrt() + (2 * (1 - mass) / (15 * mass)).sqrt())
    E = rho + L * ((4 - rho) / 3 - rho)
    gap = (f / E) ** p - a - b / 3 - loss * V.sqrt()
    deriv = p * (L - 1) / E * (f / E) ** p - loss * slope / (2 * V.sqrt())
    print("Final margin and derivative", float(gap), float(deriv))
    assert gap > 0 and deriv > 0


first()
mixing()
even()
finish()
print("PASS")

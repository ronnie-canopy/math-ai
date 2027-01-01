"""Part III, Theorem 4.9: the density of states of a constant pair, and the variance inequality.

(A) Exactly: the means of the first five coefficients of the Riccati expansion, and the identity behind
        <3/4 q'^2 - q^3> + <q>^3 >= 3 m <(q - <q>)^2>,     m = inf spec(-3 d^2 - q),
    with -q = 3(a' + a^2) + m.
(B) The inequality for random periodic q, m of either sign, and its sharpness for long waves.
(C) The fifth coefficient read from one Floquet multiplier at high energy.
(D) Nonconstant periodic pairs on the background q = c with the multipliers of the constant pair, m > 0 when c < 0,
    by double commutation. On them var(p) = J/9 with J the left side of (B), and var(p) >= (m/3) var(q).
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def exact():
    x, z = sp.symbols("x zeta")
    q, p = (sp.Function(n, real=True)(x) for n in ("q", "p"))
    f = {}

    def left(terms):  # phi'' + 3 phi phi' + phi^3 + q phi + q'/2 + i p - zeta^3, phi = zeta + sum f_j zeta^-j
        phi = z + sum(c * z**-j for j, c in terms.items())
        return sp.expand(phi.diff(x, 2) + 3 * phi * phi.diff(x) + phi**3 + q * phi + q.diff(x) / 2 + sp.I * p - z**3)

    for j in range(1, 6):
        f[j] = sp.expand(-left(f).coeff(z, 2 - j) / 3)
    mean = {1: -q / 3, 2: -sp.I * p / 3, 3: 0, 4: -sp.I * p * q / 9,
            5: (p**2 - (sp.Rational(3, 4) * q.diff(x) ** 2 - q**3) / 9) / 9}

    def is_derivative(e):
        ops = [sp.expand(sum((-1) ** k * sp.diff(e.diff(g.diff(x, k) if k else g), x, k) for k in range(6)))
               for g in (q, p)]
        return all(sp.simplify(o) == 0 for o in ops)

    assert all(is_derivative(sp.expand(f[j] - mean[j])) for j in f)

    a, m = sp.Function("a", real=True)(x), sp.Symbol("m", real=True)
    b = 3 * a**2 + m
    Q = 3 * a.diff(x) + b
    a1, a2 = a.diff(x), a.diff(x, 2)
    rest = sp.expand(sp.Rational(3, 4) * Q.diff(x) ** 2 + Q**3 - b**3
                     - 27 * (a2**2 / 4 + a1**3 / 2 + 4 * a**2 * a1**2 + m * a1**2))

    def null(e):
        return sp.simplify(sp.expand(sum((-1) ** k * sp.diff(e.diff(a.diff(x, k) if k else a), x, k)
                                         for k in range(3)))) == 0

    assert null(rest)
    assert null(sp.expand(a1**3 + 2 * a * a1 * a2))
    assert null(sp.expand(Q**2 - 9 * a1**2 - b**2))
    # a''^2/4 - a a' a'' + a^2 a'^2 is a square, so 3 a^2 a'^2 + m a'^2 remains.
    assert sp.expand(a2**2 / 4 - a * a1 * a2 + 4 * a**2 * a1**2 - (a2 / 2 - a * a1) ** 2 - 3 * a**2 * a1**2) == 0
    y, y0 = sp.symbols("y y0")
    assert sp.expand(y**3 - y0**3 - 3 * y0**2 * (y - y0) - (y - y0) ** 2 * (y + 2 * y0)) == 0


def series(coef, period, n=256):
    t = np.arange(n) * period / n
    w = 2 * np.pi / period
    q = sum(np.real(c * np.exp(1j * k * w * t)) for k, c in enumerate(coef))
    dq = sum(np.real(1j * k * w * c * np.exp(1j * k * w * t)) for k, c in enumerate(coef))
    return q, dq


def bottom(q, period):
    n = len(q)
    k = np.fft.fftfreq(n, 1 / n) * 2 * np.pi / period
    keep = np.argsort(abs(k), kind="stable")[: n // 2 - 1]
    qh = np.fft.fft(q) / n
    idx = np.rint(k[keep] * period / (2 * np.pi)).astype(int)
    return np.linalg.eigvalsh(np.diag(3 * k[keep] ** 2) - qh[(idx[:, None] - idx[None, :]) % n])[0]


def left_side(q, dq):
    return (0.75 * dq**2 - q**3).mean() + q.mean() ** 3


def inequality():
    rng = np.random.default_rng(5)
    worst, signs = np.inf, set()
    for _ in range(400):
        period = rng.choice([0.7, 2.0, 6.0, 15.0])
        coef = rng.normal(size=6) + 1j * rng.normal(size=6)
        coef *= rng.choice([0.2, 1.0, 5.0]) / (1 + np.arange(6)) ** rng.choice([0, 1, 2])
        coef[0] = rng.normal() * 4
        q, dq = series(coef, period)
        m = bottom(q, period)
        signs.add(m > 0)
        worst = min(worst, (left_side(q, dq) - 3 * m * q.var()) / (0.75 * (dq**2).mean() + abs(q**3).mean()))
    assert signs == {True, False}
    assert worst > -1e-10
    q, dq = series([-2.0, 0.01], 300.0)
    ratio = left_side(q, dq) / (3 * bottom(q, 300.0) * q.var())
    assert 1 <= ratio < 1.01  # so no constant above 3 is possible
    print(f"(B) smallest normalized slack {worst:.2e}, long wave ratio {ratio:.5f}")


def monodromy(coef, z):
    q, dq, p = coef

    def rhs(t, y):
        m = np.array([[0, 1, 0], [0, 0, 1], [z - dq(t) / 2 - 1j * p(t), -q(t), 0]])
        return (m @ y.reshape(3, 3)).ravel()

    return solve_ivp(rhs, (0, 1), np.eye(3, dtype=complex).ravel(), method="DOP853", rtol=1e-13,
                     atol=1e-13).y[:, -1].reshape(3, 3)


def fifth():
    w = 2 * np.pi
    coef = (
        lambda t: -1 + 2 * np.cos(w * t) + 0.7 * np.sin(2 * w * t),
        lambda t: -2 * w * np.sin(w * t) + 1.4 * w * np.cos(2 * w * t),
        lambda t: 0.4 + 3 * np.sin(w * t) - np.cos(2 * w * t),
    )
    t = np.arange(512) / 512
    q, dq, p = (g(t) for g in coef)
    target = ((p**2).mean() - (0.75 * dq**2 - q**3).mean() / 9) / 9
    err = []
    for zeta in (16.0, 32.0):
        ev = np.linalg.eigvals(monodromy(coef, zeta**3))
        top = np.log(ev[abs(ev).argmax()])
        rest = top - zeta + q.mean() / 3 / zeta + 1j * p.mean() / 3 / zeta**2 + 1j * (p * q).mean() / 9 / zeta**4
        err.append(rest.real * zeta**5 / target - 1)
    # The next term is smaller by zeta^-2: the error falls fourfold, and one extrapolation removes it.
    assert 3.7 < err[0] / err[1] < 4.3
    assert abs(4 * err[1] - err[0]) / 3 < 0.003
    print(f"(C) relative error of the fifth coefficient {err[0]:.4f} {err[1]:.4f}, extrapolated {(4 * err[1] - err[0]) / 3:.4f}")


def pair(c, eps, shift=0.7):
    # f = e^{i k1 x} + e e^{i k2 x}, k = a -+ pi, a = i alpha, tau = int_x^oo |f|^2, up to a factor exp(-2 alpha x).
    alpha = np.sqrt((np.pi**2 - c) / 3)
    big = 1 + np.pi**2 / alpha**2
    x, s = sp.symbols("x s", real=True)
    e = eps * sp.exp(4 * sp.pi * alpha * s)
    tau = sp.log(1 + 2 * e * sp.cos(2 * sp.pi * x) + big * e**2)
    q = c + 3 * tau.diff(x, 2)
    p = shift - sp.Rational(3, 2) * tau.diff(x, s)
    return [sp.lambdify(x, g.subs(s, 0), "numpy") for g in (q, q.diff(x), p)]


def examples():
    for c, eps in ((-4.0, 0.01), (-4.0, 0.1), (-30.0, 0.05), (5.0, 0.3)):
        coef = pair(c, eps)
        t = np.arange(512) / 512
        q, dq, p = (g(t) for g in coef)
        m = bottom(q, 1.0)
        for z in (1 + 2j, -21j, 1 + 40j):
            mono = monodromy(coef, z)
            k = np.roots([1, 0, c, 0.7j - z])
            assert abs(np.trace(mono) - np.exp(k).sum()) < 1e-8 * np.exp(k.real.max())
            assert abs(np.trace(np.linalg.inv(mono)) - np.exp(-k).sum()) < 1e-8 * np.exp((-k).real.max())
        assert abs(9 * p.var() / left_side(q, dq) - 1) < 1e-9
        assert p.var() >= (m / 3 + np.pi**2 / 7) * q.var() and q.std() > 0.1
        print(f"(D) c = {c}, eps = {eps}: m = {m:.3f}, var q = {q.var():.3f}, var p / var q = {p.var() / q.var():.3f} >= {m / 3:.3f}")


if __name__ == "__main__":
    exact()
    inequality()
    fifth()
    examples()
    print("ALL PASS")

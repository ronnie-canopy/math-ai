"""Part I, Theorem 5.7: one-sided propagation and the analyticity strip.

A = -3d^2 - q_1 >= m gives ||e^{-sx} e^{-itH} e^{sx}|| <= exp(-s(m - s^2) t), s > 0, t >= 0.
(A) Exactly: d/dt int rho |u|^2 = int rho'(3|u'|^2 - q_1|u|^2) - int rho''' |u|^2, and for rho = 1/(eps + e^{2sx}),
    rho' = -eta^2, the identity 2 eta'^2 - eta eta'' = s^2 eta^2 without error term.
(B) Random periodic coefficients, p of any size: the numerical range and the semigroup of e^{-sx} H e^{sx} on Bloch
    fibres. Control: the bound fails with m replaced by a larger number.
(C) Sharpness: constant coefficients, branch points of the energy at distance 2 (m/3)^(3/2),
and the Airy tail of the free kernel.
(D) Local decay (g, e^{-itH} g) on the line for a random potential against the bound;
the same quantity for a Schroedinger operator is not small.
"""

import mpmath as mp
import numpy as np
import sympy as sp


def exact():
    x, s, eps = sp.symbols("x s epsilon", positive=True)
    q, p = (sp.Function(n, real=True)(x) for n in ("q", "p"))
    a, b = (sp.Function(n, real=True)(x) for n in ("a", "b"))
    rho = sp.Function("rho", real=True)(x)
    u, ub = a + sp.I * b, a - sp.I * b

    def h(f, sign):  # H = i d^3 + i q d + i q'/2 - p and its complex conjugate
        i = sign * sp.I
        return i * sp.diff(f, x, 3) + i * q * sp.diff(f, x) + i * sp.diff(q, x) * f / 2 - p * f

    rate = -sp.I * h(u, 1) * ub + sp.I * h(ub, -1) * u
    flux = 3 * sp.diff(u, x) * sp.diff(ub, x) - q * u * ub - sp.diff(u * ub, x, 2)
    assert sp.simplify(sp.expand(rate + sp.diff(flux, x))) == 0
    eta = sp.Function("eta", real=True)(x)
    form = 3 * sp.diff(eta * u, x) * sp.diff(eta * ub, x) - q * eta**2 * u * ub
    left = eta**2 * (3 * sp.diff(u, x) * sp.diff(ub, x) - q * u * ub) - sp.diff(eta**2, x, 2) * u * ub
    right = form - (2 * sp.diff(eta, x) ** 2 - eta * sp.diff(eta, x, 2)) * u * ub
    rest = sp.expand(left - right)
    # The difference is an exact derivative.
    prim = -3 * eta * sp.diff(eta, x) * u * ub
    assert sp.simplify(rest - sp.expand(sp.diff(prim, x))) == 0
    r = 1 / (eps + sp.exp(2 * s * x))
    e = sp.sqrt(2 * s) * sp.exp(s * x) / (eps + sp.exp(2 * s * x))
    assert sp.simplify(sp.diff(r, x) + e**2) == 0
    assert sp.simplify(2 * sp.diff(e, x) ** 2 - e * sp.diff(e, x, 2) - s**2 * e**2) == 0
    assert sp.simplify(e**2 - 2 * s * r * (1 - eps * r)) == 0
    del rho
    # Largest value of s(m - v - s^2).
    c = sp.symbols("c", positive=True)
    assert sp.simplify((s * (c - s**2)).subs(s, sp.sqrt(c / 3)) - 2 * (c / 3) ** sp.Rational(3, 2)) == 0
    print("(A) exact identities")


class Fibres:
    """Coefficients of period ell with prescribed Fourier data."""

    def __init__(self, ell, n, q, p):
        self.ell, self.modes = ell, np.arange(-n, n + 1)
        self.q, self.p = self.toeplitz(q), self.toeplitz(p)

    def toeplitz(self, c):
        size = len(self.modes)
        out = np.zeros((size, size), complex)
        for m, v in enumerate(c):
            out += np.diag(np.full(size - m, v), -m)
            if m:
                out += np.diag(np.full(size - m, np.conj(v)), m)
        return out

    def kappa(self, k, s=0.0):
        return np.diag((k + 2 * np.pi * self.modes) / self.ell - 1j * s)

    def h(self, k, s=0.0):  # e^{-sx} H e^{sx}
        kap = self.kappa(k, s)
        return kap @ kap @ kap - (self.q @ kap + kap @ self.q) / 2 - self.p

    def bottom(self):
        return min(np.linalg.eigvalsh(3 * self.kappa(k).real ** 2 - self.q)[0] for k in np.linspace(-np.pi, np.pi, 41))


def sample(rng, ell, n, mean, size_q, size_p, bands):
    q = np.concatenate([[mean], size_q * (rng.normal(size=bands) + 1j * rng.normal(size=bands)) / np.sqrt(bands)])
    p = np.concatenate([[0.0], size_p * (rng.normal(size=bands) + 1j * rng.normal(size=bands)) / np.sqrt(bands)])
    return Fibres(ell, n, q, p)


def random_bounds():
    rng = np.random.default_rng(57)
    tight = np.inf
    control = -np.inf
    for size_p in (0.5, 8.0, 60.0):
        for mean in (-2.0, 1.0):
            fib = sample(rng, 6.0, 40, mean, 0.8, size_p, 9)
            m = fib.bottom()
            worst = -np.inf
            for s in (0.3, 0.8, 1.5):
                for k in np.linspace(-np.pi, np.pi, 9):
                    hs = fib.h(k, s)
                    top = np.linalg.eigvalsh((hs - hs.conj().T) / 2j)[-1]
                    assert top <= -s * (m - s * s) + 1e-9
                    tight = min(tight, -s * (m - s * s) - top)
                    # The derivative at zero on the extremal vector rules out
                    # replacing the sampled minimum by m + 0.01.
                    control = max(control, top + s * (m + 0.01 - s * s))
                    ev, vec = np.linalg.eig(hs)
                    for t in (0.05, 0.7):
                        semi = vec @ np.diag(np.exp(-1j * t * ev)) @ np.linalg.inv(vec)
                        worst = max(worst, np.log(np.linalg.norm(semi, 2)) / t + s * (m - s * s))
            assert worst < 1e-7
            print(f"  |p| ~ {size_p}, mean q_1 {mean}: m_* = {m:.4f}, log-norm excess {worst:.2e}")
    assert abs(tight) < 1e-9
    assert control > 0.002
    print(f"(B) smallest slack of the numerical range {tight:.1e}")


def sharp():
    m = 1.7
    for sign in (1, -1):
        k = sign * 1j * np.sqrt(m / 3)
        assert abs(3 * k * k + m) < 1e-14 and abs(k**3 + m * k - sign * 2j * (m / 3) ** 1.5) < 1e-14
    # Kernel of exp(-itH), H = i d^3 - i m d: (3t)^(-1/3) Ai(-(y - m t)/(3t)^(1/3)) up to orientation. Tail at y = v t.
    v = 0.4
    rates = []
    for t in (50, 200, 800):
        arg = (m - v) * t / mp.mpf(3 * t) ** (mp.mpf(1) / 3)
        rates.append(float(-mp.log(mp.airyai(arg)) / t))
    target = 2 * ((m - v) / 3) ** 1.5
    print("(C) Airy tail rates", [round(r, 4) for r in rates], "limit", round(target, 4))
    assert abs(rates[-1] - target) < 0.01 and rates[0] > rates[1] > rates[2] > target


def decay():
    rng = np.random.default_rng(3)
    ell = 8.0
    fib = sample(rng, ell, 60, -3.0, 0.5, 4.0, 10)
    m = fib.bottom()
    delta, s = 2 * (m / 3) ** 1.5, np.sqrt(m / 3)
    ks = (np.arange(400) + 0.5) / 400 * 2 * np.pi - np.pi
    width = 0.6
    ts = np.array([0.0, 1.0, 2.0, 4.0, 6.0])
    corr, schr = np.zeros(len(ts), complex), np.zeros(len(ts), complex)
    for k in ks:
        kap = np.diag(fib.kappa(k)).real
        g = np.exp(-(width * kap) ** 2 / 2)
        for target, h in ((corr, fib.h(k)), (schr, np.diag(kap**2) - fib.p)):
            ev, u = np.linalg.eigh(h)
            target += (np.exp(-1j * np.outer(ts, ev)) @ abs(u.conj().T @ g) ** 2) / len(ks)
    corr, schr = corr / corr[0], schr / schr[0]
    # g(x) ~ exp(-x^2/(2 width^2)); ||e^{-sx}g|| ||e^{sx}g|| / ||g||^2 = exp(s^2 width^2).
    bound = np.exp(s**2 * width**2 - delta * ts)
    print("(D) third order ", " ".join(f"{abs(c):.1e}" for c in corr), "\n    bound       ",
          " ".join(f"{c:.1e}" for c in bound),
          "\n    Schroedinger", " ".join(f"{abs(c):.1e}" for c in schr))
    assert np.all(abs(corr) <= bound + 1e-12) and abs(schr[-1]) > 1e-3


def main():
    exact()
    random_bounds()
    sharp()
    decay()
    print("ALL PASS")


if __name__ == "__main__":
    main()

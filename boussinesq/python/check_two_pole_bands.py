"""The spectrum of multiplicity three for two poles, Proposition II.4.6 (Part II, prop:twopole).

A  Exact: elimination of w, the discriminant, and for case (b) the coefficients, the value of B at h = -gamma^3,
   the discriminant of Delta, and the zeros at g = 4, h = 1/2.
B  The dictionary with Smirnov (Mat. Sb. 190 (1999), no. 5, Section 5): his (4.1') and (5.4),
and the linear relation of Brezhnev.
C  Signs of Delta against the statement on a grid of (kappa, tau) in both cases.
D  The numbers in the text for tau = 1.1 i, and inf spec(-d^2 + u + v) for imaginary s,
   by a Fourier matrix at quasi-momentum
   zero.  Every kappa below min(inf spec, wp(2s)) has no band by Proposition II.4.2,
   so this number must be at most -kappa_0.
The multipliers themselves are tested from the differential equation in check_elliptic_weight.py, parts F and G.
"""
import numpy as np
import sympy as sp

G2, G3, K, L, Y, T, G, H = sp.symbols("g2 g3 kappa lambda y t g h")


def cubic(v):
    return 4 * v ** 3 - G2 * v - G3


DELTA = (-1728 * T ** 3 + 6912 * (3 * K ** 3 + G2 * K + 2 * G3) * T ** 2 + 1024 * (3 * K ** 2 - G2) ** 3 * cubic(K)
         - 256 * (G2 ** 3 - 18 * G2 ** 2 * K ** 2 + 108 * G2 * G3 * K - 27 * G2 * K ** 4 + 108 * G3 ** 2
                  - 540 * G3 * K ** 3
                  + 324 * K ** 6) * T)


def exact():
    curve = -8 * L * Y ** 3 - 4 * (3 * K ** 2 - G2) * Y ** 2 + 12 * K * L * Y + L ** 2 + 4 * cubic(K)
    ok = sp.expand((L - 4 * Y ** 3 + 6 * K * Y) ** 2 + 4 * cubic(K - Y ** 2) - curve) == 0      # w^2 = -C(kappa - y^2)
    ok &= sp.expand(sp.discriminant(curve, Y) - DELTA.subs(T, L ** 2)) == 0
    scaled = sp.Poly(sp.expand(DELTA.subs({K: -1, G2: G, G3: H})), T)
    b = G ** 3 - 18 * G ** 2 - 27 * G + 324 + (540 - 108 * G) * H + 108 * H ** 2
    ok &= sp.expand(scaled.as_expr() - (-1728 * T ** 3 + 6912 * (2 * H - 3 - G) * T ** 2 - 256 * b * T
                                        + 1024 * (3 - G) ** 3 * (G - 4 - H))) == 0
    c = sp.Symbol("c")
    ok &= sp.expand(b.subs({H: -c ** 3, G: 3 * c ** 2})
                    - 27 * (1 - c) ** 2 * (2 + c) * (6 + 9 * c + 12 * c ** 2 + 5 * c ** 3)) == 0
    ratio = sp.cancel(sp.discriminant(scaled) / ((G ** 3 - 27 * H ** 2) * (243 - 54 * G - G ** 2 + 72 * H) ** 3))
    ok &= ratio.is_number and ratio > 0
    ok &= sp.expand((243 - 54 * G - G ** 2 + 72 * H).subs(H, G - 4) - (G - 3) * (15 - G)) == 0
    special = sp.Poly(scaled.as_expr().subs({G: 4, H: sp.Rational(1, 2)}), T)
    ok &= special.count_roots(0) == 1 and special.count_roots() == 3
    return bool(ok)


def dictionary():
    x, p, dp, lam = sp.symbols("X P Q Lambda")                        # p = wp(a) = X^2 + kappa, dp = wp'(a)
    energy = 4 * x * p - 2 * dp + 2 * K * x                          # Smirnov (5.4), k = X, c = kappa
    ok = sp.expand(energy.subs(p, x ** 2 + K) - (4 * x ** 3 + 6 * K * x - 2 * dp)) == 0
    genus = lam ** 6 + 12 * K * lam ** 4 + 4 * (12 * K ** 2 - G2) * lam ** 2 + 16 * cubic(K)     # (4.1'), chi = -4 wp'
    ok &= sp.expand(16 * cubic(x ** 2 + K) - genus.subs(lam, 2 * x)) == 0
    line = energy * dp + (3 * K ** 2 - G2) * p + energy ** 2 / 4 + K ** 3 - G3                   # Brezhnev, after (40)
    ok &= sp.rem(sp.expand(line.subs(p, x ** 2 + K)), dp ** 2 - sp.expand(cubic(x ** 2 + K)), dp) == 0
    return bool(ok)


def lattice(size):
    ks = np.arange(1, 80)
    power = np.exp(-2 * np.pi * size * ks)
    la = power / (1 - power)
    eta = np.pi ** 2 / 3 * (1 - 24 * (ks * la).sum())
    g2 = 4 * np.pi ** 4 / 3 * (1 + 240 * (ks ** 3 * la).sum())
    g3 = 8 * np.pi ** 6 / 27 * (1 - 504 * (ks ** 5 * la).sum())
    return ks, la, eta, g2, g3


def edges(kappa, g2, g3):
    zeros = np.roots([float(v) for v in sp.Poly(DELTA.subs({K: kappa, G2: g2, G3: g3}), T).all_coeffs()])
    return sorted(float(np.sqrt(z.real)) for z in zeros if abs(z.imag) < 1e-9 * abs(z) + 1e-12 and z.real > 0)


def grid():
    ok = True
    for size in (0.6, 0.8, 1.0, 1.1, 1.5, 2.2):
        *_, g2, g3 = lattice(size)
        e3, _, e1 = np.sort(np.roots([4, 0, -g2, -g3]).real)
        k0 = np.sqrt(g2 / 3)
        ok &= e1 < k0 and -k0 < e3
        for f in (0.03, 0.3, 0.7, 0.97):
            ok &= len(edges(e1 + f * (k0 - e1), g2, g3)) == 2 and len(edges(e3 - f * (e3 + k0), g2, g3)) == 1
        for f in (1.02, 1.5, 4.0, 20.0):
            ok &= len(edges(f * k0, g2, g3)) == 3 and len(edges(-f * k0, g2, g3)) == 0
    return bool(ok)


def numbers():
    ks, la, eta, g2, g3 = lattice(1.1)
    k0 = np.sqrt(g2 / 3)
    expected = {14.7: (47.93, 88.85, 196.22), 7.0: (5.95, 98.45), -6.8: (0.97,), -10.9: ()}
    ok = abs(k0 - 7.3306) < 1e-4
    for kappa, values in expected.items():
        found = edges(kappa, g2, g3)
        ok &= len(found) == len(values) and all(abs(a - b) < 6e-3 for a, b in zip(found, values, strict=True))

    def wp(z):
        return -eta + (np.pi / np.sin(np.pi * z)) ** 2 - 8 * np.pi ** 2 * (
            ks * la * np.cos(2 * np.pi * np.multiply.outer(z, ks))).sum(-1)

    bottoms = {}
    for s in (0.1, 0.2, 0.25, 0.275):
        values = []
        for cut in (24, 40):
            n, x = np.arange(-cut, cut + 1), np.arange(1024) / 1024
            four = np.fft.fft(2 * wp(x - 1j * s).real) / 1024
            values.append(np.linalg.eigvalsh(np.diag((2 * np.pi * n) ** 2) + four[np.subtract.outer(n, n) % 1024])[0])
        ok &= abs(values[0] - values[1]) < 1e-6
        ok &= min(values[1], wp(np.array(2j * s)).real) <= -k0
        bottoms[s] = round(float(values[1]), 2)
    ok &= bottoms[0.2] == -14.29
    print("inf spec(-d^2 + u + v), s = i *", bottoms, " -kappa_0 =", round(-float(k0), 4))
    return bool(ok)


if __name__ == "__main__":
    results = [exact(), dictionary(), grid(), numbers()]
    print(dict(zip("ABCD", results, strict=True)))
    print("ALL PASS" if all(results) else "FAIL")

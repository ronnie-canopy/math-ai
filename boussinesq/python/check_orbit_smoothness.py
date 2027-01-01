"""Part II, Theorem thm:orbitsmooth: the size of the orbit x -> mu_n(x) of a three-point eigenvalue and the smoothness
of the coefficients.  L_3 = d^3 + q_1 d + q_1'/2 + q_0 with period one, z = -i lambda, t_n = 2 pi n/sqrt 3.

The frame Y = e^{r_- x} l(x) e^{K x} of the two close multipliers is computed from its Fourier modes (Newton in K).
1. mu_n(x) from the frame against the zero of the three-point determinant computed by integrating the equation.
2. The orbit: z_n(x) - z_n^* against (b e^{2 pi i n x} - c e^{-2 pi i n x})/kappa_n, error of relative size 1/n.
3. 3 r_+^2 b_n - a_n^+ and 3 r_-^2 c_n - a_n^- stay bounded while a_n grows (coefficients that are only square
integrable).
4. Decay k^(-7/2) and exponential decay of the coefficients are seen in the orbits.
5. Real q_1, q_0: c = conj(b), and the two ramifications, found from the multipliers, are 4|b|/|kappa_n| apart.
6. q_1 = 0, q_0 = sum of e^{2 pi i k x}, k > 0: free ramifications, orbits that are not points.
7. q_1 = 3 (log(2 + cos 2 pi x))'', q_0 = 0 (free curve): b_n = c_n = 0 for large n."""
import cmath
import math

import numpy as np
from scipy.integrate import solve_ivp

PI2 = 2j * math.pi
RNG = np.random.default_rng(356)


def tn(n):
    return 2 * math.pi * n / math.sqrt(3)


class Frame:
    """K(z) and l for the coefficients q1, q0 given as dictionaries of Fourier coefficients."""

    def __init__(self, q1, q0, n, extra=24):
        self.n, self.t = n, tn(n)
        lo, hi = min(0, n) - extra, max(0, n) + extra
        self.j = np.arange(lo, hi + 1)
        self.rm, self.rp = -self.t / 2 - 1j * math.pi * n, -self.t / 2 + 1j * math.pi * n
        self.rho = self.rm + PI2 * self.j
        diff = self.j[:, None] - self.j[None, :]
        get = np.vectorize(lambda k, d: d.get(k, 0.0), otypes=[complex], excluded=[1])
        self.q1 = get(diff, q1)
        self.v0 = self.q1 * (self.rho[:, None] + self.rho[None, :]) / 2 + get(diff, q0)
        self.res = [n - lo, -lo]
        self.off = np.array([i for i in range(len(self.j)) if i not in self.res])

    def solve(self, z, iterations=60):
        """Fixed-point iteration for K; for fixed K a linear system for the other modes."""
        d = np.array([self.rp, self.rm])
        k = np.zeros((2, 2), complex)
        size, eye = len(self.j), np.eye(2)
        for _ in range(iterations):
            # rows l_j as one vector of length 2 size; right multiplication by K acts as K^T
            m = self.rho[:, None, None] * eye + k
            cube = m @ m @ m - z * eye
            big = np.zeros((size, 2, size, 2), complex)
            for a in range(2):
                for c in range(2):
                    big[:, a, :, c] = self.q1 * k[c, a] + (self.v0 if a == c else 0)
                    big[np.arange(size), a, np.arange(size), c] += cube[:, c, a]
            big = big.reshape(2 * size, 2 * size)
            free = np.stack([2 * self.off, 2 * self.off + 1], 1).reshape(-1)
            bound = np.array([2 * self.res[0], 2 * self.res[0] + 1, 2 * self.res[1], 2 * self.res[1] + 1])
            e = eye.reshape(-1)
            g = np.linalg.solve(big[np.ix_(free, free)], -big[np.ix_(free, bound)] @ e)
            r = (big[np.ix_(bound, bound)] @ e + big[np.ix_(bound, free)] @ g).reshape(2, 2)
            step = -r / (3 * d[:, None] ** 2)
            k = k + step
            if np.abs(step).max() < 1e-17:
                break
        full = np.zeros((size, 2), complex)
        full[self.res[0], 0] = full[self.res[1], 1] = 1
        full[self.off] = g.reshape(-1, 2)
        self.l = full
        return k

    def root(self, equation, start):
        """Secant iteration for a scalar equation in z."""
        a, b = start, start + 0.1 * self.t
        fa, fb = equation(a), equation(b)
        for _ in range(40):
            if fb == fa or abs(b - a) < 1e-14 * abs(b):
                break
            a, b, fa = b, b - fb * (b - a) / (fb - fa), fb
            fb = equation(b)
        return b

    def centre(self):
        def f(z):
            k = self.solve(z)
            return k[0, 0] - k[1, 1]
        z = self.root(f, self.t ** 3)
        k = self.solve(z)
        return z, k[0, 1], k[1, 0]

    def three_point(self, x, start):
        w = np.exp(PI2 * self.j * x)

        def f(z):
            k = self.solve(z)
            lp, lm = w @ self.l
            return (lp * k[0, 1] / lm + k[1, 1] - k[0, 0] - lm * k[1, 0] / lp)
        return self.root(f, start)


def value(c, x):
    return sum(a * cmath.exp(PI2 * k * x) for k, a in c.items())


def monodromy(q1, q0, z, x, periods=1):
    """Monodromy in the variables (y, y', y'' + q1 y/2)."""
    def rhs(s, u):
        y = u.reshape(3, 3)
        a, b = value(q1, s) / 2, value(q0, s)
        return np.array([y[1], y[2] - a * y[0], (z - b) * y[0] - a * y[1]]).reshape(-1)
    sol = solve_ivp(rhs, (x, x + periods), np.eye(3, dtype=complex).reshape(-1), method="DOP853", rtol=1e-12,
                    atol=1e-13)
    return sol.y[:, -1].reshape(3, 3)


def three_point_ode(q1, q0, x, start):
    def d(z):
        m = monodromy(q1, q0, z, x)
        m2 = m @ m
        return (m[0, 1] * m2[0, 2] - m[0, 2] * m2[0, 1]) / np.abs(m).max() ** 3
    a, b = start, start + 0.02
    fa, fb = d(a), d(b)
    for _ in range(12):
        if fb == fa or abs(b - a) < 1e-10 * abs(b):
            break
        a, b, fa = b, b - fb * (b - a) / (fb - fa), fb
        fb = d(b)
    return b


def ramifications_ode(q1, q0, z0, radius):
    """Zeros of the discriminant of the two close multipliers near z0, from its values on a circle."""
    m = 24
    pts = z0 + radius * np.exp(PI2 * np.arange(m) / m)
    val = []
    for z in pts:
        r = np.linalg.eigvals(monodromy(q1, q0, z, 0.0))
        r = r[np.argsort(-np.abs(r))]
        pair = r[1:] if z0.real > 0 else r[:2]
        val.append(((pair[0] - pair[1]) / (pair[0] + pair[1])) ** 2)
    c = np.fft.fft(val) / m
    # power series up to order 12, then its two smallest zeros
    roots = np.roots(c[:9][::-1])
    return z0 + radius * np.array(sorted(roots, key=abs)[:2])


def real_series(f, top):
    out = {0: 0.3}
    for k in range(1, top + 1):
        a = f(k) * cmath.exp(PI2 * RNG.random())
        out[k], out[-k] = a, a.conjugate()
    return out


def times(c, s):
    return {k: s * a for k, a in c.items()}


def amplitudes(q1, q0, n):
    t = tn(n)
    return t * q1.get(n, 0) / 2 - q0.get(n, 0), t * q1.get(-n, 0) / 2 - q0.get(-n, 0)


def check_frame():
    q1 = {0: 0.4, 1: 1.1 + 0.3j, -1: 0.7 - 0.2j, 2: 0.5j, -3: 0.6}
    q0 = {0: 1j, 1: 2 - 1j, -2: 1.5, 3: 1 + 1j}
    worst = 0
    for n, x in ((2, 0.13), (3, 0.4), (-2, 0.77), (-3, 0.21)):
        f = Frame(q1, q0, n)
        z = f.three_point(x, f.centre()[0])
        worst = max(worst, abs(z - three_point_ode(q1, q0, x, z + 0.05)))
    print(f"1. frame against integration of the equation, complex coefficients: {worst:.1e}")
    assert worst < 1e-5


def check_orbit():
    q1, q0 = real_series(lambda k: 0.5 * k ** -0.75, 60), times(real_series(lambda k: 0.6 * k ** -0.75, 60), 1j)
    err, off = [], []
    for n in (4, 8, 16, 32):
        f = Frame(q1, q0, n)
        z, b, c = f.centre()
        kappa = 1j / (math.sqrt(3) * f.t ** 2)
        e = max(abs(f.three_point(x, z) - z - (b * cmath.exp(PI2 * n * x) - c * cmath.exp(-PI2 * n * x)) / kappa)
                for x in (0.05, 0.31, 0.72))
        err.append(n * e * abs(kappa) / (abs(b) + abs(c)))
        ap, am = amplitudes(q1, q0, n)
        off.append(max(abs(3 * f.rp ** 2 * b - ap), abs(3 * f.rm ** 2 * c - am)))
        print(f"2-3. n = {n:2d}: n * relative error {err[-1]:.3f}; amplitudes {abs(ap):.2f}, {abs(am):.2f}; differences {off[-1]:.3f}")
    assert max(err) < 2 and max(off) < 1


def orbit(q1, q0, n):
    f = Frame(q1, q0, n)
    z = f.centre()[0]
    p = np.array([f.three_point(x / n, z) for x in np.arange(8) / 8])
    return np.abs(p[:, None] - p[None, :]).max()


def check_decay():
    rough = real_series(lambda k: k ** -3.5, 60), times(real_series(lambda k: k ** -2.5, 60), 1j)
    smooth = real_series(lambda k: math.exp(-0.5 * k), 60), times(real_series(lambda k: math.exp(-0.5 * k), 60), 1j)
    ns = (6, 12, 24)
    a = [orbit(*rough, n) * n ** 2.5 for n in ns]
    b = [orbit(*smooth, n) * math.exp(0.5 * n) / n for n in ns]
    print("4. orbit * n^(5/2):", *(f"{v:.2f}" for v in a), "  orbit * e^(n/2)/n:", *(f"{v:.2f}" for v in b))
    assert max(a) / min(a) < 4 and max(b) / min(b) < 6


def check_real():
    q1, q0 = real_series(lambda k: 1.2 / k, 12), real_series(lambda k: 1.5 / k, 12)
    for n in (2, 3, -3):
        f = Frame(q1, q0, n)
        z, b, c = f.centre()
        r = ramifications_ode(q1, q0, z, 14 * abs(b) * f.t ** 2)
        gap = abs(r[0] - r[1])
        pred = 4 * math.sqrt(3) * f.t ** 2 * abs(b)
        print(f"5. n = {n}: |c - conj b|/|b| = {abs(c - b.conjugate()) / abs(b):.1e}, Im z* = {z.imag:.0e}, "
              f"ramifications {gap:.4f} apart, 4|b|/|kappa| = {pred:.4f}, imaginary parts {np.abs(r.imag).max():.0e}")
        assert abs(c - b.conjugate()) < 1e-8 * abs(b) and abs(gap / pred - 1) < 0.5 / abs(n)


def check_triangular():
    q0 = {k: 1.0 / k for k in range(1, 40)}
    for n in (3, 6):
        f = Frame({}, q0, n)
        z, _, c = f.centre()
        print(f"6. n = {n}: z* - t^3 = {abs(z - f.t ** 3):.1e}, c = {abs(c):.1e}, orbit {orbit({}, q0, n):.4f} "
              f"(2|a|/sqrt 3 = {2 / n / math.sqrt(3):.4f})")
        assert abs(c) < 1e-14 and abs(z - f.t ** 3) < 1e-7 and orbit({}, q0, n) > 0.5 / n


def check_free_curve():
    # 2 + cos y = (1 + 2 r cos y + r^2)/(2 r), r = 2 - sqrt 3: log = const + 2 sum (-1)^(k+1) r^k cos(k y)/k
    r = 2 - math.sqrt(3)
    q1 = {s * k: 3 * (-(2 * math.pi * k) ** 2) * (-1) ** (k + 1) * r ** k / k for k in range(1, 26) for s in (1, -1)}
    for n in (3, 5):
        f = Frame(q1, {}, n)
        _, b, c = f.centre()
        a = abs(amplitudes(q1, {}, n)[0])
        print(f"7. n = {n}: |3 r^2 b| = {3 * f.t ** 2 * abs(b):.1e}, |3 r^2 c| = {3 * f.t ** 2 * abs(c):.1e}, first-order amplitude {a:.2f}")
        assert 3 * f.t ** 2 * abs(b) < 1e-6 * a


def main():
    for check in (check_frame, check_orbit, check_decay, check_real, check_triangular, check_free_curve):
        check()
    print("PASS")


if __name__ == "__main__":
    main()

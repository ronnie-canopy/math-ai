"""An operator of genus two built from a glued curve: Part V, Theorem 2.11, and the periodic approximation of #260.

Start: the cover eta^3 + A(l) eta + B(l) = 0 with one node (c, ec), six prescribed simple branch values and Z = {2}
(check_interval_curves.py): ovals over the outer intervals, a zigzag over the central one.
1. The differential theta_* = -n dl / F_eta, n = l^2 - c^2 + a (eta - ec) + b (l - c), with real periods;
it is positive.
2. The periods over the two ovals as functions of the six end points:
every three columns of the derivative have rank two.
3. The end points are moved so that T times the periods is 2 pi times integers, T prescribed.
4. The divisor moves by sum (eta_i - ec)/F_i l_i' = i, sum (l_i - c)/F_i l_i' = 0. From it n(x), with real coefficients,
   and q_1 = 3 a - A_2, p = -(3/2) b + B_3. For all four splittings of the zeros of theta_*.
5. q_1, p are real and T-periodic, and the period matrix of H = i L_3 has three unimodular eigenvalues exactly on the
   prescribed intervals.
Numerical (double precision).
"""
import itertools
import sys

import numpy as np
from check_interval_curves import START

P = np.polynomial.polynomial
FAIL = []


def report(name, ok, note=''):
    print(('PASS ' if ok else 'FAIL ') + name + (': ' + note if note else ''))
    if not ok:
        FAIL.append(name)


class Curve:
    def __init__(self, ends, guess):
        self.ends = np.array(ends, float)
        v = np.array(guess, float)
        T = P.polyfromroots(self.ends)
        for _ in range(60):
            a, b, c = v[:3], np.r_[v[3:7], 1.0], v[7]
            f = P.polymul(b, b)
            f[:7] += 4 / 27 * P.polypow(a, 3)
            f = f - P.polymul(T, [c * c, -2 * c, 1.0])
            J = np.zeros((9, 8))
            a2 = P.polymul(a, a)
            for i in range(3):
                J[i:i + 5, i] = 12 / 27 * a2
            for i in range(4):
                J[i:i + 5, 3 + i] = 2 * b
            J[:8, 7] = -P.polymul(T, [2 * c, -2.0])
            d = np.linalg.solve(J[:8], f[:8])
            v = v - d
            if np.max(abs(d) / (1 + abs(v))) < 1e-15:
                break
        self.v, self.A, self.B, self.c = v, v[:3], np.r_[v[3:7], 1.0], v[7]
        r = self.roots(self.c)
        i, j = min(itertools.combinations(range(3), 2), key=lambda t: abs(r[t[0]] - r[t[1]]))
        self.ec = ((r[i] + r[j]) / 2).real
        self.normalize()

    def roots(self, x):
        return np.roots([1, 0, P.polyval(x, self.A), P.polyval(x, self.B)])

    def Fe(self, x, y):
        return 3 * y * y + P.polyval(x, self.A)

    def Fl(self, x, y):
        return P.polyval(x, P.polyder(self.A)) * y + P.polyval(x, P.polyder(self.B))

    def pair_integral(self, lo, hi, real):
        """Integrals over [lo, hi] of the difference of the two sheets that meet at both ends, for the three
        differentials with numerators l^2 - c^2, eta - ec, l - c."""
        m = 240
        t = np.cos((np.arange(m) + 0.5) * np.pi / m)
        x = (lo + hi) / 2 + (hi - lo) / 2 * t
        out = np.zeros(3, dtype=complex)
        for xi, ti in zip(x, t):
            r = self.roots(xi)
            # the pair that forms the oval: self.oval[lo] is 0 (low) or 1 (high)
            if real:
                r = np.sort(r.real)
                y = r[[0, 1]] if self.low[lo] else r[[1, 2]]
            else:
                y = r[np.argsort(-abs(r.imag))[:2]]
                y = y[np.argsort(y.imag)]
            f = [np.array([xi ** 2 - self.c ** 2, yy - self.ec, xi - self.c]) / self.Fe(xi, yy) for yy in y]
            out += (f[1] - f[0]) * np.sqrt(1 - ti * ti) * np.pi / m * (hi - lo) / 2
        return out

    def normalize(self):
        e = self.ends
        self.low = {}
        for lo, hi in ((e[0], e[1]), (e[4], e[5])):
            s = []
            for x in (lo + 1e-7 * (hi - lo), hi - 1e-7 * (hi - lo)):
                r = np.sort(self.roots(x).real)
                s.append(r[1] - r[0] < r[2] - r[1])
            assert s[0] == s[1]
            self.low[lo] = s[0]
        M = np.array([self.pair_integral(e[1], e[2], False), self.pair_integral(e[3], e[4], False)])
        self.re_err = np.max(abs(M.real)) / np.max(abs(M))
        self.a, self.b = np.linalg.solve(M[:, 1:].imag, -M[:, 0].imag)
        k = np.array([1, self.a, self.b])
        self.per = np.array([-self.pair_integral(e[0], e[1], True) @ k, -self.pair_integral(e[4], e[5], True) @ k]).real

    def num(self, x, y, a=None, b=None):
        a, b = (self.a, self.b) if a is None else (a, b)
        return x * x - self.c ** 2 + a * (y - self.ec) + b * (x - self.c)

    def positive(self):
        """n > 0 on the simple intervals, at the ovals one sign change of theta between the arcs, and the zigzag."""
        e, ok = self.ends, True
        s = max(abs(e))
        simple = np.concatenate([np.linspace(-40 * s, e[0], 300), np.linspace(e[1], e[2], 60),
                                 np.linspace(e[3], e[4], 60), np.linspace(e[5], 40 * s, 300)])
        for x in simple:
            r = self.roots(x)
            ok &= self.num(x, r[np.argmin(abs(r.imag))].real) > 0
        for lo, hi in ((e[0], e[1]), (e[2], e[3]), (e[4], e[5])):
            for x in np.linspace(lo, hi, 80)[1:-1]:
                if abs(x - self.c) < 0.02:
                    continue
                y = np.sort(self.roots(x).real)
                th = -self.num(x, y) / self.Fe(x, y)
                ok &= np.sum(th > 0) == 1               # exactly one sheet with increasing energy
        return ok

    def zeros(self):
        """Zeros of n off the node: eta = -(l^2 - c^2 + b (l - c))/a + ec inserted in the equation,
        divided by (l - c)^2."""
        e = np.array([self.ec + (self.c ** 2 + self.b * self.c) / self.a, -self.b / self.a, -1 / self.a])
        q = P.polyadd(P.polyadd(P.polypow(e, 3), P.polymul(self.A, e)), self.B)
        q, rem = P.polydiv(q, [self.c ** 2, -2 * self.c, 1.0])
        x = P.polyroots(q)
        return [(z, P.polyval(z, e)) for z in x], np.max(abs(rem))

    def flow(self, D, T, n):
        """RK4 for the two points of the divisor; returns q_1, p, dq_1/dx on the grid of step T/n and its defect."""
        w = np.array([D[0][0], D[1][0], D[0][1], D[1][1]], dtype=complex)

        def rhs(w):
            x, y = w[:2], w[2:]
            f = self.Fe(x, y)
            dx = np.linalg.solve(np.array([(y - self.ec) / f, (x - self.c) / f]), np.array([1j, 0]))
            return np.r_[dx, -self.Fl(x, y) / f * dx]
        h, ab = T / n, []
        w0 = w.copy()
        for i in range(n + 1):
            x, y = w[:2], w[2:]
            ab.append(np.linalg.solve(np.array([y - self.ec, x - self.c]).T, -(x * x - self.c ** 2)))
            if i == n:
                break
            k1 = rhs(w)
            k2 = rhs(w + h / 2 * k1)
            k3 = rhs(w + h / 2 * k2)
            k4 = rhs(w + h * k3)
            w = w + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            for j in (0, 1):                              # back to the curve
                w[2 + j] -= (w[2 + j] ** 3 + P.polyval(w[j], self.A) * w[2 + j]
                             + P.polyval(w[j], self.B)) / self.Fe(w[j], w[2 + j])
        ab = np.array(ab)
        same = min(np.max(abs(w - w0)), np.max(abs(w[[1, 0, 3, 2]] - w0)))
        return 3 * ab[:, 0] - self.A[2], -1.5 * ab[:, 1] + self.B[3], same


def monodromy(q1, p, T, lams):
    """Period matrix with the coefficients on a uniform grid; q_1' by the Fourier series; RK4 with step 2T/n."""
    n = len(q1) - 1
    k = np.fft.fftfreq(n, 1 / n)
    dq = np.fft.ifft(2j * np.pi / T * k * np.fft.fft(q1[:-1])).real
    dq = np.r_[dq, dq[0]]
    Y = np.tile(np.eye(3, dtype=complex), (len(lams), 1, 1))

    def rhs(j, Y):
        out = np.empty_like(Y)
        out[:, 0], out[:, 1] = Y[:, 1], Y[:, 2]
        out[:, 2] = (-1j * lams - dq[j] / 2 - 1j * p[j])[:, None] * Y[:, 0] - q1[j] * Y[:, 1]
        return out
    h = 2 * T / n
    for j in range(0, n, 2):
        k1 = rhs(j, Y)
        k2 = rhs(j + 1, Y + h / 2 * k1)
        k3 = rhs(j + 1, Y + h / 2 * k2)
        k4 = rhs(j + 2, Y + h * k3)
        Y = Y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return Y


def main():
    ends = (-6, -2, -1, 1.2, 2, 5)
    guess = next(v for v in START if abs(v[7] + 0.0096404) < 1e-5)
    K = Curve(ends, guess)
    report('1 real normalization: n and its positivity', K.re_err < 1e-9 and K.positive(),
           f'a = {K.a:.6f}, b = {K.b:.6f}, periods {np.round(K.per, 6)}')
    dP = np.zeros((2, 6))
    for i in range(6):
        d = np.zeros(6)
        d[i] = 1e-4
        dP[:, i] = (Curve(K.ends + d, K.v).per - Curve(K.ends - d, K.v).per) / 2e-4
    sv = [np.linalg.svd(dP[:, list(t)], compute_uv=False)[1] for t in itertools.combinations(range(6), 3)]
    report('2 rank two for any three moving end points', min(sv) > 1e-4, f'smallest singular value {min(sv):.2e}')
    # 3. prescribed period: winding numbers (1, 1) and T = 3, by the least change of the six end points
    T, N = 3.0, np.array([1, 1])
    target = np.sign(K.per) * 2 * np.pi * N / T
    cur, e = K, K.ends.copy()
    for _ in range(40):
        J = np.zeros((2, 6))
        for i in range(6):
            d = np.zeros(6)
            d[i] = 1e-5
            J[:, i] = (Curve(e + d, cur.v).per - Curve(e - d, cur.v).per) / 2e-5
        step = np.linalg.pinv(J) @ (target - cur.per)
        e = e + step * min(1, 0.1 / np.max(abs(step)))
        cur = Curve(e, cur.v)
        if np.max(abs(target - cur.per)) < 1e-13:
            break
    report('3 end points for the prescribed period',
           np.max(abs(target - cur.per)) < 1e-11 and np.all(np.diff(e) > 0) and cur.positive(),
           f'T = {T}, winding numbers {N}, end points {np.round(e, 6)}')
    z, rem = cur.zeros()
    up = [t for t in z if t[0].imag > 0]
    ok = rem < 1e-6 * max(abs(cur.B)) and len(up) == 2
    n = 6000
    s = max(abs(e))
    lams = np.concatenate([np.linspace(e[0] - 3, e[-1] + 3, 180)]
                          + [np.array([t - 0.004 * s, t + 0.004 * s]) for t in e])
    inside = np.array([any(e[2 * i] < t < e[2 * i + 1] for i in range(3)) for t in lams])
    for sg in itertools.product((0, 1), repeat=2):
        D = [t if g == 0 else (np.conj(t[0]), np.conj(t[1])) for t, g in zip(up, sg)]
        q1, p, same = cur.flow(D, T, n)
        im = max(np.max(abs(q1.imag)), np.max(abs(p.imag)))
        q1, p = q1.real, p.real
        close = max(abs(q1[-1] - q1[0]), abs(p[-1] - p[0]))
        lg = np.sort(abs(np.log(abs(np.linalg.eigvals(monodromy(q1, p, T, lams))))), axis=1)
        good = im < 1e-7 and same < 1e-7 and close < 1e-7 and lg[inside].max() < 1e-6 and lg[~inside][:, 1].min() > 1e-3
        ok &= good
        print(f'   splitting {sg}: imaginary parts {im:.0e}, divisor after T {same:.0e}, q_1 in [{q1.min():.3f}, {q1.max():.3f}], '
              f'p in [{p.min():.3f}, {p.max():.3f}], |log|rho|| inside <= {lg[inside].max():.0e}, outside >= {lg[~inside][:, 1].min():.1e}')
    report('4-5 real T-periodic coefficients, multiplicity three exactly on the prescribed intervals', bool(ok))
    print('ALL PASS' if not FAIL else 'FAILED: ' + ', '.join(FAIL))
    return bool(FAIL)


if __name__ == '__main__':
    sys.exit(main())

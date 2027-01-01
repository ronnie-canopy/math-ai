"""Independent check of Section 1 of notes/weyl-capacity.md (#139): an atom at zero on the background q = -a^2.

Claude, 25 December 2026, written without check_weyl_capacity.py. Background H0 = i d^3 - i a^2 d, dispersion
P(k) = k^3 + a^2 k. For real E with real root r of P, the seed momentum is k = -r/2 + i sqrt(a^2 + 3r^2/4)
(k = ia at E = 0). Rows g_E = sqrt(c) gamma e^{ikx}, gamma = -1/P'(k); T = I + int_x^inf g*g (closed form),
K = T^-1, b = gK, A = b g*, B = g'K g*, q = -a^2 - 3A', p = -3(Im B)'. Here A' = 2 Re B + A^2 and
(Im B)' = Im g''Kg* + A Im B, from K' = K g*g K. Atoms E = 0, 0.8, -1.3, masses 0.5, 0.9, 0.6, a = 0.7.
For f = exp(-x^2), X = int_x^inf g* f (erfc), Vf = f - bX. Tests:
 (a) H b_j = E_j b_j, including E = 0 (numerical derivatives at 40 digits);
 (b) H Vf = V(H0 f) with H0 f = i f''' - i a^2 f' (intertwining with the changed concomitant);
 (c) J*J = I, ||Vf|| = ||f||, J*Vf = 0 by quadrature;
 (d) q + a^2 = 6 b diag(Im k) b*, p = 6 b diag(Re k Im k) b*, sum 2 Im k_j |b_j|^2/|k_j|^2 <= 1, |k|^2 <= 4 (Im k)^2/3;
 (e) for the even list E = 0, 0.9, -0.9 with equal side masses, p = 0.
Finite atomic measures only: the strong left limit and the half-line estimates of Sections 2-3 are not tested.
"""

import mpmath as mp

mp.mp.dps = 40
A_BG = mp.mpf("0.7")


def seed_k(E, a=A_BG):
    r = mp.findroot(lambda t: t**3 + a * a * t - E, mp.sign(E) * mp.cbrt(abs(E)))
    assert abs(mp.im(r)) == 0
    r = mp.re(r)
    return -r / 2 + 1j * mp.sqrt(a * a + 3 * r * r / 4)


class Model:
    def __init__(self, energies, masses, a=A_BG):
        self.E = [mp.mpf(e) for e in energies]
        self.a = a
        self.k = [seed_k(e, a) for e in self.E]
        self.amp = [mp.sqrt(mp.mpf(c)) * (-1 / (3 * k * k + a * a)) for c, k in zip(masses, self.k, strict=True)]
        self.n = len(self.E)

    def g(self, x, d=0):
        return mp.matrix([[self.amp[j] * (1j * self.k[j]) ** d * mp.exp(1j * self.k[j] * x) for j in range(self.n)]])

    def K(self, x):
        T = mp.eye(self.n)
        for i in range(self.n):
            for j in range(self.n):
                kap = self.k[j] - mp.conj(self.k[i])
                T[i, j] += mp.conj(self.amp[i]) * self.amp[j] * 1j * mp.exp(1j * kap * x) / kap
        return T**-1

    def b(self, x):
        return self.g(x) * self.K(x)

    def coeffs(self, x):
        K = self.K(x)
        g, g1, g2 = self.g(x), self.g(x, 1), self.g(x, 2)
        A = mp.re((g * K * g.H)[0, 0])
        B = (g1 * K * g.H)[0, 0]
        C2 = (g2 * K * g.H)[0, 0]
        D11 = mp.re((g1 * K * g1.H)[0, 0])
        A1 = 2 * mp.re(B) + A * A
        q = -self.a**2 - 3 * A1
        p = -3 * (mp.im(C2) + A * mp.im(B))
        q1 = -3 * (2 * mp.re(C2) + 2 * A * mp.re(B) + 2 * D11 + 2 * A * A1)
        return q, q1, p

    def H(self, fun, x):
        q, q1, p = self.coeffs(x)
        d = [mp.diff(fun, x, n) for n in range(4)]
        return 1j * d[3] + 1j * q * d[1] + 0.5j * q1 * d[0] - p * d[0]


def f(x):
    return mp.exp(-x * x)


def h0f(x):
    return 1j * (-8 * x**3 + 12 * x) * mp.exp(-x * x) - 1j * A_BG**2 * (-2 * x) * mp.exp(-x * x)


def main():
    ok = True
    m = Model(["0", "0.8", "-1.3"], ["0.5", "0.9", "0.6"])
    print("k =", [mp.nstr(k, 8) for k in m.k])
    pts = [mp.mpf(v) for v in ("-2.3", "-0.4", "0.9", "2.1")]
    err_a = max(abs(m.H(lambda t, j=j: m.b(t)[0, j], x) - m.E[j] * m.b(x)[0, j]) for j in range(m.n) for x in pts)
    print(f"(a) max |H b_j - E_j b_j| = {mp.nstr(err_a, 3)}")
    ok &= err_a < mp.mpf(10) ** -15

    def Xf(j, x):
        bb = mp.conj(m.k[j])
        return mp.conj(m.amp[j]) * mp.exp(-bb * bb / 4) * mp.sqrt(mp.pi) / 2 * mp.erfc(x + 1j * bb / 2)

    def Xh(j, x):
        return mp.quad(lambda y: mp.conj(m.g(y)[0, j]) * h0f(y), [x, x + 4, mp.inf])

    def V(fun, Xfun):
        return lambda x: fun(x) - (m.b(x) * mp.matrix([[Xfun(j, x)] for j in range(m.n)]))[0, 0]

    Vf, Vh = V(f, Xf), V(h0f, Xh)
    err_b = max(abs(m.H(Vf, x) - Vh(x)) for x in pts)
    print(f"(b) max |H Vf - V(H0 f)| = {mp.nstr(err_b, 3)} (scale {mp.nstr(max(abs(Vh(x)) for x in pts), 3)})")
    ok &= err_b < mp.mpf(10) ** -12

    worst_q = worst_p = mass_max = mp.mpf(0)
    for x in [mp.mpf(v) for v in ("-6", "-2.3", "-0.4", "0.9", "2.1", "6")]:
        q, _, p = m.coeffs(x)
        bx = m.b(x)
        sq = 6 * sum(mp.im(m.k[j]) * abs(bx[0, j]) ** 2 for j in range(m.n))
        sp = 6 * sum(mp.re(m.k[j]) * mp.im(m.k[j]) * abs(bx[0, j]) ** 2 for j in range(m.n))
        worst_q = max(worst_q, abs(q + m.a**2 - sq))
        worst_p = max(worst_p, abs(p - sp))
        mass_max = max(mass_max, sum(2 * mp.im(m.k[j]) * abs(bx[0, j]) ** 2 / abs(m.k[j]) ** 2 for j in range(m.n)))
    ratio = max(abs(k) ** 2 / mp.im(k) ** 2 for k in m.k)
    print(f"(d) |q+a^2-6bvb*| = {mp.nstr(worst_q, 3)}, |p-6b(uv)b*| = {mp.nstr(worst_p, 3)}, "
          f"max mass sum = {mp.nstr(mass_max, 6)}, max |k|^2/v^2 = {mp.nstr(ratio, 6)}")
    ok &= worst_q < 1e-25 and worst_p < 1e-25 and mass_max <= 1 and ratio <= mp.mpf(4) / 3

    mp.mp.dps = 60  # T grows like e^{2 v |x|}; integrands below 1e-15 beyond |x| = 40
    br = [-40, -8, -3, 0, 3, 8, 40]
    JJ = mp.matrix(m.n, m.n)
    for i in range(m.n):
        for j in range(m.n):
            JJ[i, j] = mp.quad(lambda x, i=i, j=j: mp.conj(m.b(x)[0, i]) * m.b(x)[0, j], br)
    e_jj = mp.mnorm(JJ - mp.eye(m.n), 1)
    nv = mp.quad(lambda x: abs(Vf(x)) ** 2, br)
    nf = mp.quad(lambda x: f(x) ** 2, br)
    jv = max(abs(mp.quad(lambda x, j=j: mp.conj(m.b(x)[0, j]) * Vf(x), br)) for j in range(m.n))
    print(f"(c) ||J*J - I|| = {mp.nstr(e_jj, 3)}, ||Vf||^2 - ||f||^2 = {mp.nstr(nv - nf, 3)}, max |J*Vf| = {mp.nstr(jv, 3)}")
    ok &= e_jj < 1e-10 and abs(nv - nf) < 1e-10 and jv < 1e-10
    mp.mp.dps = 40

    ev = Model(["0", "0.9", "-0.9"], ["0.5", "0.7", "0.7"])
    pmax = max(abs(ev.coeffs(mp.mpf(x))[2]) for x in ("-3", "-0.7", "0.3", "1.8"))
    print(f"(e) even list: max |p| = {mp.nstr(pmax, 3)}")
    ok &= pmax < 1e-30
    print("ALL PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)

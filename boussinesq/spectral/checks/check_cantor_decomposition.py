"""Independent check of the whole-line decomposition of notes/weyl-cantor.md (#138, Section 1).

Claude, 25 December 2026, written without check_weyl_cantor.py. Finite atomic measure with atoms
E = 1.0, 1.4, -0.9 (both signs) and masses 0.7, 0.4, 1.1. Rows g_E = sqrt(c) (-e^{ikx}/(3k^2)) with
the root Im k > 0, T = I + int_x^inf g*g (closed form), K = T^-1, a = gK, A = a g*, B = g'K g*,
q = -3A' = -3(2 Re B + A^2), p = -3(Im g''Kg* + A Im B) (identities from K' = K g*g K).
For f = exp(-x^2), X = int_x^inf g* f (closed form via erfc), Vf = f - aX, J xi = a xi. Tests:
 (a) H_g a_j = E_j a_j at sample points (numerical x-derivatives at 40 digits);
 (b) H_g(Vf) = V(i f''') at sample points (the intertwining identity of Section 1);
 (c) J*J = I, ||Vf|| = ||f||, J*Vf = 0 by quadrature on the line.
For a finite measure K -> 0 at -inf trivially; the infinite-dimensional strong limit is the
Cauchy-transform argument of Section 1, which this check does not test.
"""

import mpmath as mp

mp.mp.dps = 40
EN = [mp.mpf(1), mp.mpf("1.4"), mp.mpf("-0.9")]
MASS = [mp.mpf("0.7"), mp.mpf("0.4"), mp.mpf("1.1")]


def upper_root(E):
    rts = [mp.cbrt(abs(E)) * mp.sign(E) * mp.exp(2j * mp.pi * j / 3) for j in range(3)]
    return max(rts, key=lambda k: mp.im(k))


K3 = [upper_root(E) for E in EN]
AMP = [mp.sqrt(c) * (-1 / (3 * k * k)) for c, k in zip(MASS, K3, strict=True)]
N = len(EN)


def g_row(x, n=0):
    return mp.matrix([[AMP[j] * (1j * K3[j]) ** n * mp.exp(1j * K3[j] * x) for j in range(N)]])


def Kmat(x):
    T = mp.eye(N)
    for i in range(N):
        for j in range(N):
            kap = K3[j] - mp.conj(K3[i])
            T[i, j] += mp.conj(AMP[i]) * AMP[j] * 1j * mp.exp(1j * kap * x) / kap
    return T**-1


def a_row(x):
    return g_row(x) * Kmat(x)


def coeffs(x):
    K = Kmat(x)
    g, g1, g2 = g_row(x), g_row(x, 1), g_row(x, 2)
    A = mp.re((g * K * g.H)[0, 0])
    B = (g1 * K * g.H)[0, 0]
    C2 = (g2 * K * g.H)[0, 0]
    D11 = mp.re((g1 * K * g1.H)[0, 0])
    A1 = 2 * mp.re(B) + A * A
    q = -3 * A1
    p = -3 * (mp.im(C2) + A * mp.im(B))
    q1 = -3 * (2 * mp.re(C2) + 2 * A * mp.re(B) + 2 * D11 + 2 * A * A1)
    return q, q1, p


def H(fun, x):
    q, q1, p = coeffs(x)
    d = [mp.diff(fun, x, n) for n in range(4)]
    return 1j * d[3] + 1j * q * d[1] + 0.5j * q1 * d[0] - p * d[0]


def f(x):
    return mp.exp(-x * x)


def f3(x):
    return (-8 * x**3 + 12 * x) * mp.exp(-x * x)


def X_of(x, fun_closed):
    return mp.matrix([[fun_closed(j, x)] for j in range(N)])


def Xf(j, x):
    b = mp.conj(K3[j])  # int_x^inf conj(g_j) e^{-y^2} dy, conj(g_j) = conj(AMP_j) e^{-i b y}
    return mp.conj(AMP[j]) * mp.exp(-b * b / 4) * mp.sqrt(mp.pi) / 2 * mp.erfc(x + 1j * b / 2)


def Xf3(j, x):
    return mp.quad(lambda y: mp.conj(g_row(y)[0, j]) * 1j * f3(y), [x, x + 4, mp.inf])


def V(fun, Xfun):
    return lambda x: fun(x) - (a_row(x) * X_of(x, Xfun))[0, 0]


def main():
    ok = True
    pts = [mp.mpf(v) for v in ("-2.3", "-0.4", "0.9", "2.1")]
    err_a = max(abs(H(lambda t, j=j: a_row(t)[0, j], x) - EN[j] * a_row(x)[0, j]) for j in range(N) for x in pts)
    print(f"(a) max |H_g a_j - E_j a_j| = {mp.nstr(err_a, 3)}")
    ok &= err_a < mp.mpf(10) ** -15
    Vf = V(f, Xf)
    Vif3 = V(lambda t: 1j * f3(t), Xf3)
    err_b = max(abs(H(Vf, x) - Vif3(x)) for x in pts)
    scale = max(abs(Vif3(x)) for x in pts)
    print(f"(b) max |H_g Vf - V(i f''')| = {mp.nstr(err_b, 3)} (scale {mp.nstr(scale, 3)})")
    ok &= err_b < mp.mpf(10) ** -12
    mp.mp.dps = 60  # T grows like e^{2 v |x|}; integrands below 1e-15 beyond |x| = 40
    br = [-40, -8, -3, 0, 3, 8, 40]
    JJ = mp.matrix(N, N)
    for i in range(N):
        for j in range(N):
            JJ[i, j] = mp.quad(lambda x, i=i, j=j: mp.conj(a_row(x)[0, i]) * a_row(x)[0, j], br)
    e_jj = mp.mnorm(JJ - mp.eye(N), 1)
    nv = mp.quad(lambda x: abs(Vf(x)) ** 2, br)
    nf = mp.quad(lambda x: f(x) ** 2, br)
    jv = max(abs(mp.quad(lambda x, j=j: mp.conj(a_row(x)[0, j]) * Vf(x), br)) for j in range(N))
    print(f"(c) ||J*J - I|| = {mp.nstr(e_jj, 3)}, ||Vf||^2 - ||f||^2 = {mp.nstr(nv - nf, 3)}, max |J*Vf| = {mp.nstr(jv, 3)}")
    ok &= e_jj < 1e-10 and abs(nv - nf) < 1e-10 and jv < 1e-10
    print("ALL PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)

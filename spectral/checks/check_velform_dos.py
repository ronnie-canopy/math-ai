"""III.4.6 (cor:velformdos). Density of states under a nonnegative velocity form.

Tests:
1. Exact (sympy, jets): with w > 0, a = w'/w, g = -3w''/w - q_1, Y = |u|^2,
   Du = u' - a u and F = Y' - 3aY, the identity F' = B + 3|Du|^2 + gY.
   This uses only Y'' = 3|u'|^2 - q_1 Y + B. In the variable s with ds = dx/w^3,
   (Y/w^3)_s = F and (Y/w^3)_ss = w^3 F'. So Y/w^3 is convex in s when
   B >= 0 and g >= 0 (the gauge of the status note).
2. Periodic example with q_1 = -1/2 + 2 cos(2 pi x) (positive where cos > 1/4) and
   p = 0.7 sin(2 pi x) + 0.3 cos(4 pi x). The lowest periodic eigenvalue m_* of
   -3d^2 - q_1 comes from a Fourier truncation, and m_* > 0 is asserted.
   A periodic family is ergodic under translation. Its density of states is the
   x-average of D_x, computed as Im G_H(x,x,t+i eps)/pi by lax3.green_monodromy.
   Asserted: |G_H(x,x,E+ih)| <= 3 h^(-2/3) at every node; nu(I_h(E)) <= 6 h^(1/3);
   h^(-1/3) nu(I_h(E)) decreases as h decreases (the little-oh estimate); the Floquet
   exponent is positive at every tested real energy.
3. The free case gives |G_0| = |lambda|^(-2/3)/3 <= h^(-2/3)/3, and the constant 3 of
   Theorem I.5.4 is not sharp there.

This finite test cannot exclude singular spectrum, and it says nothing about the
open extension of III.2.12-2.15.
"""

import time

import lax3
import numpy as np
import sympy as sp

TWO_PI = 2 * np.pi
POT = (lambda x: -0.5 + 2 * np.cos(TWO_PI * x),
       lambda x: -2 * TWO_PI * np.sin(TWO_PI * x),
       lambda x: 0.7 * np.sin(TWO_PI * x) + 0.3 * np.cos(2 * TWO_PI * x),
       lambda x: 0.7 * TWO_PI * np.cos(TWO_PI * x) - 0.6 * TWO_PI * np.sin(2 * TWO_PI * x))


def gauge_identity():
    q1 = sp.symbols('q1', real=True)
    u0, u1, u2 = sp.symbols('u0 u1 u2')
    c0, c1, c2 = sp.conjugate(u0), sp.conjugate(u1), sp.conjugate(u2)
    w, w1, w2 = sp.symbols('w w1 w2', positive=True)
    big_b = u2 * c0 - u1 * c1 + u0 * c2 + q1 * u0 * c0
    y = u0 * c0
    y1 = u1 * c0 + u0 * c1
    y2 = 3 * u1 * c1 - q1 * y + big_b  # the convexity identity
    a = w1 / w
    ap = w2 / w - a**2
    g = -3 * w2 / w - q1
    f = y1 - 3 * a * y
    f1 = y2 - 3 * ap * y - 3 * a * y1
    du = u1 - a * u0
    assert sp.expand(f1 - (big_b + 3 * du * sp.conjugate(du) + g * y)) == 0
    # s-derivatives: d/ds = w^3 d/dx
    ratio1 = y1 / w**3 - 3 * y * w1 / w**4
    assert sp.simplify(w**3 * ratio1 - f) == 0
    print('gauge identity F\' = B + 3|Du|^2 + gY and (Y/w^3)_s = F: exact')


def m_star(nmodes=40):
    k = np.arange(-nmodes, nmodes + 1)
    mat = np.diag(3 * (TWO_PI * k) ** 2 + 0.5).astype(float)
    for i in range(len(k) - 1):  # -q_1 contributes -2 cos = -(e + e^-1)
        mat[i, i + 1] = mat[i + 1, i] = -1.0
    return float(np.linalg.eigvalsh(mat)[0])


def free():
    worst = 0.0
    for h in (1e-6, 1e-3, 1.0):
        for e in (-2.0, 0.0, 0.5):
            g = lax3.g0(e + 1j * h)
            worst = max(worst, abs(g) * h ** (2 / 3))
    assert worst <= 1 / 3 + 1e-12
    print(f'free: max h^(2/3)|G_0| = {worst:.6f} <= 1/3')


def periodic():
    ms = m_star()
    assert ms > 0.4, ms
    print(f'm_* = {ms:.6f} > 0 while max q_1 = 1.5')
    xs, xw = np.polynomial.legendre.leggauss(8)
    xs, xw = (xs + 1) / 2, xw / 2
    worst = 0.0
    for e in (-1.0, 0.0, 0.7):
        ratios = []
        for h in (0.3, 0.03, 0.003):
            gs = [lax3.green_monodromy(e + 1j * h, x, POT) for x in xs]
            worst = max(worst, max(abs(g) for g in gs) * h ** (2 / 3))
            ts, tw = np.polynomial.legendre.leggauss(24)
            mass = 0.0
            for t, wt in zip(ts, tw):
                dens = sum(wx * lax3.green_monodromy(e + h * t + 1e-7j, x, POT).imag
                           for x, wx in zip(xs, xw)) / np.pi
                assert dens > 0
                mass += wt * h * dens
            ratios.append(mass / h ** (1 / 3))
            assert mass <= 6 * h ** (1 / 3)
        assert ratios[0] > ratios[1] > ratios[2], ratios
        ev = lax3.floquet(e, 0.0, POT)[0]
        gamma = np.log(abs(ev[0]))
        assert gamma > 1e-3, gamma
        print(f'E = {e:+.1f}: nu(I_h)/h^(1/3) = ' + ', '.join(f'{r:.4f}' for r in ratios)
              + f' (h = 0.3, 0.03, 0.003); Floquet exponent {gamma:.4f}')
    assert worst <= 3
    print(f'max h^(2/3)|G_H| over nodes = {worst:.4f} <= 3')


def main():
    t0 = time.time()
    gauge_identity()
    free()
    periodic()
    print(f'ALL PASS ({time.time() - t0:.1f} s)')


if __name__ == '__main__':
    main()

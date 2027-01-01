"""Cnoidal waves of KdV are dispersively spectrally stable (notes/cnoidal-dispersion.md, issue 372).

U_t + U U_x + U_xxx = 0, U = c_0 - 12 W, W(x) = wp(x + i t/2), periods 1 and i t. L g = -(g'' - 12 W g)'.
A. Symbolic: with psi'/psi = (W' - wp'(u))/(2 (W - wp(u))), f = psi^2, one has L f' = -4 wp'(u) f'.
B. Fourier matrices of L against lambda = -4 wp'(u), i xi = 2 (c u - zeta(u)), on both real curves.
C. An independent proof by elliptic integrals of the inequalities (the note uses the variance of W,
   check_cnoidal_variance.py). The inequalities 12 c^2 < g_2 and V(e_3) < V(e_2) < 0 < V(e_1), V(y) = (3 y^2 - g_2/4)/(y
   + c), exactly in terms of m = k^2 and R = E/K on the region sqrt(1 - m) < R < 1 - m/2, and with intervals of m by
   python-flint.
D. From Fourier matrices only: the eigenvalues are imaginary, distinct for xi not 0,
   and one second difference changes sign exactly at the eigenvalue zero.
E. Control: the same discriminant test fails for a constant c outside the proved range."""
import flint
import mpmath as mp
import numpy as np
import sympy as sp
from check_contact_genus import lattice, wp_jet


def symbolic():
    w, w1, e, e1, g2 = sp.symbols('w w1 e e1 g2')
    # derivative in x of an expression in W, W' times f, with f' = 2 phi f
    phi = (w1-e1)/(2*(w-e))

    def dx(a):
        return sp.diff(a, w)*w1+sp.diff(a, w1)*(6*w**2-g2/2)+2*phi*a
    f1 = 2*phi
    f3 = dx(dx(f1))
    res = sp.together(-(f3-12*w*f1)+4*e1)  # L f' + 4 wp'(u) f' = d/dx of this times f
    num = sp.expand(sp.numer(res))
    g3 = 4*w**3-g2*w-w1**2
    num = sp.expand(num)
    # wp'(u)^2 = 4 e^3 - g2 e - g3 with g3 from W
    rel = e1**2-(4*e**3-g2*e-g3)
    assert sp.rem(sp.Poly(num, e1), sp.Poly(rel, e1)).as_expr().expand() == 0
    print('A. L f\' = -4 wp\'(u) f\' holds identically')


def inequalities():
    m, r, s = sp.symbols('m R s')
    # e_1 - e_3 = 1, e_2 - e_3 = m, -c - e_3 = 1 - R
    e3 = -(1+m)/3
    e1, e2, c = e3+1, e3+m, -e3-1+r
    g2 = -4*(e1*e2+e1*e3+e2*e3)
    gap = sp.factor(sp.expand(g2-12*c**2))
    # concave in R, so it is enough to look at the two ends of the range of R
    assert sp.diff(gap, r, 2) == -24
    left = sp.factor(sp.expand(gap.subs({m: 1-s**2, r: s}, simultaneous=True)))
    right = sp.factor(sp.expand(gap.subs(r, 1-m/2)))
    print(f"C. g_2 - 12 c^2 at R = k': {left}; at R = 1 - m/2: {right}")
    for x in np.linspace(.01, .99, 99):
        assert left.subs(s, x) > 0 and right.subs(m, x) > 0
    order = sp.expand((r-1+m)-(1-m)*(1-r))
    assert sp.expand(order.subs({m: 1-s**2, r: s}, simultaneous=True)-s*(1-s)**2) == 0 and sp.diff(order, r) == 2-m
    flint.ctx.prec = 80
    for j in range(2, 4000):
        x = flint.arb(mp.nstr(mp.mpf(j)/4001, 20), 1/8000)
        ell = flint.acb(x).elliptic_e().real/flint.acb(x).elliptic_k().real
        lo, hi = (1-x).sqrt(), 1-x/2
        if not (ell-lo > 0 and hi-ell > 0):
            mid = flint.arb(mp.nstr(mp.mpf(j)/4001, 20))
            ell = flint.acb(mid).elliptic_e().real/flint.acb(mid).elliptic_k().real
            assert ell-(1-mid).sqrt() > 0 and 1-mid/2-ell > 0
    print("   k' < E/K < 1 - m/2 at 3998 values of m (by Jensen and Chebyshev)")
    assert gap.subs({m: sp.Rational(1, 2), r: sp.Rational(1, 5)}) < 0
    print('E. control: the discriminant has the other sign at m = 1/2, R = 1/5')


def matrix(t, size):
    x = np.arange(256)/256
    w = np.array([float(mp.re(wp_jet(mp.mpf(v)+.5j*mp.mpf(t), mp.mpf(t))[0])) for v in x])
    hat, n = np.fft.fft(w)/256, np.arange(-size, size+1)
    diff = n[:, None]-n[None, :]
    toep = np.where(abs(diff) < 128, hat[diff % 256], 0)

    def mat(xi):
        d = 1j*(xi+2*np.pi*n)
        return -np.diag(d**3)+12*d[:, None]*toep
    return mat


def fourier():
    for t, size in ((.35, 40), (.8, 26), (1.6, 22)):
        mat, tm = matrix(t, size), mp.mpf(t)
        c = lattice(tm)[2]
        worst = 0
        for x in (0, mp.mpf(1)/2):
            for part in ('.2', '.37', '.61'):
                u = x+1j*tm*mp.mpf(part)
                lam = complex(-4*wp_jet(u, tm)[1])
                # zeta(u) = 1/u - int_0^u (wp - 1/w^2) dw along the segment
                zeta = 1/u-u*mp.quad(lambda v, u=u, tm=tm: wp_jet(v*u, tm)[0]-1/(v*u)**2, [mp.mpf(10)**-9, 1])
                xi = complex(-2j*(c*u-zeta))
                assert abs(xi.imag) < 1e-6
                worst = max(worst, min(abs(np.linalg.eigvals(mat(xi.real))-lam))/(1+abs(lam)))
        assert worst < 1e-6
        # D: seven central eigenvalues as functions of xi in (0, 2 pi)
        grid = np.linspace(0, 2*np.pi, 241)[1:-1]
        ev = np.array([np.linalg.eigvals(mat(v)) for v in grid])
        keep = [v[np.argsort(abs(v.imag))[:15]] for v in ev]
        real = max(abs(v.real).max() for v in keep)
        im = np.array([np.sort(v.imag) for v in ev])
        mid = np.array([np.searchsorted(v, 0) for v in im])
        assert real < 1e-5 and np.all(mid == mid[0])
        cols = im[:, mid[0]-4:mid[0]+4]
        gap = np.diff(cols, axis=1).min()
        second = np.diff(cols, 2, axis=0)
        signs = [set(np.sign(second[:, j])) for j in range(8)]
        assert gap > 0 and all(len(v) == 1 for v in signs)
        assert abs(cols).min() > 0
        print(f'B, D. t = {t}: distance to the Fourier spectrum {worst:.1e}; real parts {real:.0e}; for 0 < xi < 2 pi the eight branches '
              f'nearest zero are distinct, not zero, and have second differences of one sign')


if __name__ == '__main__':
    symbolic()
    inequalities()
    fourier()
    print('PASS')

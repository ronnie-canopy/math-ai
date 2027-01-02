"""A periodic pair of genus four with contact of order five (notes/genus-four-contact.md, issue 373).

H = D^3 - (q D + D q)/2, p = 0, q = c + eps cos x + sum_{n >= 3} 2 h_n cos(n x), period 2 pi.
The h_n close the double points of index n >= 3.
A. Exact: the three modes -1, 0, 1 at k = eps kappa give E = 2k + eps^3 F(kappa) + ...,
   F = const kappa - (11 + 144 s) kappa^3 - 216 kappa^5, where 1 - c = (s + 3/32) eps^2.
   The cubic term vanishes at 1 - c = 5 eps^2/288, the value of Dispersion, Theorem 2.2.
B. Newton's method for h_3, ..., h_7: at each double point the 2 x 2 Schur complement vanishes completely (four
   equations, three unknowns k, E, h_n by symmetry). h_n = O(eps^n).
C. For these q the constant c with E'''(0) = 0, and E^(5)(0) eps^2 -> -216 * 120.
D. Discriminant of the monodromy: winding number 8 near E = 0 with distinct zeros,
2 at each closed double point with a double zero.
E. The two-pole pairs of genus two (II.4.6): number of inflections on a grid,
all of contact three (numerical, no theorem)."""
from concurrent.futures import ProcessPoolExecutor
from itertools import pairwise

import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 34


def limit():
    k, e, d, x = sp.symbols('kappa epsilon s x')
    kk, c = e*k, 1-(d+sp.Rational(3, 32))*e**2
    modes = [-2, -1, 0, 1, 2]
    m = sp.zeros(5)
    for i, a in enumerate(modes):
        m[i, i] = (kk+a)**3-c*(kk+a)
        if i < 4:
            m[i, i+1] = m[i+1, i] = -e/2*(kk+a+sp.Rational(1, 2))
    const = sp.Symbol('A')
    f = const*k-(11+144*d)*k**3-216*k**5
    det = sp.expand((m-(2*kk+e**3*x)*sp.eye(5)).det(method='berkowitz'))
    low = min(sp.Poly(det, e).monoms())[0]
    lead = sp.expand(sp.Poly(det, e).coeff_monomial(e**low))
    res = sp.expand(sp.solve(lead, x)[0]-f)
    assert sp.Poly(res, k).degree() == 1 and sp.solve(11+144*d, d) == [-sp.Rational(11, 144)]
    assert sp.Rational(3, 32)-sp.Rational(11, 144) == sp.Rational(5, 288)
    print('A. limit F(kappa) =', sp.collect(sp.expand(f-const*k), k), '+ const kappa')


SIZE = 10


def matrix(k, c, eps, h):
    n = 2*SIZE+1
    a = mp.matrix(n, n)
    co = {1: eps/2, **h}
    for i in range(n):
        ki = k+i-SIZE
        a[i, i] = ki**3-c*ki
        for j, v in co.items():
            if i+j < n:
                a[i, i+j] = a[i+j, i] = -v*(ki+mp.mpf(j)/2)
    return a


def schur(k, en, c, eps, h, n):
    """2 x 2 block of modes n0 and n0 + n, centred, after elimination of the others."""
    a = matrix(k, c, eps, h)
    one = SIZE-n//2
    idx = [one, one+n]
    rest = [i for i in range(a.rows) if i not in idx]
    d = mp.matrix(len(rest), len(rest))
    b = mp.matrix(len(rest), 2)
    ct = mp.matrix(2, len(rest))
    for i, r in enumerate(rest):
        for j, q in enumerate(rest):
            d[i, j] = a[r, q]-(en if r == q else 0)
        for j, q in enumerate(idx):
            b[i, j], ct[j, i] = a[r, q], a[q, r]
    cols = [mp.lu_solve(d, b[:, j]) for j in range(2)]
    s = mp.matrix(2, 2)
    for j in range(2):
        for i in range(2):
            s[i, j] = sum(ct[i, m]*cols[j][m] for m in range(len(rest)))
    return mp.matrix([[a[idx[0], idx[0]]-en-s[0, 0], a[idx[0], idx[1]]-s[0, 1]],
                                          [a[idx[1], idx[0]]-s[1, 0], a[idx[1], idx[1]]-en-s[1, 1]]])


def close(c, eps, top=7, sweeps=4, start=None):
    h = dict(start or {n: mp.mpf(0) for n in range(3, top+1)})
    pts, worst = {}, 0
    for n in range(3, top+1):
        k = mp.mpc(-mp.mpf(n)/2+n//2, mp.sqrt(3*n*n-12*c)/6)
        k1 = k-n//2
        pts[n] = [k, k1**3-c*k1]
    for sweep in range(sweeps):
        for n in range(3, top+1):
            k, en = pts[n]
            for _ in range(2 if sweep else 4):
                def f(v, n=n):
                    s = schur(v[0], v[1], c, eps, {**h, n: v[2]}, n)
                    return [s[0, 0], s[1, 1], s[0, 1]]
                v0 = [k, en, h[n]]
                f0 = f(v0)
                jac = mp.matrix(3, 3)
                for j in range(3):
                    dv = list(v0)
                    dv[j] += mp.mpf(10)**-14
                    f1 = f(dv)
                    for i in range(3):
                        jac[i, j] = (f1[i]-f0[i])*mp.mpf(10)**14
                st = mp.lu_solve(jac, mp.matrix(f0))
                k, en, h[n] = k-st[0], en-st[1], mp.re(h[n]-st[2])
            pts[n] = [k, en]
    for n in range(3, top+1):
        s = schur(*pts[n], c, eps, h, n)
        worst = max(worst, *(abs(s[i, j]) for i in range(2) for j in range(2)))
    return h, pts, worst


def taylor(c, eps, h):
    """Derivatives 1, 3, 5 at zero of the central band, from values of the odd function E on a small circle."""
    r, m = eps/20, 12
    vals = []
    for j in range(m):
        k = r*mp.expjpi(mp.mpf(2*j)/m)
        a, en = matrix(k, c, eps, h), 2*k
        v = mp.matrix([1 if abs(i-SIZE) == 1 else 0 for i in range(a.rows)])
        for _ in range(5):
            v = mp.lu_solve(a-(en+mp.mpf(10)**-25)*mp.eye(a.rows), v)
            v = v/mp.norm(v)
            en = (v.T*a*v)[0]/(v.T*v)[0]
        vals.append(en)
    return [mp.re(sum(v*mp.expjpi(-mp.mpf(2*j*q)/m) for j, v in enumerate(vals))/m/r**q*mp.factorial(q))
            for q in (1, 3, 5)]


def discriminant(en, c, eps, h):
    """prod (mu_i - mu_j)^2 for the monodromy over a period, by Taylor steps."""
    from scipy.integrate import solve_ivp
    n = np.array([1, *h])
    co = 2*np.array([float(eps)/2, *(float(v) for v in h.values())])

    def rhs(x, y):
        q = float(c)+(co*np.cos(n*x)).sum()
        # jet (u, Du, D^2 u - q u/2): D^3 u - q Du - (Dq) u/2 = E u
        a = np.array([[0, 1, 0], [q/2, 0, 1], [en, q/2, 0]], complex)
        return (1j*a@y.reshape(3, 3)).ravel()
    m = solve_ivp(rhs, (0, 2*np.pi), np.eye(3, dtype=complex).ravel(), method='DOP853', rtol=1e-12,
                  atol=1e-13).y[:, -1].reshape(3, 3)
    a, b = np.trace(m), np.trace(np.linalg.inv(m))
    return a*a*b*b-4*a**3-4*b**3+18*a*b-27


def winding(centre, radius, c, eps, h, m=160):
    v = np.array([discriminant(centre+radius*np.exp(2j*np.pi*j/m), c, eps, h) for j in range(m)])
    ph = np.unwrap(np.angle(np.r_[v, v[:1]]))
    return (ph[-1]-ph[0])/(2*np.pi), v


def tuned(eps):
    """Secant method for the constant c with E'''(0) = 0, all double points of index 3 to 7 closed at each step."""
    eps = mp.mpf(eps)
    c0, c1 = (1-mp.mpf(5)/288*eps**2+j*eps**4 for j in (0, .05))
    h, _, _ = close(c0, eps)
    g0 = taylor(c0, eps, h)[1]
    for _ in range(3):
        h, _, _ = close(c1, eps, start=h, sweeps=2)
        g1 = taylor(c1, eps, h)[1]
        c0, c1, g0 = c1, c1-g1*(c1-c0)/(g1-g0), g1
    h, pts, worst = close(c1, eps, start=h, sweeps=2)
    return eps, c1, h, pts, worst, taylor(c1, eps, h)


def two_poles():
    y, w, k, c, g2, g3 = sp.symbols('y w k c g2 g3')
    t = k-y**2
    cub, dcub = 4*t**3-g2*t-g3, 12*t**2-g2

    def ds(e):
        """d/ds with dy = w ds, dw = y C'(t) ds on w^2 = -C(t)."""
        return sp.diff(e, y)*w+sp.diff(e, w)*y*dcub
    num, den = w*(12*y**2-6*k)+2*y*dcub, w-2*y*(t+c)
    infl = sp.lambdify((y, w, k, c, g2, g3), ds(num)*den-num*ds(den))
    fc = sp.lambdify((y, k, g2, g3), cub)

    def arc_changes(kap, eta, a, b, pts):
        # near the central point terms of size y^10 cancel to y^2, so use 40 digits
        with mp.workdps(40):
            v = [infl(r, sg*mp.sqrt(-fc(r, kap, a, b)), kap, eta, a, b) for r, sg in pts]
        return sum(mp.sign(i) != mp.sign(j) for i, j in pairwise(v))
    n = np.arange(1, 400)
    out = set()
    for tau in (.3, .5, .8, 1., 1.4, 2.):
        q = np.exp(-2*np.pi*tau*n)
        la = q/(1-q)
        eta = np.pi**2/3*(1-24*(n*la).sum())
        a, b = 4*np.pi**4/3*(1+240*(n**3*la).sum()), 8*np.pi**6/27*(1-504*(n**5*la).sum())
        e3, e2, e1 = np.sort(np.roots([4, 0, -a, -b]).real)
        th = (np.arange(4000)+.5)*2*np.pi/4000
        for rel in (.02, .1, .4, 1., 3., 10.):
            kap = e1+rel*(e1-e3)
            tt = (e1+e2)/2+(e1-e2)/2*np.cos(th)
            yy = np.sqrt(kap-tt)
            f = infl(yy, np.sign(np.sin(th))*np.sqrt(np.maximum(-fc(yy, kap, a, b), 0)), kap, eta, a, b)
            oval = int((np.sign(f) != np.sign(np.roll(f, 1))).sum())
            x = [mp.mpf(j)/40+mp.mpf(1)/333 for j in range(-200, 200)]
            r = mp.sqrt(mp.mpf(kap)-mp.mpf(e3)+mp.mpf(10)**-13*abs(kap))
            arc = arc_changes(mp.mpf(kap), eta, a, b, [(r*mp.cosh(v), mp.sign(v)) for v in x])
            kap = e3-rel*(e1-e3)
            r = mp.sqrt(abs(mp.mpf(kap)))
            out.add((oval, arc, arc_changes(mp.mpf(kap), eta, a, b, [(r*mp.sinh(v), 1) for v in x])))
    print('E. two poles, 36 pairs in each case: (inflections on one oval, on one arc in case (a), on one arc in case (b)):', out)
    assert out == {(2, 0, 0)}


def main():
    limit()
    two_poles()
    with ProcessPoolExecutor(2) as pool:
        res = list(pool.map(tuned, ('.2', '.1')))
    for eps, c, h, pts, worst, (e1, e3, e5) in res:
        print(f'B. eps = {mp.nstr(eps, 3)}: largest entry of the five closed blocks {mp.nstr(worst, 2)}; h_n/eps^n =',
              [mp.nstr(h[n]/eps**n, 4) for n in h])
        print(f'C. (1 - c)/eps^2 = {mp.nstr((1-c)/eps**2, 8)} (5/288 = {5/288:.8f}); E\'(0) = {mp.nstr(e1, 6)}, E\'\'\'(0) = {mp.nstr(e3, 2)}, '
              f'E^(5)(0) eps^2 = {mp.nstr(e5*eps**2, 7)}')
        assert worst < 1e-12 and abs(e3) < 1e-6 and abs((1-c)/eps**2-mp.mpf(5)/288) < .1*eps
        assert abs(e5*eps**2+25920) < 25920*20*eps**2
    w0, _ = winding(0, .2, c, eps, h)
    wn = []
    for n in (3, 4):
        en = complex(pts[n][1])
        w, v = winding(en, .05*abs(en), c, eps, h, 48)
        wn.append((round(w, 3), abs(discriminant(en, c, eps, h))/abs(v).min()))
    print(f'D. zeros of the discriminant with |E| < 0.2: {w0:.3f}; at the closed points 3 and 4: number and relative value {wn}')
    assert abs(w0-8) < .01 and all(a == 2 and b < 1e-6 for a, b in wn)
    print('PASS')


if __name__ == '__main__':
    main()

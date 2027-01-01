"""Multiplicity three for two poles and a rhombic lattice, Proposition II.4.6, case (c) (issue 382).

One real zero e of C, kappa < e. G = g2 - 3 kappa^2, delta = -C(kappa) > 0, E = -G (G - 12 kappa^2) - 72 delta kappa.
A. Exact: discriminant of Delta, factorizations at kappa = +-1 with u = (1 + G/3)^(1/2), zeros of Delta for E = 0,
sample points.
B. Random (kappa, g2, g3): number of positive zeros of Delta against the signs of E and G.
C. Monodromy matrices of H u = lambda u for actual pairs, p != 0 and p = 0:
number of unit multipliers on both sides of every endpoint."""
import numpy as np
import sympy as sp
from check_two_pole_bands import DELTA, G2, G3, K, T
from scipy.integrate import solve_ivp

G, D, U = sp.symbols('G delta u')
SHIFT = {G2: G+3*K**2, G3: K**3-G*K+D}
EE = -G*(G-12*K**2)-72*D*K


def exact():
    assert sp.expand((4*K**3-G2*K-G3).subs(SHIFT)+D) == 0
    dl = sp.expand(DELTA.subs(SHIFT, simultaneous=True))
    disc = sp.factor(sp.discriminant(sp.Poly(dl, T)))
    lattice = sp.expand((G2**3-27*G3**2).subs(SHIFT))
    ratio = sp.cancel(disc/(lattice*EE**3))
    assert ratio.is_number and ratio > 0
    # kappa = 1: g2^3 < 27 g3^2 and delta > 0 mean delta > (u - 1)(u + 2)^2 if G > 0. There E < 0
    sub = {G: 3*(U**2-1)}
    for k, f, want in ((1, (U-1)*(U+2)**2, (U-1)*(U+3)**3/8), (-1, (U-2)**2*(U+1), (U+1)*(U-3)**3/8)):
        lat = sp.expand(lattice.subs({K: k}).subs(sub))
        other = {1: -(U+1)*(U-2)**2, -1: -(U-1)*(U+2)**2}[k]
        assert sp.expand(lat+27*(D-f)*(D-other)) == 0
        edge = sp.solve(EE.subs(K, k), D)[0].subs(sub)
        diff = f-edge if k == 1 else edge-f
        assert sp.expand(diff-want) == 0
    # kappa = -1, G < 0: the bound for delta is below both roots of the lattice condition
    low, up, edge = -(U-1)*(U+2)**2, (U+1)*(U-2)**2, (U**2-1)*(U**2-5)/8
    assert sp.expand(low-edge-(1-U)*(U+3)**3/8) == 0
    assert sp.expand(up-low-2*U**3) == 0
    # E = 0, kappa = -1: a double zero at G^2/18 and a simple one at 8 (G - 12)/3, difference (G - 24)^2/18
    edge = sp.expand(dl.subs(K, -1).subs(D, G*(G-12)/72))
    simple = 8*(G-12)/3
    assert sp.expand(edge+1728*(T-G**2/18)**2*(T-simple)) == 0
    assert sp.expand(G**2/18-simple-(G-24)**2/18) == 0
    # kappa = 0
    assert sp.expand(dl.subs({K: 0, G: 0})+1728*T*(T-4*D)**2) == 0
    # sample points of the connected sets
    for k, g, d, num in ((1, 3, 100, 3), (-1, 72, 57, 3), (0, 1, 1, 3), (-1, -4, sp.Rational(1, 2), 2), (1, -1, 1, 2),
                         (0, -1, 1, 2)):
        vals = {K: k, G: g, D: d}
        assert EE.subs(vals) < 0
        assert lattice.subs(vals) < 0
        poly = sp.Poly(dl.subs(vals), T)
        assert poly.count_roots() == 3
        assert poly.count_roots(0) == num
    print('A. identities exact')


def random():
    rng = np.random.default_rng(3)
    dl = sp.lambdify((K, G2, G3), [sp.Poly(DELTA, T).coeff_monomial(T**i) for i in (3, 2, 1, 0)])
    seen = {}
    for _ in range(60000):
        k, g2, g3 = rng.normal(), 3*rng.standard_cauchy(), 2*rng.standard_cauchy()
        c = 4*k**3-g2*k-g3
        if g2**3-27*g3**2 >= 0 or c >= 0:
            continue
        g, e = g2-3*k*k, -(g2-3*k*k)*(g2-15*k*k)+72*c*k
        scale = max(abs(k), abs(g2)**.5, abs(g3)**(1/3))
        r = np.roots(np.array(dl(k, g2, g3), float)/scale**np.array([0, 6, 12, 18]))
        if abs(e) < 1e-3*scale**4 or abs(g) < 1e-3*scale**2 or abs(c) < 1e-3*scale**3:
            continue
        num = sum(abs(z.imag) < 1e-6*abs(z) and z.real > 0 for z in r)
        want = (1 if g > 0 else 0) if e > 0 else (3 if g > 0 else 2)
        assert num == want, (k, g2, g3, r)
        if e > 0:
            assert k < 0
        seen[want] = seen.get(want, 0)+1
    print('B. positive zeros of Delta: number of random triples', dict(sorted(seen.items())))
    assert set(seen) == {0, 1, 2, 3}


def lattice(h):
    ks = np.arange(1, 200)
    q = (-1.)**ks*np.exp(-2*np.pi*h*ks)
    la = q/(1-q)
    return (np.pi**2/3*(1-24*(ks*la).sum()), 4*np.pi**4/3*(1+240*(ks**3*la).sum()),
            8*np.pi**6/27*(1-504*(ks**5*la).sum()))


def wp(x, h, eta, der=0):
    n = np.arange(-40, 41)
    z = np.pi*(np.asarray(x, complex)[..., None]+n*(.5+1j*h))
    if der:
        return (-2*np.pi**3*np.cos(z)/np.sin(z)**3).sum(-1)
    return (np.pi**2/np.sin(z)**2).sum(-1)-eta


def unit(h, kappa, s, energies, zero_p):
    eta, *_ = lattice(h)
    diff = wp(2j*s, h, eta).real-kappa
    if zero_p:
        assert abs(diff) < 1e-10
        b = 0.
    else:
        assert diff > 0
        b = 3*np.sqrt(diff)

    def rhs(x, w):
        u, du = wp(x-1j*s, h, eta), wp(x-1j*s, h, eta, 1)
        q1, dq, q0 = 3*(kappa-2*u.real), -6*du.real, 2j*b*u.imag
        m = np.array([[0, 1, 0], [0, 0, 1], [-1j*lam-dq/2-q0, -q1, 0]])
        return (m@w.reshape(3, 3)).ravel()
    out = []
    for lam in energies:
        sol = solve_ivp(rhs, (0, 1), np.eye(3, dtype=complex).ravel(), method='DOP853', rtol=1e-11, atol=1e-11)
        assert sol.success and sol.t[-1] == 1
        mu = np.linalg.eigvals(sol.y[:, -1].reshape(3, 3))
        out.append(int(np.sum(abs(np.log(abs(mu))) < 1e-5)))
    return out


def pairs():
    dl = sp.lambdify((K, G2, G3), [sp.Poly(DELTA, T).coeff_monomial(T**i) for i in (3, 2, 1, 0)])
    for h, kappa, want in ((1., 6., 2), (1., 3., 3), (1., -2., 1), (1., -6., 0), (.5, -1., 2),
                           (.5629562922385735, -16.884424529467794, 0)):
        eta, g2, g3 = lattice(h)
        e = max(z.real for z in np.roots([4, 0, -g2, -g3]) if abs(z.imag) < 1e-6)
        assert kappa < e and g2**3 < 27*g3**2
        ends = sorted(np.sqrt(z.real) for z in np.roots(dl(kappa, g2, g3)) if abs(z.imag) < 1e-6*abs(z) and z.real > 0)
        assert len(ends) == want, (h, kappa, ends)
        # p = 0 at wp(2 i s) = kappa, and one value of s beyond
        lo, hi = 1e-2, h/2
        for _ in range(60):
            mid = (lo+hi)/2
            lo, hi = (mid, hi) if wp(2j*mid, h, eta).real < kappa else (lo, mid)
        en = [.37] if not ends else sorted({x*t for x in ends for t in (.99, 1.01)})
        exp = [3 if np.polyval(np.array(dl(kappa, g2, g3), float), x*x) > 0 else 1 for x in en]
        for s, zero_p in ((hi, True), ((hi+h/2)/2, False)):
            assert unit(h, kappa, s, en, zero_p) == exp
            assert unit(h, kappa, s, [-x for x in en], zero_p) == exp
        print(f'C. h = {h:.4g}, kappa = {kappa:.5g}: positive endpoints', [round(float(x), 3) for x in ends],
              'agree with the multipliers')


if __name__ == '__main__':
    exact()
    random()
    pairs()
    print('PASS')

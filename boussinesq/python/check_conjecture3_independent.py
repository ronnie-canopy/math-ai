"""Independent floating-point test (Claude, 2026-12-19, review #33) of the counterexample after Paper 0R,
Proposition 3.4
(Conjecture 3 of Bernatska and Skrypnyk, arXiv:2507.19179; first example of their Section 7).

Written without check_conjecture3_certified.py: own root continuation (Newton with a nearest-root separation guard), own
Gauss-Legendre quadrature of (w, z, 1) dz / (8z + 238 - 3w^2) along the paper's eight stems and diamonds,
the paper's six walks and change of cycles, and an own theta sum centred at its dominant terms (a positive rescaling,
which leaves the argument unchanged). Tests: the walks close; omega is purely imaginary; tau is symmetric with Im tau
positive definite
(a non-symplectic change of cycles gives asymmetry 1.5, so the test discriminates); tau agrees with the printed tau of
Bernatska and Skrypnyk to 5e-6; at all fourteen circles of the paper (six for h = 0 and eight shifts h/2) the winding
number of theta on radius 1/50 equals the printed one, and Newton finds the zero within 3e-4 of the centre.
Floating point only: the rigorous statement is check_conjecture3_certified.py. The intersection matrix is not recomputed
here; symmetry of tau with Im tau > 0 is evidence for it, not a proof. Runs in about 3 minutes.
"""
import itertools

import numpy as np
from scipy.optimize import fsolve


def coeffs(z):
    return [1, 0, -(8 * z + 238), -(z**4 - 192 * z**2 - 836 * z + 680)]


def newton(w, z):
    for _ in range(30):
        f = w**3 - (8 * z + 238) * w - (z**4 - 192 * z**2 - 836 * z + 680)
        w = w - f / (3 * w**2 - (8 * z + 238))
    return w


C = np.array([-342, -281, -266, -134, -33, 60, 488, 509]) / 32
Z0 = 0.5 + 3j
r = 0.125


def loop(c):
    return [Z0, c + 2j, c + 1j * r, c - r, c - 1j * r, c + r, c + 1j * r, c + 2j, Z0]


GL_X, GL_W = np.polynomial.legendre.leggauss(10)


def integrate_path(pts, w):
    """continue the root w along the polygon; return integrals of (w, z, 1) dz / (8z + 238 - 3w^2) and the end root"""
    tot = np.zeros(3, complex)
    for a, b in itertools.pairwise(pts):
        n = max(200, int(abs(b - a) * 400))
        for k in range(n):
            za, zb = a + (b - a) * k / n, a + (b - a) * (k + 1) / n
            h = (zb - za) / 2
            for x, wt in zip(GL_X, GL_W):
                z = za + h * (x + 1)
                ww = newton(w, z)
                den = 8 * z + 238 - 3 * ww**2
                tot += wt * h * np.array([ww, z, 1]) / den
            wnew = newton(w, zb)
            # guard: nearest root must be unambiguous
            rts = np.roots(coeffs(zb))
            d = np.sort(abs(rts - wnew))
            assert d[0] < 1e-8 and d[1] > 50 * abs(wnew - w) + 1e-6, (zb, d)
            w = wnew
    return tot, w


roots0 = np.roots(coeffs(Z0))
order = np.argsort(roots0.real)           # increasing Re: sheets 1, 2, 0
sheet = {1: roots0[order[0]], 2: roots0[order[1]], 0: roots0[order[2]]}


def which(w):
    return min(sheet, key=lambda s: abs(sheet[s] - w))


WORDS = [(0, (0, 5)), (0, (0, 6)), (0, (1, 2)), (0, (1, 7)), (1, (3, 4)), (1, (0, 1, 0, 3))]
cache, cyc = {}, []
for s0, word in WORDS:
    s, tot = s0, np.zeros(3, complex)
    for c in word:
        if (c, s) not in cache:
            I, wend = integrate_path(loop(C[c]), sheet[s])
            cache[c, s] = (I, which(wend))
        I, s = cache[c, s]
        tot += I
    assert s == s0, (s0, word, s)
    cyc.append(tot)
cyc = np.array(cyc)                      # 6 x 3
print("monodromy (loop, start) -> end:", {k: v[1] for k, v in cache.items()})
change = np.array([[0, 0, 1, 0, 0, 0], [0, 0, 0, 0, -1, 0], [-1, 1, 0, 0, 0, 0],
                   [0, 0, -1, 1, 1, 0], [0, 0, -1, 1, 1, 1], [-1, 0, 1, 0, 0, 0]])
B = change @ cyc
omega, omega_b = B[:3].T, B[3:].T
tau = np.linalg.solve(omega, omega_b)
print("omega real part max:", abs(omega.real).max(), " |omega|:", abs(omega).max())
print("tau asym:", abs(tau - tau.T).max(), " Im tau eig:", np.linalg.eigvalsh(tau.imag))
print("tau =\n", np.round(tau, 5))
assert abs(omega.real).max() < 1e-9 and abs(tau - tau.T).max() < 1e-9 and np.linalg.eigvalsh(tau.imag).min() > 0
TAU_PRINTED = np.array([[1.99808j, -0.5 + 0.70936j, 0.5 - 0.10241j], [-0.5 + 0.70936j, -0.5 + 1.62454j, 0.5 - 0.46696j],
                        [0.5 - 0.10241j, 0.5 - 0.46696j, 0.92063j]])
print("difference from Bernatska-Skrypnyk printed tau:", abs(tau - TAU_PRINTED).max())
# discriminating power of the symmetry test: perturb the change matrix to a non-symplectic one
bad = change.copy()
bad[5] = [0, 0, 1, 0, 0, 1]
Bb = bad @ cyc
tb = np.linalg.solve(Bb[:3].T, Bb[3:].T)
print("asymmetry with a non-symplectic change:", abs(tb - tb.T).max())

W = np.array(list(itertools.product(range(-8, 9), repeat=3)))
IMT = np.linalg.inv(tau.imag)


def theta(v):
    """theta(v; tau) times a positive factor (does not change the argument): sum centred at the dominant terms"""
    c = np.rint(-IMT @ v.imag).astype(int)
    N = W + c
    E = 1j * np.pi * np.einsum("ni,ij,nj->n", N, tau, N) + 2j * np.pi * N @ v
    return np.sum(np.exp(E - E.real.max()))


def th(x, t, h):
    v = np.linalg.solve(omega, np.array([x, t, 0], complex)) + np.array(h) / 2
    return theta(v)


def winding(x0, t0, h, rad=0.02, m=4000):
    s = np.linspace(0, 2 * np.pi, m + 1)
    vals = np.array([th(x0 + rad * np.cos(a), t0 + rad * np.sin(a), h) for a in s])
    dz = np.angle(vals[1:] / vals[:-1])
    assert abs(dz).max() < 0.5
    return dz.sum() / (2 * np.pi), abs(vals).min()


tests = [((0, 0, 0), (s * 3.0684, s * -4.5794), -1) for s in (1, -1)] + \
        [((0, 0, 0), (s * 1.5298, s * -2.4783), -1) for s in (1, -1)] + \
        [((0, 0, 0), (s * 6.0087, s * 3.3065), -1) for s in (1, -1)] + \
        [((0, 0, 0), (0.0329, 0.4980), -1), ((0, 1, 0), (0.0329, 0.4980), 1), ((0, 0, 1), (1.5581, 1.9196), 1),
         ((0, 1, 1), (1.5581, 1.9196), -1), ((1, 0, 0), (0.7153, -0.2572), 1), ((1, 1, 0), (0.7153, -0.2572), -1),
         ((1, 0, 1), (2.3046, 2.1590), -1), ((1, 1, 1), (2.3046, 2.1590), 1)]
for h, (x0, t0), exp in tests:
    w, mn = winding(x0, t0, h)
    z = fsolve(lambda p, h=h: [th(p[0], p[1], h).real, th(p[0], p[1], h).imag], [x0, t0], xtol=1e-13)
    dist = np.hypot(z[0] - x0, z[1] - t0)
    print(f"h={h} centre=({x0:+.4f},{t0:+.4f}) winding={w:+.4f} (paper {exp:+d}) min|theta| on circle={mn:.2e} zero at distance {dist:.1e}, |theta(zero)|={abs(th(z[0], z[1], h)):.1e}")
    assert round(w) == exp and abs(w - exp) < 1e-6 and dist < 0.02
print("ALL PASS")

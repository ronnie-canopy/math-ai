"""Slower decay on periodic backgrounds (notes/flat-dispersion.md, issue 367). Period 2 pi, D = -i d/dx.

A. p = 0, q_1 = q + eps cos x with q near 1. Exact expansion of the odd band through E = 0 at quasimomentum 0:
   E = 2k + eps^3 (linear - (11 + 144 b) s^3 - 216 s^5) + O(eps^5), k = eps s, q = 1 - eta eps^2,
   b = eta - 3/32 (sympy, five modes).
B. The zero of E'''(0): q = 1 - (5/288) eps^2 + O(eps^4),
and eps^2 times the coefficient of k^5 tends to -216 (Fourier matrices, 40 digits).
C. The same band from the monodromy matrix of the differential equation. Packets of its Bloch waves decay like t^(-1/5).
D. q_1 = q constant near 1/4, p = eps cos x: E'' = E''' = 0 near quasimomentum 1/2 at k = -eps/9,
q = 1/4 - (5/18) eps^2, E'''' = 54/eps.
E. Controls: constant q_1 has E''' = 6. For five random pairs with q_1 <= 0,
p = 0 the third derivative at 0 is positive."""
import mpmath as mp
import numpy as np
import sympy as sp
from numpy.polynomial import chebyshev as ch
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve


def exact_expansion():
    s, e, eta, x3, x5 = sp.symbols('s e eta x3 x5')
    x1 = sp.symbols('x1')
    k, q = e*s, 1-eta*e**2
    m = sp.Matrix(5, 5, lambda i, j: (k+i-2)**3-q*(k+i-2) if i == j else (-e*(2*k+i+j-4)/4 if abs(i-j) == 1 else 0))
    band = 2*k+e**3*(x1*s+x3*s**3+x5*s**5)
    det = sp.Poly(sp.expand((m-band*sp.eye(5)).det(method='berkowitz')), e)
    low = min(p[0] for p in det.monoms())
    c = sp.Poly(det.coeff_monomial(e**low), s)
    sol = sp.solve([v for v in c.coeffs()], [x1, x3, x5], dict=True)
    assert len(sol) == 1
    b = eta-sp.Rational(3, 32)
    assert sp.expand(sol[0][x3]+11+144*b) == 0 and sol[0][x5] == -216
    root = sp.solve(sol[0][x3], eta)
    print(f'A. order eps^{low} of the determinant: coefficient of s^3 is {sp.expand(sol[0][x3])}, of s^5 is {sol[0][x5]}, zero at eta = {root[0]}')
    assert root == [sp.Rational(5, 288)]


def odd_band(k, q, e, n=7):
    a = mp.matrix(2*n+1, 2*n+1)
    for i in range(2*n+1):
        x = k+i-n
        a[i, i] = x**3-q*x
        if i < 2*n:
            a[i, i+1] = a[i+1, i] = -e*(2*x+1)/4
    return min(mp.eigsy(a, eigvals_only=True), key=lambda z: abs(z))


def odd_coefficients(q, e, h):
    pts = [h*j for j in range(1, 6)]
    v = mp.matrix(5, 5)
    b = mp.matrix(5, 1)
    for i, x in enumerate(pts):
        b[i] = odd_band(x, q, e)
        for j in range(5):
            v[i, j] = x**(2*j+1)
    return mp.lu_solve(v, b)


def flat_q(e):
    """Secant method for the zero of the coefficient of k^3."""
    h, q0, q1 = e/500, 1-e**2/60, 1-e**2*mp.mpf(5)/288
    f0, f1 = odd_coefficients(q0, e, h)[1], odd_coefficients(q1, e, h)[1]
    for _ in range(12):
        q0, q1, f0 = q1, q1-f1*(q1-q0)/(f1-f0), f1
        f1 = odd_coefficients(q1, e, h)[1]
        if abs(f1) < mp.mpf(10)**-12:
            break
    return q1, odd_coefficients(q1, e, h)


def fourier(k, q1hat, p_hat, n=12):
    """D^3 - (q_1 D + D q_1)/2 - p on exp(ikx) times periodic functions; hat arrays are coefficients for m = 0, 1, 2,
    ..."""
    x = k+np.arange(-n, n+1)
    a = np.diag(x**3).astype(complex)
    for m, c in enumerate(q1hat):
        d = -c*(2*x[:2*n+1-m]+m)/2
        a += np.diag(d, -m)+(np.diag(np.conj(d), m) if m else 0)
    for m, c in enumerate(p_hat):
        d = -c*np.ones(2*n+1-m)
        a += np.diag(d, -m)+(np.diag(np.conj(d), m) if m else 0)
    return a


def monodromy(en, q, e):
    """H psi = E psi with p = 0 reads psi''' = -i E psi - q_1 psi' - q_1' psi/2."""
    def rhs(x, y):
        m = np.array([[0, 1, 0], [0, 0, 1], [-1j*en+e*np.sin(x)/2, -q-e*np.cos(x), 0]], complex)
        return (m@y.reshape(3, 3)).ravel()
    return solve_ivp(rhs, (0, 2*np.pi), np.eye(3, dtype=complex).ravel(), method='DOP853', rtol=1e-12,
                     atol=1e-13).y[:, -1].reshape(3, 3)


def packets(q, e):
    w = .04
    nodes = w*np.cos(np.pi*(np.arange(40)+.5)/40)

    def track(k):
        val = np.linalg.eigvalsh(fourier(k, [q, e/2], []))
        return val[abs(val).argmin()]
    c = ch.chebfit(nodes/w, [track(k) for k in nodes], 30)
    x = np.linspace(-1, 1, 400001)
    chi = np.exp(1-1/np.maximum(1-x**2, 1e-12))*(x[1]-x[0])
    c[1] -= ch.chebval(0, ch.chebder(c))
    en = ch.chebval(x, c)
    ts = np.array([1e6, 1e7, 1e8])
    out = np.array([max(abs((chi*np.exp(1j*(x*v-t*en))).sum()) for v in np.linspace(-3, 3, 25)*(t/1e6)**.2*8)
                    for t in ts])
    return -np.diff(np.log10(out))


def second_example(e):
    def derivs(v):
        h = e/4
        x = np.cos(np.pi*(np.arange(24)+.5)/24)
        c = ch.chebfit(x, [np.linalg.eigvalsh(fourier(.5+v[0]*e+h*t, [.25-v[1]*e**2], [0, e/2]))[12] for t in x], 12)
        return [ch.chebval(0, ch.chebder(c, j))/h**j for j in (2, 3, 4)]
    sol = fsolve(lambda v: [derivs(v)[0]/e, derivs(v)[1]], [-1/9, 5/18], xtol=1e-9)
    d = derivs(sol)
    print(f'D. eps = {e}: k/eps = {sol[0]:.5f} (-0.11111), (1/4 - q)/eps^2 = {sol[1]:.5f} (0.27778), '
          f"E'' = {d[0]:.0e}, E''' = {d[1]:.0e}, eps E'''' = {d[2]*e:.2f} (54)")
    assert max(abs(d[0]), abs(d[1])) < 1e-5 and abs(d[2]*e/54-1) < 3*e**2+.001
    return abs(sol-np.array([-1/9, 5/18])).max()


def main():
    exact_expansion()
    mp.mp.dps = 40
    dev = []
    for e in (mp.mpf('.4'), mp.mpf('.2'), mp.mpf('.1')):
        q, c = flat_q(e)
        dev.append((abs((1-q)/e**2-mp.mpf(5)/288), abs(c[2]*e**2+216)))
        print(f'B. eps = {mp.nstr(e, 3)}: q = {mp.nstr(q, 12)}, (1 - q)/eps^2 = {mp.nstr((1-q)/e**2, 7)} (0.01736111), '
              f'coefficient of k^3 {mp.nstr(c[1], 2)}, eps^2 times that of k^5 {mp.nstr(c[2]*e**2, 7)} (-216)')
        assert abs(c[1]) < 1e-12
        if len(dev) == 1:
            q4 = float(q)
    assert all(3.5 < dev[j][i]/dev[j+1][i] < 4.5 for i in (0, 1) for j in (0, 1))
    for k in (.03, .1):
        en = float(odd_band(mp.mpf(k), mp.mpf(q4), mp.mpf('.4')))
        gap = abs(np.linalg.eigvals(monodromy(en, q4, .4))-np.exp(2j*np.pi*k)).min()
        assert gap < 1e-8
    print(f'C. the band gives multipliers of the differential equation to {gap:.0e}')
    r = packets(q4, .4)
    r3 = packets(q4-.05, .4)
    print('   rates of a packet between successive times:', np.round(r, 3), ' away from the critical q:',
          np.round(r3, 3))
    assert abs(r[-1]-.2) < .01 and abs(r3[-1]-1/3) < .02
    d = [second_example(e) for e in (.2, .1)]
    assert d[1] < .5*d[0]
    rng = np.random.default_rng(1)
    low = []
    for _ in range(5):
        g = rng.normal(size=4)+1j*rng.normal(size=4)
        x = np.linspace(0, 2*np.pi, 64, endpoint=False)
        f = -abs(sum(v*np.exp(1j*j*x) for j, v in enumerate(g)))**2*.3
        hat = np.fft.fft(f)[:7]/64
        h = .02
        val = [min(np.linalg.eigvalsh(fourier(j*h, hat, [])), key=abs) for j in (1, 2, 3)]
        low.append(6*np.linalg.solve([[(j*h)**i for i in (1, 3, 5)] for j in (1, 2, 3)], val)[1])
    print("E. q_1 <= 0, p = 0, third derivative at 0:", np.round(low, 3))
    assert min(low) > 0
    print('PASS')


if __name__ == '__main__':
    main()

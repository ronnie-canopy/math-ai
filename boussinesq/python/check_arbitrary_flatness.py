"""Bands flat to a prescribed order (notes/arbitrary-flatness.md, issue 369). H = D^3 + D - p, that is q_1 = -1.

A. The semiclassical momentum G(w), G^3 + G = w. For N = 3, ...,
   8 linear programming finds weights t_i > 0 and values s_i with sum t_i G^(j)(s_i) = 0 for j = 2, ..., N.
   The same for G^5 + G = w, N = 3, ..., 6. For G(w) = w^(1/3) (q_1 = 0) no such weights exist, since G''' > 0.
B. The band E(K) for p = P(eps x) from Fourier matrices, for a profile without symmetry:
   it tends to the inverse function of the average of G(E + P) with an error O(eps^2), with three derivatives.
C. p = A cos(x/2): the odd band has E''' = 0 at a critical A, and p = A cos y + B cos 3y, y = x/4, has E''' = E^(5) = 0,
E^(7) > 0.
D. Packet rate 1/5 for the first example. For the second the derivatives are the test:
the rate 1/7 would need times near 1e13."""
import numpy as np
from numpy.polynomial import chebyshev as ch
from scipy.optimize import brentq, fsolve, linprog


def big_g(w, n=3):
    """The root of G^n + G = w that is real for real w."""
    a = abs(np.real(w))
    g = np.sign(np.real(w))*a**(1/n)*a/(1+a)+0j*w
    for _ in range(30):
        g = g-(g**n+g-w)/(n*g**(n-1)+1)
    return g


def derivatives(f, center, n, radius=.15, m=32):
    """f^(j)(center), j = 0, ..., n by the trapezoidal rule on a circle; f is vectorized."""
    u = np.exp(2j*np.pi*np.arange(m)/m)
    c = np.fft.fft(f(center+radius*u))/m
    fact = np.cumprod(np.r_[1, np.arange(1, n+1)])
    return np.real(c[:n+1]*fact/radius**np.arange(n+1))


def band_jets(harmonics, eps, n, k0=0.):
    """Derivatives 0 to n in K of the band of D^3 + D - p with |E| smallest at K = k0.
    Fourier matrices at complex K on a circle of radius 0.3 eps,
    which is less than half the distance to the next copy of the band.
    p has the coefficients harmonics[m] at exp(i m eps x)."""
    size = int(6/eps)+4
    j = eps*np.arange(-size, size+1)
    off = np.zeros((len(j), len(j)), complex)
    for m, c in harmonics.items():
        off -= np.diag(np.full(len(j)-abs(m), c, complex), -m)

    def f(ks):
        w = [np.linalg.eigvals(off+np.diag((k+j)**3+k+j)) for k in ks]
        return np.array([v[abs(v).argmin()] for v in w])
    return derivatives(f, k0, n, radius=.3*eps, m=24)


def cosines(a):
    """Coefficients of sum a[m] cos(m y)."""
    return {s*m: v/2 for m, v in a.items() for s in (1, -1)}


def inverse_series(d):
    """Derivatives 1 to 4 of the inverse function from those of the function."""
    k1, k2, k3, k4 = d[1:5]
    return np.array([1/k1, -k2/k1**3, (3*k2**2-k1*k3)/k1**5, (10*k1*k2*k3-15*k2**3-k1**2*k4)/k1**7])


def packet_rate(harmonics, eps, order):
    """Rate of a packet at K = 0: sup over the velocity of the integral of chi(K) exp(i(x K - t E(K))) dK."""
    w = .3*eps
    size = int(6/eps)+4
    j = eps*np.arange(-size, size+1)
    off = np.zeros((len(j), len(j)), complex)
    for m, c in harmonics.items():
        off -= np.diag(np.full(len(j)-abs(m), c, complex), -m)
    nodes = np.cos(np.pi*(np.arange(32)+.5)/32)
    vals = []
    for k in w*nodes:
        v = np.linalg.eigvalsh(off+np.diag((k+j)**3+k+j))
        vals.append(v[abs(v).argmin()])
    c = ch.chebfit(nodes, vals, 24)
    k = np.linspace(-1, 1, 400001)
    phase = ch.chebval(k, c)-ch.chebval(0, ch.chebder(c))*k
    chi = np.exp(1-1/np.maximum(1-k**2, 1e-12))*(k[1]-k[0])
    scale = abs(ch.chebval(0, ch.chebder(c, order)))/np.prod(np.arange(1, order+1))
    ts = np.array([1e3, 1e4, 1e5, 1e6])/scale
    out = [max(abs((chi*np.exp(1j*v*k-1j*t*phase)).sum()) for v in np.linspace(-3, 3, 13)*(t*scale)**(1/order))
           for t in ts]
    return -np.diff(np.log10(out))


def main():
    s = np.concatenate([np.linspace(-3, 3, 241), np.sinh(np.linspace(1.9, 8, 60)), -np.sinh(np.linspace(1.9, 8, 60))])
    support = []
    for order, n in [(3, k) for k in range(3, 9)]+[(5, k) for k in range(3, 7)]:
        der = np.array([derivatives(lambda w, o=order: big_g(w, o), v, n, radius=.25, m=64) for v in s])
        a = der[:, 2:n+1].T
        a = a/abs(a).max(axis=1)[:, None]
        r = linprog(np.zeros(len(s)), A_eq=np.vstack([a, np.ones(len(s))]), b_eq=np.r_[np.zeros(n-1), 1],
                    bounds=(0, None), method='highs')
        assert r.status == 0 and abs(a@r.x).max() < 1e-9
        support.append(int((r.x > 1e-9).sum()))
    print('A. weights exist for N = 3, ..., 8 in order 3 and N = 3, ..., 6 in order 5, number of values used:', support)
    t = s[abs(s) > .1]
    exact = np.array([derivatives(lambda w, c=v: np.cbrt(c)*(w/c)**(1/3), v, 3, radius=.05)[3] for v in t])
    assert exact.min() > 0 and np.allclose(exact, 10/27*abs(t)**(-8/3), rtol=1e-5, atol=1e-9)
    print('   none for q_1 = 0: the third derivative of w^(1/3) is 10/27 |w|^(-8/3) > 0')

    y = 2*np.pi*np.arange(400)/400

    def average(h, e):
        prof = sum(c*np.exp(1j*m*y) for m, c in h.items()).real
        return np.array([big_g(z+prof).mean() for z in e])
    h = {**cosines({1: .8}), 0: .3, 2: -.25j, -2: .25j}
    lim = derivatives(lambda e: average(h, e), 0., 4)
    target = inverse_series(lim)
    err = []
    for eps in (.1, .05, .025):
        j = band_jets(h, eps, 3, lim[0].real)
        err.append(abs(j-np.r_[0, target[:3]]).max()/eps**2)
    print(f'B. derivatives 1 to 3 of the limiting band {np.round(target[:3], 4)}, errors divided by eps^2 for eps = 0.1, 0.05, 0.025:', np.round(err, 3))
    assert max(err) < 3.5 and abs(err[2]-err[1]) < .6*abs(err[1]-err[0])

    a = brentq(lambda v: band_jets(cosines({1: v}), .5, 3)[3], .2, 2, xtol=1e-12)
    j = band_jets(cosines({1: a}), .5, 5)
    print(f'C. A = {a:.8f}, derivatives 1 to 5 of E:', np.round(j[1:], 5))
    assert abs(j[2:5]).max() < 1e-5 and abs(j[5]) > .1 and j[1] > 0

    def semi(v):
        d = derivatives(lambda e: average(cosines({1: v[0], 3: v[1]}), e), 0., 5)
        return [d[3], d[5]/20]
    best = fsolve(semi, [1.5, 0.], xtol=1e-11)
    assert max(abs(np.array(semi(best)))) < 1e-8
    print('   semiclassical amplitudes with the third and fifth derivatives zero:', np.round(best, 5))

    def two(v):
        d = band_jets(cosines({1: v[0], 3: v[1]}), .25, 5)
        return [d[3], d[5]/20]
    v = fsolve(two, best, xtol=1e-9)
    h7 = cosines({1: v[0], 3: v[1]})
    j = band_jets(h7, .25, 7)
    print(f'   A, B = {np.round(v, 6)}, derivatives 1 to 7 of E:', np.round(j[1:], 4))
    assert abs(j[2:6]).max() < 1e-4 and abs(j[6]) < 1e-2 and abs(j[7]) > 1 and j[1] > 0
    r5 = packet_rate(cosines({1: a}), .5, 5)
    print('D. packet rates between successive decades, first example:', np.round(r5, 3), '(0.2)')
    assert abs(r5[-1]-.2) < .01
    print('PASS')


if __name__ == '__main__':
    main()

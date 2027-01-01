"""Floating point tests of notes/planar-combined.md. Prepared for Lotfi Hermi.

Shares no formula code with certify_planar_combined.py. Tests the inequalities
on real eigenfunctions and domains. It supports the proof, it is not part of it.
"""
from math import pi, sqrt

import numpy as np
from scipy.special import ive, jn_zeros

Z, S1, TH = 2.12, .9, .4


def psi(K):
    return 1.7508-1.4940*np.exp(-K*K/10)-.2575*np.exp(-K*K/5)


rng = np.random.default_rng(5)


def multiplier():
    """W by plain random sampling of plane waves against psi."""
    n = 400000
    s, ph = Z*(np.arange(n)+.5)/n, 2*pi*((np.arange(n)*.6180339887498949) % 1)
    a = np.where(s < S1, 1, TH)*(Z-s)
    worst = 9
    for K in np.r_[np.linspace(.02, 4, 200), np.geomspace(4, 80, 60)]:
        b = np.maximum(s+K*K+2*K*np.sqrt(s)*np.cos(ph)-Z, 0)
        worst = min(worst, Z*np.mean(a*b/(a+b+1e-300))-psi(K))
    print("multiplier minus psi, least value %.1e" % worst)
    assert worst > 0


def disc_loss():
    """Heat kernel overlap of the disc by Gaussian displacements."""
    x, w = np.polynomial.legendre.leggauss(400)
    for M, tau in ((50., .1), (70., .2), (8., .2)):
        t = tau/M
        r = 1+x                                       # displacement in (0,2)
        cap = 2/pi*(np.arccos(r/2)-r/2*np.sqrt(1-r*r/4))
        kept = (w*r/(2*t)*np.exp(-r*r/(4*t))*cap).sum()
        u = M/(2*tau)
        assert abs(1-kept-ive(0, u)-ive(1, u)) < 1e-6
    print("disc loss formula agrees with quadrature")


def rectangles():
    """Caps, density bound, moments and overlap loss for rectangle modes."""
    for rho, k in ((1., 32), (2., 26), (1.3, 40), (4., 22), (1., 5)):
        A, B = sqrt(pi*rho), sqrt(pi/rho)
        m = np.arange(1, 60)
        la = pi*pi*(m[:, None]**2/A**2+m[None]**2/B**2)
        p, q = np.unravel_index(np.argsort(la.ravel())[:k], la.shape)
        lam = la[p, q]
        M = lam.mean()
        y = lam/M
        X = 16
        g = (np.arange(1500)+.5)*X/1500

        def ft(n, L):
            z = g*sqrt(M)
            o = n*pi/L

            def h(c):
                return L/2*np.sinc(c*L/2/pi)*np.exp(1j*c*L/2)
            return 2/L*np.abs(h(o+z)-h(z-o))**2/1.
        fx, fy = {n: ft(n+1, A) for n in set(p)}, {n: ft(n+1, B) for n in set(q)}
        s = g[:, None]**2+g[None]**2
        r = np.sqrt(s)
        dA = (X/1500)**2*4/pi
        fi = [np.outer(fx[i], fy[j])/pi for i, j in zip(p, q)]
        f = sum(fi)
        mass = f.sum()*dA*M/4/k
        assert .985 < mass < 1.001 and f.max() < 1
        a = y[0]
        b, top = sqrt(1-a), 0
        for c in (3, 1.2, .5, 0):
            N = 1+2*b*c+c*c
            Q = (1+c/b)/N
            top = max(top, (sum(v/(1+Q*(t-1)) for v, t in zip(fi, y))*(r+c)**2/N).max())
        assert top < 1
        G = (np.where(s < S1, 1, TH)*(Z-s)*(1-f))[s < Z].sum()*dA+((s-Z)*f)[s > Z].sum()*dA
        D = 1.7508-sum(c*(1-ive(0, M/2/t)-ive(1, M/2/t)) for t, c in ((.1, 1.494), (.2, .2575)))
        assert G > D
        print("rectangle %.1f, k=%d: mass %.4f, cap ratio %.3f, loss %.3f > %.3f" % (rho, k, mass, top, G, D))


def heat():
    """sum g(y_i-1) <= Z_disc(x/M)-kP for real spectra."""
    x = .8
    disc = np.sort(np.concatenate([np.repeat(jn_zeros(l, 40)**2, 1 if l == 0 else 2) for l in range(90)]))
    disc = disc[disc < 7000]
    m = np.arange(1, 90)
    specs = {"disc": disc}
    for rho in (1., 1.5, 3.):
        specs["rectangle %.1f" % rho] = np.sort((pi*(m[:, None]**2/rho+m[None]**2*rho)).ravel())
    specs["two discs"] = np.sort(np.r_[2*disc, 2*disc])
    e1, e3 = np.exp(-x), np.exp(-3*x)
    K, P = e3*(1/(9*x)+1/3+x/2), e1+e3*(1/3+4/(9*x))
    least = 9
    for name, v in specs.items():
        for k in range(2, 60):
            M = v[:k].mean()
            T = v[:k]/M-1
            assert T[-1] <= 2 and M > 2*k+jn_zeros(0, 1)[0]**2-2
            gsum = (K*T*T+e1*(np.exp(-x*T)-1+x*T)).sum()
            least = min(least, np.exp(-x/M*disc).sum()-k*P-gsum)
    print("heat inequality, least slack %.3f" % least)
    assert least > 0


if __name__ == "__main__":
    multiplier()
    disc_loss()
    rectangles()
    heat()
    print("PASS")

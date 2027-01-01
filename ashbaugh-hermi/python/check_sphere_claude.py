"""Separate floating check of the explicit part of Section 8 of polya-low-eigenvalues.tex. Needs numpy, scipy.
1. Phi_d(b) <= Phi(b) + eps_p(b) with Phi_d computed directly from its definition.
2. The sphere and Gaussian averages of the overlap: |f(t) - exp(-t^2/2)| <= sqrt(2/((d-1)(d+2))).
3. The norm bound N_+ and the lower value r_-, from scratch by quadrature."""
from math import e, erfc, exp, log, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import hyp0f1
from scipy.stats import chi2

s, T, w = 5 / 9, 2.6, 2.8
M0 = 19 / 162 * exp(T)
K, a, J0 = 847 / 250, 494 / 125 * 6 / 5, -309971 / 39375


def chi(y):
    u = np.maximum(T - y, 0)
    return 1 - np.exp(-u) - s * u


GX, GW = np.polynomial.hermite_e.hermegauss(80)
GW = GW / GW.sum()
yy = np.linspace(-45, T, 6001)


def trap(v):
    return float(np.sum((v[1:] + v[:-1]) / 2) * (yy[1] - yy[0]))


def Phi(b):
    return trap(np.exp(yy) * chi(yy) * (GW[:, None] * chi(yy + b * b + sqrt(2) * b * GX[:, None])).sum(0))


def Phi_d(b, d):
    p = d / 2
    q = (np.arange(60) + .5) / 60
    perp = chi2.ppf(q, d - 1)
    base = np.maximum(1 + yy / p, 0)
    r = np.sqrt(base)
    tot = 0
    for g, wt in zip(GX, GW):
        for c in perp:
            y1 = yy + b * b * (g * g + c) / d + sqrt(2) * b * g * r
            tot = tot + wt / len(perp) * chi(y1) * (base + b * g / (sqrt(2) * p) * r)
    with np.errstate(divide="ignore"):
        dens = np.where(base > 0, np.exp((p - 1) * np.log(np.maximum(base, 1e-300))), 0)
    return trap(dens * chi(yy) * tot)


def eps(b, p):
    h = sqrt(1 + T / p)
    W = np.where(yy <= 0, np.exp(yy - yy / p), np.exp(yy))
    A = np.abs(chi(yy))
    f = yy**2 / (2 * e) + 2 * b * np.abs(yy) / sqrt(pi) + b * b * (1 / sqrt(2) + h * h) + b**3 / sqrt(pi) * (.5 + h / p)
    return s / p * trap(W * A * f)


for d in (160, 250, 850):
    for b in (.5, 1., 2., 4.):
        x, y, z = Phi_d(b, d), Phi(b), eps(b, d / 2)
        assert x <= y + z + 1e-6, (d, b, x, y, z)
        print(f"d={d} b={b}: Phi_d - Phi = {x - y:+.5f} <= eps = {z:.5f}")
for d in (3, 10, 160):
    t = np.linspace(0, 12, 2000)
    f = hyp0f1(d / 2, -d * t * t / 4)
    gap = np.abs(f - np.exp(-t * t / 2)).max()
    print(f"d={d}: largest gap {gap:.5f} <= {sqrt(2 / ((d - 1) * (d + 2))):.5f}")
    assert gap <= sqrt(2 / ((d - 1) * (d + 2)))

rows = [(1.5, 160, 1.3158), (1.75, 200, 1.3973), (2, 250, 1.4549), (2.5, 420, 1.5445), (3, 850, 1.6109),
        (3.5, 3700, 1.6526),
        (3.75, 67000, 1.65625), (3.8, 5200000, 1.652817)]
rplus = [1.3048, 1.3762, 1.4390, 1.5371, 1.6092, 1.6517, 1.65611, 1.652809]
for (C, D, printed), up in zip(rows, rplus):
    p = D / 2
    g = e / (4 * sqrt(2 * C)) * exp(-(log(pi * D) / D + 1 / (3 * D * D)))

    def ang(v):
        return np.cos(v)**2 * (4 + 5 * np.cos(v)**2) / (1 + 8 * np.cos(v)**2) * erfc(g / max(np.cos(v), 1e-12))
    N = 32 * exp(T) / (81 * pi) * quad(ang, 0, pi / 2)[0]
    grid = np.linspace(2.05 * g, 8, 40)
    best = 9
    for b0 in (2, 3, 4, 5, 6, 7):
        th = np.arcsin(2 * g / b0)
        best = min(best, N + 2 * th / pi * (M0 * exp(-b0**2 / 4) + eps(b0, p))
                   + 2 / pi * quad(lambda v: eps(2 * g / np.sin(v), p), th, pi / 2, limit=30, epsabs=1e-9)[0]
                   + 3 * M0 / D)
    W = np.where(yy <= 0, np.exp(yy - yy / p), np.exp(yy))
    E = trap(W * np.maximum(-yy * (1 - s * yy - chi(yy)), 0))
    r = 1 - (J0 + a * a * best / 4 + 2 * a * E / p + 43 * up / (5 * p)) / K
    print(f"C={C} D={D}: r_- = {r:.6f}, printed {printed}, r_+ printed {up}")
    assert abs(r - printed) < 2e-4 and r > up
print("PASS")

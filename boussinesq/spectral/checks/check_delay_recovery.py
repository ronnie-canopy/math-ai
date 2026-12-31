"""Proposition IV.4.3: N, m and the eigenvalue of a decaying soliton (kappa = 1) from its time delay alone.

tau is known in closed form through D = (K - conj k1)/(K - k1), K = -i zeta_+. Only raw moments of tau are used, no
constants of motion and no values of xi_K. The error must fall like R^(-K).
"""
from itertools import pairwise

import numpy as np
from numpy.polynomial.legendre import leggauss

K1 = 1/np.sqrt(3)+1j
LAM = (K1**3).real
X, W = leggauss(40)


def tau_dk(k):
    """tau(lam) d lam / dk for lam = k^3."""
    kk = -1j*np.abs(k)*np.exp(-1j*np.pi*np.sign(k)/6)
    return -2*np.imag(kk/(3*k**3)*(1/(kk-np.conj(K1))-1/(kk-K1)))*3*k*k


def moment(j, r):
    top = r**(1/3)
    base = np.unique(np.concatenate(([0.], np.geomspace(1e-6, top, 60), np.linspace(0, 8, 65)[1:])))
    base = base[base <= top]
    total = 0.
    for sign in (1, -1):
        edges = np.sort(np.append(base, abs(np.cbrt(LAM)))) if np.sign(LAM) == sign else base
        for u, v in pairwise(edges):
            if v-u > 1e-13:
                k = sign*((u+v)/2+(v-u)/2*X)
                total += (v-u)/2*np.sum(W*k**(3*j)*tau_dk(k))
    return -total/(2*np.pi)


def recover(j, order, r):
    w = np.array([1.])
    for p in range(-3*order+1, 3*j):
        if p % 3:
            w = (np.append(0, w)-2.**p*np.append(w, 0))/(1-2.**p)
    return sum(c*moment(j, 8.**b*r) for b, c in enumerate(w))


errors = {}
for order in (1, 2, 3):
    for r in (8, 64, 512):
        s0, s1 = recover(0, order, r), recover(1, order, r)
        errors[order, r] = max(abs(s0-1), abs(s1-LAM))
    print(f"K = {order}: errors of (s_0, s_1) at R = 8, 64, 512:", *(f"{errors[order, r]:.1e}" for r in (8, 64, 512)))
s0, s1 = recover(0, 3, 64), recover(1, 3, 64)
print(f"s_0 = {s0:.9f} (N = 1, m = 2), s_1 = {s1:.9f}, eigenvalue {LAM:.9f}")
assert abs(s0-1) < 1e-7 and abs(s1-LAM) < 1e-7
assert errors[1, 64] < errors[1, 8]/8 and errors[1, 512] < errors[1, 64]/8
print("PASS")

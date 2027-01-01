"""Continuum checks for notes/continuum-criterion.md.

Exact free flux, jet Gram estimate and Poisson-kernel normalization.
For unit cells with step potential 0.7 cos(2 log(1+n)), compare a
backwards complex Weyl recursion with the independently integrated
travel-time prediction on two logarithmic phases. Exact constant-cell
propagators avoid a finite-difference approximation to the Laplacian.
"""

from math import exp, pi, sqrt

import numpy as np
import sympy as sp
from scipy.special import roots_legendre


def algebra():
    k, x, b, c, s = sp.symbols("k x b c s", positive=True)
    u = sp.exp(sp.I*k*x)/sp.sqrt(2*k)
    assert sp.simplify(sp.conjugate(u)*u.diff(x) - sp.conjugate(u.diff(x))*u) == sp.I
    # Real transfer of the Robin jet through a constant cell.
    v = sp.cos(k*x) + b*sp.sin(k*x)/k
    p = sp.I*k
    den = sp.expand_complex((p*v-v.diff(x))*sp.conjugate(p*v-v.diff(x)))
    assert sp.trigsimp(den) == k**2+b**2
    # Two small half-interval integrals of u_0 + x u'_0 recover its jet.
    probes = sp.Matrix([[s/2, s**2/8], [s/2, 3*s**2/8]])
    assert probes.det() == s**3/8
    speed = 2*sp.sqrt(k**2-c)
    assert sp.simplify(sp.diff(sp.sqrt(k**2-c), k) / (2*k) - 1/speed) == 0
    print("Free flux, Robin density, jet probe determinant and DOS derivative exact")


def cells(t, energy, rate, amplitude):
    # u(x) = exp(i sqrt(z - V) x) on the far right. If its slope is m
    # at n+1, backward transport gives the ratios u(n)/u(n+1) and u'(n)/u(n).
    z = energy + 1j*rate/t
    n = np.arange(18*t+1)
    k = np.sqrt(z - amplitude*np.cos(2*np.log1p(n)))
    m = 1j*k[-1]
    c = np.cos(k)
    s = np.sin(k)
    scale = 1.0
    tail = 0.0
    for j in range(len(n)-2, -1, -1):
        if j+1 == t:
            tail = m.imag
        ratio = c[j] - s[j]/k[j]*m
        m = (k[j]*s[j]+c[j]*m)/ratio
        if j < t:
            scale *= abs(ratio)**2
    return tail/(scale*m.imag)


def profile():
    rate = 1.3
    energy = 1.65
    free = cells(2048, energy, rate, 0)
    # The exact free tail is exp(-2 T Im sqrt(E + i rate/T)).
    true = exp(-4096*np.sqrt(energy+1j*rate/2048).imag)
    assert abs(free-true) < 3.e-12
    assert abs(free-exp(-rate/sqrt(energy))) < 5.e-8
    print(f"Free cell recursion residual {abs(free-true):.2g}")
    u, w = roots_legendre(384)
    results = []
    for angle in [0.2, 3.1]:
        v = 0.7*np.cos(angle-40*(u+1))
        travel = 20*np.dot(w, np.exp(-20*(u+1))/(2*np.sqrt(energy-v)))
        expected = exp(-2*rate*travel)
        tails = [cells(round(exp(n*pi+angle/2)), energy, rate, 0.7) for n in [1, 2, 3]]
        assert abs(tails[-1]-expected) < 2.e-4
        assert abs(tails[-1]-expected) < abs(tails[0]-expected)/50
        print(f"phase={angle:.1f}  tails={np.round(tails, 7)}  limit={expected:.7f}")
        results.append(expected)
    assert abs(results[0]-results[1]) > .01


if __name__ == "__main__":
    algebra()
    profile()
    print("ALL PASS")

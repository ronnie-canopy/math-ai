"""Checks for notes/joint-cluster.md, a few seconds. Needs SymPy and NumPy.

1. Exact: the polynomial inequalities, the scalar conclusion and the heat bound for C = 5/2.
2. Floating point: the pair inequality on a grid, and the resulting bound for the Hilbert-Schmidt norm on
   intervals and boxes, computed from explicit sine matrices before the limit of large d.
"""
from itertools import product
from math import comb, factorial, isqrt

import numpy as np
from check_commutator import sine
from check_moments import Q, atan_inv, exp_sum, polynomials
from sympy import Poly, cancel, expand, symbols
from sympy import Rational as R

t = symbols('t')
w, B, s, kappa = R(14, 5), R(6, 5), R(1, 2), R(677, 1000)
al, be, K, q, c0, J = R(73, 50), R(129, 100), R(147, 50), R(29, 25), R(143, 100), R(181, 100)
F, P = t**3, al*t**2+be*t**3
E = -w*(al*t**3/3+be*t**4/4)
a = R(36, 5)/w
A = a*t**5
Eplus = E.subs(t, 1)
E0 = Eplus+J
m = 2*kappa*q


def bernstein(p, pieces):
    low = []
    for i in range(pieces):
        c = Poly(expand(p.subs(t, (i+t)/R(pieces))), t)
        n = c.degree()
        low.append(min(sum(c.nth(j)*R(comb(k, j), comb(n, j)) for j in range(k+1)) for k in range(n+1)))
    return min(low)


def exact():
    x = w*(1-t)
    assert expand(E.diff(t)+w*P) == 0
    cross = expand(J-(E-Eplus)-c0*x/2+x*P/2+B**2*x*(1-F)**2/2+(a-A)/2-2*(1-t**3)*(1+t+t**2)/w)
    gap = cancel(expand(K*t**2-A-4*B*(B-1)*F**2-2*(E+P)+m*(1-s*x)*F)/t**2)
    u, v = bernstein(cross, 32), bernstein(gap, 32)
    print('least Bernstein coefficients: crossing condition', float(u), 'final comparison', float(v))
    assert u > 0 and v > 0
    assert c0 <= B**2 and 2*c0 <= m*s+2*K/w
    # kappa <= 2 B^2 exp(-1/s-1/B)/s^2 with exponent 17/6
    z = Q(17, 6)
    assert Q(677, 1000)*(exp_sum(z, 25)+2*z**26/factorial(26)) < Q(1152, 100)
    j0 = a+4*B*(B-1)+2*E0-2*c0-m
    r = 1-(j0+kappa*q**2)/K
    assert j0 < 0
    X = Q(7389, 10000)
    assert 10*X < exp_sum(Q(2), 18)
    even, odd = polynomials(X, 12)
    pi0 = 16*atan_inv(5, 9)-4*atan_inv(239, 4)
    root = Q(isqrt(int(2*X*pi0*10**20)), 10**10)
    assert root**2 < 2*X*pi0 and odd > 0
    z = Q(14, 5)-X/6
    bound = 2/Q(14, 5)**2*(even-root*odd)*(exp_sum(z, 18)+2*z**19/factorial(19))
    print('second mean needed for n >= 1:', float(r), ' available at C = 5/2:', float(bound))
    assert bound < Q(13058, 10000) and r > R(13059, 10000)


def functions(x):
    W, b = float(w), float(B)
    T = np.clip(1-x/W, 0, 1)
    neg = x <= 0
    f = np.where(neg, 1., T**3)
    p = np.where(neg, -float(c0), float(al)*T**2+float(be)*T**3)
    e = np.where(neg, float(E0)-float(c0)*x, -W*(float(al)*T**3/3+float(be)*T**4/4))
    aa = float(a)*T**5
    return f, aa/2-2*b*f**2+e, b*b*f**2+p/2


def pairs():
    x = np.concatenate([np.linspace(-30, 0, 400), np.linspace(1e-7, 2.8, 1500), np.linspace(2.81, 60, 300)])
    f, D, S = functions(x)
    i, j = np.triu_indices(len(x), 1)
    g = x[j]-x[i]
    left = 2*((f[i]-f[j])-float(B)*g*(f[i]+f[j])/2)**2/g
    worst = (D[i]-D[j]+g*(S[i]+S[j])-left).min()
    print(len(g), 'pairs, least slack', worst)
    assert worst > -1e-10


def matrices(sides, N):
    d = len(sides)
    p = d/2
    data = [sine(l, N) for l in sides]
    idx = np.array(list(product(range(N), repeat=d)))
    lam = sum(data[k][0][idx[:, k]] for k in range(d))
    f, D, S = functions(lam-p)
    act = np.where(lam-p < float(w))[0]
    total = 0
    for k in range(d):
        same = np.ones((len(act), len(idx)), bool)
        for b in range(d):
            if b != k:
                same &= idx[act][:, None, b] == idx[None, :, b]
        X = data[k][1][idx[act][:, k][:, None], idx[:, k][None]]*same
        G = data[k][2][idx[:, k][None], idx[act][:, k][:, None]]*same
        fi, fj = f[act][:, None], f[None]
        total += (np.where(fj > 0, 1, 2)*((fi-fj)*X+float(B)*(fi+fj)*G)**2).sum()
    upper = 2*p*D[act].sum()+4*(lam*S)[act].sum()
    print(f'{sides}: norm squared {total:.4f} <= bound {upper:.4f}')
    assert total <= upper


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    exact()
    pairs()
    for args in (([13.], 1500), ([40.3], 2000), ([14., 14.], 70), ([5., 30.], 80), ([6.3, 7.1, 8.2], 16)):
        matrices(*args)
    print('ALL PASS')

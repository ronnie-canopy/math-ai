"""Checks for the second part of notes/joint-cluster.md (C = 7/2). Needs SymPy, NumPy and SciPy, a few seconds.

Exact: the overlap constant, the two polynomial inequalities, the scalar conclusion and the heat bound.
Floating point: the pair inequality on a grid, the limiting law of the Fourier kernel at finite p, and the overlap
integral.
"""
from math import cos, e, erfc, factorial, isqrt, pi, sqrt

import numpy as np
from check_joint import bernstein, t
from check_moments import Q, atan_inv, exp_sum, polynomials
from scipy.integrate import quad
from sympy import Rational as R
from sympy import cancel, expand

w, B, s, kappa = R(3), R(7, 4), R(5, 9), R(141, 50)
al, be, K, q, c0, J = R(6, 5), R(11, 5), R(11, 4), R(13, 10), R(29, 10), R(8, 5)
F, P = t**5, al*t**2+be*t**3
E = -w*(al*t**3/3+be*t**4/4)
a = R(100, 9)/w
A = a*t**9
Eplus = E.subs(t, 1)
E0 = Eplus+J
m = 2*kappa*q
pi_low = 16*atan_inv(5, 9)-4*atan_inv(239, 4)
pi_high = 16*atan_inv(5, 10)-4*atan_inv(239, 3)


def upper_exp(z, n=25):
    return exp_sum(z, n)+2*z**(n+1)/factorial(n+1)


def exact():
    # Overlap: a0 < e/(4 sqrt 7), log 15 < 2.7081, sin = 112/113 on the arc.
    a0 = Q(2568, 10000)
    assert (4*a0)**2*7 < exp_sum(Q(1), 18)**2
    assert exp_sum(Q(27081, 10000), 25) > 15
    scale = 10**12
    root_pi = Q(isqrt(int(pi_high*scale**2))+1, scale)
    assert root_pi**2 > pi_high
    overlap = 1-8*a0/(pi_high*root_pi)*(Q(112, 113)-a0**2/3*Q(27081, 10000))
    assert 0 < overlap < Q(6564, 10000)
    # kappa * overlap <= 2 B^2 exp(-1/s-1/B)/s^2, exponent 83/35
    assert Q(141, 50)*Q(6564, 10000)*upper_exp(Q(83, 35)) < 2*Q(49, 16)*Q(81, 25)
    print('overlap factor below', float(overlap))

    x = w*(1-t)
    assert expand(E.diff(t)+w*P) == 0
    assert expand(A.diff(t)-4*F.diff(t)**2/w) == 0
    # (1-F)^2/x = (1-t^5)(1+t+t^2+t^3+t^4)/w
    cross = expand(J-(E-Eplus)-c0*x/2+x*P/2+B**2*x*(1-F)**2/2+(a-A)/2-2*(1-t**5)*(1+t+t**2+t**3+t**4)/w)
    gap = cancel(expand(K*t**2-A-4*B*(B-1)*F**2-2*(E+P)+m*(1-s*x)*F)/t**2)
    u, v = bernstein(cross, 32), bernstein(gap, 32)
    print('least Bernstein coefficients', float(u), float(v))
    assert u > 0 and v > 0
    assert c0 <= B**2 and 2*c0 <= m*s+2*K/w
    j0 = a+4*B*(B-1)+2*E0-2*c0-m
    r = 1-(j0+kappa*q**2)/K
    assert j0 < 0
    X = Q(5277, 10000)
    assert 14*X < exp_sum(Q(2), 18)
    even, odd = polynomials(X, 12)
    root = Q(isqrt(int(2*X*pi_low*10**20)), 10**10)
    assert root**2 < 2*X*pi_low and odd > 0
    bound = Q(2, 9)*(even-root*odd)*upper_exp(3-X/6)
    print('j0', j0, ' needed for n >= 1:', float(r), ' available at C = 7/2:', float(bound))
    assert bound < Q(1685, 1000) and r > R(1695, 1000)


def functions(x):
    W, b = float(w), float(B)
    T = np.clip(1-x/W, 0, 1)
    neg = x <= 0
    f = np.where(neg, 1., T**5)
    p = np.where(neg, -float(c0), float(al)*T**2+float(be)*T**3)
    en = np.where(neg, float(E0)-float(c0)*x, -W*(float(al)*T**3/3+float(be)*T**4/4))
    return f, float(a)*T**9/2-2*b*f**2+en, b*b*f**2+p/2


def pairs():
    x = np.concatenate([np.linspace(-30, 0, 400), np.linspace(1e-7, 3, 1500), np.linspace(3.01, 60, 300)])
    f, D, S = functions(x)
    i, j = np.triu_indices(len(x), 1)
    g = x[j]-x[i]
    worst = (D[i]-D[j]+g*(S[i]+S[j])-2*((f[i]-f[j])-float(B)*g*(f[i]+f[j])/2)**2/g).min()
    print(len(g), 'pairs, least slack', worst)
    assert worst > -1e-10


def kernel_law():
    b, k = float(B), float(s)
    c, T = b-1, 1/k+1/b

    def test(y):
        u = np.clip(T-y, 0, None)
        return k/c*((1/b+1/c)*(1-np.exp(-c*u))-u)
    p, d = 400, 800
    y = np.linspace(-45, T, 4000)
    rho, weight = np.sqrt(p+y)[:, None], (1+y/p)**(p-1)
    u, wu = np.polynomial.legendre.leggauss(801)
    wu = wu*(1-u*u)**((d-3)/2)
    wu /= wu.sum()
    for h in (.5, 1., 2.):
        shifted = test(y[:, None]+h*h+2*h*rho*u)
        num = ((weight*test(y))[:, None]*shifted*(rho**2+h*rho*u)*wu).sum(1)
        ratio = np.trapezoid(num, y)/np.trapezoid(weight*test(y)**2*rho[:, 0]**2, y)
        limit = 4/pi*quad(lambda z: cos(z)**2*np.exp(-h*h/4/cos(z)**2), 0, pi/2)[0]
        print('shift', h, 'characteristic function at p = 400:', round(ratio, 5), ' limit', round(limit, 5))
        assert abs(ratio-limit) < .005
    true = 4/pi*quad(lambda z: cos(z)**2*erfc(e/(4*sqrt(7))/cos(z)), 0, pi/2)[0]
    print('overlap integral', true)
    assert true < .6564


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    exact()
    pairs()
    kernel_law()
    print('ALL PASS')

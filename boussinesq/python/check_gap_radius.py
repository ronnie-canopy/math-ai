"""Proposition XII.7.3: growth of the coefficients C_j of the zero-energy expansion for S = -d^2 - Q >= delta > 0.

A. Q = -1, m = 2, exactly: C_j from the power series of the inverse of E = xi^3 + 4 xi, and the first ones by composition
   of the kernel (eq:gapkernel); C_j^(1/j) -> 3 sqrt(3)/16.
B. Periodic Q, m = 2 and 4, the kernel on a grid: C_{j+1}/C_j and the same ratio at one point converge to one number.
"""
from math import factorial as f

import numpy as np
import sympy as sp

E, x, t = sp.symbols("E x t", real=True)
# xi(E) by Lagrange inversion: [E^n] xi = (1/n) [u^(n-1)] (4+u^2)^(-n)
J = 60
C = []
for j in range(J):
    n = 2*j+1
    coef = sp.binomial(-n, j)*sp.Integer(4)**(-n-j)/n
    C.append((-1)**j*coef*n)           # d xi/dE = sum n [E^n] xi E^(n-1); density = (1/2 pi) d xi/dE
# pi dnu/dE = (1/2) d xi/dE = sum (-1)^j C_{2j} E^{2j}
even = [sp.Rational(c)/2 for c in C]
assert all(c > 0 for c in even) and even[0] == sp.Rational(1, 8)  # E G^m/(2 (r!)^2), G = 1/2
L = 3*sp.sqrt(3)/16
r1 = float(even[-1]/even[-2])
assert abs(r1/float(L)**2-1) < .02
extrap = (J-1)*r1-(J-2)*float(even[-2]/even[-3])
assert abs(extrap/float(L)**2-1) < 5e-4
print("A: ratio limit", extrap**.5, "L", float(L))
# C_1 = K^2(0,0) and C_2 = K^3(0,0) by integration; s = -1, B = G^2 w/2 with w = exp(-2|x|)
g2 = sp.Rational(1, 4)
Kp = g2*sp.exp(-2*x)/2                  # x - t < 0 has s(x-t) > 0
Km = g2*(1-sp.exp(-2*x)/2)              # other side, x = distance
C1 = 2*sp.integrate(sp.expand(Kp*Km), (x, 0, sp.oo))
conv = sp.expand(Kp*Km)
# K2(d) for d on the decaying side, then C_2 = int K2(d) K(-d)
a = sp.symbols("a", positive=True)


def k(d, sign):
    e = sp.exp(-2*d)/2
    return g2*e if sign > 0 else g2*(1-e)


# K2(a) with total displacement a >= 0 in the decaying direction (sign +) and -a (sign -)
K2p = (sp.integrate(sp.expand(k(t, 1)*k(a-t, 1)), (t, 0, a))
       + 2*sp.integrate(sp.expand(k(a+t, 1)*k(t, -1)), (t, 0, sp.oo)))
K2m = (sp.integrate(sp.expand(k(t, -1)*k(a-t, -1)), (t, 0, a))
       + 2*sp.integrate(sp.expand(k(a+t, -1)*k(t, 1)), (t, 0, sp.oo)))
C2 = sp.integrate(sp.expand(K2p*k(a, -1)), (a, 0, sp.oo))+sp.integrate(sp.expand(K2m*k(a, 1)), (a, 0, sp.oo))
assert sp.simplify(C2-even[1]) == 0 and sp.simplify(K2p.subs(a, 0)-C1) == 0
print("A: C_1, C_2 =", C1, C2)


def grid(amp, r, period=2., per=40, nper=16):
    M = per*nper
    dx = period/per
    xs = np.arange(M)*dx
    q = 1+amp*np.cos(2*np.pi*xs/period)+.4*amp*np.cos(4*np.pi*xs/period+1)
    one_step = np.roll(np.eye(M), 1, axis=0)
    S = (2*np.eye(M)-one_step-one_step.T)/dx**2+np.diag(q)
    G = np.linalg.inv(S)/dx
    d = np.diag(G)
    gg = np.outer(d, d)
    w = G*G/gg
    B = sum((-1)**(p+1)*f(r)**2/(f(r+p)*f(r-p))*w**p for p in range(1, r+1))*gg**r
    i = np.arange(M)
    diff = (-1)**r*(i[:, None]-i[None, :])
    K = np.where(diff > 0, B, np.where(diff == 0, .5*gg**r, gg**r-B))/f(r)**2
    K[abs(diff) >= M//2] = 0
    mid = slice(M//2-per//2, M//2+per//2)
    P, mean, one = K.copy(), [], []
    for _ in range(24):              # spread of the path well inside the window
        D = np.diag(P)[mid]
        mean.append(D.mean())
        one.append(D[3])
        P = P@K*dx
    return np.array(mean), np.array(one)


for amp, r in ((0., 1), (.6, 1), (.6, 2)):
    limits = []
    for per in (24, 48):
        mean, one = grid(amp, r, per=per, nper=22)
        ra, rb = mean[1:]/mean[:-1], one[1:]/one[:-1]
        n = len(ra)
        limits.append(n*ra[-1]-(n-1)*ra[-2])   # ratio L (1 - a/n + ...)
        assert (np.diff(ra) > 0).all() and abs(ra[-1]/rb[-1]-1) < 1e-3
    lim = (4*limits[1]-limits[0])/3            # second-order grid error
    print(f"B: amplitude {amp}, m = {2*r}: last ratios {ra[-1]:.6f} (mean), {rb[-1]:.6f} (one point), "
          f"limits {limits[0]:.5f}, {limits[1]:.5f}, extrapolated {lim:.5f}")
    if amp == 0:
        assert abs(lim/float(L)-1) < 1e-3
print("PASS")

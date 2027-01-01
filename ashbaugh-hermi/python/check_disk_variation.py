"""Floating-point check of the coefficient Q_{n,t} in notes/disk-window.md, independent of its derivation.

Solve the Dirichlet problem on the image of the unit disc under w + eps w^(n+1), scale to the area of the disc,
and compare the second difference of the Riesz sum in eps with sigma * Q_{n,t}. Includes the split clusters n = 2m."""
import numpy as np
from scipy.special import eval_jacobi, jn_zeros, jv, jvp, roots_legendre


def Q(n, t, z):
    s = 0
    for m in range(int(z**.5)+1):
        for k in jn_zeros(m, int(z**.5)+2):
            x = k*k
            if x >= z:
                break

            def D(q):
                return 1. if q == m else k*jvp(q, k)/jv(q, k)
            s -= (1+(m > 0))*x*(1+(D(m+n)+D(abs(m-n)))/2)*(z-x)**(1+t)
            if n == 2*m:
                s += (1+t)*x*x*(z-x)**t
    return s


K = 22
Mx = 34
X, W = roots_legendre(90)
r = (X+1)/2
w = W/2*r


def basis(m):
    m = abs(m)

    def g(r):
        return np.array([r**m*(1-r*r)*eval_jacobi(k, 2, m, 2*r*r-1) for k in range(K)])
    P = g(r)
    dP = []
    for k in range(K):
        J = eval_jacobi(k, 2, m, 2*r*r-1)
        dJ = 0 if k == 0 else .5*(k+m+3)*eval_jacobi(k-1, 3, m+1, 2*r*r-1)*4*r
        dP.append((m*r**(m-1) if m else 0*r)*(1-r*r)*J+r**m*(-2*r)*J+r**m*(1-r*r)*dJ)
    return P, np.array(dP)


B = {m: basis(m) for m in range(Mx+1)}
# orthonormalise against stiffness: G = I
T = {}
for m in B:
    P, dP = B[m]
    A = (dP*w)@dP.T+(P*(w*m*m/r**2))@P.T
    L = np.linalg.cholesky(A)
    T[m] = np.linalg.solve(L, P)


def riesz(n, e, z, sig):
    tot = 0
    area = 1+(n+1)*e*e
    # angular classes mod n (signed orders)
    for c in range(n):
        ms = [m for m in range(-Mx, Mx+1) if (m-c) % n == 0]
        N = len(ms)
        M = np.zeros((N*K, N*K))
        for i, a in enumerate(ms):
            Pa = T[abs(a)]
            M[i*K:(i+1)*K, i*K:(i+1)*K] = (Pa*(w*(1+(n+1)**2*e*e*r**(2*n))))@Pa.T
            if i+1 < N:
                b = ms[i+1]
                o = (Pa*(w*(n+1)*e*r**n))@T[abs(b)].T
                M[i*K:(i+1)*K, (i+1)*K:(i+2)*K] = o
                M[(i+1)*K:(i+2)*K, i*K:(i+1)*K] = o.T
        mu = np.linalg.eigvalsh(M)
        lam = area/mu[mu > 1e-9]
        lam = lam[(lam > 0)&(lam < z)]
        tot += ((z-lam)**sig).sum()
    return tot


for z in (60., 200., 330.):
    for n in (2, 3, 4, 6):
        for t in (0., .3372316, 1.):
            s = 2+t
            R0 = riesz(n, 0, z, s)

            def g(e):
                return (riesz(n, e, z, s)+riesz(n, -e, z, s)-2*R0)/(2*e*e*s)
            h = .002
            a, b = g(h), g(h/2)
            d = (4*b-a)/3
            q = Q(n, t, z)
            assert abs(d/q-1) < 1e-5
            print(z, n, round(t, 3), "difference quotient %.6g" % d, "formula %.6g" % q, "rel %.1e" % abs(d/q-1))
print("PASS")

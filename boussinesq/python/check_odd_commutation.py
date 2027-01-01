"""Odd-order double commutation. Exact nonconstant jets and free Green matrices.

Use unrestricted local solutions, setting the integral constant by the
boundary form. The local calculation need not impose decay. For the free
global test select the larger decaying space and solve jump systems on the
transformed basis. The integral to the left is signed.
"""
from math import comb

import numpy as np
import sympy as sp

I = sp.I


def product(u, v, j):
    return sp.expand(sum(comb(j, l)*u[l]*v[j-l] for l in range(j+1)))


def exact(n, zero):
    # H = i d^n + i(q d + q'/2) + V. Arrays are derivatives, not coefficients.
    k = n//2
    lam = 3+2*I
    q = [sp.Integer(j+2) for j in range(n+2)]
    v = [(-1)**j*(j+3) for j in range(n+2)]
    f = [sp.Integer(j+1)+I*(j % 3) if j >= zero else sp.S.Zero for j in range(n)]
    h = [sp.S.Zero]*(n+1)
    h[n], h[1], h[0] = I, I*q[0], v[0]+I*q[1]/2
    f.append(sp.expand((lam*f[0]-h[0]*f[0]-h[1]*f[1])/I))
    g = [sp.conjugate(t) for t in f]
    boundary = q[0]*g[0]*f[0]+sum((-1)**r*g[r]*f[n-1-r] for r in range(n))
    tau = [sp.expand(-boundary/4)]+[-product(f, g, j) for j in range(n)]
    assert tau[0] != 0
    b = []
    for j in range(n+1):
        b.append(sp.expand((f[j]-sum(comb(j, l)*b[l]*tau[j-l] for l in range(j)))/tau[0]))
    new = h.copy()
    for j in reversed(range(n)):
        # coefficient of u^(j) in d^r (b integral(g u)) after dropping b^(r) integral
        def local(r, j=j):
            return -sum(comb(r, l)*comb(r-l-1, j)*b[l]*g[r-l-1-j] for l in range(r-j))
        flux = I*((-1)**(n-1-j)*g[n-1-j]+(q[0]*g[0] if j == 0 else 0))
        new[j] = sp.expand(h[j]+b[0]*flux+sum(new[r]*local(r) for r in range(j+1, n+1)))
    assert new[n-1] == 0
    assert sp.expand(new[n-2]-h[n-2]+I*n*product(b, g, 1)) == 0
    assert sp.expand(sum(new[r]*b[r] for r in range(n+1))-sp.conjugate(lam)*b[0]) == 0
    if zero == k:
        assert sp.expand(-I*n*product(b, g, 2*k)-4*I*n*(-1)**k*comb(2*k, k)) == 0


def green(n, sign):
    k = n//2

    def roots(z):
        return np.exp((np.log(-1j*z)+2j*np.pi*np.arange(n))/n)
    lam = .4+sign*1.2j
    r = roots(lam)
    end = 1 if sum(r.real < 0) == k+1 else -1
    r = r[end*r.real < 0]
    sites = np.linspace(-1, 1, k)
    c = np.linalg.svd(np.exp(np.outer(sites, r)))[2][-1].conj()
    z = -.8+.6j
    w = roots(z)

    def basis(x):
        a = c*np.exp(r*x)
        f = np.array([a@(r**j) for j in range(n)])
        tau = [-np.sum(np.outer(a, a.conj())/(r[:, None]+r.conj()))]
        assert end*tau[0].real > 0 and abs(f[0]) < 1e-12
        b = []
        for j in range(n):
            b.append((f[j]-sum(comb(j, l)*b[l]*tau[j-l] for l in range(j)))/tau[0])
            tau.append(-sum(comb(j, l)*f[l]*f[j-l].conjugate() for l in range(j+1)))
        y = np.exp(w*x)
        raw = np.array([w**j*y for j in range(n)])
        phi = [-y*(a.conj()[:, None]/(r.conj()[:, None]+w)).sum(axis=0)]
        for j in range(n-1):
            phi.append(-sum(comb(j, l)*f[l].conjugate()*raw[j-l] for l in range(j+1)))
        return np.array([raw[j]-sum(comb(j, l)*b[l]*phi[j-l] for l in range(j+1))
                         for j in range(n)])

    for y in sites:
        jump = np.zeros(n, complex)
        jump[-1] = -1j
        coeff = np.linalg.solve(basis(y), jump)
        free = np.linalg.solve(np.array([w**j*np.exp(w*y) for j in range(n)]), jump)
        for x in sites:
            mask = w.real < 0 if x >= y else w.real > 0
            assert abs(basis(x)[0, mask]@coeff[mask]-np.exp(w[mask]*x)@free[mask]) < 2e-9


def main():
    for n in (3, 5, 7, 9):
        for zero in (0, n//2):
            exact(n, zero)
        for sign in (-1, 1):
            green(n, sign)
    print("ALL PASS")


if __name__ == "__main__":
    main()

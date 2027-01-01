"""VII. Verify graded brackets for two controls and the zero threshold tail.

Use Gaussian integer matrices for sample orders and formal binomial
correlations for all orders. Test the scaled Euler graph normalization
numerically in the modified jet, including a nontrivial block transfer.
"""
from math import comb

import numpy as np
import sympy as sp


def trace_word(n, d, entries):
    """Start in degree d+1. Repeated bracketing with the upper shift."""
    v = [0]*(n-1-d)
    offset = (len(v)-len(entries))//2
    v[offset:offset+len(entries)] = entries
    shift = sp.eye(n)[1:, :]
    shift = shift.col_join(sp.zeros(1, n))
    a = (d+1)//2
    mat = sp.zeros(n)
    for j, x in enumerate(v):
        mat[j+d+1, j] = x
    flux = sp.zeros(n)
    for j in range(n):
        flux[j, n-1-j] = (-1)**j
    assert (flux*mat+mat.conjugate().T*flux).is_zero_matrix
    for _ in range(d+1-a):
        mat = shift*mat-mat*shift
    return mat, shift


def brackets():
    for n in [5, 7, 9, 11, 15]:
        for d in range(2, n-2):
            if d % 2 == 0:
                a = d//2
                u, shift = trace_word(n, d, [1, 1])
                v, _ = trace_word(n, d, [sp.I, -sp.I])
                tr = sp.trace(shift**d*(u*v-v*u))
                assert tr == (-1)**(a+1)*sp.I*2*a*(2*a+3), (n, d, tr)
            else:
                a = (d+1)//2
                b = 2*a+1
                for x, y in [(1, 0), (0, 1), (1, 1)]:
                    u, shift = trace_word(n, d, [sp.I*x, sp.I*y, sp.I*x])
                    h = u*shift-shift*u
                    tr = sp.trace(shift**d*(u*h-h*u))
                    q = ((2*b+comb(b, 3))*x*x-2*(1+comb(b, 2))*x*y+b*y*y)
                    assert tr == 2*(-1)**(a+1)*q, (n, d, tr, q)


def correlations():
    # For v=(1-z)^h times a short polynomial, the coefficient of z^j in
    # v(z)v(1/z) gives the lag-j correlation. Work only at the two end lags.
    a, x, y, z = sp.symbols("a x y z")
    b = 2*a+1
    tri = x+y*z+x*z**2
    r = sum((-z)**j*sp.binomial(b, j) for j in range(4))
    # [z^3] (1-z)^(2a+1) (x+yz+xz²)^2
    q = (2*b+sp.binomial(b, 3))*x**2-2*(1+sp.binomial(b, 2))*x*y+b*y**2
    assert sp.expand((r*tri**2).expand().coeff(z, 3)+q) == 0
    # [z²] (1-z)^(2a+2) (1-z²)
    assert sp.expand_func(sp.binomial(2*a+2, 2)-1-a*(2*a+3)).expand() == 0
    t = sp.Symbol("t")
    det = b*(2*b+sp.binomial(b, 3))-(1+sp.binomial(b, 2))**2
    assert all(v < 0 for v in sp.Poly(sp.expand_func(det).subs(a, t+2), t).all_coeffs())


def euler(n):
    # x^s with z=s-k. Large gamma separates left/right exponents.
    k = n//2
    gamma = (-1)**k*(4*k+3)**(2*k)/2
    p = np.poly1d([1.])
    for j in range(1, k+1):
        p *= np.poly1d([1., 0., -float(j*j)])
    roots = np.r_[np.roots(p+2*gamma), 0j]+k
    roots = roots[np.argsort(roots.real)]
    assert roots[k-1].real < -.5 and abs(roots[k]-k) < 1e-9
    v = np.ones((n, n), complex)
    for j in range(1, n):
        v[j] = v[j-1]*(roots-j+1)
    v[-1] += gamma
    # The flip is its own inverse and interchanges the two endpoint flags.
    flip = np.eye(n)[::-1]
    frame = np.linalg.solve(v[:k, :k].T, v[:, :k].T).T
    frame[:k] = np.eye(k)

    def graph(weighted):
        coeff = np.linalg.solve(v, weighted)
        return np.linalg.solve(coeff[:k].T, coeff[k:].T).T

    limit = graph(np.eye(n)[:, -k:])
    rows, cols = np.arange(n)[:, None], np.arange(k)[None, :]
    errors = []
    for r in (100., 1000., 10000.):
        right = frame*(r+1)**(cols-rows)
        weighted = (flip@right)*r**(rows-(n-1-cols))
        errors.append(np.linalg.norm(graph(weighted)-limit)/np.linalg.norm(limit))
    assert errors[2] < errors[1] < errors[0] and errors[2] < 1e-4, errors



def reversal():
    # Direct high precision propagation in scaled coordinates. The inverse
    # similarity amplifies roundoff by delta^(-(n-1)).
    import mpmath as mp
    with mp.workdps(100):
        for n in (3, 5, 7, 9):
            shift = mp.matrix(n)
            f = mp.matrix(n)
            y = mp.matrix(n)
            y[n-1, 0] = 1j
            for j in range(1, n):
                shift[j-1, j] = 1
                f[j, j-1] = j*(n-j)
            target = mp.expm(f/4)
            assert mp.norm(mp.expm(2*mp.pi*(shift-f))-mp.eye(n)) < mp.mpf('1e-80')
            for lam in (-2, 0, 3):
                errors = []
                for delta in (mp.mpf('1e-3'), mp.mpf('1e-5')):
                    d = mp.diag([delta**(-j) for j in range(n)])
                    inv = mp.diag([delta**j for j in range(n)])
                    a = shift-f-lam*delta**n*y
                    gen = shift-lam*y-f/delta**2
                    assert mp.norm(d*a*inv-delta*gen) < mp.mpf('1e-75')
                    pulse = d*mp.expm((2*mp.pi-delta/4)*a)*inv
                    errors.append(mp.norm(pulse-target)/mp.norm(target))
                assert errors[1] < errors[0]/50 and errors[1] < .001, errors


def main():
    reversal()
    correlations()
    brackets()
    for n in (3, 5, 7, 9):
        euler(n)
    print("ALL PASS: periodic reversal, graded traces, sign polynomial and Euler graph")


if __name__ == "__main__":
    main()

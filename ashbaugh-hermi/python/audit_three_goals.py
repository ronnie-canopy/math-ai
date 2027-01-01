"""Codex. Exact endpoint arithmetic and exploratory tests for notes/three-goals.md."""
from fractions import Fraction as Q
from math import factorial

import numpy as np
from flint import arb, ctx

ctx.prec = 140
B = Q(178, 125)
assert arb.pi()*arb(1).exp()/6 < arb(178)/125
for d, r, l, h, a in zip(range(2, 10), [319, 385, 451, 515, 579, 642, 705, 768],
                      [18, 25, 32, 38, 44, 50, 55, 61],
                      [401, 470, 522, 563, 597, 626, 651, 672],
                      [667, 603, 545, 492, 445, 402, 363, 328]):
    n = Q(d+2, 2)
    R, D, T = [Q(v, 1000) for v in (r, h, a)]
    z = Q(70*d, 9)
    # R is an upper bound on the squared radius.
    k = (d+1)//2
    g = factorial(k) if d % 2 == 0 else Q(factorial(2*k), 4**k*factorial(k))
    assert g*g < R**d * Q(314159, 100000)**(d-d % 2)
    assert (l*R)**3 < 4*d**3*n*(n+1)
    assert n*l > (n-1)*z+B*d
    assert 12*z*R*D**2 < d*d*(d+2)*(1-D)
    assert T**2 < (1-B*d/z)**(d+2)
    assert h+a >= 1000
    print(d, 'endpoint lower sum', h+a, '/1000')
d = 10
z = arb(70)*d/9
R = arb(120)**(arb(1)/5)/arb.pi()
assert 20/(10+(100+4*z*R).sqrt()) + (1-arb.pi()*arb(1).exp()*d/(6*z))**6 < 1
print('d=10 fails the common endpoint as expected')
for j in range(1, 101):
    x = arb(j)/101
    u = x.sqrt()
    q = ((1+u)*(1+u).log()-(1-u)*(1-u).log())/u-2
    assert q.exp() < 1-x/3-2*x*x/45
print('100 entropy samples passed')
rng = np.random.default_rng(731)
for _ in range(200):
    m = 5
    w = rng.uniform(size=(m, m))
    w = w+w.T
    A = np.linalg.inv(np.eye(m)+np.diag(w.sum(1))-w)
    H = rng.normal(size=(m, 2, 2))
    H = (H+H.transpose(0, 2, 1))/2
    e, U = np.linalg.eigh(H)
    P = (U*np.exp(e[:, None, :]))@U.transpose(0, 2, 1)
    C = np.kron(A, np.eye(2))

    def block(X):
        return np.einsum('ij,ikl->ikjl', np.eye(m), X).reshape(2*m, 2*m)
    G = block(H)
    sign, ld = np.linalg.slogdet(np.eye(2*m)+C@(block(P)-np.eye(2*m)))
    loss = (ld-np.trace(C@G))/2
    V = np.trace(C@G@G-C@G@C@G)
    pair = sum(A[i, j]**2*np.sum((H[i]-H[j])**2) for i in range(m) for j in range(i))
    assert abs(V-pair-np.diag(A-A@A)@np.sum(H*H, axis=(1, 2))) < 1e-10
    r = max(0, e.max())-min(0, e.min())
    assert sign == 1 and (np.expm1(-r)+r)*V/(2*r*r) <= loss <= (np.expm1(r)-r)*V/(2*r*r)
print('200 matrix tests passed (floating point)')

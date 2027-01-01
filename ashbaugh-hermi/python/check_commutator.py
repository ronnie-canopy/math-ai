"""Finite-dimensional test of (1)-(3) in notes/cluster-gap.md on intervals and boxes.

The energy scale is p = d/2, as in the note. The sine matrices are explicit. Quadrature and truncation are floating
point, so this is a diagnostic and not a certificate. It tests the inequalities before the limit of large d.
"""
from itertools import product
from math import gamma, pi, sqrt

import numpy as np


def sine(l, N):
    n = np.arange(1, N+1)
    I, J = np.meshgrid(n, n, indexing='ij')
    odd = (I+J) % 2 == 1
    gap = np.where(odd, I**2-J**2., 1.)
    X = np.where(odd, -8*l*I*J/pi**2/gap**2, 0.)
    np.fill_diagonal(X, l/2)
    return (pi*n/l)**2, X, np.where(odd, 4*I*J/(l*gap), 0.)


def run(sides, N):
    d = len(sides)
    p, V = d/2, np.prod(sides)
    M = V*(4*pi)**-p/gamma(p+1)*p**p
    data = [sine(l, N) for l in sides]
    idx = np.array(list(product(range(N), repeat=d)))
    lam = sum(data[a][0][idx[:, a]] for a in range(d))
    x = lam-p
    F = np.clip(1-x/2, 0, 1)
    act = np.where(F > 0)[0]
    E2 = W = cross = 0
    for a in range(d):
        same = np.ones((len(act), len(idx)), bool)
        for b in range(d):
            if b != a:
                same &= idx[act][:, None, b] == idx[None, :, b]
        Xa = data[a][1][idx[act][:, a][:, None], idx[:, a][None]]*same
        Da = data[a][2][idx[:, a][None], idx[act][:, a][:, None]]*same
        assert np.allclose(Da, -.5*(lam[None]-lam[act][:, None])*Xa, atol=1e-9)
        Fi, Fj = F[act][:, None], F[None]
        w = np.where(Fj > 0, 1, 2)
        E2 += (w*((Fi-Fj)*Xa+(Fi+Fj)*Da)**2).sum()
        cross += (w*(Fi**2-Fj**2)*Xa*Da).sum()
        W += (Fi*Fj*Da**2).sum()
    # The cross term equals -d sum F^2 up to truncation of the eigenbasis.
    assert abs(cross/(d*(F**2).sum())+1) < 2e-3
    upper = d*F.sum()-2*d*(F**2).sum()+2*(F**2*lam).sum()+2*W
    for s in (0., .5, 1.):
        assert W <= p*np.clip(s-x, 0, None).sum()+2*(p+2)*F[x > s].sum()

    g, wg = np.polynomial.legendre.leggauss(400 if d == 1 else 140)
    q, wq = g*sqrt(p+2), wg*sqrt(p+2)/(2*pi)
    f, y, w = F.reshape((N,)*d), -p, 1.
    n = np.arange(1, N+1)
    for a, l in enumerate(sides):
        k = pi*n/l
        u = sqrt(2/l)*k*(1-(-1.)**n*np.exp(-1j*l*q[:, None]))/(k**2-q[:, None]**2)
        f = np.moveaxis(np.tensordot(abs(u)**2, f, (1, a)), 0, a)
        shape = [-1 if b == a else 1 for b in range(d)]
        y, w = y+(q**2).reshape(shape), w*wq.reshape(shape)
    kernel = np.where(y < 2, (p+y)*(2-y)/2+y*(2-y)**2/4, 0.)
    h, wh = np.polynomial.legendre.leggauss(200)
    t = -p+(h+1)*(p+2)/2
    T = (w*kernel*f).sum()
    norm = M*(wh*(p+2)/2*(p+t)*(1+t/p)**(p-1)*(2-t)**4/16).sum()
    lower = (2*T)**2/norm
    print(f'{sides}: lower bound {lower:.4f} <= ||E||^2 {E2:.4f} <= upper bound {upper:.4f}')
    assert lower <= E2 <= upper


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    run([13.], 1500)
    run([40.3], 2000)
    run([9.1, 11.7], 60)
    run([14., 14.], 70)
    run([5., 30.], 80)
    run([6.3, 7.1, 8.2], 16)
    print('ALL PASS')

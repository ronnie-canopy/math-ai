"""Recovery III #353. Recover relative signs across a free gap.

Use the original potential and its derivative in a Nystrom solve, independent
of the integration by parts in the path bound. Subtract only the corrections
to the free kernel. Subtraction of the full kernels can lose the entire effect.
Four cells include a competing sign on either side of the measured pair.
"""
from itertools import product

import numpy as np
import scipy.linalg as la
from scipy.special import roots_legendre


def profile(x):
    # Compactly supported on [1/8,7/8], asymmetric about the center.
    y = (x-.5)*8/3
    bump = np.exp(1-1/(1-y*y))
    return (1+y/3)*bump, 8/3*bump*(1/3-(1+y/3)*2*y/(1-y*y)**2)


def modes(n):
    p = np.exp(1j*np.pi*np.arange(1, n, 2)/n)
    return p, -1j*p/n


def slow(n):
    p, a = modes(n)
    terms = []
    for k, l, m in product([0, len(p)-1], repeat=3):
        t = a[k]*a[l]*a[m]*(p[k]-p[l])*(p[m]-p[l])/4
        terms.append(t)
    angle = np.pi/n
    want = 4*np.sin(angle)*np.cos(angle)**2/n**3
    assert abs(2*sum(terms)-want) < 1e-14
    return want


def gap(n, h, count, reverse=False):
    p, a = modes(n)
    alpha = np.sin(np.pi/n)

    def free(t, order):
        out = sum(v*(1j*z)**order*np.exp(1j*z*np.abs(t)) for z, v in zip(p, a, strict=True))
        if order == 1:
            out *= np.sign(t)
        assert abs(out.imag).max() < 2e-14
        return out.real

    grid, w = roots_legendre(count)
    nodes = .5+3/8*grid
    w = w*3/8/h
    b, db = profile(nodes)
    if reverse:
        db = b+(nodes-.5)*db
        b = (nodes-.5)*b
    expect = slow(n)*h**(2*n-2)
    for dist in (2-nodes, nodes+1):
        expect *= np.dot(w*b, np.exp(-2*alpha*dist/h))
    assert (expect < 0) == reverse
    t = np.concatenate([(nodes+3*k-2)/h for k in range(-1, 3)])
    diff = t[:, None]-t[None, :]
    k0, k1 = free(diff, 0), free(diff, 1)
    u, du = free(t, 0), free(t, 1)
    # u = g + i h^(n-1) g * (b u' + h b'/2 u). Solve for the source.
    vals = []
    for signs in [(1, 1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)]:
        v, dv = [np.kron(signs, w*f) for f in (b, h*db/2)]
        mat = v[:, None]*k1+dv[:, None]*k0
        rhs = v*du+dv*u
        factor = 1j*h**(n-1)
        sol = la.solve(np.eye(len(t))-factor*mat, rhs)
        vals.append((factor*(u @ sol)).real)
    return (np.array(vals[1:])-vals[0])/(-2*expect)


def main():
    for n in range(4, 42, 2):
        slow(n)
    for n, h in [(4, .19), (6, .10), (8, .075)]:
        coarse, fine = (gap(n, h, count) for count in (64, 112))
        print(n, 'normalized differences', fine, 'grid drift', max(abs(fine-coarse)))
        assert max(abs(fine-1)) < .002, (n, fine)
        assert max(abs(fine-coarse)) < .0001, (coarse, fine)
    assert max(abs(gap(4, .16, 112, reverse=True)-1)) < .002
    print('ALL PASS slow pairs 4 to 40 and four-cell solves at 4, 6, 8')


if __name__ == '__main__':
    main()

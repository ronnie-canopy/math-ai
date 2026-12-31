"""More sites than free coefficients in the decaying seed, Part VII.

For a constant lower term, count zeros around a simultaneous resonance
of all conjugate pairs. Factor out the optimal exponential in each
permutation before summing to avoid underflow and ill conditioning.
"""
from itertools import permutations

import numpy as np


def count(n, index):
    k = n//2
    sigma = (-1)**(k+1)
    roots = np.exp(1j*(np.arange(n)*2+(sigma < 0))*np.pi/n)
    roots = sorted(roots[roots.real < 0], key=lambda r: (round(r.real, 8), r.imag))
    assert len(roots) == k+1
    pairs = list(range((k+1) % 2, k, 2))
    steps = np.ones(k)
    for j in pairs:
        assert abs(roots[j].conjugate()-roots[j+1]) < 1e-12
        steps[j] = 1/roots[j+1].imag
    x = np.r_[0., steps.cumsum()]
    alpha = np.array(roots)
    leading = alpha.real@x
    center = np.pi*index
    r = center+3/center*np.exp(2j*np.pi*np.arange(257)/256)
    w = np.tile(alpha, (len(r), 1))
    # H = i(d^n+d^(n-2)), exponents r*w at energy i*sigma*r^n
    for _ in range(4):
        w -= (w**n+w**(n-2)/r[:, None]**2-sigma)/(n*w**(n-1)+(n-2)*w**(n-3)/r[:, None]**2)
    assert np.max(abs(w**n+w**(n-2)/r[:, None]**2-sigma)) < 1e-12
    full = np.zeros_like(r)
    blocks = np.zeros_like(r)
    for perm in permutations(range(k+1)):
        sign = (-1)**sum(a > b for j, a in enumerate(perm) for b in perm[j+1:])
        term = sign*np.exp(r*(w[:, perm]@x-leading))
        full += term
        if abs(alpha.real[list(perm)]@x-leading) < 1e-10:
            blocks += term
    assert np.min(abs(blocks)) > .1/center**len(pairs)
    assert np.max(abs(full-blocks)) < 1e-8*np.min(abs(blocks))
    phases = np.angle(full[1:]/full[:-1])
    assert max(abs(phases)) < .2
    assert abs(phases.sum()/(2*np.pi)-len(pairs)) < 1e-7
    print(n, index, "sampled winding", len(pairs))


def main():
    for n in (3, 5, 7, 9, 11):
        for index in (60, 90):
            count(n, index)
    print("ALL PASS")


if __name__ == "__main__":
    main()

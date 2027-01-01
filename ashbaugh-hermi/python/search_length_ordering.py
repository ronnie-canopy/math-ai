"""Search for a large motion whose cost grows with the length of the interval.
For Lotfi Hermi. Exploratory floating point only, it proves nothing. Requires NumPy.

The path b rests for a time tau_i at position p_i and then jumps to p_{i+1}, with total time 1.
Then Z_b is the trace of the product of exp(-tau_i E) S(p_{i+1}-p_i) in the sine basis, where
S(h) holds the overlaps of a mode with a shifted mode. Such a path has infinite free cost but a
finite cost C as long as the rest positions overlap. The script reports the largest value of
d log C / d log D. A positive value with C >= 0.02 would be a counterexample.
"""
import sys
import time
from math import pi

import numpy as np

MODES = int(sys.argv[1]) if len(sys.argv) > 1 else 44
SECONDS = float(sys.argv[2]) if len(sys.argv) > 2 else 20
k = np.arange(1, MODES+1.)
a, b = np.meshgrid(k, k, indexing='ij')


def cosine(c, lo, hi, phase):
    zero = abs(c) < 1e-12
    d = np.where(zero, 1, c)
    return np.where(zero, (hi-lo)*np.cos(phase), (np.sin(c*hi+phase)-np.sin(c*lo+phase))/d)


def shift(D, h):
    lo, hi, p = max(0, h), min(D, D+h), pi/D
    if hi <= lo:
        return np.zeros((MODES, MODES))
    return (cosine((a-b)*p, lo, hi, b*p*h)-cosine((a+b)*p, lo, hi, -b*p*h))/D


def survival(D, tau, pos):
    energy, m = (pi*k/D)**2, np.eye(MODES)
    for i in range(len(tau)):
        m = (m*np.exp(-tau[i]*energy))@shift(D, pos[(i+1) % len(tau)]-pos[i])
    return np.trace(m)/np.exp(-energy*sum(tau)).sum()


def slope(D, tau, pos, e=1e-4):
    r = [survival(D*s, tau, pos) for s in (1-e, 1+e)]
    if min(r) < 1e-9 or max(r) > .98:
        return None
    c = -np.log(r)
    return (np.log(c[1])-np.log(c[0]))/(2*e)


if __name__ == '__main__':
    rng, start, found = np.random.default_rng(3), time.time(), []
    while time.time()-start < SECONDS:
        n = rng.integers(2, 6)
        tau = np.maximum(rng.dirichlet(np.ones(n)), .03)
        tau /= tau.sum()
        D = np.exp(rng.uniform(np.log(.8), np.log(7)))
        pos = np.cumsum(rng.normal(size=n))*rng.choice([.1, .4, 1.])*D/2
        s = slope(D, tau, pos)
        if s is not None:
            found.append((s, D))
    found.sort(reverse=True)
    print(len(found), 'motions, largest slopes', [(round(float(s), 4), round(float(D), 3)) for s, D in found[:3]])
    print('positive slopes', sum(s >= 0 for s, _ in found))

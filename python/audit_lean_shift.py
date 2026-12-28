"""Independent floating point diagnostic for Lotfi Hermi. No interval guarantees.

Run with scipy and numpy. Recompute all heat tests from the radial order,
the harmonic dimension formula and the Taylor coefficients of the Riesz tail.
"""
import ast
from fractions import Fraction
from hashlib import sha256
from math import comb, factorial, gamma, exp
from pathlib import Path
import re

import numpy as np
from scipy.optimize import brentq
from scipy.special import binom, jv, gammaincc


def roots(nu, limit):
    mesh = np.arange(max(1., nu), limit + .5, .25)
    values = jv(nu, mesh)
    return [brentq(lambda x: jv(nu, x), mesh[i], mesh[i+1])
            for i in np.flatnonzero(np.signbit(values[1:]) != np.signbit(values[:-1]))]


def audit(src, d, start, end, cutoff):
    p = d / 2
    s = 1 + 2 / p
    weyl = 4 * gamma(p+1)**(2/p)
    tables = [ast.literal_eval(re.search(
        rf'def {name}{d} : List .*? :=\s*(\[\[.*?\]\])', src, re.S)[1])
        for name in ('n', 'z')]
    nodes, left = tables
    assert len(nodes) == len(left)
    energies, weights = [], []
    tested = 0
    for l in range(128):
        zeros = roots(l+p-1, 128)
        if l == 0:
            ground = zeros[0]**2
        if l < len(nodes):
            row = nodes[l]
            assert row[-1] >= 16384*cutoff
            actual = [x for x in zeros if x*16384 <= row[-1]]
            assert len(actual) == len(left[l]), (d, l, actual, left[l])
            for x, a in zip(actual, left[l]):
                assert a < 16384*x < row[row.index(a)+1], (d, l, x, a)
                tested += 1
        mult = comb(l+d-1, d-1) - (comb(l+d-3, d-1) if l >= 2 else 0)
        energies.extend(x*x for x in zeros)
        weights.extend([mult]*len(zeros))
    targets = []
    heat = []

    def test(a, b, x, t, y=1.):
        assert t*128**2 > 100
        z = np.dot(weights, np.exp(-t*np.array(energies)))
        target = ground + p/(p+1)*weyl*(b**(1/p)-1)
        targets.append((x/t-target, b))
        # Taylor coefficients of (s-1)^2 (1+u/s)^(p+2) - (s-1+u)^2.
        tail = sum(((s-1)**2*binom(p+2, i)/s**i - (i == 2))
                   * factorial(i)/(2*x**(i-2)) for i in range(2, int(p+2)+1))
        lower = exp(-x*(a-(a-1)*y)) + (a-1)*exp(-x*y) + a*exp(-s*x)*tail
        heat.append((lower-z, a))
        if y != 1:
            if d == 4:
                assert y < 2**(1/p)*ground/target
            else:
                assert abs(a-(a-1)*y-.9) < 1e-12
                u = s-1
                full = (u*u*gamma(p+3)*gammaincc(p+3, s*x)/(2*x**p*s**(p+2))
                        - exp(-s*x)*(1+x*u+(x*u)**2/2))
                raw = np.dot(weights, np.exp(-(x/target)*np.array(energies)))
                gap = lower+a*(full-exp(-s*x)*tail)-raw
                assert gap > lower-z
                print(f'  full tail at exact target k={a} gap {gap:.10g}')
            print(f'  special k={a} heat gap {lower-z:.10g}')

    # First high index. The exact scalar criterion is z D(z) >= (p+1) A.
    shift = ground - p/(p+1)*weyl
    energy = shift+weyl*(end+1)**(1/p)
    deficit = 2*d/(d+(d*d+48*energy/(d+2))**.5)
    assert energy*deficit > (p+1)*shift
    blocks = re.findall(rf'def b{d}_\d+ : List Blk := \[(.*?)\]', src, re.S)
    next_index = start
    for body in blocks:
        for line in re.findall('⟨(.*?)⟩', body):
            a, b, x, t, r = map(Fraction, line.split(', '))
            assert next_index == a <= b and b.denominator == 1 and r**d >= b**2
            next_index = int(b)+1
            test(int(a), int(b), float(x), float(t))
    assert next_index == end+1
    count = len(heat)
    special = re.findall(rf'theorem special{d}_(\d+) : D{d}.test₂ (\d+) \((.*?)\) \((.*?)\) \((.*?)\)', src)
    assert len(special) == max(0, d-3)
    for k, a, y, x, t in special:
        assert k == a
        test(int(k), int(k), float(Fraction(x)), float(Fraction(t)), float(Fraction(y)))
    print(f'd={d} cells={tested} blocks={count} min heat gap {min(heat)[0]:.9g} '
          f'at k={min(heat)[1]} min target slack {min(targets)[0]:.9g} at k={min(targets)[1]}')
    assert min(heat)[0] > 0 and min(targets)[0] > 0


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    source = (Path(__file__).resolve().parents[1]/'lean/Shift.lean').read_text()
    print('Shift.lean SHA256', sha256(source.encode()).hexdigest())
    for case in [(2, 2, 11, 18), (3, 3, 48, 22), (4, 5, 213, 26), (5, 6, 1031, 32)]:
        audit(source, *case)

"""Exact and interval checks for #261.

Evaluate the canonical pencil on all six ramification points of each
certified nodal model. Check a finite instance of the primitive lattice
obstruction and the local pole cancellation, not a period integral.
"""
from itertools import combinations, product
from math import gcd, prod

import sympy as sp
from check_interval_certificate import CONTINUED, ENDS, SECOND, SEEDS, certify
from flint import arb, ctx, fmpq
from sympy.ntheory.modular import crt


def rational(q):
    r = sp.Rational(q)
    return fmpq(int(r.p), int(r.q))


def pencil(ends, seeds):
    count = 0
    for center, radius in certify(ends, seeds):
        a, b, d, f, g, h, j, node = [arb(rational(t), rational(radius)) for t in center]

        def eta(t, a=a, b=b, d=d, f=f, g=g, h=h, j=j):
            # The double root of y^3 + A y + B is -3B/(2A).
            A = a+t*(b+t*d)
            B = f+t*(g+t*(h+t*(j+t)))
            assert 0 not in A
            return -3*B/(2*A)
        y0 = eta(node)
        cols = [(eta(t)-y0, t-node) for t in (arb(rational(e)) for e in ends)]
        for (x, y), (u, v) in combinations(cols, 2):
            assert 0 not in x*v-y*u
            count += 1
    assert count == 135


def obstruction():
    shifts = list(product(range(-2, 3), repeat=2))
    primes = list(sp.primerange(2, 100))[:len(shifts)]
    z = [int(crt(primes, [-s[i] for s in shifts])[0]) for i in range(2)]
    for p, (i, j) in zip(primes, shifts, strict=True):
        assert gcd(z[0]+i, z[1]+j) % p == 0
    # Elementary inclusion-exclusion lower bound in a short interval.
    for n in [6, 210, 2310, 30030]:
        ps = list(sp.factorint(n))
        k = 4**len(ps)+1
        actual = sum(gcd(j, n) == 1 for j in range(12345, 12345+k))
        assert actual >= k*prod(1-sp.Rational(1, p) for p in ps)-2**len(ps) > 0


def braids():
    # Follow both the transpositions and their labels. For edges sharing
    # a vertex, transport, twist three times, and undo transport.
    def step(word, i, inverse=False):
        a, b = word[i:i+2]

        def by(e, s):
            x, y = s[0]
            return (tuple(sorted(y if k == x else x if k == y else k for k in e[0])), e[1])
        word[i:i+2] = [by(b, a), a] if inverse else [b, by(a, b)]

    for n in (3, 5, 7):
        edges = list(combinations(range(n), 2))
        initial = [(e, i) for i, e in enumerate(edges+edges[:3])]
        for i, j in combinations(range(len(initial)), 2):
            if not set(initial[i][0]).intersection(initial[j][0]):
                continue
            w = initial.copy()
            for k in range(i, j-1):
                step(w, k, True)
            for _ in range(3):
                step(w, j-1)
            for k in reversed(range(i, j-1)):
                step(w, k)
            assert [a for a, _ in w] == [a for a, _ in initial]
            assert all(label == (j if k == i else i if k == j else k) for k, (_, label) in enumerate(w))


def main():
    braids()
    with ctx.workprec(192):
        pencil(ENDS, SEEDS)
        pencil(SECOND, CONTINUED)
    obstruction()
    z, v, f, b = sp.symbols('z v f b')
    drift = sp.diff(-v*(f+b*z)/(2*z), z)
    assert sp.simplify(drift-sp.diff(-v*f/(2*z), z)) == 0
    print('ALL PASS 270 certified canonical minors, lattice obstruction, pole identity')


if __name__ == '__main__':
    main()

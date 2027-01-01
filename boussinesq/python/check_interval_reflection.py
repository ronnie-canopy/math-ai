"""XI.3.2. Enumerate labelled covers up to relabelling and check reflection.

The slit model has two extra transpositions over nonreal branch values.
Only the real intervals with one real inverse are stored. At zero a triple
point splits the central one in two. Also check the constant operator,
four genus-two models, and the imaginary coefficient of the wave equation.
No theta-function reconstruction is tested.
"""
from itertools import permutations, product

import sympy as sp

ID = (0, 1, 2)
SWAP = (0, 2, 1)
PERMS = tuple(permutations(ID))
TRANS = [p for p in PERMS if sum(i == j for i, j in enumerate(p)) == 1]


def mul(a, b):
    return tuple(a[j] for j in b)


def conj(a, b):
    return mul(mul(a, b), a)  # here a is an involution


def count(n, kind):
    # Use label 0 for the upper half-plane Weyl section.
    slit = SWAP if kind == 'slit' else ID
    length = n + 1 + int(kind == 'triple')
    accepted = set()
    for word in product([p for p in TRANS if p[0] != 0], repeat=length):
        # A large circle crosses both slits and the two exterior seams.
        mon = mul(mul(word[0], slit), mul(word[-1], slit))
        if any(mon[i] == i for i in ID):
            continue
        if kind == 'triple' and word[n//2] == word[n//2+1]:
            continue
        flips = [a for a in (ID, SWAP) if tuple(conj(a, p) for p in word) == word[::-1]]
        if not flips:
            continue
        assert flips == ([ID] if kind == 'slit' else [SWAP])
        # Compute connected components of the complement of the real locus.
        edges = [(i, 3+p[i]) for p in word for i in ID if p[i] != i]
        edges += [(j+i, j+slit[i]) for i in ID for j in (0, 3)]
        reached = {0}
        for _ in range(6):
            reached |= {v for a, b in edges for u, v in ((a, b), (b, a)) if u in reached}
        assert reached == {0, 4, 5}
        accepted.add(min(word, tuple(conj(SWAP, p) for p in word)))
    return len(accepted)


def main():
    for n in range(1, 13):
        assert count(n, 'ordinary') == (2**(n//2) if n % 2 else 0)
        if n % 2 == 0:
            assert count(n, 'triple') == count(n, 'slit') == 2**(n//2)
    z, t, a, u, v, b = sp.symbols('z t a u v b')
    assert sp.discriminant(z**3-3*a**2*z-t, z) == 27*(4*a**6-t**2)
    # For 0 < u < v the cuspidal plane model has a triple point of the
    # projection on its normalization. Both signs give the same four ends.
    for s in (-1, 1):
        eq = z**3-3*a*t**2*z+t**4+s*u*v*t**2
        disc = sp.discriminant(eq, z).subs(a**3, (v+s*u)**2/4)
        assert sp.expand(disc+27*t**4*(t**2-u**2)*(t**2-v**2)) == 0
        assert sp.expand(eq.subs({t: b**3, z: b**2*z})/b**6).subs(b, 0) == z**3+s*u*v
        # For nonreal extra branch points the double discriminant zero
        # at t=0 is an ordinary node, not a ramification of the normalization.
        r = sp.Rational(s, 10)
        eq = z**3-3*(t**2+r**2)*z+t**4+s*t**2+2*r**3
        assert sp.expand(eq.subs(t, 0)-(z-r)**2*(z+2*r)) == 0
        h = sp.Poly(sp.cancel(-sp.discriminant(eq, z)/(27*t**2)), t)
        assert h.degree() == 6 and h.is_sqf and h.eval(0) != 0
        assert h.count_roots(0, sp.oo) == 2
        assert sp.Poly(h.as_expr().subs(t, sp.I*b), b).count_roots(0, sp.oo) == 1
    # Conjugation and k -> -conj(k) force a2 real and a1 imaginary.
    r, dr, ddr, da2 = sp.symbols('r dr ddr da2', real=True)
    a1, da1, dda1 = sp.I*r, sp.I*dr, sp.I*ddr
    q, dq = -3*sp.I*da1, -3*sp.I*dda1
    q0 = 3*da2-3*sp.I*dda1-sp.I*q*a1-dq/2
    assert sp.simplify(sp.im(q0)) == 0
    print('ALL PASS reflection and connected halves through N=12, cubic models and wave coefficients')


if __name__ == '__main__':
    main()

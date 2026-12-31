"""Paper 0, 10.11–10.12. All orders, including the missing order, on a trigonal triangle.

Exact rational certificates for the three nonvertex orders of the pentagon.
Krasikov Example 2.13 is checked separately with a phase identity and Arb.
The phase inequalities must hold on a whole torus, not just
on a mesh. The test keeps a margin for adding the other terms. In degrees
5,...,32 (m = 3n+2) check all orders simultaneously and prove smoothness by
squarefreeness of a degree-preserving discriminant reduction modulo a prime.
Compare the sharp count with Forsberg, Passare and Tsikh, Propositions 2.4–6.
For the multi-sector construction test exact plane gaps and coefficient errors
for every subset at maximal k. Absence of the inactive orders uses the proof.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd

import sympy as sp
from check_patchwork import area2, heights, lattice, lower_faces
from flint import acb_poly, arb, ctx

# (sign, base-two log of absolute coefficient) in coordinates r=1/z, u=y/z^(n+1).
CORE = {(-1, 3): (1, -4), (0, 0): (-1, 0), (1, 0): (-1, -2),
        (2, 1): (-1, -12), (1, 2): (1, -2), (0, 2): (1, 0), (1, 1): (-1, -4)}
VERTICES = {(-1, 3): (-8, 0), (0, 0): (-2, -2), (1, 0): (6, -2),
            (2, 1): (14, 0), (1, 2): (6, 2)}
E, B = F(1, 16), F(1, 16)
DELTA = F(1, 2**20)
MISSING = (0, 1)


def krasikov():
    # Example 2.13, arXiv:2305.00743. Divide by z^2 w^3 to get
    # w^3 + w^(-3) + 50 Q(z)/z^2. When |z|=1, Q(z)/(2z^2) traces a
    # parabola back and forth. It avoids the disk of radius 1/4.
    c, s = sp.symbols("c s", real=True)
    z, inv = c+sp.I*s, c-sp.I*s
    x = c+s
    q = (inv**2 + 2*sp.I*inv + 2*z - z**2)/2
    assert sp.expand(q - (x + sp.I*(x+1-x**2)) - sp.I*(c**2+s**2-1)) == 0
    assert 1-F(1, 4)-F(1, 4)**2 > F(1, 4) and 100*F(1, 4) > 2
    with ctx.workprec(120):
        roots = acb_poly([1, 2j, 0, 2, -1]).roots(tol=2.0**-80)
        assert len(roots) == 4
        for r, expected in [(arb(2)/3, 1), (arb(3)/2, 3)]:
            lower = 50/r**2
            for root in roots:
                lower *= abs(abs(root)-r)
            assert lower > 2 and sum(abs(root) < r for root in roots) == expected
    print("Krasikov comparison: orders (1,3), (2,3), (3,3)")


def phase_test():
    r, u = sp.symbols("r u", nonzero=True)
    f = sum(sign*sp.Rational(2)**k*r**a*u**j for (a, j), (sign, k) in CORE.items())
    assert sp.expand(f - ((1+4*E*r)*(u**2-1) + E*(u**3/r-r*u) - B*E**2*r**2*u)) == 0
    c, s, d, q = sp.symbols("c s d q", real=True)
    # u=c+is, r=d+iq. Use the conjugate for each inverse on the unit torus.
    g = (1+4*E*(d+sp.I*q))*2*sp.I*s + E*((c+sp.I*s)**2*(d-sp.I*q)-d-sp.I*q) - B*E**2*(d+sp.I*q)**2
    ideal = sp.groebner([c*c+s*s-1, d*d+q*q-1], c, d, s, q, domain=sp.QQ)
    real = -2*E*s*((4-c)*q+s*d)-B*E**2*(1-2*q*q)
    imag = 2*(s*(1+E*(4+c)*d)-E*q*(c*c+B*E*d))
    assert ideal.reduce(sp.expand(sp.re(g)-real))[1] == 0
    assert ideal.reduce(sp.expand(sp.im(g)-imag))[1] == 0

    # Even with an additive error of modulus <= DELTA, Im G=0 implies
    # s/E=A*q+e, 1/2<A<2, |e|<=eta. First bound |s/E| to control c^2.
    low, high = 1-5*E, 1+5*E
    eta = DELTA/(2*E*low)
    assert (1+B*E)/low+eta < 2
    assert (1-(2*E)**2-B*E)/high > F(1, 2)
    # Lower bound for -Re G/E^2. Use (s/E)^2 <= 8 q^2 + 2 eta^2.
    assert 3-16*E-2*B > 0
    assert B-10*eta-4*E*eta**2-DELTA/E**2 > F(1, 20)
    # Neighbouring orders (1,1) and (0,2), respectively.
    assert 2/(64*E)+F(1, 64**2)+64*B*E+DELTA/(64*E) < 1
    assert 1+4*E*5+10*E+2*B*E**2+DELTA < 4
    print("pentagon: missing order and two neighbouring orders stable to 2^(-20)")


def no_oval():
    # On the unit torus at real signs p/u < 0. On every side of the
    # rectangle some sign pair gives a strictly positive value.
    lo, hi = F(3, 4), F(5, 4)
    assert B*E**2 > DELTA
    assert E*(2*lo**2-F(1, 2))-B*E**2/4 > DELTA
    assert E*(2-hi**2/2)-4*B*E**2 > DELTA
    assert min(1/lo-lo, hi-1/hi)-2*E-4*B*E**2 > DELTA
    # Every zero over this rectangle is a graph over r, in all quadrants.
    assert (1-8*E)*(1+1/hi**2)-4*E*hi > F(1, 2)


def excess(a, j):
    return max(0, a-j-1, a+j-3)


def example(n):
    m = 3*n+2
    tri = {(m-i-(n+1)*j, j) for i, j in lattice(n)} | {MISSING}
    assert {p for p in tri if excess(*p) == 0} == set(CORE) | {MISSING}
    outside = tri - set(CORE) - {MISSING}
    coeff = CORE.copy()
    witnesses = VERTICES.copy()
    # A concrete simultaneous extension. In the manuscript the simpler
    # vertex peeling argument works for any containing lattice polygon.
    for a, j in outside:
        coeff[a, j] = (1, -32*(16*excess(a, j)+a*a+j*j-12))
        witnesses[a, j] = (32*(16+2*a), 32*(2*j+(16 if j >= 1 else -16)))
    for v, (x, y) in witnesses.items():
        logs = {(a, j): k+a*x+j*y for (a, j), (_, k) in coeff.items()}
        # Round tiny positive summands UP to avoid huge denominators.
        assert sum(F(2)**max(-64, t-logs[v]) for p, t in logs.items() if p != v) < 1
    for x, y in [(0, 0), (0, 1), (6, 0)]:
        assert sum(F(2)**max(-64, coeff[a, j][1]+a*x+j*y) for a, j in outside) < DELTA
    orders = set(witnesses) | {MISSING, (0, 2), (1, 1)}
    assert orders == tri
    assert sum(1 for a, j in tri if j > 0 and m-a-(n+1)*j > 0 and 3*a+j > 0) == 3*n+1

    # Smoothness in the affine plane. Coefficients have only powers of
    # two in their denominators, the cubic leading coefficient is constant.
    z = sp.Symbol("z")
    for prime in (1009, 1013, 1019, 1021):
        d, c, b, a = [sp.Poly.from_dict({m-x-(n+1)*j: s*pow(2, k, prime)
                                         for (x, j), (s, k) in coeff.items() if j == row}, z, modulus=prime)
                      for row in range(4)]
        disc = b*b*c*c - 4*a*c**3 - 4*b**3*d - 27*a*a*d*d + 18*a*b*c*d
        if disc.degree() == 2*m and disc.is_sqf:
            break
    else:
        raise AssertionError("could not certify smoothness")
    # With the same signs use the triangulation from Paper 0R, Proposition 4.2.
    pts = lattice(n)
    faces = lower_faces(pts, heights(n))
    assert len(set(faces)) == len(faces) and sum(area2(*face) for face in faces) == 3*m
    assert all(gcd(x-u, y-v) == 1 for face in faces for (x, y), (u, v) in combinations(face, 2))
    print(f"m={m}: {len(orders)} orders, {3*n+1} holes, discriminant squarefree mod {prime}")


def sectors(n, k, active):
    """All lattice points in (a,j). The sectors meet only at the common apex
    on this finite set. Test the complete lift, including the omitted orders.
    """
    m = 3*n+2
    points = {(m-i-(n+1)*j, j) for i, j in lattice(n)} | {MISSING}
    apex = (-1, 3)
    cell = set(CORE) | {MISSING}
    small = {apex, (0, 0), (1, 0), MISSING}

    def local(i, p):
        a, j = p
        return a-2*i*(3-j), j

    def plane(i, p):
        a, j = p
        return 6*i*(a+1) - (3-j)*i*(6*i+7)

    def constraints(large):
        return [(0, -1, 0), (-3, -1, 0)] + (
            [(1, -1, 1), (1, 1, 3), (1, 2, 5)] if large else [(3, 2, 3)])

    def linear(line, p):
        return line[0]*p[0]+line[1]*p[1]-line[2]

    groups, coeffs, lift, tangent, baseline = {}, {}, {}, {}, {}
    for p in sorted(points):
        i = max(range(k), key=lambda h: plane(h, p))
        baseline[p] = plane(i, p)
        if p != apex:
            assert all(plane(s, p) < baseline[p] for s in range(k) if i != s)
        a, j = local(i, p)
        groups[p] = i
        rule = max(constraints(i in active), key=lambda r: linear(r, (a, j)))
        d = max(0, linear(rule, (a, j)))
        assert (d == 0) == ((a, j) in (cell if i in active else small))
        if (a, j) != MISSING:
            coeffs[p] = CORE.get((a, j), (1, 0))
        if d:
            lift[p] = 16*d+a*a+j*j-12
            tangent[p] = (16*rule[0]+2*a, 16*rule[1]+2*j)
        else:
            lift[p] = 0

    for i in range(k):
        sector = {local(i, p) for p in points if groups[p] == i or p == apex}
        assert cell <= sector
        assert {local(i, p) for p in points if plane(i, p) == baseline[p] and lift[p] == 0} == (
            cell if i in active else small)
    assert len(points-coeffs.keys()) == k
    # Select the coefficient of the first lift so every external point
    # lies strictly above every other point's supporting plane.
    big = 1
    gaps = []
    for p, (x, y) in tangent.items():
        i = groups[p]
        a, j = local(i, p)
        for q in points-{p}:
            b, lq = local(i, q)
            diff = lift[q]-lift[p]-x*(b-a)-y*(lq-j)
            gap = baseline[q]-plane(i, q)
            if gap == 0:
                assert diff > 0
            else:
                big = max(big, (-diff)//gap+1)
            gaps.append((diff, gap))
    assert all(d+big*g >= 1 for d, g in gaps)
    # At scale 2^(-128) every external order is dominant. Bound the error
    # in all core tori in local coordinates (including the large vertex radii).
    assert len(points)*2**12 < 2**128
    for i in range(k):
        radii = list(VERTICES.values()) + [(0, 0), (0, 1), (6, 0)] if i in active else [
            VERTICES[p] for p in small-{MISSING}]
        for x, y in radii:
            err = 0
            for p, (_, coeff_log) in coeffs.items():
                above = big*(baseline[p]-plane(i, p))+lift[p]
                if above:
                    a, j = local(i, p)
                    err += F(2)**max(-64, -128*above+coeff_log+x*a+y*j)
            assert err < DELTA
    return coeffs


def test_subsets():
    total = 0
    for n in range(1, 11):
        k = (n+1)//2
        fixed = sectors(n, k, set())
        for mask in range(2**k):
            active = {i for i in range(k) if mask & (1 << i)}
            assert sectors(n, k, active) == fixed
            total += 1
    print(f"multi-sector lift: {total} choices with k=ceil(n/2), n=1,...,10")


def main():
    krasikov()
    phase_test()
    no_oval()
    test_subsets()
    for n in range(1, 11):
        example(n)
    print("ALL PASS")


if __name__ == "__main__":
    main()

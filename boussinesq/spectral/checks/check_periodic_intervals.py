"""#260. Exact checks for the moving branch coordinate and the period rank.

The fixed-energy derivative of a regular differential at simple ramification
has a double pole without residue. The elliptic order-five example provides
a separate check on which branch velocities enter. No analytic periods
are evaluated here.
"""
import sympy as sp


def main():
    z, v = sp.symbols("z v")
    f = sum(a*z**j for j, a in enumerate(sp.symbols("a:8")))
    # lambda = e + z^2, e' = v
    drift = -v/(2*z)
    variation = sp.expand(sp.diff(f*drift, z))
    assert variation.coeff(z, -2) == v*f.subs(z, 0)/2
    assert variation.coeff(z, -1) == 0
    # RR for a simple-pole divisor of degree d > 2g-2.
    g, d = sp.symbols('g d')
    assert sp.expand(d-((d+1-g)-1)) == g
    # Finite nonzero critical points on w^2 = e^3-e for #259.
    # dt = ((e+2)R' + 2R + 2w(6e+3)) de/(2w).
    e = sp.Symbol("e")
    r = e**3-e
    h = (e+2)*sp.diff(r, e)+2*r
    critical = sp.Poly(h**2-4*r*(6*e+3)**2, e)
    assert critical.degree() == 6 and critical.is_sqf
    assert critical.count_roots(-sp.oo, sp.oo) == 6
    assert critical.gcd(sp.Poly(r*(6*e+3), e)).degree() == 0
    # Symmetrization of an onto derivative J that intertwines involutions.
    j, a, b = sp.symbols('J A B', commutative=False)
    assert sp.expand(j*(1+a)-(1+b)*j-(j*a-b*j)) == 0
    print("ALL PASS branch variation, rank arithmetic and elliptic critical points")


if __name__ == '__main__':
    main()

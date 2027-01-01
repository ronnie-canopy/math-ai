"""Exact fibres for the proposed function-field answer to Bernatska Conjecture 1.

Cut a smooth (3,4) and (4,5) curve by x^n-y. Check all Abel evaluation
matrices and first coefficient slopes by rational arithmetic. The derivative
of F(x,x^n) includes both partials. Interpolate the order-three differential
on each half and add complementary coefficients to test the even field. No numerical sigma values or priority test.
"""

from itertools import combinations
from math import comb, prod

import sympy as sp

x, y = sp.symbols("x y")


def check(n, roots, *, tie=False):
    # n+1 is the covering degree. Surface monomials chosen by weight.
    p = n+1
    g = len(roots)//2
    cut = sp.Poly(prod(x-t for t in roots), x)
    f = y**p + x**n-y
    for (k,), c in cut.terms():
        if k == 2*g:
            continue
        i, j = (k, 0) if k <= p+1 else (k % n, k//n)
        assert p*i+(p+1)*j <= p*(p+1)
        f += c*x**i*y**j
    assert sp.Poly(f.subs(y, x**n), x) == cut
    assert f.coeff(x, p+1) != 0
    disc = sp.Poly(sp.discriminant(f, y), x)
    assert disc.degree() == (p-1)*(p+1) and disc.is_sqf
    # Infinity is smooth by the x^(p+1) term in the projective equation.
    basis = sorted(((p*i+(p+1)*j, i+n*j) for i in range(p) for j in range(p)
                    if p*i+(p+1)*j <= 2*g-2), reverse=True)
    assert len(basis) == g and basis[0][0] == 2*g-2
    vals, polar = {}, {}
    # Weight 2g+1 is xy for (3,4) and x^2 y for (4,5).
    assert (n-1)*p+p+1 == 2*g+1
    assert basis[1][0] == 2*g-3
    for d in combinations(roots, g):
        phi = sp.Matrix([[a**k for a in d] for _, k in basis])
        inverse = phi.inv()
        v = inverse[:, 0]
        polar[d] = inverse.T*sp.Matrix([a**(2*n-1) for a in d])
        vals[d] = sum(cut.diff().eval(a)*b**2 for a, b in zip(d, v, strict=True))
    for d, slope in vals.items():
        assert slope and slope == -vals[tuple(a for a in roots if a not in d)], (d, slope)
    if tie:
        left, right = (-91, 17, 45), (-53, -21, 45)
        assert vals[left] == vals[right]
        print("Special fibre tie", left, right, vals[left])
        return
    assert len(set(vals.values())) == comb(2*g, g), len(set(vals.values()))
    pairs = [polar[d]+polar[tuple(a for a in roots if a not in d)]
             for d in vals if roots[0] in d]
    assert len({v[0] for v in pairs}) == 1
    assert len({v[1] for v in pairs}) == comb(2*g, g)//2
    print(f"{len(pairs)} complementary pairs separated by one even coefficient")
    print(f"({p},{p+1}) genus {g}: {len(vals)} distinct slopes, complementary signs")


def quartic():
    # Bernatska (18), (45). All six displayed coefficients agree.
    f = -y**3+x**4+y-x
    assert sp.groebner([f, f.diff(x), f.diff(y)], x, y).contains(sp.Integer(1))
    for pair in combinations([-1, 0, 1], 2):
        d = [(1, 0), (0, pair[0]), (0, pair[1])]
        assert all(f.subs({x: i, y: j}) == 0 for i, j in d)
        a = sp.Matrix([[j, i, 1] for i, j in d])
        assert a.inv()*sp.Matrix([i*i for i, _ in d]) == sp.Matrix([0, 1, 0])
        assert a.inv()*sp.Matrix([2*i*j for i, j in d]) == sp.zeros(3, 1)
    print("Three distinct nonspecial divisors with identical R6 and R7")


def main():
    quartic()
    check(2, [1, 2, 4, 8, 16, -31])
    check(3, [-420192, 420192, 312611, 366469, -270281, 592844,
              22606, -243307, -376376, 461261, -662193, -203634])
    check(2, [-91, -53, -21, 17, 45, 103], tie=True)
    print("ALL PASS")


if __name__ == "__main__":
    main()

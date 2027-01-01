"""Effective moment discriminant. Check weight budgets by integer arithmetic.
On a period-two line derive both quartics from (7.1), test against eight
direct lattice walks, distinguish ramification from coincident readings,
and certify an integer example. No root approximation is used.
"""
from math import comb, factorial, gcd, prod

import sympy as s


def budget(n, r):
    h = gcd(n, r)
    size = n*(r+1)
    germs = h*prod(comb(r, j*r//n) for j in range(1, n))
    genus = (size-r-h)//2
    mult = factorial(h-1)*comb(2*genus, genus)
    degree = germs*mult
    bound = factorial(size)//factorial(r+1)**n
    weight = (size+1)*bound//mult
    cap = (bound-degree)*size*(r+2)//2+size*bound+(2*germs-1)*weight-germs**2*(size+1)
    assert weight >= germs*(size+1) and bound >= degree and cap > 0
    return germs, degree, bound, weight, cap


def line():
    a, b, c, v, y, z = s.symbols("a b c v y z")
    moments = [1, 0, 1, 1, 0, 0, v, y]

    def mean(f):
        return sum(co*moments[i] for (i,), co in s.Poly(f, z).terms())

    d = 1+a*z-z**2
    second = mean(d**2)/2+b*z
    third = d**3/3-d*second
    bval, = s.solve(-mean(z*(second-d*d/2)), b)
    left = -mean(z*d)-bval
    right = bval-left
    eq = s.expand((-mean(third)).subs(b, bval)+left*right)
    residual = -mean(z*third).subs(b, bval)
    vval, = s.solve(eq, v)
    yval, = s.solve(residual.subs(v, vval), y)
    assert s.degree(vval, a) == 4
    u2 = s.expand(mean(d*d)/2+a*left)
    # The two -1 coefficients sum to 1 and have product u2.
    relation = s.Poly(c**2-c+u2, c)
    rows = [{1: 1, 0: 0, -1: c, -2: left}, {1: 1, 0: a, -1: 1-c, -2: right}]
    current = {0: 1}
    for target in moments[1:]:
        nxt = {}
        for site, val in current.items():
            for jump, weight in rows[site % 2].items():
                nxt[site+jump] = nxt.get(site+jump, 0)+val*weight
        current = {i: s.rem(f, relation.as_expr(), c) for i, f in nxt.items()}
        assert s.expand(current[0]-s.sympify(target).subs({v: vval, y: yval})) == 0

    eighth = s.expand(s.rem(sum(val*rows[i % 2].get(-i, 0) for i, val in current.items()),
                            relation.as_expr(), c))
    assert c not in eighth.free_symbols
    poly = s.primitive(s.resultant(eq, residual, a))[1]
    disc = s.discriminant(poly, y)
    ram = (v-65)*(4*v*v-158*v-755)
    assert s.degree(s.cancel(s.discriminant(eq, a)/ram), v) == 0
    pieces = s.factor_list(disc, v)[1]
    assert sorted((s.degree(f, v), e) for f, e in pieces) == [(1, 1), (2, 1), (6, 2)]
    crossing, = [f for f, e in pieces if e == 2]
    assert s.degree(s.cancel(disc/(ram*crossing**2)), v) == 0
    bad = s.resultant(eq, left*right*(1-4*u2), a)
    assert bad.subs(v, 0) != 0 and disc.subs(v, 0) != 0
    assert s.gcd(bad, crossing) == 1
    disc8 = s.discriminant(s.resultant(eq, y-eighth, a), y)
    assert s.gcd(disc8, crossing) == 1
    print("M8 =", s.factor(eighth))
    special = s.Poly(poly.subs(v, 0), y)
    assert special.degree() == 4 and abs(special.LC()) == 144
    assert s.degree(poly, v) <= budget(2, 2)[3]//6
    print("v(a) =", s.factor(vval), "y(a) =", s.factor(yval))
    print("bad =", s.factor(bad), "crossings =", crossing)


def main():
    for n in range(2, 31):
        for r in range(2, 31):
            budget(n, r)
    print(budget(2, 2))
    line()
    print("ALL PASS")


if __name__ == "__main__":
    main()

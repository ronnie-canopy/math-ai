"""Paper 0, inversion at repeated projections.

Test the base multiplicity formula by exact local expansions and ranks on
smooth (p,m) curves. Repeated projected roots of a determinant do not by
themselves label the points. Compare with p=2 and with ramified, confluent
and ordinary examples. No Abel integrals or floating-point root sorting.
"""
from itertools import combinations
from math import gcd

import sympy as sp

z, y, t = sp.symbols("z y t")


def smooth(left, right):
    # Separate critical values for left(y) = right(z).
    assert sp.gcd(sp.discriminant(left-t, y), sp.discriminant(right-t, z)) == 1


def monomials(p, m, bound):
    return [z**i*y**j for j in range(p) for i in range((bound-m*j)//p+1)]


def expansions(f, point, basis, order):
    a, b = point
    assert f.subs({z: a, y: b}) == 0
    u, v, c, d = z, y, a, b
    if f.diff(y).subs({z: a, y: b}) == 0:
        u, v, c, d = y, z, b, a
    scale = f.diff(v).subs({u: c, v: d})
    assert scale != 0
    graph = sp.Integer(d)
    eq = f.subs(u, c+t)
    for j in range(1, order):
        graph -= eq.subs(v, graph).expand().coeff(t, j)*t**j/scale
    a = [mon.subs({u: c+t, v: graph}).expand() for mon in basis]
    return sp.Matrix([[value.coeff(t, j) for value in a] for j in range(order)])


def test_curve(left, right, divisor, fibres):
    smooth(left, right)
    p, m = sp.degree(left, y), sp.degree(right, z)
    g = (p-1)*(m-1)//2
    assert gcd(p, m) == 1 and sum(divisor.values()) == g
    for j in (-2, p-2, p-1):
        basis = monomials(p, m, 2*g+j)
        jets = {}
        for a, fibre in fibres.items():
            assert left-right.subs(z, a) == sp.expand(sp.prod((y-b)**e for b, e in fibre.items()))
            for b in fibre:
                jets[a, b] = expansions(left-right, (a, b), basis, divisor.get((a, b), 0)+4)
        rows = sp.Matrix.vstack(*(jets[pt][:d, :] for pt, d in divisor.items()))
        assert rows.rank() == g
        kernel = rows.nullspace()
        if j == -2:
            assert not kernel  # nonspecial
            continue
        assert len(kernel) == j+1
        for (a, b), jet in jets.items():
            d = divisor.get((a, b), 0)
            orders = [divisor.get((a, v), 0)//(e-int(b == v))
                      for v, e in fibres[a].items() if e > int(b == v)]
            predicted = min(orders) if j == p-2 else 0
            image = jet*sp.Matrix.hstack(*kernel)
            actual = next(i for i in range(image.rows) if not image[i, :].is_zero_matrix)
            assert actual == d+predicted, (p, m, a, b, actual, d, predicted)


def main():
    fibre = {-1: 1, 0: 1, 1: 1}
    for a, b in combinations(fibre, 2):
        d = {(0, a): 1, (0, b): 1, (1, 0): 1}
        test_curve(y**3-y, z**4-z, d, {0: fibre, 1: fibre})
        assert all((u*(u-1), u*v) == (0, 0) for u, v in d)
    print("three nonspecial choices, same rows z(z-1), zy, determinant z^2(z-1)")
    test_curve(y**3-y, z**7-z, {(0, -1): 2, (0, 1): 2, (1, 0): 1, (-1, 0): 1},
               {a: fibre for a in (-1, 0, 1)})
    test_curve(y**3, z**4-z, {(0, 0): 2, (1, 0): 1}, {0: {0: 3}, 1: {0: 3}})
    print("excess 2 at an omitted point, excess 1 at a triple branch with multiplicity 2")
    for p in range(2, 6):
        f = sp.prod(y-i for i in range(p)).expand()
        h = sp.prod(z-i for i in range(p+1)).expand()
        d = {(i, j): 1 for i in range(p-1) for j in range(p-1-i)}
        test_curve(f, h, d, {a: dict.fromkeys(range(p), 1) for a in range(p)})
    print("ALL PASS: p=2,3,4,5, short rows and completed systems")


if __name__ == "__main__":
    main()

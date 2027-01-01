"""Smith defect of free spectral rings C[t^p,t^m]. Work over QQ[z].
Compare all coordinates with one corner. Test a smooth genus-two frame
including one deliberately bad second row, and the moving first-row defect.
"""
from math import gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


def smooth_frame():
    # C[z,y,w] with y^2=zw, yw=zB, w^2=By. The two simple poles of
    # the normalized eigenvector prescribe the first-coordinate divisor.
    z = sp.Symbol("z")
    for points in ([(1, 2, 4), (2, 6, 18)], [(1, 3, 9), (3, 6, 12)]):
        b = z**2+sp.interpolate([(a, sp.Rational(y**3, a**2)-a**2)
                                  for a, y, _ in points], z)
        assert b.subs(z, 0) and sp.discriminant(b, z)
        ymat = sp.Matrix([[0, 1, 0], [0, 0, z], [z*b, 0, 0]])
        wmat = sp.Matrix([[0, 0, 1], [z*b, 0, 0], [0, b, 0]])
        f = sp.Matrix.vstack(sp.Matrix([[1, 0, 0]]),
                             *(sp.Matrix([[y*w, w, y]])/(z-a) for a, y, w in points))
        jets = [(f*h*f.inv()).applyfunc(sp.cancel) for h in (sp.eye(3), ymat, wmat)]
        assert all(v.is_polynomial(z) for h in jets for v in h)
        first = sp.Matrix.hstack(*(h[0, :].T for h in jets))
        assert sp.Poly(first.det(), z).monic().as_expr() == sp.expand(
            (z-points[0][0])*(z-points[1][0]))
        for c, expected in [([0, 1, 1], 1), ([0, 1, 0], z-points[1][0])]:
            second = sp.Matrix.hstack(*((sp.Matrix([c])*h).T for h in jets))
            sm = smith_normal_form(first.col_join(second), domain=sp.QQ.poly_ring(z))
            assert sp.Poly(sm[:3, :].det(), z).monic().as_expr() == expected


def main():
    smooth_frame()
    z = sp.Symbol("z")
    for p in range(2, 7):
        t = sp.zeros(p)
        t[p-1, 0] = z
        for i in range(p-1):
            t[i, i+1] = 1
        assert t**p == z*sp.eye(p)
        dual = [sp.eye(p)/p]+[t**(p-j)/(p*z) for j in range(1, p)]
        assert sp.Matrix([[sp.trace(t**i*v) for v in dual] for i in range(p)]) == sp.eye(p)
        for m in range(1, 2*p+1):
            if gcd(m, p) != 1:
                continue
            entries = sp.Matrix.hstack(*[(t**(m*i)).reshape(p*p, 1) for i in range(p)])
            sm = smith_normal_form(entries, domain=sp.QQ.poly_ring(z))
            orders = [sp.degree(sm[i, i], z) for i in range(p)]
            assert orders == [m*i//p for i in range(p)]
            assert sum(orders) == (p-1)*(m-1)//2
            assert entries[:p, :].rank() == p
            assert entries[p-1, :].rank() == 1
    print("ALL PASS")


if __name__ == "__main__":
    main()

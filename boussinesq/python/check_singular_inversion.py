"""Paper 0. Test ideal lengths, omitted generator and two flows without root finding."""

from math import gcd

import sympy as s

x, t, k, y, z = s.symbols("x t k y z")


def free(p, m):
    u = s.zeros(p)
    for i in range(p-1):
        u[i, i+1] = 1
    u[p-1, 0] = z
    j = u**m
    a = (y*s.eye(p)-j).adjugate()
    g = (p-1)*(m-1)//2
    d = s.gcd_list(list(j[0, 1:]))
    for entries in (a[0, :], a[:, -1], a[0, 1:]):
        # Count standard monomials independently by a Groebner basis.
        basis = s.groebner([y**p-z**m, *entries], y, z)
        lm = [f.LM().exponents for f in basis.polys]
        bound = min(b for i, b in lm if not i)
        length = sum(not any(i <= r and b <= c for i, b in lm)
                     for r in range(p) for c in range(bound))
        assert length == g + (s.degree(d, z) if entries == a[0, 1:] else 0)
    assert d == z**(m//p)


def dressed():
    # W kills x and exp(t d^2)(x^4+1), invariant under d^3 and d^5.
    f = x**4 + 12*t*x**2 + 12*t**2 + 1
    b = s.cancel(-x*f.diff(x, 2)/(x*f.diff(x)-f))
    w = k**2 + b*k - b/x
    q = -3*b.diff(x)
    assert s.cancel(w.diff(t)-w.diff(x, 2)-2*k*w.diff(x)-2*q*w/3) == 0
    alpha = b.diff(x)
    beta = (-b/x).diff(x) - b*alpha
    q0 = s.cancel(-3*beta - 3*alpha.diff(x)/2)
    assert s.cancel(q.diff(t)-2*q0.diff(x)) == 0
    assert s.cancel(q0.diff(t)+q.diff(x, 3)/6+2*q*q.diff(x)/3) == 0
    pt = {x: 2, t: 1}
    jets = [w]
    for _ in range(2):
        jets.append(jets[-1].diff(x)+k*jets[-1])
    c = s.Matrix([[sum(v*z**(i//3) for (i,), v in s.Poly(jet, k).terms() if i % 3 == r)
                   for r in range(3)] for jet in jets])
    u = s.Matrix([[0, 1, 0], [0, 0, 1], [z, 0, 0]])
    c0 = c.subs(pt)
    inv = c0.inv()
    j = (c0*u**5*inv).applyfunc(s.cancel)
    a = ((y*s.eye(3)-j).adjugate()).subs({z: k**3, y: k**5}).applyfunc(s.expand)
    row = list(a[0, ::-1])
    assert [s.degree(v, k) for v in row] == [8, 9, 10]
    assert min(i for (i,), v in s.Poly(row[0], k).terms()) == 3
    for expected, seq in enumerate((list(a[:, 2]), row), 1):
        mat = s.Matrix([
            [sum(v*z**(i//3) for (i,), v in s.Poly(h, k).terms() if i % 3 == r)
             for r in range(3)] for h in seq])
        det = s.cancel(mat.det()/z**4)  # 1,k^5,k^10 has determinant +/-z^4
        assert min(i for (i,), v in s.Poly(det, z).terms()) == expected
        assert s.degree(det, z) == 4

    def reduce(poly):
        while s.degree(poly, k) >= 8:
            n = int(s.degree(poly, k))-8
            poly = s.expand(poly-s.Poly(poly, k).LC()*row[n % 3]*k**(3*(n//3)))
        return poly

    for order, time in enumerate((x, t), 1):
        # Find h from the ideal alone by imposing h*row in C[k^3,k^5].
        coeff = s.symbols("c:8")
        num = k**order*row[0]+sum(coeff[i]*k**i for i in range(8))
        eq = []
        products = []
        for v in row:
            quotient, rem = s.div(s.expand(num*v), row[0], k)
            eq.extend(s.Poly(rem, k).all_coeffs())
            eq.extend(s.Poly(quotient, k).nth(i) for i in (1, 2, 4, 7))
            products.append(quotient)
        sol, = s.solve(eq, coeff, dict=True)
        assert len(sol) == 8
        if order == 1:
            # Compare the normalized multiplier from the ideal with the dressed wave.
            assert s.cancel(num.subs(sol)/row[0]-k-(w.diff(x)/w).subs(pt)) == 0
        v = (c.diff(time).subs(pt)*inv).applyfunc(s.cancel).subs(z, k**3)
        da = (v*a-a*v).applyfunc(s.cancel)
        for h, derivative in zip(products, da[0, ::-1], strict=True):
            assert reduce(h.subs(sol).expand()) == reduce(derivative)
        print(time, "ideal velocity", reduce(products[0].subs(sol).expand()))


if __name__ == "__main__":
    for p in range(2, 8):
        for m in range(2, 10):
            if gcd(p, m) == 1:
                free(p, m)
    dressed()
    print("PASS, free cusps and dressed (3,5), cusp lengths 2 and 1, x and t2")

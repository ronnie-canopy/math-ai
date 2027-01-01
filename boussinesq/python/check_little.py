"""Two-cusp theta via monomial sections. Check Little (12), KP and the
first two weighted orders below the top. Y=2iy, X=x+3t. No floating tests.
"""
from math import comb, factorial

import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

R = fmpq_mpoly_ctx.get(("X", "Y", "t"))
X, Y, t = R.gens()


def determinant(rows):
    # Exterior product, avoiding division and numerical pivots.
    d = {0: R.constant(1)}
    for row in rows:
        out = {}
        for mask, val in d.items():
            for i, entry in enumerate(row):
                bit = 1 << i
                if mask & bit:
                    continue
                sign = (-1)**((mask >> i).bit_count())
                out[mask | bit] = out.get(mask | bit, 0) + sign*val*entry
        d = out
    return d.popitem()[1]


def tau(n):
    rows = []
    for a in (1, -1):
        e = [sum((X+a*Y)**(k-3*j)*t**j*fmpq(1, factorial(k-3*j)*factorial(j))
                 for j in range(k//3+1)) for k in range(2*n)]
        h = [sum(e[k-j]*comb(n+j-1, j)*fmpq((-a)**j, 2**j)
                 for j in range(k+1)) for k in range(2*n)]
        for k in range(1, 2*n, 2):
            rows.append([sum(h[k-j]*comb(m, j)*a**(m-j)
                             for j in range(min(k, m)+1)) for m in range(2*n)])
    f = determinant(rows)
    return f/f.to_dict()[(n*(n+1), 0, 0)]


def check(n):
    f = tau(n)
    if n == 2:
        p, q, r, s = 4*(X+Y)+8, 4*(X-Y)-8, -12*t-11, -12*t+11
        assert 4096*f == ((p**3-24*p**2+192*p+16*r-336)
                          * (q**3+24*q**2+192*q+16*s+336)
                          + 36*(p*q+10*p-6*q-56)*(p*q+6*p-10*q-56))
    fx = f.derivative(0)
    fxx = fx.derivative(0)
    fxxx = fxx.derivative(0)
    fy = f.derivative(1)
    assert not (f*fxxx.derivative(0)-4*fx*fxxx+3*fxx**2
                - 4*(f*fx.derivative(2)-fx*f.derivative(2))
                - 12*(f*fxx-fx**2)+12*(f*fy.derivative(1)-fy**2))
    z = sp.Symbol("z")

    def h(k):
        return sum(z**(k-3*j)/(factorial(k-3*j)*factorial(j)) for j in range(k//3+1))
    poly = sp.Poly(sp.Matrix(n, n, lambda i, j: h(2*i+1-j)).det(), z).monic()
    assert poly.is_sqf

    def evaluate(p, x):
        return sum(x**k*t**((p.degree()-k)//3)*int(c) for (k,), c in p.terms())
    a, b = X+Y, X-Y
    rem = f-evaluate(poly, a)*evaluate(poly, b)
    rem -= evaluate(poly.diff(), a)*evaluate(poly.diff(), b)*fmpq(1, 4)
    assert all(j % 2 == 0 for i, j, k in f.to_dict())
    assert all(i+j+3*k <= n*(n+1)-3 for i, j, k in rem.to_dict())
    print(n, len(f.to_dict()), poly.as_expr())


def rows():
    # Rouche disks of radius 0.001. Use rational bounds on complex moduli.
    z = sp.Symbol("z")
    q = z**10 - 45*z**7 - 4725*z
    centers = [(36121, 0), (18272, 11432), (0, 0), (765, 21540),
               (-19037, 10108), (-18060, 31282)]
    centers += [(x, -y) for x, y in centers if y]
    assert len(centers) == 10
    for x, y in centers:
        assert all((x-u)**2+(y-v)**2 > 20**2 for u, v in centers if (x, y) != (u, v))
        c = (x+sp.I*y)/10000
        p = sp.Poly(q.subs(z, c+z/1000), z)
        linear = max(map(abs, p.nth(1).as_real_imag()))
        assert linear > sum(sum(map(abs, p.nth(j).as_real_imag()))
                            for j in range(11) if j != 1)


def main():
    rows()
    for order in range(1, 5):
        check(order)
    print("ALL PASS")


if __name__ == "__main__":
    main()

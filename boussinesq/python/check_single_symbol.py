"""Independent exact IX generator checks for #231, including signs.

Build the generators from the flux and the weak form. The row in the
Vandermonde inverse is unnormalized, so no root approximations enter.
"""

import sympy as sp


def main():
    x, y, c, lam, t = sp.symbols("x y c lam t")
    for n in range(3, 12, 2):
        b = sp.zeros(n)
        a = sp.zeros(n)
        for i in range(n):
            b[i, n-1-i] = (-1)**i
            if i:
                a[i-1, i] = 1
        a[-1, 0] = -sp.I*lam
        row = sp.Matrix([[y**i for i in reversed(range(n))]])
        col = sp.Matrix([x**i for i in range(n)])
        parity = sp.diag(*[(-1)**i for i in range(n)])
        for j in range(n-1):
            m = j//2
            s = sp.zeros(n)
            if j % 2:
                s[m, m+1] = sp.I*(-1)**m
                s[m+1, m] = -s[m, m+1]
                entry = -(x*y)**m*(x+y)
                coeff = 2
            else:
                s[m, m] = (-1)**m
                entry = sp.I*(x*y)**m
                coeff = -sp.I
            gen = sp.I*b*s
            assert gen.H*b+b*gen == sp.zeros(n)
            assert parity*gen.conjugate()*parity == -gen
            assert sp.expand((row*gen*col)[0]-entry) == 0
            poly = (a+c*gen).charpoly(t).as_expr()
            assert sp.expand(poly-t**n-sp.I*lam-coeff*c*t**j) == 0
        print("odd order", n, "passed")
    print("ALL PASS")


if __name__ == "__main__":
    main()

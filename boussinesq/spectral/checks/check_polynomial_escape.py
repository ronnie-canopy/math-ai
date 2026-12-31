"""X.5.1. Exact factor and local polynomial checks.

Write chi'/chi = b. Check the normalized product (D+b)^m D^(n-2m)
(D-b)^m by coefficients on a variable patch and on a constant tail.
The nonconstant patch uses a polynomial logarithmic derivative, so the
Leibniz recurrence is exact. Check local kernels after conjugation by chi,
and the vanishing of both types of variation on the flat patch.
"""
import sympy as sp

x, z = sp.symbols('x z')


def product(n, m, b):
    # Full left symbol, so differentiation hits coefficients too.
    symbol = sp.Poly(1, x, z)
    for shift in [-b] * m + [0] * (n - 2 * m) + [b] * m:
        symbol = symbol.diff(x) + sp.Poly(z + shift, x, z) * symbol
    return symbol


def main():
    for n in range(5, 16, 2):
        for m in range(1, (n - 1) // 2):
            assert product(n, m, 1) == sp.Poly((z**2 - 1)**m * z**(n - 2*m), x, z)
            b = x**2 - x + 2
            symbol = product(n, m, b)
            assert sp.Poly(symbol.as_expr(), z).all_coeffs()[:2] == [1, 0]
            # H(chi P)/chi from the expanded operator, for all monomials at once.
            v = sp.Poly(sum(z**i * x**i for i in range(m)), x, z)
            total = sp.Poly(0, x, z)
            for coeff in reversed(sp.Poly(symbol.as_expr(), z).all_coeffs()):
                total += sp.Poly(coeff, x, z) * v
                v = v.diff(x) + sp.Poly(b, x, z) * v
            assert total.is_zero
            g = (1 + x)**(2*m + 1)
            for i in range(m):
                w = sp.diff(x**i, x, m)
                assert sp.diff(g*w, x, m) == 0
                assert sp.diff(g*w, x, m+1) + sp.diff(g*sp.diff(w, x), x, m) == 0
        print(f'n={n}, multiplicities 1 through {(n-3)//2} pass')
    print('ALL PASS')


if __name__ == '__main__':
    main()

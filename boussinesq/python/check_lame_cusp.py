"""Compare the node product (#251) with the Fourier formula (#250).

Use exact arithmetic in the multiplier w. The two calculations here use
different normalizations: leading() already includes the sign changing from
the pre-modular form to the monic matching resultant. No theta truncation.
"""
import sympy as sp
from check_cusp_nodes import leading, w


def degeneration(n):
    """Squared solution on the degenerate cubic in units pi=1."""
    u, k = sp.symbols("u k")
    a = n*(n+1)
    # u = csc(x)^2 - 1/3, spectral parameter B = a/3-k^2
    cubic = 4*u**3 - sp.Rational(4, 3)*u - sp.Rational(8, 27)
    potential = a*(u+sp.Rational(1, 3))-k**2

    def third(poly):
        return sp.expand(cubic*sp.diff(poly, u, 3) + 3*cubic.diff(u)*sp.diff(poly, u, 2)/2
                         + (12*u-4*potential)*sp.diff(poly, u) - 2*a*poly)

    poly = u**n
    for d in reversed(range(n)):
        diag = (4*d+2)*(d*(d+1)-a)
        poly = sp.expand(poly-u**d*third(poly).coeff(u, d)/diag)
    assert third(poly) == 0
    # Evaluate the constant first integral at the double root of the cubic.
    limit = sp.expand(-4*k**2*poly.subs(u, -sp.Rational(1, 3))**2)
    nodes = k**2*sp.prod((k**2-j**2)**2 for j in range(1, n+1))
    ratio = sp.cancel(limit/nodes)
    assert ratio.is_Rational and ratio != 0


def main():
    for n in range(1, 9):
        degeneration(n)
    for n in range(1, 31):
        for half in (False, True):
            m = (n + int(half)) // 2
            beta = -(2*m + int(not half))
            constant = (-1)**m * sp.prod(
                (sp.I*(beta-j))**((n+1-abs(j))//2) for j in range(1-n, n)
            )
            assert constant != 0
            shape = (w-1/w)**m
            if not half and n % 2:
                shape *= (w+1)/(w-1)
            assert sp.cancel(leading(n, half)/(constant*shape)) == 1, (n, half)
    print("ALL PASS matching node and Fourier leading coefficients for both signs through n=30")


if __name__ == "__main__":
    main()

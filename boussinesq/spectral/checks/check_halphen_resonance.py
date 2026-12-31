"""Local resonance test for notes/halphen-resonance.md.

Start at the lower end of the cylinder, without the global cotangent ansatz.
Compare the resulting poles with the independent transfer in check_cusp_nodes.
The double resonance at p=0 must retain exactly one denominator factor.
"""
import sympy as sp
from check_cusp_nodes import k, limit_transfer

u = k


def obstructions(n, C):
    b = n*n-1
    coeffs = [sp.Integer(1)]
    result = {}
    for j in range(1, n):
        diff = 3*(u-j)**2 + j*j-C
        rhs = -4*b*sum(d*(u-2*j+d)*coeffs[j-d] for d in range(1, j+1))
        current = sp.cancel(rhs/(2*j*diff))
        coeffs.append(current)
        factor = sp.Poly(sp.gcd(diff, sp.denom(current)), u).monic()
        if factor.degree():
            assert factor.is_sqf
            assert factor == sp.Poly(diff, u).sqf_part().monic()
            result[j] = factor.as_expr()
    return result


def main():
    for n, shift, indices in [(2, 0, [1]), (4, 4, [1, 3]), (4, -4, [1, 2]), (5, 0, [1, 3]),
                              (7, sp.Rational(60, 7), [1, 2, 5]), (7, sp.Rational(-60, 7), [1, 3, 4])]:
        size = sp.Rational(n*n-1, 3)
        C = shift + size
        factors = obstructions(n, C)
        assert list(factors) == indices
        # Distinct repeated exponents or a third multiplier in the same class
        # require 3p to be integral with the parity of j.
        for j in range(1, int(sp.sqrt(C))+1):
            assert not any(m*m == 3*(C-j*j) for m in range(j % 2, int(sp.sqrt(3*C))+1, 2))
        den = sp.prod(factors.values()).expand()
        num = sp.prod(f.subs(u, u+2*j) for j, f in factors.items()).expand()
        assert sp.degree(den, u) == n-1 and sp.gcd(num, den) == 1
        assert sum(j*sp.degree(f, u) for j, f in factors.items()) == size
        assert (num-den).expand().coeff(u, n-2) == 2*size
        transfer, _ = limit_transfer(n, shift)
        assert sp.cancel(transfer-num/den) == 0
        if n == 4:
            j = int(sp.sqrt(C))
            assert sp.cancel(num/den.diff(u)).subs(u, j) == (60 if shift == 4 else 10)
            # Local inverses of D(x)=C*x-x^3 agree to first but not second order.
            z = sp.Symbol("z")
            for sign in (-1, 1):
                x = sign*j - z/(2*j*j) - 3*sign*z**2/(8*j**5)
                assert sp.series(C*x-x**3-z, z, 0, 3).removeO().expand() == 0
        print(n, shift, indices, size)
    print("ALL PASS resonance factors, weighted degrees, transfer residues and inverse jets")


if __name__ == "__main__":
    main()

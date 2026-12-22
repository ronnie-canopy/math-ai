"""Sharpness in Proposition 3, Bernatska–Skrypnyk comment.

Exact checks of the separated powers construction. Isolate the real roots
of the discriminant and Q together, so no sign at a fold uses a floating
point approximation. The discriminant square-free test includes complex
roots. The genericity argument for all N is in the text. For N=2 check
both choices of scales recorded in notes/h2-sharp.md. The first does
not produce enough ovals. Runtime about one second.
"""

from itertools import pairwise

import sympy as sp

z, t = sp.symbols("z t")


def count(p, q):
    """Count by sign at both folds, independently of the node construction."""
    disc = 4*p**3 - 27*q**2
    assert disc.gcd(disc.diff()).degree() == 0
    assert disc.gcd(q).degree() == 0
    assert disc.LC() < 0 and disc.degree() % 2 == 0
    signs = []
    sign = (-1)**q.degree() * sp.sign(q.LC())
    for _, multiplicities in sp.polys.polytools.intervals([disc, q], fast=True):
        if 0 in multiplicities:
            assert multiplicities == {0: 1}
            signs.append(sign)
        else:
            sign *= (-1)**multiplicities[1]
    assert len(signs) % 2 == 0
    return sum(a == b for a, b in zip(signs[::2], signs[1::2], strict=True))


def example(n):
    k = 3*n - 2
    beta = sp.Poly(sum(sp.Rational(1, 4**((3*j)**2))*z**j for j in range(n)), z)
    gamma = sp.Poly(sum(sp.Rational(1, 4**((3*j+1)**2))*z**j for j in range(n)), z)
    h = sp.Poly(beta.as_expr().subs(z, t**3) - t*gamma.as_expr().subs(z, t**3), t)
    for side, expected in [(1, 2*n-1), (-1, n-1)]:
        vals = [h.eval(side*4**(2*i)) for i in range(k+1) if i % 3 != 2]
        assert all(vals) and sum(1 for a, b in pairwise(vals) if a*b < 0) == expected
    x = sp.Poly(z, z, domain="QQ")
    p = 3*x*beta*gamma
    q = x*beta**3 + x**2*gamma**3
    assert 4*p**3 - 27*q**2 == -27*x**2*(beta**3 - x*gamma**3)**2
    # The scales here are witnesses for the finite checks only.
    length = 4**(6*k + 12)
    q = sp.Rational(999, 1000)*q*(1 - x.mul_ground(sp.Rational(1, length)))**2 + sp.Rational(1, 4**40)
    assert p.degree() == 2*n-1 and q.degree() == 3*n+1 and q.LC() > 0
    # Make Q monic by scaling w and remove the next term by translation.
    # Positive scaling of w leaves signs of Q and the discriminant unchanged.
    shift = -q.nth(3*n)/(q.degree()*q.LC())
    normalized = q.monic().shift(shift)
    assert normalized.LC() == 1 and normalized.nth(3*n) == 0
    assert p.shift(shift).nth(2*n) == 0
    return p, q


def main():
    assert count(sp.Poly(2-z, z), sp.Poly(z**4-3*z**2+2, z)) == 2
    # A = 2 in the quartic discussed in the comment. This checks only its ovals.
    assert count(sp.Poly(3, z), sp.Poly((z**2 - 2)**2, z)) == 2
    # A smaller N=2 witness from the degree-five pair in Paper 0, Proposition 10.2.
    b, c = 25*z + 66, 6*z + 85
    small_p = sp.Poly(3*z*b*c, z)
    base = z*b**3 + z**2*c**3
    trial = sp.Poly(base*sp.Rational(999, 1000)*(1-z/10**6)**2 + 1, z)
    assert count(small_p, trial) == 4
    small_q = sp.Poly(base*sp.Rational(999999, 10**6)*(1-z/10**10)**2 + sp.Rational(1, 10**4), z)
    assert small_p.degree() == 3 and small_q.degree() == 7
    assert (small_count := count(small_p, small_q)) == 5, small_count
    for n in range(1, 9):
        p, q = example(n)
        total = count(p, q)
        print(f"N={n}, compact ovals={total}", flush=True)
        assert total == 3*n-1
    print("ALL PASS")


if __name__ == "__main__":
    main()

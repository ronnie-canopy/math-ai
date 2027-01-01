"""Independent algebra checks for Lotfi Hermi. Requires SymPy and check_ball_zeta."""
from functools import lru_cache

import sympy as S
from check_ball_zeta import solve, value

if not __debug__:
    raise RuntimeError("Enable assertions")

u = S.Symbol('u')


@lru_cache(None)
def radial(s):
    # -t F'/F for F = normalized J_u(sqrt(t)), using the power series.
    def coeff(n):
        return (-1)**n/(4**n*S.factorial(n)*S.rf(u+1, n))
    return S.cancel(-s*coeff(s)-sum(radial(j)*coeff(s-j) for j in range(1, s)))


def audit(d, s):
    start = S.Rational(d, 2)-1
    l = u-start
    # Difference of dimensions of unrestricted homogeneous polynomials.
    mult = S.expand_func(S.binomial(l+d-1, d-1)-S.binomial(l+d-3, d-1))
    mult = S.cancel(mult)
    r = S.cancel(radial(s)*mult)
    assert S.degree(S.denom(r), u)-S.degree(S.numer(r), u) >= 2
    formal = {0: -radial(s).subs(u, 0) if d == 2 else S.Integer(0)}
    residue = 0
    for term in S.Add.make_args(S.apart(r, u)):
        num, den = S.fraction(term)
        j = int(S.degree(den, u))
        k = -S.roots(den, u).popitem()[0]
        coef = num/S.LC(den, u)
        assert 1 <= k <= s and j <= s//k and S.cancel(term-coef/(u+k)**j) == 0
        if j == 1:
            residue += coef
        else:
            formal[j] = formal.get(j, 0)+coef*(2**j-1 if d % 2 else 1)
        base = S.Rational(1, 2) if d % 2 else S.Integer(1)
        formal[0] -= coef*sum((base+i)**(-j) for i in range(int(start+k-base)))
    assert residue == 0
    formal = {int(j): c for j, c in formal.items() if c}
    assert formal == value(d, s), (d, s, formal)
    return formal


if __name__ == '__main__':
    count = 0
    for s in range(2, 11):
        for d in range(2, 2*s):
            audit(d, s)
            count += 1
    print(count, "coefficient vectors agree")
    for d in (2, 3):
        for s in range(2, 11):
            combined = {}
            for n, c in solve(d, s).items():
                for j, a in (value(d, n) if n else {0: 1}).items():
                    combined[j] = combined.get(j, 0)+a*c
            assert {j: c for j, c in combined.items() if c} == {s: 1}
    print("18 formal inversions agree")

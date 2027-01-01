"""Exact cusp orders for the two branches at n=4. See notes/halphen-cusp.md."""
from math import gcd

import sympy as sp
from check_halphen_modular import P, Q, X, eliminate, h


def check():
    t, w, c, s = sp.symbols("t w c s", nonzero=True)
    first, form = eliminate(4, h)
    W = form.as_expr()
    assert W.subs({X: 0, Q: 0}) == 0
    assert first.subs({X: 0, Q: 0}) == -sp.Symbol("lam")/15
    # pi is scaled to 1. Keep all terms through t^3, t=exp(pi i tau).
    x = 2*sp.I*sum((w**j-w**(-j))*t**j/(1-t**(2*j)) for j in range(1, 4))
    p = -sp.Rational(1, 3)+8*t*t-4*sum(j*(w**j+w**(-j))*t**j/(1-t**(2*j)) for j in range(1, 4))
    for sign, degree, factor in ((1, 3, 640), (-1, 1, 40)):
        branch = sign*4*(1+120*t*t)
        y = W.subs({P: p, Q: 2*sp.I*w*p.diff(w), X: x, h: branch})
        initial = y.series(t, 0, degree+1).removeO()
        assert sp.expand(initial-factor*sp.I*(w-1/w)*t**degree) == 0
        edge = W.subs({X: -c, P: c*c+sp.Rational(2, 3), Q: -2*c*(1+c*c), h: 4*sign})
        assert sp.expand(edge) == -5*c
        inner = W.subs({X: sp.I*(1-2*s), P: -sp.Rational(1, 3), Q: 0, h: 4*sign})
        assert sp.Poly(sp.expand(inner/sp.I), s).count_roots(0, 1) == 1
        assert inner.subs(s, sp.Rational(1, 2)) == 0
    for n in range(3, 101):
        count = sum(gcd(i, j, n) == 1 for i in range(n) for j in range(n))
        half = sum(gcd(i, n//2) == 1 for i in range(n)) if n % 2 == 0 else 0
        assert half == (2*sp.totient(n//2) if n % 2 == 0 else 0)
        assert 5*count > 12*half


if __name__ == "__main__":
    check()
    print("PASS half-height expansions, other cusps, two-torsion and counts for N=3..100")

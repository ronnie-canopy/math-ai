"""Part I. Exact checks of the flux compression and a singular boundary limit.

The Poisson differentiation and spectral representation are analytic only.
"""

import sympy as s


def main():
    B = s.diag(1, -1, -1)
    t = s.symbols("t", positive=True)
    v = s.Matrix([1, (1-t)/(1+t), 0])
    u = s.Matrix([1, (1-2*t)/(1+2*t), s.I*t/(1+2*t)])
    K = ((v*u.H)/(u.H*B*v)[0]+(u*v.H)/(v.H*B*u)[0]-B)/2
    assert s.simplify((B*K).trace()) == -s.Rational(1, 2)
    N = s.Matrix.hstack(*v.H.nullspace())
    assert (N.H*(2*K+B)*N).applyfunc(s.simplify) == s.zeros(2)
    T = K.trace()
    limit = (K/T).applyfunc(lambda a: s.limit(a, t, 0, dir="+"))
    w = v.subs(t, 0)
    assert limit == w*w.H/2 and limit.rank() == 1 and limit*B*limit == s.zeros(3)
    assert s.limit(t*T, t, 0, dir="+") > 0
    # Part II: real zeros of m13 at the two critical interval energies.
    # The free exponential divided differences give m13 = -sum exp(ikL)/F'(k).
    # At common phase the terms from differentiating 1/F' sum to zero.
    for sign in (-1, 1):
        roots = [sign*k for k in (-4, -1, 5)]
        assert len({k % 3 for k in roots}) == 1
        assert all(k**3-21*k == sign*20 for k in roots)
        weights = [s.Rational(1, 3*k*k-21) for k in roots]
        assert sum(weights) == 0
        assert sum(-6*k*w**3 for k, w in zip(roots, weights, strict=True)) == 0
        # Squared norm per unit length from the three orthogonal exponentials.
        assert sum(w*w for w in weights) == s.Rational(14, 54**2)
    print("ALL PASS")


if __name__ == "__main__":
    main()

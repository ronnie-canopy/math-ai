"""#382. Outer interval collapse at E=0 including the zero-kappa boundary."""
import sympy as sp
from check_two_pole_bands import DELTA, G2, G3, K, T


def main():
    c = 4*K**3-G2*K-G3
    g = G2-3*K**2
    e = -g*(g-12*K**2)+72*c*K
    assert sp.expand(K*sp.diff(e, K)-e-(27*K**2-G2)**2) == 0
    assert sp.expand(e.subs(G2, 27*K**2)+72*K*(G3+27*K**3)) == 0
    assert sp.expand((G2**3-27*G3**2).subs({G2: 27*K**2, G3: -27*K**3})) == 0
    assert sp.expand(DELTA.subs({K: 0, G2: 0})+1728*T*(T-4*G3)**2) == 0
    assert e.subs({K: 0, G2: 0}) == 0 and sp.diff(e, K).subs({K: 0, G2: 0}) == -72*G3
    # Undo normalization at K < 0.
    double = -g**2/(18*K)
    simple = -sp.Rational(8, 3)*K*(g-12*K**2)
    assert sp.cancel(double-simple+(g-24*K**2)**2/(18*K)) == 0
    edge = sp.solve(e, G3)[0]
    assert sp.cancel(DELTA.subs(G3, edge)+1728*(T-double)**2*(T-simple)) == 0
    # Exact positive-root counts on opposite sides of the exceptional collapse.
    for k, count in [(sp.Rational(-1, 10), 0), (sp.Rational(1, 10), 2)]:
        poly = sp.Poly(DELTA.subs({G2: 0, G3: 1, K: k}), T)
        assert poly.count_roots(0, sp.oo) == count
    print('PASS. General double root and both sides of the equianharmonic transition')


if __name__ == '__main__':
    main()

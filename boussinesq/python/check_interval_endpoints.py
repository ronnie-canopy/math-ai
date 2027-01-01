"""XI.4.1. Symbolic checks for reflection across (0,1) and the endpoint bound."""
import sympy as sp

y = sp.Symbol('y', positive=True)
z = sp.Symbol('z')
r = z/(1-z)
assert sp.cancel(r/(1+r) - z) == 0
for end in (0, 1):
    square = sp.simplify(r.subs(z, end+sp.I*y).expand(complex=True))
    modulus = sp.simplify(abs(square))
    assert sp.simplify(sp.im(square)).is_positive
    # w is the principal square root. Re w = sqrt((|w|^2 + Re(w^2))/2).
    real = sp.sqrt((modulus+sp.re(square))/2)
    # Cauchy bounds (|w+1|+|w-1|)^2 by 4(1+|w|^2).
    bound = (1+modulus)/real
    assert sp.limit(sp.sqrt(y)*bound, y, 0, dir='+') == sp.sqrt(2)
    assert sp.limit(y*bound, y, 0, dir='+') == 0
    # Extremal positive harmonic functions Re w and Re(1/w).
    example = real if end else real/modulus
    assert sp.limit(sp.sqrt(y)*example, y, 0, dir='+') == 1/sp.sqrt(2)
print('ALL PASS both endpoint estimates and sharp harmonic examples')

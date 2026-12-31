"""#380. Multiplicity-three intervals with M=4.

At the free crossings compare velocity signs and branch values, and verify
both kinds are available at once. Check three channels directly in the
two-mode cosine model. Floating samples use simple interior energies only.
"""
from fractions import Fraction

import numpy as np
import sympy as sp
from lax3 import constant, monodromy


def main():
    d, r, y, z = sp.symbols('d r y z')
    a, b = (3*(r+sign*d/2)**2-sp.Rational(1, 4) for sign in (-1, 1))
    assert sp.rem(a*b, r**2-(1-d**2)/12, r).expand() == d**4-sp.Rational(3, 4)*d**2
    f = (z-a*y)*(z-b*y)-1
    assert sp.expand(sp.discriminant(f, y)-(a-b)**2*z**2-4*a*b) == 0
    assert sp.factor(sp.discriminant(f.subs(z, 0), y)-4*a*b) == 0
    for g in range(2, 51):
        ell = 8*g+1
        coeff = [Fraction(m, ell)**2 for m in range(1, ell)]
        signs = [v*(4*v-3) for v in coeff]
        assert min(sum(v < 0 for v in signs), sum(v > 0 for v in signs))*2 >= g-2
        assert all(0 < (1-v)*(4*v-1)**2 < 1 for v in coeff)
    print('Exact signs, both crossing types available, g=2..50')
    bound = 1/(12*np.sqrt(3))
    for e in (0., .02, .01):
        q = .25-5*e**2/18
        pot = constant(q) if not e else (
            lambda x, q=q, e=e: q-2*e**2*np.cos(2*x)/3,
            lambda x, e=e: 4*e**2*np.sin(2*x)/3,
            lambda x, e=e: e*np.cos(x), lambda x, e=e: -e*np.cos(x))
        for t in (-1.3, -.7, -.4, .4, .7, 1.3):
            mu = np.linalg.eigvals(monodromy(t*bound, 0., pot, period=2*np.pi))
            num = np.sum(abs(abs(mu)-1) < 1e-8)
            assert num == (3 if abs(t) < 1 else 1)
        print('Channels from monodromy OK at epsilon', e)
    print('ALL PASS')


if __name__ == '__main__':
    main()

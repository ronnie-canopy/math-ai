"""V.3.3: an exact invisible eigenvalue on the q1 = -1 background.

Check the Gram equations for every positive weight of the zero mode.
A tiny observed mass alone cannot distinguish an exact zero from near
cancellation. Also integrate the third-order equations independently,
comparing at the zero and at a nearby point.
"""

import numpy as np
import sympy as sp
from check_transform import Solitons, green_weyl


def main():
    i = sp.I
    c = sp.symbols('c', positive=True)
    k = [i, -1+2*i, 1+2*i]
    assert [sp.expand(z**3+z) for z in k] == [0, 10, -10]
    m = sp.diag(1/c, sp.Rational(1, 20), sp.Rational(1, 20))
    m += sp.Matrix(3, 3, lambda j, l: i/(k[j]-sp.conjugate(k[l])))
    e = sp.ones(3, 1)
    h = sp.Rational(5, 2)*sp.Matrix([0, 1+i, 1-i])
    assert (m*h-e).applyfunc(sp.simplify) == sp.zeros(3, 1)
    # Differentiate M h = e, with M' = -e e*, twice at the origin.
    ep = sp.Matrix([i*z for z in k])
    epp = sp.Matrix([-z**2 for z in k])
    hp = (m.inv()*(ep+e*e.H*h)).applyfunc(sp.simplify)
    hpp = (m.inv()*(epp+(ep*e.H+e*ep.H)*h+2*e*e.H*hp)).applyfunc(sp.simplify)
    assert hp[0] == 0
    assert sp.simplify(hpp[0]-20*c/(c+10)) == 0
    print(f"zero mode second derivative {sp.factor(hpp[0])}")

    two = Solitons(-1., 0., np.array([-1., 1.]), np.array([20., 20.]))
    three = Solitons(-1., 0., np.array([0., -1., 1.]), np.array([2., 20., 20.]))
    for z in (1+2j, -3+4j):
        same = abs(green_weyl(z, 0., two)-green_weyl(z, 0., three))
        away = abs(green_weyl(z, .6, two)-green_weyl(z, .6, three))
        print(f"{z}: diagonal difference at zero {same:.3g}, at .6 {away:.3g}")
        assert same < 1.e-8 and away > 1.e-5
    print("ALL PASS")


if __name__ == "__main__":
    main()

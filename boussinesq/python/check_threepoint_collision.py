"""Contour and collision checks for II.5.3(iii) and II.5.4(ii).

The free multiplier ratio reaches exp(sqrt(3)) on the unit circle.
Use the discriminant rather than labeling individual roots of a defective
matrix. Check a cubic discriminant exactly, then measure a splitting with
one vanishing first-order coupling via monodromy and contour moments.
"""

import numpy as np
import sympy as sp
from check_threepoint_asym import EXAMPLES, KE, NU, X, job_h, pair_moments, pair_zeros


def main() -> None:
    assert 2 < np.exp(np.sqrt(3)) < 8
    h, z = sp.symbols("h z")
    # The separated component gives the effective (2,1) entry h^2 at
    # leading order. The bare two-by-two block has a repeated eigenvalue.
    mat = sp.Matrix([[2, h, 0], [0, 1, h], [h, 0, 1]])
    disc = sp.discriminant(mat.charpoly(z).as_expr(), z)
    assert sp.expand(disc) == -4*h**3 - 27*h**6
    print("Free extreme ratio", np.exp(np.sqrt(3)), "model discriminant", disc)

    # At n=1, a^+=0 and a^-=t_1/2. The second harmonic permits a
    # two-step coupling. Use distinct example numbers for the coefficient cache.
    theta = 2*sp.pi*X
    q = sp.cos(theta) + sp.cos(2*theta)
    p = sp.pi/sp.sqrt(3)*sp.sin(theta)
    t = sp.Symbol("t", positive=True)

    def root(j):
        return t*(-1 + sp.I*sp.sqrt(3)*(2*j-1))/2

    def coupling(j, l):
        return (root(j)+root(l))/4 + ((j-l)*t/4 if abs(j-l) == 1 else 0)

    assert sp.simplify(coupling(1, 0)) == 0
    second = -sum(coupling(1, j)*coupling(j, 0)/(root(j)**3-t**3) for j in (-1, 2))
    assert sp.simplify(second + 1/(36*t)) == 0
    prod = sp.simplify(second*coupling(0, 1))
    assert prod == sp.Rational(1, 72)
    w, d = sp.symbols("w d")
    poly = (3*root(1)**2*w+sp.I*d)*(3*root(0)**2*w+sp.I*d) - prod
    assert sp.simplify(sp.discriminant(poly, w)/t**4 - (27*d**2+sp.Rational(1, 2))) == 0
    sizes = []
    for j, eps in enumerate((sp.Rational(1, 5), sp.Rational(1, 20), sp.Rational(1, 80))):
        ex = 200+j
        EXAMPLES[ex] = (eps*q, eps*p)
        hv = np.array([complex(*job_h((ex, 1, k))) for k in range(KE)])
        assert pair_moments(hv, 1)[0] == 2
        a, b = pair_zeros(hv, 1)
        gap = abs(a-b)
        sizes.append(gap)
        assert abs(gap/float(eps)**1.5 - 2/np.sqrt(54)) < 0.002
        print(f"h={float(eps):.4g}  gap={gap:.7g}  gap/h^1.5={gap/float(eps)**1.5:.6g}")
        assert abs((a+b)/2 - 1j*NU**3) < float(eps)**2
    ratios = np.array(sizes[:-1])/sizes[1:]
    print("Gap ratios", ratios)
    assert np.all((7 < ratios) & (ratios < 9))
    print("ALL PASS")


if __name__ == "__main__":
    main()

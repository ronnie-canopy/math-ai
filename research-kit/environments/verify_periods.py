"""Sage installation test on a smooth trigonal quartic, separate from the 0R proof."""

from sage.all import QQ, PolynomialRing, matrix
from sage.schemes.riemann_surfaces.riemann_surface import RiemannSurface


def main():
    x, y = PolynomialRing(QQ, names=("x", "y")).gens()
    curve = RiemannSurface(y**3 + y - x**4 + 1, prec=80, certification=True,
                           integration_method="rigorous")
    omega = curve.riemann_matrix()
    assert omega.dimensions() == (3, 3)
    defect = max(abs(z) for z in (omega-omega.transpose()).list())
    assert defect < 1e-12
    imaginary = matrix(3, 3, [z.imag() for z in omega.list()])
    assert all(imaginary[:k, :k].det() > 0 for k in (1, 2, 3))
    print("Genus three period matrix, symmetry defect", defect)
    print("ALL PASS")


if __name__ == "__main__":
    main()

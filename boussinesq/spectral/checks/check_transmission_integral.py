"""#217. Test the bound-state derivative independently by integration.

The support-centered solutions each need exp(-az). Include both infinite
tails analytically. Compare the integrated concomitant with the six-jet
variation at two signs and two coefficient choices to absolute 2e-8.
"""
import numpy as np
import sympy as sp
from check_embedded import Prescribed
from check_scattering import A_SUPPORT, jost, jost_right
from check_transmission_conventions import radial
from lax3 import zeta_plus
from scipy.integrate import simpson


def main():
    # Exact E=1 example. s is the real logarithmic derivative.
    s, ds, dds = sp.symbols("s ds dds", real=True)
    z = s-sp.I/2
    q = sp.Rational(3, 4)-s**2-2*ds
    dq = -2*s*ds-2*dds
    p = -sp.Rational(3, 4)+s**2+ds/2
    assert sp.expand(sp.I*(z**3+3*z*ds+dds+q*z+dq/2)-p-1) == 0
    a = A_SUPPORT
    grid = np.linspace(-a, a, 2001)
    for E in (1., -1.):
        z = zeta_plus(E)
        for c, d in ((.12, -.2), (0., 0.)):
            pot = Prescribed(E, c, d).potential()
            D, u = jost(E, grid, pot)
            w = jost_right(E, grid, pot).conjugate()
            assert abs(D) < 2e-8
            product = u[0]*w[0]
            tails = (product[0]+product[-1])/(2*z.real)
            integral = (simpson(product, x=grid)+tails)*np.exp(-2*a*z)
            slope = -1j*E*integral/z**2
            error = abs(slope-radial(E, pot))
            assert abs(slope) > .01 and error < 2e-8
            print(E, c, d, abs(slope), error)
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""#319. Test the paired box multiplier and the sparse-sample obstruction.

Do not detect complex zeros by evaluating large cancelling products.
Use exact polynomial division for an entire set of cubic measurement rays
and independently test the real-space convolution via quadrature.
"""
import numpy as np
import sympy as sp
from scipy.integrate import quad


def exact():
    z, t = sp.symbols("z t", real=True)
    assert (1-(1+t/4)*(1-t/8)**2-t**2*(12-t)/256).expand() == 0
    # The two cubic differences 1-exp(+-2pi i/3) satisfy z^2-3z+3=0.
    poly = sp.S.One
    for k in (1, 2, 4, 8):
        poly *= 1-z**2/(3*k*k)+z**4/(9*k**4)
    for k in (1, 2, 4, 8):
        assert sp.rem(poly, z**2-3*k*z+3*k*k, z) == 0
    assert poly.subs(z, 0) == 1


def boxes():
    grid = np.linspace(-20, 20, 4001)
    for n in (3, 5, 7, 9):
        roots = np.exp(2j*np.pi*np.arange(n)/n)
        for z in (roots[roots.real > 0, None]-roots[None, roots.real < 0]).ravel():
            r = 2/abs(z)
            multiplier = (1+(grid/z)**2)*np.sinc(grid*r/np.pi)**2
            assert np.max(abs(multiplier)) <= 1+1e-13
            # Second derivative of a triangular density is three point masses.
            integral = quad(lambda t, z=z, r=r: np.exp(-z*t)*(2*r-abs(t))/(4*r*r),
                            -2*r, 2*r, points=[0], complex_func=True, epsabs=1e-12)[0]
            correction = (np.exp(2*r*z)-2+np.exp(-2*r*z))/(4*r*r*z*z)
            assert abs(integral-correction) < 1e-12
    print("ALL PASS")


def main():
    exact()
    boxes()


if __name__ == "__main__":
    main()

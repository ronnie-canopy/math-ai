"""Independent controls for notes/half-line-criterion.md and half-line-example.md.

Jet flux and density algebra with SymPy. Exact quadrature and low-index
bounds for the translating intervals. Direct complex continued fractions
check the limiting flux law on the free and oscillating leads, with the
arithmetic phase integral evaluated separately by Gauss quadrature.
The large finite scales are diagnostics, not a proof of asymptotics.
"""

from math import exp, pi, sqrt

import numpy as np
import sympy as sp
from scipy.special import roots_legendre


def algebra():
    u, v, x, y, s, t, a, b, e = sp.symbols("u v x y s t a b E", real=True)
    p, q = x+sp.I*y, s+sp.I*t
    jet = sp.Matrix([u, v])
    mat = sp.Matrix([[x*x+y*y, -x], [-x, 1]])/y
    limit = sp.Matrix([[1, x], [x, x*x+y*y]])/(2*y)
    assert sp.simplify(sp.trace(mat*limit)) == 1

    def density(z):
        return sp.im(z)/((sp.re(z)*u-v)**2+(sp.im(z)*u)**2)

    assert sp.cancel(sp.trace(mat*jet*jet.T)*density(q)-density(q)/density(p)) == 0
    transfer = sp.Matrix([[0, -1/a], [a, -(b-e)/a]])
    assert transfer.det() == 1
    assert sp.simplify((transfer*sp.Matrix([1, p]))[1]/(-p/a)-(b-e-a*a/p)) == 0
    assert sp.simplify(2*a*sp.im(-p/a)/(2*y)) == -1
    print("Exact splice density, transfer determinant and outgoing sign pass")


def quadrature():
    z, y = sp.symbols("z y")
    # At the roots of T_m(x/2), averaging a polynomial modulo T_m is
    # its degree-zero cosine coefficient. Test common translations exactly.
    for m in range(2, 11):
        def mean(poly):
            poly = sp.Poly(sp.expand(poly), z)
            return sum(coef*sp.binomial(n, n//2) for (n,), coef in poly.terms() if n % 2 == 0)
        nodes = 2*sp.chebyshevt(m, z/2)
        h = m-1
        poly = (2*sp.chebyshevt(h, z/2) + (z+1)**(h-1)).subs(z, z+y)
        rem = sp.rem(poly**2, nodes, z)
        assert sp.expand(mean(rem)-mean(poly**2)) == 0
        assert mean(poly.subs(y, 0)**2) >= 2
        # Sum of the discrete cosine modes gives zero at all needed orders.
        numerical = np.pi*(np.arange(m)+.5)/m
        modes = np.cos(np.arange(1, 2*m)[:, None]*numerical)
        assert np.max(abs(modes.mean(axis=1))) < 3.e-15
    # Squared low-index bound after division by (13/20)^(2N).
    # Each summand decreases. At N=64 they already sum to less than one.
    n = 64
    two = sp.Integer(2)
    low = 3*two**(2*n-13*n//8+2) + 3*two**(-2*n) + 4*two**(-4*n)
    assert low < sp.Rational(13, 10)**(2*n)
    assert two**3 < sp.Rational(13, 10)**8
    print("Translated Gauss rules through m=10 and the low-index bound pass")


def model_tail(energy, phase, rate, free):
    # Evolve in log radius. The part beyond 40 has mass below 1e-17 here.
    u, w = roots_legendre(300)
    offset = 0 if free else 0.5*np.cos(phase-40*(u+1))
    speed = np.sqrt(4-(energy-offset)**2)
    travel = 20*np.dot(w, np.exp(-20*(u+1))/speed)
    return np.exp(-2*rate*travel)


def tail(energy, n, rate, free=False):
    # Independent direct continued fraction, frozen beyond 14 n.
    height = rate/n
    z = complex(energy, height)
    b = np.zeros(14*n+1) if free else 0.5*np.cos(2*np.log1p(np.arange(14*n+1)))
    root = np.sqrt((z-b[-1])**2-4)
    m = (-(z-b[-1]) + (root if root.imag > 0 else -root))/2
    for j in range(len(b)-2, n-1, -1):
        m = -1/(z-b[j]+m)
    flux = m.imag
    for j in range(n-1, -1, -1):
        m = -1/(z-b[j]+m)
        flux *= abs(m)**2
    return flux/m.imag


def profile():
    energy, rate = 0.94, 1.35
    exact = exp(-2*rate/sqrt(4-energy**2))
    assert abs(model_tail(energy, 0, rate, True)-exact) < 1.e-12
    assert abs(tail(energy, 8192, rate, True)-exact) < 1.e-8
    laws = []
    for phase in [0.3, 2.8]:
        predicted = model_tail(energy, phase, rate, False)
        values = []
        for j in (1, 2, 3):
            n = round(exp(j*pi+phase/2))
            values.append(tail(energy, n, rate))
        print(f"phase={phase:.1f}  direct tails={np.round(values, 7)}  law={predicted:.7f}")
        assert abs(values[-1]-predicted) < 2.e-4
        assert abs(values[-1]-predicted) < abs(values[0]-predicted)/10
        laws.append(predicted)
        moment = (np.exp(1j*phase)/(1+2j)).real/2
        assert abs(0.5*np.cos(2*np.log(np.arange(1, n+1))).mean()-moment) < 3/n
    assert abs(laws[0]-laws[1]) > 0.005


def main():
    algebra()
    quadrature()
    profile()
    print("ALL PASS")


if __name__ == "__main__":
    main()

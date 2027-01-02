"""#388. Test residue jumps, Stone weights and cancellation at equal velocities.

Genus zero with several real inverse images, compared with the free
resolvent and the constant-coefficient ODE. Orders 3 to 11. A ninth-order
polynomial has two separate points of maximal contact at one velocity.
The genus-four nonconstant test is check_genus_four_operator.py.
"""
import numpy as np
import sympy as sp
from lax3 import constant, g0, green_monodromy
from numpy.polynomial import Polynomial
from scipy.integrate import quad
from scipy.special import ellipj, ellipk, gamma


def jump():
    worst = 0.
    for n in range(3, 12, 2):
        # The residue at infinity is the coefficient of k^(-1) with reversed sign.
        k = sp.Symbol('k')
        p = k**n-3*k-sp.I
        for j in range(n):
            assert sp.limit(k*(sp.I*k)**j/p, k, sp.oo) == (sp.I**j if j == n-1 else 0)
        assert (-sp.I)**n*sp.I*sp.I**(n-1) == 1
        poly = Polynomial([0, 1])**n-3*Polynomial([0, 1])
        roots = (poly-1j).roots()
        for j in range(n):
            got = np.sum((1j*roots)**j/poly.deriv()(roots))
            worst = max(worst, abs(got-(1j**j if j == n-1 else 0)))
    assert worst < 1e-11
    return worst


def resolvent():
    def kernel(c, z, x):
        roots = np.roots([1, 0, -c, -z])
        sign = 1 if x >= 0 else -1
        r = roots[roots.imag*sign > 0]
        return sign*1j*np.sum(np.exp(1j*r*x)/(3*r**2-c))
    for z in (.4+.3j, 4+1j, -1.5+.1j):
        assert abs(kernel(0, z, 0)-g0(z)) < 1e-12
        assert abs(kernel(3, z, 0)-green_monodromy(z, 0, constant(3))) < 1e-9
    for e in (-3., -.4, 0., .91, 3.):
        roots = np.roots([1, 0, -3, -e])
        roots = roots[abs(roots.imag) < 1e-10]
        assert len(roots) == (3 if abs(e) < 2 else 1)
        for x in (-.7, 0., 1.3):
            stone = (kernel(3, e+1e-9j, x)-kernel(3, e-1e-9j, x))/1j
            weight = np.sum(np.exp(1j*roots*x)/abs(3*roots**2-3))
            assert abs(stone-weight) < 2e-8
    # Fold: the density grows like (2-E)^(-1/2) on the inner side.
    values = [np.sqrt(d)*sum(1/abs(3*r*r-3) for r in np.roots([1, 0, -3, d-2]))
              for d in (1e-4, 1e-6, 1e-8)]
    assert abs(values[-1]-1/np.sqrt(3)) < 3e-5


def equal_velocities():
    # E'=1+(k^2-1)^4. Take the difference of two translates of the
    # same input to kill the wave at -1 while preserving that at +1.
    k = Polynomial([0, 1])
    p = (1+(k*k-1)**4).integ()
    for centre in (1., -1.):
        assert abs(p.deriv()(centre)-1) < 1e-13
        assert all(abs(p.deriv(j)(centre)) < 1e-12 for j in (2, 3, 4))
        assert abs(p.deriv(5)(centre)/120-16/5) < 1e-12

    def factor(s):
        return 1+1j*np.exp(-1j*s*np.pi/2)
    assert abs(factor(-1)) < 1e-14 and abs(factor(1)-2) < 1e-14
    # Check the leading constant on a steepest-descent ray for the model phase.
    w = np.exp(-1j*np.pi/10)
    integral = quad(lambda t: (w*np.exp(-1j*16/5*(t*w)**5)).real, 0, 3, epsabs=1e-13)[0]
    assert abs(integral-gamma(1.2)*np.cos(np.pi/10)*(5/16)**.2) < 1e-12


def real_divisor():
    # Dispersion 4.1 with gamma=0 and Weierstrass roots 1,0,-1. At E=0 the
    # three half-period solutions have squared amplitudes proportional
    # to |y-W(x)|. At x=0 the pole y=-1 is real. Its cleared solution
    # sn(sqrt(2)x,1/2) has initial derivative sqrt(2) and flux -2.
    def jacobi(x):
        return ellipj(np.sqrt(2)*x, .5)[:3]

    def q(x):
        return 3*(1-jacobi(x)[0]**2)

    def dq(x):
        return -6*np.sqrt(2)*np.prod(jacobi(x))
    pot = q, dq, lambda x: 0., lambda x: 0.
    length = np.sqrt(2)*ellipk(.5)
    for x in (0., .4, 1.):
        w = -q(x)/3
        weights = [abs(y-w)/abs(3*y*y-1) for y in (-1, 0, 1)]
        assert abs(weights[0]-jacobi(x)[0]**2/2) < 1e-13
        jump = 2*green_monodromy(1e-6j, x, pot, length).imag
        assert abs(jump-sum(weights)) < 1e-8
        if x:
            assert abs(jump-sum(weights[1:])) > .1


def cubic_involution():
    # On removing exp(i w x), the top term of the cubic equation
    # is -3 i w^2 times the derivative. Reversal requires p = 0.
    x = sp.Symbol('x', real=True)
    w, p, q, dq = sp.symbols('w p q dq', real=True)
    f = sp.Function('f', real=True)(x)

    def conjugated(w, p):
        def shift(y):
            return sp.diff(y, x) + sp.I*w*y
        return sp.expand(sp.I*(shift(shift(shift(f)))+q*shift(f)+dq*f/2)-(p+w**3)*f)
    expr = conjugated(w, p)
    assert expr.coeff(w, 2) == -3*sp.I*sp.diff(f, x)
    assert sp.expand(expr.xreplace({sp.I: -sp.I})+conjugated(-w, p)) == -2*p*f


def main():
    error = jump()
    resolvent()
    equal_velocities()
    cubic_involution()
    real_divisor()
    print(f'ALL PASS residue error {error:.2g}')


if __name__ == '__main__':
    main()

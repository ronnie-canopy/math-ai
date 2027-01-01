"""#379. Independent, division-free curvature polynomial on the two-pole curve.

Build T directly using the tangent vector (w, y C'), keeping the terms in
1 and yw separately. Verify the sign after substitution in a rational
polynomial ring. Also check the bound on E/K by Taylor coefficients and
the reflection at a nonzero-energy contact in the genus-two example.
"""
import sympy as sp
from sympy.polys.rings import ring


def coefficients():
    n = sp.symbols('n')
    # Normalized K has coefficients b_n, normalized E has b_n/(1-2n).
    r = (2*n/(2*n-1))**2
    expr = 16-16*r+3*r*((2*n-2)/(2*n-3))**2+16/(2*n-1)-8*r/(2*n-3)
    assert sp.factor(expr-48*n*(n-1)*(n-2)*(n-3)/((2*n-1)*(2*n-3))**2) == 0
    m = sp.symbols('m')
    k = sum(sp.binomial(2*j, j)**2*(m/16)**j for j in range(6))
    e = sum(sp.binomial(2*j, j)**2*(m/16)**j/(1-2*j) for j in range(6))
    poly = sp.Poly((4-m)*(4-3*m)*k-8*(2-m)*e, m)
    assert min(poly.monoms()) == (4,) and poly.nth(4) > 0
    print('E/K bound, first nonzero coefficient', poly.nth(4))


def positive():
    _, x, h, p, q, eta = ring('X,H,P,R,eta', sp.QQ)
    # p=e2-e3, q=e1-e2, t=e3-X, s=y^2. Keep z multiplied by den.
    e3 = -(2*p+q)/3
    k = e3+p+q+h
    t = e3-x
    s = k-t
    den = 24*(p+2*q)
    z = den*(t-eta)+p*p+16*p*q+16*q*q
    c = -4*x*(x+p)*(x+p+q)
    cp = -c.diff(x)
    cpp = -cp.diff(x)
    a, b = 12*s-6*k, 2*cp
    u, v = -24*c+a*cp, b-4*s*cpp
    t0 = -2*s*z*u-den*(v*c+b*s*cp)+a*c*(4*s*den-2*z)
    t1 = den*(u-a*cp-4*s*b)+2*z*(b-v)
    f = t0**2+s*c*t1**2
    assert len(f) == 526 and all(v > 0 for v in f.values())
    assert {m[0] for m in f} == set(range(7))
    assert {m[0] for m in f if m[4] == 0} >= {0, 6}
    # Compare the normalization of the leading coefficient with the
    # rhombic calculation. Clear the denominator of the zeta constant.
    e2, e1 = e3+p, e3+p+q
    g2 = -4*(e1*e2+e2*e3+e3*e1)
    g3 = 4*e1*e2*e3
    mean = z-den*t
    ell = den*(3*k**4+6*g2*k*k-12*g3*k-g2*g2)-24*mean*(k**3-g3)
    assert f.diff(x).diff(x).diff(x).diff(x).diff(x).diff(x) == 720*768*den*ell
    print('Coefficients in X^0 to X^6:', [sum(m[0] == j for m in f) for j in range(7)])


def symmetry():
    s, b = sp.symbols('s b')

    def f(u, sign):
        return u**3+sign*(3*u**2+b)**2/4

    assert sp.expand(f(s, 1)+f(-s, -1)) == 0
    assert ((s+1)/2).subs(s, -sp.Rational(1, 9)) == sp.Rational(4, 9)


def main():
    coefficients()
    positive()
    symmetry()
    print('ALL PASS')


if __name__ == '__main__':
    main()

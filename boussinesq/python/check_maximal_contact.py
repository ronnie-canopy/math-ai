"""#384. Global uniqueness of symmetric genus-two contact seven.

Reconstruct the two contact equations from the local square root, check
their elimination and both period derivatives by exact arithmetic. Compare
the real integral to the Fourier series independently and test the unique
crossings. Numerical quadrature only illustrates the analytic proof. Use
the rationalized integrand to avoid cancellation at infinity.
"""
import numpy as np
import sympy as sp
from check_rhombic_bands import lattice
from scipy.integrate import quad
from scipy.optimize import brentq
from sympy.polys.rings import ring

k, x, y, c, t = sp.symbols('k X Y c t')
g = x-3*k*k
d = y-k**3
e0 = 243*k**4-54*x*k*k-72*k*y-x*x
req = k/2+g**2/(24*d)


def zero(expr):
    assert sp.cancel(expr) == 0, sp.factor(expr)


def equations():
    # Same local parameter as Dispersion 5.3. Expand the square root directly.
    u = sp.Symbol('u')
    w = sp.series(-sp.sqrt(4-12*k*u+(12*k*k-x)*u**2+(-4*k**3+x*k+y)*u**3), u, 0, 5).removeO()
    lam = sp.cancel(2*(w+2-3*k*u)/u**2)  # lambda/s
    assert lam.is_polynomial(u)
    res = sp.expand((k-2*c)*w*(lam+2*u*lam.diff(u))+2*lam.subs(u, 0)*sp.cancel((w+2-2*(k+c)*u)/u))
    zero(res.coeff(u, 0))
    a, b = res.coeff(u, 1), res.coeff(u, 2)
    zero(a+6*d*(c-req))
    zero(req.diff(k)-(k**3-x*k+2*y)**2/(8*d**2))
    f = 5*k**6-13*k**4*x+56*k**3*y-k**2*x**2-8*k*x*y+x**3-16*y**2
    zero(sp.resultant(a, b, c)+3*g*f/32)
    zero(f.subs(k, 0)-x**3+16*y**2)
    zero(sp.discriminant(f, y)-64*g**2*(x+6*k**2))
    zero((4*(2*req)**3-x*(2*req)-y).subs(k, 0).subs(x**3, 16*y**2).subs(x**6, 256*y**4)+sp.Rational(47, 27)*y)
    print('Jet equations and elimination OK')
    return f


def periods():
    z = sp.Symbol('z')
    poly = 4*z**3-x*z-y
    for j, h, r in [(0, -z/4, z*z/2-x/12), (1, x/48, x*z/24+y/8)]:
        zero(z**j*(-3*y*z/2-x**2/12)/2 - h*poly - r.diff(z)*poly+r*poly.diff(z)/2)
    print('Both period variations modulo exact differentials OK')


def variation(xx, yy, rr):
    a, b = sp.Matrix([[-3*yy/2, 2*xx], [-xx**2/12, 3*yy]]).inv()*sp.Matrix([xx.diff(t), yy.diff(t)])
    return sp.factor(a*(-rr**2/4-xx/48)+b*rr-rr.diff(t))


def seventh(f):
    xx, yy = t**2-6, -(t**3-t**2-9*t+13)/4
    rr = -(t*t+3*t-12)/(6*(t-1))
    p = 11*t*t+12*t-99
    sub = {k: -1, x: xx, y: yy}
    zero(f.subs(sub))
    zero(f.diff(y).subs(sub)-8*t*(t*t-9))
    zero(-4+xx-yy-(t-3)*(t+3)**2/4)
    zero(4-xx+yy+(t-3)*(t+3)**2/4)
    zero(req.subs(sub)-rr)
    zero(d.subs(sub)+(t-3)*(t-1)*(t+3)/4)
    zero(xx**3-27*yy**2+(t-3)**3*(t+3)*p/16)
    zero(e0.subs(sub)+(t**2-9)*(t*t+18*t+33))
    zero(variation(xx, yy, rr)+15*(t-3)**2*(t+3)/(2*(t-1)**2*p))
    z = sp.Rational(12, 5)
    assert p.subs(t, z) < 0 and yy.subs(t, z) > 0 and rr.subs(t, z) < 0
    print('Order seven, admissible range, signs and simple crossing OK')


def curvature():
    # Evaluate the division-free norm from Dispersion 5.1 in a fresh polynomial ring.
    ring0, r, v = ring('r,v', sp.QQ)
    arg = -1-r
    xx = v**2-6
    yy = -(v**3-v**2-9*v+13)/4
    den = 6*(v-1)
    z = den*arg-(v**2+3*v-12)
    poly = 4*arg**3-xx*arg-yy
    cp, cpp = 12*arg**2-xx, 24*arg
    a, b = 12*r+6, 2*cp
    u, w = -24*poly+a*cp, b-4*r*cpp
    t0 = -2*r*z*u-den*(w*poly+b*r*cp)+a*poly*(4*r*den-2*z)
    t1 = den*(u-a*cp-4*r*b)+2*z*(b-w)
    norm = t0**2+r*poly*t1**2
    common = 9*(v-3)**4*(v+3)**3
    coeff = [v**2*(v+3)**3, 4*(v+3)**2*(8*v**2-3*v-9),
             4*(53*v**3+213*v**2-117*v-405), 192*(v+3)*(3*v-4), 576*(v-1)]
    assert norm == common*sum(u*r**j for j, u in enumerate(coeff))
    for u in coeff:
        assert all(a > 0 for a in u.compose(v, v+ring0(3)/2).values())
    # At t=3/2, C(-1/4)<0<C(0) and c<7/4.
    for point, sign in [(sp.Rational(-1, 4), -1), (0, 1)]:
        assert sign*(4*point**3+sp.Rational(15, 4)*point+sp.Rational(5, 32)) > 0
    assert sp.Rational(1, 4)+sp.sqrt(sp.Rational(18, 16)) < sp.Rational(7, 4)
    print('Order seven has no finite-y inflections, exact quartic norm OK')


def prepared():
    # Units at a double zero in z = k^2 do not change real root counts.
    a, b, u0, u1, z = sp.symbols('a b u0 u1 z')
    pol = (u0+u1*z)*(z**2+a*z+b)
    mat = sp.Matrix([pol.subs(z, 0), pol.diff(z).subs(z, 0)]).jacobian([b, a])
    assert mat.det() == u0**2
    for r, s, count, order in [(-2, -1, 1, 3), (-1, 2, 3, 3), (1, 2, 5, 3),
                                (1, 1, 3, 4), (0, -1, 1, 5), (0, 1, 3, 5), (0, 0, 1, 7)]:
        curv = sp.Poly(z*(z**2-r)*(z**2-s), z)
        assert curv.count_roots() == count
        assert 2+max(j for _, j in curv.sqf_list()[1]) == order
    print('Prepared quadratic and all seven inflection patterns OK')


def transition():
    xx, yy = 3-t, t*(t-60)/72-1
    rr = -sp.Rational(1, 2)+3*t/(t-60)
    sub = {k: -1, x: xx, y: yy}
    zero(e0.subs(sub))
    zero(-4+xx-yy+t*(t+12)/72)
    zero(e0+g*(g-12*k*k)-72*k*(4*k**3-x*k-y))
    zero(e0.subs({k: 0})+x**2)
    zero(req.subs(sub)-rr)
    zero(variation(xx, yy, rr)-4*(t+12)*(t+120)/(3*(t-60)**2*(t+24)))
    print('Multiplicity transition OK')


def branches():
    z, w = sp.symbols('z w')
    for xx, yy, kk, count in [(4, 0, 2, 6), (4, 0, -2, 0), (4, 0, sp.Rational(1, 2), 4),
                              (0, 4, 0, 0), (0, 4, 2, 2)]:
        arg = kk-z**2
        poly = sp.Poly(-4*arg**3+xx*arg+yy, z)
        assert poly.degree() == 6 and poly.discriminant() != 0
        assert poly.count_roots() == count
        energy = 4*z**3-6*kk*z+2*w
        zero(energy.subs({z: -z, w: -w})+energy)
        zero((4*z**3-6*kk*z)**2-4*poly.as_expr() -
             (4*(xx-3*kk**2)*z**2+4*(4*kk**3-xx*kk-yy)))
    print('Branch counts 0, 2, 4 and 6 and cancellation at the second infinity OK')


def integral(xx, yy):
    roots = np.roots([4, 0, -xx, -yy])
    e, = [z.real for z in roots if abs(z.imag) < 1e-8]
    delta = (3*e**2-xx)/4
    assert delta > 0

    def weight(z):
        return np.hypot(z*z+1.5*e, np.sqrt(delta))

    den = quad(lambda z: 1/weight(z), 0, np.inf, epsabs=1e-12, epsrel=1e-12)[0]
    num = quad(lambda z: delta/weight(z)/(weight(z)+z*z+1.5*e), 0, np.inf, epsabs=1e-12, epsrel=1e-12)[0]
    cc = e/2+num/den
    assert cc > e/2
    if e > 0:
        assert cc < e/2+delta/(6*e)
    return cc


def numerical():
    for h in (.36, .5, .5629562922385735, .8, 1.):
        eta, xx, yy = lattice(h)
        assert abs(integral(xx, yy)-eta) < 1e-9

    def seven(a):
        return integral(a*a-6, -(a**3-a*a-9*a+13)/4)+(a*a+3*a-12)/(6*(a-1))

    def edge(a):
        return integral(3-a, a*(a-60)/72-1)+.5-3*a/(a-60)

    root = brentq(seven, 1.01, 2.4)
    boundary = brentq(edge, 61, 1e4)
    eta, xx, yy = lattice(.5629562922385735)
    kk = -16.884424529467794
    assert abs(root**2-6-xx/kk**2) < 1e-10
    assert abs(-(root**3-root**2-9*root+13)/4-yy/abs(kk)**3) < 1e-10
    assert seven(2) < 0 < seven(2.2) and edge(61) < 0 < edge(1e4)
    return root, boundary


def main():
    seventh(equations())
    periods()
    curvature()
    prepared()
    transition()
    branches()
    root, edge = numerical()
    print(f'ALL PASS. t = {root:.11f}, u = {edge:.10f}')


if __name__ == '__main__':
    main()

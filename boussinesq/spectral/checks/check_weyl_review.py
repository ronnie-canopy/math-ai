"""Independent finite checks of Paper I review #337."""
import numpy as np
import sympy as sp
from scipy.integrate import quad


def kernel(r):
    """Cutoff kernel at unit scale, obtained by integrating along the arc."""
    if r == 0:
        return 1/np.pi
    w = np.exp(2j*np.pi/3)
    return 2/(np.pi*r)*sum((v/(1-v))*np.expm1(-(1-v)*np.exp(1j*np.pi/6)*r)
                           for v in (w, w**2)).imag


def traces():
    assert abs(2*quad(kernel, 0, 60)[0]-2/3) < 1e-11
    # Independent real-axis integral at a jump, with the two outgoing roots.
    a, b = -2., 5.

    def shift(e):
        def root(t):
            return abs(t)**(1/3)*np.exp(-1j*np.sign(t)*np.pi/6)
        l, r = root(e+a), root(e+b)
        return np.angle(1j/(l*l+l*r+r*r))/np.pi-(5/6 if e > 0 else 1/6)

    for radius in (6, 60):
        val = quad(shift, -radius, radius, points=[-b, 0, -a], epsabs=1e-11)[0]
        assert abs(val-(a+b)/3) < 1e-9
    # Unit box p on [0,L]. Compare the real-axis cutoff's linear response
    # from the arc and the integrated spatial kernel.
    for length in (.1, 1., 4.):
        def response(theta, length=length):
            z = np.exp(1j*(theta-np.pi/2)/3)
            w = np.exp(2j*np.pi/3)
            linear = sum(v*(-np.expm1(-(1-v)*z*length))/((1-v)*z)
                         for v in (w, w**2))
            return -(np.exp(1j*theta)*linear/(3*z*z)).imag/np.pi
        assert abs(quad(response, 0, np.pi)[0]-quad(kernel, 0, length)[0]) < 1e-11
    print("Kernel mass, three box responses and two step cutoffs passed")


def endpoint():
    c, s, t, w, q, e, x = sp.symbols("c s t w q e x", real=True)
    # Null jet at u=1. Differentiate Q using the modified system.
    u, v, y = 1, s+sp.I*t, (s*s+t*t)/2+sp.I*w
    dv, dy = y-q*u/2, -sp.I*e*u-q*v/2
    cone = -2*sp.im(v.conjugate()*y)-3*c*c*t-2*c**3
    deriv = -2*sp.im(dv.conjugate()*y+v.conjugate()*dy)-3*c*c*w-4*c**3*s
    assert sp.expand(cone-t*s*s-(t-2*c)*(t+c)**2+2*s*w) == 0
    assert sp.expand(deriv-2*(e-2*c**3)*s+(3*c*c-q)*w) == 0
    assert sp.expand(x**3-3*c*c*x-2*c**3-(x+c)**2*(x-2*c)) == 0
    print("Endpoint cone identity and double root passed")


def constants_and_speeds():
    h, z, s, r = sp.symbols("h z s r", positive=True)
    lower = h*z+(3/(2*z)+h*z*z/4)**2/2
    assert sp.expand(lower-11*h*z/8-9/(8*z*z)-h*h*z**4/32) == 0
    for expr, var, optimum in [
        (11*h*z/8+9/(8*z*z), z, (18/(11*h))**sp.Rational(1, 3)),
        (h/(3*s)+s*s/8, s, (4*h/3)**sp.Rational(1, 3)),
        ((1+r*r)/r**sp.Rational(5, 3), r, sp.sqrt(5)),
    ]:
        assert sp.simplify(sp.diff(expr, var).subs(var, optimum)) == 0
    for left, right in [(1., 3.), (3., 1.)]:
        for alpha in (.01, 1/left, .75, 2., 10.):
            speed = left if alpha <= 1/left else right+(1-right/left)/alpha
            distance = alpha*speed
            time = min(distance, 1)/left+max(distance-1, 0)/right
            assert abs(time-alpha) < 1e-12
    print("Cubic estimates, Poisson optimization and block inversion passed")


if __name__ == "__main__":
    traces()
    endpoint()
    constants_and_speeds()
    print("ALL PASS")

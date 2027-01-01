"""IV, Section 5. Angular cutoff and mixed L1 bound.

Exact dilation identities and endpoint constant. Sample the angular
differential inequality under nonconstant perturbations of both signs.
Check its endpoints for a closed form embedded state, using the modified
jet rather than the ordinary second derivative. Finite tests only.
"""
import numpy as np
import sympy as sp


def algebra():
    q, p, k = sp.symbols("Q P k", positive=True)
    scale = q/sp.pi+p/q
    # At the minimum allowed P for fixed k, scale/k >= sqrt(2) - 1/2.
    a = sp.pi*k/q
    gap = scale.subs(p, (sp.pi*k**2-q*k)/2)/k-(sp.sqrt(2)-sp.Rational(1, 2))
    assert sp.simplify(gap-(a-sp.sqrt(2))**2/(2*a)) == 0
    assert sp.sqrt(2)-sp.Rational(1, 2) > sp.Rational(10, 11)
    cost = (q*sp.sqrt(scale)+p/sp.sqrt(scale))**2
    assert sp.simplify(cost-4*q*p-q**4/(sp.pi**2*scale)) == 0
    # The equality family Q ~ P ~ 4r in IX.3.1, rescaled to P = 1.
    r = sp.symbols("r", positive=True)
    s = 1/sp.sqrt(4*r)
    assert sp.simplify(s**sp.Rational(3, 2)*r/sp.sqrt(s*4*r)) == sp.Rational(1, 4)
    assert (45+sp.Rational(40, 7)*sp.Rational(15, 2))*96 < 8500


def modes(sign, k):
    theta = k*np.array([np.sqrt(3)/2-.5j*sign, 1j*sign, -np.sqrt(3)/2-.5j*sign])
    v = (theta[None, :]/k)**np.arange(3)[:, None]/np.sqrt(3)
    assert np.linalg.norm(v.conj().T@v-np.eye(3)) < 1e-14
    return theta, v


def product_obstruction():
    # u = sech(bx)^(a/b) exp(-ix/2), h = tanh(bx).
    a = sp.sqrt(3)/2
    b, h = sp.symbols("b h", positive=True)
    d = -a*h-sp.I/2
    q = (sp.Rational(3, 4)+2*a*b)*(1-h**2)
    p = -(sp.Rational(3, 4)+a*b/2)*(1-h**2)

    def dx(y):
        return b*(1-h**2)*sp.diff(y, h)

    z = d**2+dx(d)+q/2
    assert sp.expand(dx(z)+d*z+sp.I*(1+p)+q*d/2) == 0
    product = -4*q.subs(h, 0)*p.subs(h, 0)/b**2
    assert sp.limit(product, b, sp.oo) == 3
    assert product.subs(b, 1) < 16


def angles():
    rng = np.random.default_rng(183)
    for sign in (-1, 1):
        for k in (.2, 1., 4.):
            theta, v = modes(sign, k)
            for _ in range(300):
                z = rng.normal(size=3)+1j*rng.normal(size=3)
                q, p = rng.normal(size=2)
                b = -q/(2*k)*np.eye(3, k=-1, dtype=complex)
                b[2, 0] = -1j*p/k**2
                dz = theta*z+v.conj().T@b@v@z
                f, g = abs(z[0]), np.linalg.norm(z[1:])
                df = (z[0].conjugate()*dz[0]).real/f
                dg = np.vdot(z[1:], dz[1:]).real/g
                assert (f*dg-g*df)/(f*f+g*g) <= abs(q)/(2*k)+abs(p)/k**2+1e-12

        # E = sign, u = sech(x)^a exp(-i sign x/2), a = sqrt(3)/2.
        _, v = modes(sign, 1.)
        a = np.sqrt(3)/2
        x = np.linspace(-20, 20, 4001)
        w = np.cosh(x)**-2
        d = -a*np.tanh(x)-.5j*sign
        q = (.75+2*a)*w
        p = -sign*(.75+a/2)*w
        z2 = d**2-a*w+q/2
        z2p = -2*a*w*d-.75*w*np.tanh(x)
        assert np.max(abs(z2p+d*z2+1j*(sign+p)+q*d/2)) < 1e-13
        z = v.conj().T@np.array([np.ones_like(x), d, z2])
        angle = np.arctan2(np.linalg.norm(z[1:], axis=0), abs(z[0]))
        assert angle[0] < 1e-12 and abs(angle[-1]-np.pi/2) < 1e-12
        assert np.trapezoid(abs(q)/2+abs(p), x) > np.pi/2


def main():
    algebra()
    product_obstruction()
    angles()
    print("ALL PASS")


if __name__ == "__main__":
    main()

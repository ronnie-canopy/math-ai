"""IV, #375. Exact contact and the inflection count for the tuned cubic.

Check both asymptotic curvature signs symbolically. Test against Fourier
eigenvector derivatives, a constant control, and lax3 monodromy. Subtracting
two band energies to get curvature is inaccurate near fifth-order contact.
These finite samples cannot exclude further or multiple zeros.
"""
import numpy as np
import sympy as sp
from lax3 import constant, monodromy
from scipy.optimize import brentq


def identities():
    r, u, z, v = sp.symbols('r u z v')
    # After division by k at k=0, the central mode has energy -1.
    a = sp.Matrix([[2, -u/4, 0], [-u/4, -1, u/4], [0, u/4, 2]])
    assert sp.expand((a-z*sp.eye(3)).det()-(2-z)*((2-z)*(-1-z)-u**2/8)) == 0
    assert sp.expand((1-sp.sqrt(9+u**2/2))/2).series(u, 0, 4).removeO() == -1-u**2/24
    b = sp.diag(3*v, -3*v)+sp.Matrix([[1, -1], [-1, 1]])/48
    for sign in (-1, 1):
        poly = (b-sp.eye(2)*(1+sign*r)/48).det()
        assert sp.expand(poly).subs(r**2, 1+20736*v**2).expand() == 0

        def diff(f):
            return 3*(r-1/r)*sp.diff(f, r)
        f = 1+sign*r
        curvature = diff(diff(f))-3*diff(f)+2*f
        assert sp.factor(curvature-(1+sign*r)*(2*r**3+9*r-9*sign)/r**3) == 0
    assert sp.limit((1-sp.sqrt(1+20736*v**2))/(48*v**2), v, 0) == -216
    print('Exact scaled roots and curvatures OK')


def bands(k, eps, eta, tail=0., size=7):
    """E, E'', E''' by the reduced resolvent. Eigenvalues ordered by energy."""
    x = np.arange(-size, size+1)+k
    q = 1-eta*eps**2
    h = np.diag(x**3-q*x)
    first = np.diag(3*x**2-q)
    for j, value in ((1, eps/2), (3, tail*eps**3/2)):
        i = np.arange(len(x)-j)
        h[i, i+j] = h[i+j, i] = -value*(x[i]+j/2)
        first[i, i+j] = first[i+j, i] = -value
    e, basis = np.linalg.eigh(h)
    d = basis.T@first@basis
    d2 = basis.T@(6*x[:, None]*basis)
    result = []
    for i in range(size-1, size+2):
        g = e[i]-e
        g[i] = np.inf
        w = d[:, i]/g
        second = d2[i, i]+2*w@d[:, i]
        third = 6+6*(w@d2[:, i]+w@(d@w-d[i, i]*w))
        result.append((e[i], second, third))
    return np.array(result)


def compare_ode(k, eps, eta, tail):
    q = 1-eta*eps**2
    pot = constant(q) if not eps else (
        lambda x: q+eps*np.cos(x)+tail*eps**3*np.cos(3*x),
        lambda x: -eps*np.sin(x)-3*tail*eps**3*np.sin(3*x),
        lambda x: 0., lambda x: 0.)
    expected = np.exp(2j*np.pi*k)
    for en in bands(k, eps, eta, tail)[:, 0]:
        m = monodromy(en, 0., pot, period=2*np.pi)
        assert np.min(np.abs(np.linalg.eigvals(m)-expected)) < 2e-8


def main():
    identities()
    k = .13
    free = bands(k, 0., 0.)
    assert np.allclose(free[:, 1], 6*np.array([k, k-1, k+1]), rtol=0, atol=1e-12)
    assert np.max(abs(free[:, 2]-6)) < 1e-12
    compare_ode(k, 0., 0., 0.)
    for tail in (0., .23):
        for eps in (.08, .04, .02):
            eta = brentq(lambda z, eps=eps, tail=tail: bands(0., eps, z, tail)[1, 2], -.03, .07)
            assert abs(eta-5/288) < eps**2
            compare_ode(.071, eps, eta, tail)
            for shift in (-.04, 0., .04):
                def curv(x, shift=shift, eps=eps, eta=eta, tail=tail):
                    return bands(x, eps, eta+shift, tail)[:, 1]
                left = brentq(lambda x: curv(x)[0], eps*.08, .25)
                assert abs(left/np.sqrt(eps)-72**(-.25)) < .1*eps
                assert abs(bands(left, eps, eta+shift, tail)[0, 2]-24) < 50*eps
                side = 0.
                if shift < 0:
                    side = brentq(lambda x: curv(x)[1], eps*.02, eps*.2)
                    assert abs(side/eps-np.sqrt(-shift/5)) < eps**2
                xs = np.geomspace(.016*eps, .35, 100)
                data = np.array([curv(x) for x in xs])
                assert np.all(data[:, 2] > 0)
                assert np.all(data[:, 1]*(side-xs) > 0)
                assert np.all(data[:, 0]*(xs-left) > 0)
            print(f'tail={tail} eps={eps} eta*={eta:.8f} outer root/sqrt(eps)={left/np.sqrt(eps):.7f}')
    print('ALL PASS')


if __name__ == '__main__':
    main()

"""Spectral projection flux, family 262 comparison, and the stationary cubic bound."""

import numpy as np
import sympy as s
from scipy.special import gamma


def identities():
    # The jet matrix is the Hermitian part of the half-jump expression.
    q = s.symbols("q", real=True)
    b = s.Matrix([[q, 0, 1], [0, -1, 0], [1, 0, 0]])
    v, u = (s.Matrix(s.symbols(prefix + "0:3")) for prefix in ("v", "u"))
    a = v*u.T/(u.T*b*v)[0]
    assert s.cancel(s.trace(b*(a-b.inv()/2))) == -s.Rational(1, 2)
    # Sharp shell rearrangement in dk/(2 pi). d is the L1 distance.
    k, m, d = s.symbols("k m d", positive=True)
    r, h = s.pi*m, s.pi*d/2
    cost = (s.integrate(k**2, (k, r, r+h))-s.integrate(k**2, (k, r-h, r)))/s.pi
    assert s.simplify(3*cost-3*s.pi**2*m*d**2/2) == 0
    # The cutoff correction in the local trace formula.
    x = s.Symbol("x")
    w, rho = s.Function("w")(x), s.Function("rho")(x)
    error = w**2*rho.diff(x, 2)/3+w*w.diff(x)*rho.diff(x)+w.diff(x)**2*rho
    primitive = (w**2*rho.diff(x)+w*w.diff(x)*rho)/3
    assert s.expand(error-primitive.diff(x)-(2*w.diff(x)**2-w*w.diff(x, 2))*rho/3) == 0
    g, c = s.symbols("g c", positive=True)
    opt = (2*g+1)/3
    assert s.simplify(((g+s.Rational(1, 2))/c-3*g/(3*c-1)).subs(c, opt)) == 0


def singular_mass():
    # One unit atom at zero plus constant density on the line. On (-1,1)
    # take the positive excess above M. Reversing the limits gives zero.
    for cutoff in (2, 5, 10):
        eps = 10.**(-np.arange(2, 10))
        radius = np.sqrt(eps/(np.pi*(cutoff-1))-eps**2)
        excess = 2*np.arctan(radius/eps)/np.pi-2*radius*(cutoff-1)
        assert np.all(np.diff(excess) > 0) and excess[-1] > 0.999
    # A rank-one ring need not be saturated (Paper 0, #112).
    z = s.Symbol("z")
    u = s.Matrix([[0, 1, 0], [0, 0, 1], [z, 0, 0]])
    assert u**4 == z*u and (u**4).subs(z, 0) == s.zeros(3)
    assert (u**4).charpoly().as_expr() == s.Symbol("lambda")**3-z**4


def periodic():
    # Period 1, q=-1+0.6 cos(2 pi x), p=2 cos(2 pi x).
    # Central Bloch eigenvalue is strictly increasing. Integrate with no
    # derivative data in the endpoint calculation, then test the flux.
    from scipy.optimize import brentq

    for n in (4, 7):
        modes = np.arange(-n, n+1)
        off = np.diag(np.ones(2*n), 1)+np.diag(np.ones(2*n), -1)
        q = -np.eye(len(modes))+0.3*off

        def cell(theta, modes=modes, q=q, off=off, n=n):
            k = 2*np.pi*modes+theta
            H = np.diag(k**3)-(k[:, None]+k[None, :])*q/2-off
            vals, vec = np.linalg.eigh(H)
            u = vec[:, n]
            return vals[n], (k*u) @ (k*u), u @ q @ u

        total = np.zeros(3)
        length = 0
        nodes, weights = np.polynomial.legendre.leggauss(36)
        for left, right in ((-4., -0.3), (0.8, 2.)):
            a, b = [brentq(lambda z, e=e, cell=cell: cell(z)[0]-e, -2.5, 2.5)
                    for e in (left, right)]
            for t, w in zip(nodes, weights, strict=True):
                _, kinetic, potential = cell((a+b+t*(b-a))/2)
                total += np.array([1, kinetic, potential])*w*(b-a)/(4*np.pi)
            length += right-left
        mass, kinetic, potential = total
        err = abs(3*kinetic-potential-length/(2*np.pi))
        assert err < 2e-9
        assert np.pi**2*mass**3 <= 3*kinetic < length/(2*np.pi)
        print("modes, DOS, flux residual", 2*n+1, mass, err)


def soliton():
    # Part IV, normalized wave sech(x) exp(-ix/sqrt(3))/sqrt(2).
    # K=1/3+1/3 and q=3 sech^2 x. Compare all moments on a grid.
    k = 2/3
    assert abs(3*k-3*0.5*4/3) < 1e-14
    g = np.linspace(1, 1.499, 500)
    c = (2*g+1)/3
    p = g+0.5
    lt = ((g-0.5)/p)**(g-0.5)*gamma(g+1)/(np.sqrt(np.pi)*gamma(g+1.5))
    integral = 3**p*np.sqrt(np.pi)*gamma(p)/gamma(p+0.5)
    ratio = ((3*c-1)*k)**g/(lt*c**p*integral)
    assert np.all(ratio < 1)
    print("soliton ratio range", ratio.min(), ratio.max())


if __name__ == "__main__":
    identities()
    singular_mass()
    periodic()
    soliton()
    print("PASS")

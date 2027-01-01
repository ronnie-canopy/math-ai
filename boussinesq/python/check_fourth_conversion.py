"""Scattering II. Conversion under F(D^2) perturbations and transparent cells.

Compare transfer commutation and flux with scattering at four and six
real frequencies. For the fourth order square, integrate the expanded
equation independently of the two Schrodinger equations. Sort incoming
waves by velocity (not momentum). For the cell construction use the
weighted equation to avoid differencing steep smooth transitions.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def integrate(a, n, end=1., step=.1):
    sol = solve_ivp(lambda x, v: (a(x)@v.reshape(n, n)).ravel(), (0., end),
                    np.eye(n).ravel(), method="DOP853", rtol=1e-12, atol=1e-13, max_step=step)
    assert sol.success
    return sol.y[:, -1].reshape(n, n)


def bump(x):
    y = 2*x-1
    d = 1-y*y
    if d < .002:
        return 0., 0., 0.
    v = .2*np.exp(1-1/d)
    return v, -4*y*v/d**2, 4*v*(4*y*y/d**4-2/d**2-8*y*y/d**3)


def equation(roots, kind):
    # P(D)-E = product(D^2-roots[j]); ordinary derivative coordinates.
    n = 2*len(roots)
    p = np.polynomial.Polynomial.fromroots(roots)
    coeff = p.coef*(-1)**np.arange(len(roots)+1)
    a = np.eye(n, k=1)
    a[-1, ::2] = -coeff[:-1]/coeff[-1]

    def ode(x):
        v, dv, ddv = bump(x)
        m = a.copy()
        if kind == "square":
            assert n == 4
            m[-1, :3] -= [v*v-sum(roots)*v-ddv, -2*dv, -2*v]
        elif kind == "scalar":
            m[-1, 0] -= v/coeff[-1]
        return m
    t = integrate(ode, n)
    k = np.sort(np.r_[np.sqrt(roots), -np.sqrt(roots)])
    speed = 2*k*p.deriv()(k**2)
    jets = (1j*k)**np.arange(n)[:, None]
    g = np.exp(-1j*k[:, None])*np.linalg.solve(jets, t@jets)
    pos = np.diag((speed > 0).astype(float))
    neg = np.eye(n)-pos
    s = np.linalg.solve(pos-g@neg, g@pos-neg)
    w = np.sqrt(abs(speed))
    unit = w[:, None]*s/w[None, :]
    assert abs(unit.conj().T@unit-np.eye(n)).max() < 3e-9
    mix = abs(unit[abs(k[:, None]) != abs(k)]).max()
    comm = abs(t@a@a-a@a@t).max()
    print(n, kind, "conversion and commutator", mix, comm)
    if kind == "scalar":
        assert min(mix, comm) > 1e-4
    else:
        assert max(mix, comm) < 2e-9
    if kind == "free":
        assert abs(s-np.eye(n)).max() < 1e-10
    if kind == "square":
        assert abs(unit-np.diag(np.diag(unit))).max() > .01
        for lam in roots:
            # The bump and its derivatives vanish at both ends.
            q = integrate(lambda x, e=lam: np.array([[0., 1.], [bump(x)[0]-e, 0.]]), 2)
            j = np.vstack((np.eye(2), -lam*np.eye(2)))
            assert abs(t@j-j@q).max() < 1e-9


def symbolic():
    x = sp.Symbol("x")
    u, v = (sp.Function(name)(x) for name in ("u", "v"))
    c = sp.Symbol("c")

    def L(f):
        return -sp.diff(f, x, 2)+v*f

    expected = u.diff(x, 4)+(c-2*v)*u.diff(x, 2)-2*v.diff(x)*u.diff(x)+(v**2-c*v-v.diff(x, 2))*u
    assert sp.expand(L(L(u))-c*L(u)-expected) == 0
    # A non-affine conversion in the fourth-order band.
    q = sp.sqrt(c-x*x)
    assert sp.simplify(q.diff(x, 2)*q**3+c) == 0


def cells():
    ell = 1.5*np.pi
    rho = 3.

    def smooth_step(t):
        if t <= 0:
            return 0.
        if t >= 1:
            return 1.
        return 1/(1+np.exp(np.clip(1/t-1/(1-t), -650, 650)))

    def matrix(d, k=1.):
        def ode(x):
            z = (x-ell/2)**2
            w = 1+(rho-1)*smooth_step((d/2-np.sqrt(z))/.025+.5)
            return np.array([[0., 1/w], [-k*k*w, 0.]])
        return integrate(ode, 2, ell, .035)
    lo, hi = np.pi/4, 3*np.pi/4
    for d in (lo, hi):
        sharp = -(rho+1/rho-2)*np.sin(d)*np.sin(ell-d)
        assert abs(matrix(d).trace()-sharp) < .06
    assert matrix(lo).trace() > 0 > matrix(hi).trace()
    d = brentq(lambda d: matrix(d).trace(), lo, hi, xtol=1e-11)
    t = matrix(d)
    assert abs(t@t+np.eye(2)).max() < 2e-9
    assert abs(matrix(d, 0.)[:, 0]-[1, 0]).max() < 1e-12
    assert abs(matrix(lo)@matrix(lo)+np.eye(2)).max() > .1
    print("smooth plateau length, transparency error", d, abs(t@t+np.eye(2)).max())


def jumps():
    """Tail tests with a jump at the origin and a reflected term.

    Use the triangular Fourier cutoff on [-1, 1]. Its positive half
    has a 1/x tail. Translate to -N, where reflection cannot cancel it.
    The paired infinity test uses a symmetric punctured interval.
    """
    from scipy.special import sici

    def kernel(x):
        return 1j/x+(1-np.exp(1j*x))/x**2

    last = np.zeros(2)
    for n in (64, 256, 1024, 4096):
        z = np.linspace(1., n/2, n)
        # This reflected jump cancels the direct one at coincident centers.
        direct = kernel(z)
        image = kernel(2*n-z)
        area = np.trapezoid(abs(direct-image), z)
        si, ci = sici(np.array([2., 2.*n]))
        focus = abs(np.log(n)-(ci[1]-ci[0]+1j*(si[1]-si[0])))
        assert min(area, focus) > np.log(n)-3
        assert np.all(np.array([area, focus]) > last+.7)
        last = np.array([area, focus])
    print("model endpoint tests at N=4096", last)


def gauge():
    """Check the third derivative term and a phase jump at infinity.

    A Gaussian approximate identity has bounded L1 norm. A relative
    minus sign in the tails yields a Dawson kernel with logarithmic mass.
    """
    from scipy.special import dawsn

    x = sp.Symbol("x", real=True)
    f, h = (sp.Function(name)(x) for name in ("f", "h"))
    g = sp.exp(sp.I*h)
    left = sp.expand(g*sp.diff(f/g, x, 4))
    assert sp.simplify(left.coeff(f.diff(x, 3))+4*sp.I*h.diff(x)) == 0
    # A smooth cutoff is not needed for the Gaussian high-frequency test.
    z = np.geomspace(1., 4096., 32769)
    primitive = 2*dawsn(z)
    mass = np.trapezoid(primitive, z)
    assert abs(mass-np.log(4096)) < 1.
    assert abs(primitive[-1]*z[-1]-1) < 1e-6
    print("phase flip, rescaled tail mass", mass)


def main():
    symbolic()
    for roots in ([.35, 1.65], [.35, 1.65, 3.2]):
        for kind in ("free", "scalar"):
            equation(roots, kind)
    equation([.35, 1.65], "square")
    cells()
    jumps()
    gauge()
    print("ALL PASS")


if __name__ == "__main__":
    main()

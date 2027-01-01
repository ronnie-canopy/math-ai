"""Part V draft, independent right masses of hidden eigenfunctions.

Check the one-step integral algebra and the formal spatial reduction of
Dimakis, Müller-Hoissen and Chen (arXiv:1805.09711v2, §2) exactly.
For a smooth bump background
solve the canonical ODE at +2 and -2, then integrate the Volterra maps by
quadrature in both orders. Measure the resulting eigenfunctions directly.
Only the two specified energies are tested. No search for other eigenvalues.

The bump heights came from solving Im(v1/v3) = Re(v2/v3) = Im(v2/v3) = 0
in each interval, backwards from the free decaying jet on the right, then
from e3 in the middle. The real part of v1/v3 is quadratic at the target.
Use a reversed mesh to avoid cancellation in right integrals. Both ends are
truncated at distance 14. The separate closed-form test uses a free seed.
"""

import numpy as np
import sympy as sp
from lax3 import zeta_plus
from scipy.integrate import cumulative_simpson, simpson, solve_ivp

X = np.linspace(-14., 14., 28001)
SITES = [np.searchsorted(X, a) for a in (-3., 0.)]
HEIGHTS = np.array([[17.01703664548658, -7.969591977109136, 17.017036645514366],
                    [11.552406963238885, -2.0754368719623533, 8.475113237116073]])


def algebra():
    # Derivative of |X_u|^2 / tau. Represent complex conjugates by independent symbols.
    u, uc, f, fc, w, wc, t = sp.symbols('u uc f fc w wc t')
    derivative = (-fc*u*wc-w*f*uc)/t+w*wc*f*fc/t**2
    assert sp.expand((u-f*w/t)*(uc-fc*wc/t)-u*uc-derivative) == 0
    # Free solution exp(s*x), r = -2 Re s. The normalized density is
    # alpha exp(-r*x)/(alpha + exp(-r*x)/r)^2. Integrate using y=exp(-r*x).
    r, a, b, y = sp.symbols('r a b y', positive=True)
    mass = sp.integrate(a/r/(a+y/r)**2, (y, 0, b))
    assert sp.simplify(mass-(b/r)/(a+b/r)) == 0
    assert sp.limit(mass, b, sp.oo) == 1


def darboux():
    # Equations (2.1), (2.2), K=1. At fixed time the two spatial equations
    # reduce to the canonical scalar equation and its complex conjugate.
    beta, q, qx, p, energy = sp.symbols('beta q qx p energy', real=True)
    u, ux = sp.symbols('u ux')
    px, pxx, pt = beta+q/3, qx/3, 2*sp.I*p/3
    for sign in (1, -1):
        constant = -sign*sp.I*energy
        rhs = 3*(beta-px)*ux + (constant-3*(sign*pt+pxx)/2)*u
        assert sp.expand(rhs+q*ux+(qx/2+sign*sp.I*(p+energy))*u) == 0

    # Differentiate -F M^{-1} F* using (2.1)-(2.4). Write r_ab for
    # F^(a) M^{-1} (F^(b))*, so d_x r_ab = r_(a+1)b + r_a(b+1) + r_a0 r_0b.
    r00, r01, r10, r02, r11, r20 = sp.symbols('r00 r01 r10 r02 r11 r20')
    change_t = -(r20+2*px*r00)-(-r02-2*px*r00)-r00*r10+r01*r00
    change_x = (r11+r02+r00*r01)-(r20+r11+r10*r00)
    assert sp.expand(change_t-change_x) == 0


def potential(x):
    if abs(x) >= 3:
        return 0.
    t = ((x % 3.)-.75*np.arange(1, 4))/.75
    keep = abs(t) < 1
    return HEIGHTS[int(x >= 0), keep] @ np.exp(1-1/(1-t[keep]**2))


def seed(energy):
    def rhs(x, jet):
        q = potential(x)
        u, v, w = jet
        return [v, w-q*u/2, -1j*energy*u-q*v/2]

    s = -np.conj(zeta_plus(energy))
    # Start at the edge of the support, avoiding tiny initial values at 14.
    grid = X[X <= 3.]
    sol = solve_ivp(rhs, (3., X[0]), np.exp(3*s)*np.array([1., s, s*s]),
                    t_eval=grid[::-1], method='DOP853', max_step=.04, rtol=2e-13, atol=2e-15)
    assert sol.success
    jets = sol.y[:, ::-1]
    assert np.max(abs(jets[:2, SITES]/jets[2, SITES])) < 2e-9
    return np.r_[jets[0], np.exp(s*X[X > 3.])]


def tail(y):
    def integral(v):
        return cumulative_simpson(v[::-1], x=-X[::-1], initial=0.)[::-1]

    if np.iscomplexobj(y):
        return integral(y.real)+1j*integral(y.imag)
    return integral(y)


def transform(f, u, tau):
    return u-f*tail(f.conj()*u)/tau


def jets(values):
    """Five-point differences on both sides, independent of the ODE jets."""
    step = X[1]-X[0]
    samples = values[:, np.array(SITES)[:, None]+np.arange(-2, 3)]
    first = samples @ [1., -8., 0., 8., -1.]/(12*step)
    second = samples @ [-1., 16., -30., 16., -1.]/(12*step**2)
    return first, second


def main():
    algebra()
    darboux()
    seeds = np.array([seed(2.), seed(-2.)])
    kernel = np.array([[tail(f.conj()*g) for g in seeds] for f in seeds]).transpose(2, 0, 1)
    initial = np.diagonal(kernel[SITES], axis1=1, axis2=2).real.T
    overlap = tail(seeds[0].conj()*seeds[1])[SITES]/np.sqrt(initial.prod(axis=0))
    assert max(abs(overlap)) < 1e-8
    worst = 0.
    curvature_error = 0.
    for target in (np.array([.2, .7]), np.array([.8, .7]), np.array([.2, .35])):
        # Prescribe at zero. Predict also at the other site from the original seeds.
        alpha = initial[:, 1]*(1-target)/target
        expected = initial/(initial+alpha[:, None])
        # Compare sequential insertions to the full Gram formula throughout the mesh.
        inverse = np.linalg.inv(kernel+np.diag(alpha))
        simultaneous = np.einsum('ix,xij,j->jx', seeds, inverse, np.sqrt(alpha))
        for i, j in ((0, 1), (1, 0)):
            f = seeds[i]
            t = alpha[i]+tail(abs(f)**2)
            g = transform(f, seeds[j], t)
            h = alpha[j]+tail(abs(g)**2)
            eigen = np.empty_like(seeds)
            eigen[i] = transform(g, np.sqrt(alpha[i])*f/t, h)
            eigen[j] = np.sqrt(alpha[j])*g/h
            assert np.max(abs(eigen-simultaneous)) < 1e-8
            gram = simpson(eigen[:, None]*eigen.conj()[None, :], x=X, axis=-1)
            assert np.max(abs(gram-np.eye(2))) < 2e-8
            assert np.max(abs(eigen[:, SITES])) < 1e-8
            first, second = jets(eigen)
            predicted = jets(seeds)[1]*np.sqrt(alpha[:, None])/(initial+alpha[:, None])
            assert np.max(abs(first)) < 1e-8
            curvature_error = max(curvature_error, np.max(abs(second/predicted-1)))
            observed = np.array([simpson(abs(eigen[:, k:])**2, x=X[k:], axis=-1)
                                 for k in SITES]).T
            worst = max(worst, np.max(abs(observed-expected)), max(abs(observed[:, 1]-target)))
    assert worst < 2e-8, worst
    assert curvature_error < 1e-7, curvature_error
    print(f'ALL PASS (max mass error {worst:.2e}, relative second derivative error {curvature_error:.2e})')


if __name__ == '__main__':
    main()

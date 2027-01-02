"""Dispersion 3.2. Test the central Floquet projection and the phase derivative.

Use D=-i d/dx and the modified final jet. Compare the derivative of the
multiplier with the integrated density and remove the phase over 10^4
cells. Propagating the full transfer matrix over that length is unstable.
Compare the holomorphic transfer derivative with its two endpoint terms
and the integrated density at nonreal energies. High energies use a scaled cell with fixed length in the scaled
variable. The uniform dispersive estimate itself is analytic.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

L = 1.45
BETA = .1


def coeffs(x, mode):
    if mode == 0:
        return 1.4, .2
    u = 2*np.pi*x/L
    return 1.7+.48*np.cos(mode*u), .3*np.sin(u)+.21*np.cos(2*u)


def data(n, energy, mode=1, scale=1):
    j = np.eye(n)[::-1]

    def ode(x, flat):
        a, p = coeffs(x, mode)
        a /= scale**(n-1)
        p /= scale**n
        mat = np.diag(np.ones(n-1), 1).astype(complex)
        mat[-2, 0] -= a/2
        mat[-1, 1] -= a/2
        mat[-1, 0] += energy+p
        return (1j*mat@flat.reshape(n, n)).ravel()

    sol = solve_ivp(ode, (0, L), np.eye(n, dtype=complex).ravel(), method='DOP853',
                    rtol=3e-13, atol=2e-14, dense_output=True)
    assert sol.success
    mat = sol.y[:, -1].reshape(n, n)
    ev, vec = np.linalg.eig(mat)
    ids = np.flatnonzero(abs(np.log(abs(ev))) < BETA*L)
    assert len(ids) == 1
    i = ids[0]
    proj = np.outer(vec[:, i], np.linalg.inv(vec)[i])
    if energy.imag:
        def at(t):
            mat_t = sol.sol(t).reshape(n, n)
            return mat_t@proj@np.linalg.inv(mat_t)
        nodes, weights = np.polynomial.legendre.leggauss(24)
        mass_t = .43/2*sum(w*at(.43*(1+x)/2)[0, -1] for x, w in zip(nodes, weights, strict=True))
        return proj, at(.43), sol.sol(.43).reshape(n, n)@proj, mass_t
    assert abs(abs(ev[i])-1) < 1e-10
    assert np.max(abs(mat.conj().T@j@mat-j)) < 1e-9
    u = vec[:, i]
    flux = (u.conj()@j@u).real
    assert flux > 0
    u = u/np.sqrt(flux)
    assert np.max(abs(proj-np.outer(u, u.conj()@j))) < 1e-10

    def value(x):
        return sol.sol(x).reshape(n, n)@u
    nodes, weights = np.polynomial.legendre.leggauss(48)

    def mass(t):
        return t/2*sum(w*abs(value(t*(1+x)/2)[0])**2 for x, w in zip(nodes, weights, strict=True))
    return ev[i], proj[0, -1].real, mass(L), value(.43)[0]*u[0].conj(), mass(.43)


def main():
    s = sp.Symbol('s', real=True)
    for n in (3, 5, 7):
        # Verify a gap on both horizontal boundaries, including s=0.
        beta = sp.Rational(1, 10)
        f = sp.Poly(sp.im((s+sp.I*beta)**n).expand()/beta+sp.Rational(1, 2), s)
        assert f.eval(0) > 0 and f.count_roots(-sp.oo, sp.oo) == 0
        for e in (-1., .4, 1.):
            k = brentq(lambda r, n=n, e=e: r**n+1.4*r-e-.2, -2., 2.)
            mu, rho, *_ = data(n, e, 0)
            assert abs(mu-np.exp(1j*k*L)) < 1e-10
            assert abs(rho-1/(n*k**(n-1)+1.4)) < 1e-10
        for mode in (1, 9):
            for z in (.36+.03j, .36-.03j):
                py, px, trans, integral = data(n, z, mode)
                assert max(np.linalg.norm(py), np.linalg.norm(px)) < 10
                dz = 1.e-5
                plus, minus = data(n, z+dz, mode), data(n, z-dz, mode)
                dy, dx, dt = [(plus[j]-minus[j])/(2*dz) for j in range(3)]
                assert np.linalg.norm(dt-dx@trans-trans@dy-1j*integral*trans) < 5e-8
            h = 2e-5
            mu, rho, total, amp, partial = data(n, .36, mode)
            mr, _, _, ar, _ = data(n, .36+h, mode)
            ml, _, _, al, _ = data(n, .36-h, mode)
            rate = np.angle(mr/ml)/(2*h)
            assert abs(rate-total) < 3e-9
            results = []
            for cells in (0, 10000):
                right = ar*(mr/mu)**cells*np.exp(-1j*h*(cells*total+partial))
                left = al*(ml/mu)**cells*np.exp(1j*h*(cells*total+partial))
                results.append((right-left)/(2*h))
            drift = abs(results[1]-results[0])
            assert drift < 3e-5 and abs(amp) > .02
            print(n, mode, 'mass error', abs(rate-total), 'phase-stripped drift', drift)
        for sign in (1, -1):
            errors = [abs(n*data(n, float(sign), 1, scale)[1]-1) for scale in (4, 8, 16)]
            assert max(errors) < .2 and errors[2] < errors[0]/8
            print(n, sign, 'scaled density error', errors)
    # Loss of strict positivity allows three unit multipliers for k^3-k.
    assert sum(abs(x.imag) < 1e-10 for x in np.roots([1, 0, -1, .1])) == 3
    print('ALL PASS')


if __name__ == '__main__':
    main()

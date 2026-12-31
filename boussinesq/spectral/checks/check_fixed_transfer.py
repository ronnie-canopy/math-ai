"""IV.2.4 and IV.2.6(iv). Exact Lie algebra identities and a local test of
eigenvalue removal with a full prescribed transfer. Start with the rounded
two-energy fit from check_control.py. Integrate canonical fundamental matrices
and their variations together, first imposing two null-line matches, then
keeping the transfer at -8 while breaking the match at 3 transversally.
Use all entries in the final comparison. The sampled energy window cannot
establish a global eigenvalue count or the arbitrary-target assertion.
"""

import numpy as np
import sympy as sp
from check_control import CENTERS, FORM, FOUND, E, X, Y, bracket, coordinates
from lax3 import zeta_plus
from scipy.integrate import solve_ivp
from scipy.linalg import expm

ENERGIES = (-8., 3.)
GEN = np.array([m.tolist() for m in (E, X, Y)], complex)


def algebra():
    # Two conjugates of Y suffice to obtain a recurrent direction.
    w = FORM
    assert w.det() == 1 and w.H*FORM*w == FORM
    p = Y+w*Y*w.inv()
    assert p != sp.zeros(3) and p.H == -p
    basis = [E, X, bracket(E, X), Y]
    for _ in range(4):
        basis.append(bracket(E, basis[-1]))
    assert sp.Matrix([coordinates(v) for v in basis]).rank() == 8
    # Upper triangular zero transfer. Its first two orders vanish.
    a, b, c, h, k, z = sp.symbols('a b c h k z', nonzero=True)
    t = sp.Matrix([[a, b, h], [0, c/a, k], [0, 0, 1/c]])  # c = conjugate(a)
    poly = (sp.Matrix([[z*z, z, 1]])*t*sp.Matrix([1, z, z*z]))[0]
    assert sp.expand(poly-z*z*(a+c/a+1/c)-z**3*(b+k)-z**4*h) == 0


def transfers(coeff, energies=ENERGIES, derivative=True):
    # First index = energy, second = fundamental matrix or one of 18 variations.
    e, xmat, ymat = GEN
    drift = e-np.asarray(energies)[:, None, None]*ymat
    initial = np.zeros((len(energies), 19 if derivative else 1, 3, 3), complex)
    initial[:, 0] = np.eye(3)

    def rhs(x, u):
        t = 2*(x-CENTERS)
        phi = np.zeros(9)
        inside = abs(t) < 1.
        phi[inside] = np.exp(1-1/(1-t[inside]**2))
        q, p = coeff.reshape(2, 9) @ phi
        a = drift-q*xmat/2-p*ymat
        jets = u.reshape(initial.shape)
        result = a[:, None] @ jets
        if derivative:
            result[:, 1:10] -= phi[None, :, None, None]*(xmat @ jets[:, :1])/2
            result[:, 10:] -= phi[None, :, None, None]*(ymat @ jets[:, :1])
        return result.ravel()

    sol = solve_ivp(rhs, (-1.5, 1.5), initial.ravel(), method='DOP853', rtol=4e-13, atol=5e-15)
    assert sol.success
    return sol.y[:, -1].reshape(initial.shape)


def gamma(flow, lam):
    z = zeta_plus(lam)
    roots = np.array([z, 1j*np.cbrt(lam), -z.conjugate()])
    free = np.vander(roots, 3, increasing=True).T
    d, a, b = np.linalg.solve(free, (flow @ free[:, 0]).T)
    ratios = np.array([d, a])/b[0]
    ratios[:, 1:] -= ratios[:, :1]*b[1:]/b[0]
    return np.array([(z*z*ratios[0]).imag, ratios[1].real, ratios[1].imag])


def fit(c, keep=None, target=None):
    for _ in range(10):
        left, right = transfers(c)
        if keep is None:
            first = gamma(left, -8.)
        else:
            delta = left.copy()
            delta[0] -= keep
            flat = delta.reshape(19, -1).T
            first = np.vstack((flat.real, flat.imag))
        last = gamma(right, 3.)
        if target is not None:
            last[:, 0] -= target
        residual, *columns = np.vstack((first, last)).T
        jac = np.array(columns).T
        if max(abs(residual)) < 1e-10:
            return c, left[0]
        change, _, rank, _ = np.linalg.lstsq(jac, residual, rcond=1e-9)
        assert rank == (6 if keep is None else 11), rank
        c = c-change
    raise AssertionError(max(abs(residual)))


def main():
    algebra()
    free = transfers(np.zeros(18), (0., -8., 3.), False)
    for mat, lam in zip(free[:, 0], (0., -8., 3.), strict=True):
        assert np.max(abs(mat-expm(3*(GEN[0]-lam*GEN[2])))) < 2e-10
    c, fixed = fit(np.array(FOUND[ENERGIES]))
    near = transfers(c, (3.-1e-4, 3.+1e-4), False)
    tangent = gamma(near[1], 3.+1e-4)-gamma(near[0], 3.-1e-4)
    direction = np.linalg.svd(tangent.T)[2][1]
    changed, _ = fit(c, fixed, .01*direction)
    grid = np.linspace(2.9, 3.1, 41)
    final = transfers(changed, np.r_[-8., grid], False)
    error = np.max(abs(final[0, 0]-fixed))
    gap = min(np.linalg.norm(gamma(m, lam)) for m, lam in zip(final[1:], grid, strict=True))
    assert error < 1e-9 and np.linalg.norm(gamma(final[0], -8.)) < 1e-9, error
    assert gap > .008, gap
    print(f'ALL PASS (full transfer error {error:.2g}, min sampled gamma {gap:.5g})')


if __name__ == '__main__':
    main()

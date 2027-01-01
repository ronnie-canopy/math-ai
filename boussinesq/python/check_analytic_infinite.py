"""Finite tests of the four-frequency proposal in notes/analytic-infinite.md.

A flux-preserving model cell has the exact two-root geometry. Test the
three global displacement controls after pinning several plus roots.
Separately test asymmetric buffers in the smooth cubic ODE model.
"""

from fractions import Fraction

import check_qp_operator as ode
import numpy as np
from scipy.optimize import root

ALPHA = np.array([(np.sqrt(5)-1)/2, np.sqrt(2), np.sqrt(3)])
J = np.eye(3)[::-1]
R = J.copy()
J[1, 1] = -1.
R[1, 1] = -1.
ENERGY = np.array([-.36, 0., .36])
G = np.diag(np.exp([4., 0., -4.]))


def raw(t):
    a, b, c = np.moveaxis(2*np.pi*t, -1, 0)
    return np.stack([np.sin(a), np.sin(b), np.sin(c)+2-np.cos(a)-np.cos(b)], axis=-1)


def anchors(E, minus=False):
    a = np.arcsin(E)
    z = np.arcsin(np.cos(a)-1)
    return np.array([a, 0., np.pi-z if minus else z])/(2*np.pi)


def basis(t):
    u = np.sin(2*np.pi*t[:, 0])
    b = np.stack([np.prod([(u-r)/(e-r) for r in ENERGY if r != e], axis=0)
                  for e in ENERGY], axis=1)
    w = (1-np.cos(2*np.pi*t[:, 2]))/2
    return np.column_stack(((1-w[:, None])*b, w))


def chart(x):
    u, z = x[:2]/x[2]
    assert abs(2*u.real-abs(z)**2) < 1e-7
    return np.array([u.imag, z.real, z.imag])


def mismatch(t, E, controls, n):
    ts = t+np.arange(-n, n+1)[:, None]*ALPHA
    v, x, y = (raw(ts)+basis(ts)@controls).T
    z = x+1j*y
    U = np.tile(np.eye(3, dtype=complex), (2*n+1, 1, 1))
    U[:, 0, 1], U[:, 1, 2] = z.conj(), z
    U[:, 0, 2] = abs(z)**2/2+1j*(v-E)
    A = U@R
    assert np.max(abs(A.conj().transpose(0, 2, 1)@J@A-J)) < 1e-12
    P = G@A@G
    left, right = J[2], J[0]
    for k in range(n):
        left = P[k]@left
        left /= left[0]
        right = J@P[-k-1].conj().T@J@right
        right /= right[2]
    return chart(A[n]@G@left)-chart(np.linalg.solve(G, right))


def solve_marks(w, n):
    def pin(c):
        controls = np.vstack((c.reshape(3, 3), w))
        return np.concatenate([mismatch(anchors(e), e, controls, n) for e in ENERGY])

    sol = root(pin, np.zeros(9))
    assert np.max(abs(pin(sol.x))) < 1e-10
    controls = np.vstack((sol.x.reshape(3, 3), w))
    displacements = []
    for e in ENERGY:
        minus = root(lambda t, e=e: mismatch(t, e, controls, n), anchors(e, True))
        assert np.max(abs(minus.fun)) < 1e-9
        displacements.append(minus.x-anchors(e))
    return np.array(displacements)


def check_cuts():
    # Upper bound with a=1, including endpoint rounding.
    sizes = [8*12**i for i in range(41)]
    worst = 0
    for m, n in enumerate(sizes[1:], 1):
        excluded = sum(2*(4*k+1)*(1+Fraction(18*(n+4*k), (1000*k)**6))
                       for k in sizes[:m])
        worst = max(worst, excluded/n)
        assert excluded < Fraction(9*n, 10)
        if m <= 4:
            # At these sizes each type can spoil at most one block
            # per scale. Pack the blocks consecutively to maximize loss.
            assert all(18*(n+4*k) < (1000*k)**6 for k in sizes[:m])
            cuts = np.arange(n, 2*n+1)
            safe = np.ones_like(cuts, dtype=bool)
            start = n
            for k in sizes[:m]:
                for _ in range(2):
                    hit = start+2*k
                    safe &= abs(cuts-hit) > 2*k
                    start += 4*k+1
            assert safe.sum() == len(cuts)-(start-n)
            assert 10*safe.sum() > n
    print("largest excluded fraction bound", float(worst))


def check_tail():
    # Normalize b/(4C)=1. Check floor rounding at nonsquare 1/r
    # and compare a partial sum with the integral bound for both signs.
    for m in (10, 100, 1000):
        r = Fraction(1, m*m+m)
        assert m*m <= 1/r < (m+1)**2
        volume = 2*sum(Fraction(1, j**12) for j in range(m+1, 2*m+1))
        bound = Fraction(2, 11*m**11)
        assert volume < bound
        assert bound/r**3 < Fraction(1, m**5)


def check_cubic():
    # Linearized control coordinates in the smooth suspension before
    # Fourier truncation. The first control follows the energy slope.
    jac, de = ode.local()
    frame = np.column_stack((de, np.eye(3)[:, :2]))
    transform = np.linalg.solve(jac, frame)
    rho = .01
    n = 16

    def residual(t, energy, l, r):
        sites = t+np.arange(-n, n+1)[:, None]*ALPHA
        controls = rho*raw(sites)@transform.T
        V, rates = ode.free(energy)
        A = np.linalg.inv(V)@ode.cores(energy, controls)@V
        gap = np.exp(14*rates)
        left, right = J[2], J[0]
        for k in range(n-l, n):
            left = gap*(A[k]@left)
            left /= left[0]
        for k in range(n+r-1, n, -1):
            right = np.linalg.solve(A[k], right)/gap
            right /= right[2]
        return ode.chart(A[n]@left)-ode.chart(right)

    for minus in (False, True):
        positions = []
        for e in (-.001, 0., .001):
            guess = anchors(-e/rho, minus)
            sol = root(residual, guess, args=(e, 8, 13), tol=1e-9)
            assert np.linalg.norm(sol.x-guess) < .01
            assert np.linalg.norm(sol.fun) < 1e-9
            assert np.linalg.norm(residual(sol.x, e, 16, 10)) < 1e-8
            positions.append(sol.x[0])
        print("cubic first coordinates", positions)
        assert max(np.diff(positions)) < -.01


def main():
    for e in ENERGY:
        for sign in (False, True):
            assert np.linalg.norm(raw(anchors(e, sign))-[e, 0., 0.]) < 1e-14
    h = 1e-5
    for n in (8, 32):
        jac = np.stack([(solve_marks(v, n)-solve_marks(-v, n))/(2*h)
                        for v in h*np.eye(3)], axis=-1)
        low = np.linalg.svd(jac, compute_uv=False).min()
        print("buffer", n, "least displacement singular value", low)
        assert low > .08
    check_cubic()
    check_cuts()
    check_tail()
    print("ALL PASS")


if __name__ == "__main__":
    main()

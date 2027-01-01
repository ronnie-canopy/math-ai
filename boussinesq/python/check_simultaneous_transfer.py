"""#303. Fixed-length real Schrödinger transfer at finitely many energies.
Exact blow-up and two-plateau variation ranks. Independent real square pulses
approximate the singular lens powers. Direct nonconstant shooting checks
the derivative and solves a small simultaneous inverse problem. Numerical
conditioning deteriorates for clustered energies. Neither the global
surjectivity nor the absence of uniform size bounds follows from the tests.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import expm


def exact():
    r, t, z, a, b, c = sp.symbols('r t z a b c', nonzero=True)
    # Free flight at E has diagonal 1+O(t²), upper t+O(t³), lower O(t).

    def lens(x):
        return sp.Matrix([[1, 0], [x, 1]])

    free = sp.Matrix([[1+a*t**2, t+b*t**3], [c*t, 1+a*t**2]])
    product = lens((1/r-1)/t)*free*lens((r-1)/t)
    assert product.applyfunc(lambda x: sp.cancel(x).subs(t, 0)) == sp.diag(r, 1/r)
    d = sp.diag(r, 1/r)
    drift = sp.Matrix([[0, 1], [-z, 0]])
    assert (t**2*d*drift*d.inv()).subs(r, 1/t).applyfunc(lambda x: x.limit(t, 0)) == sp.Matrix([[0, 1], [0, 0]])
    assert (t**2*d*drift*d.inv()).subs(r, t).applyfunc(lambda x: x.limit(t, 0)) == sp.Matrix([[0, 0], [-z, 0]])
    for n in range(1, 8):
        energies = [j-2 for j in range(n)]
        cols = []
        for q in [-8, -4]:
            # T(s)^(-1) F T(s), based at the common junction
            vs = [sp.Matrix([[0, 0], [1, 0]]) for _ in energies]
            matrices = [drift.subs(z, e-q) for e in energies]
            for _ in range(2*n+1):
                cols.append([v[i, j] for v in vs for i, j in [(0, 0), (0, 1), (1, 0)]])
                vs = [v*m-m*v for v, m in zip(vs, matrices, strict=True)]
        assert sp.Matrix(cols).rank() == 3*n
    print('lens scaling, drift limits and two-plateau ranks 3 through 21 exact')


def pulses():
    r = 2.3
    for e in [-3., 0., np.sqrt(2)]:
        def transfer(length, integral, energy=e):
            return expm([[0, length], [integral-energy*length, 0]])

        for t in [.01, .001, .0001]:
            # Width small relative to t² is important in this limit.
            m = transfer(t**4, (1/r-1)/t) @ transfer(t, 0) @ transfer(t**4, (r-1)/t)
            assert np.linalg.norm(m-np.diag([r, 1/r])) < 12*t
    print('finite pulses at three energies OK')


def shooting(stress=False):
    energies = np.array([-1., 0., 2.]) if stress else np.array([.45, 1.7, 4.8])
    amplitude, step = (.4, .001) if stress else (1.2, 1e-5)
    centers = np.linspace(.25, 5.75, 21)
    n = len(centers)

    def evaluate(weights, derivative=False):
        def rhs(x, y):
            mat = y[:12].reshape(3, 2, 2)
            bumps = np.exp(-30*(x-centers)**2)
            q = amplitude*np.cos(1.7*x)+weights@bumps
            out = np.empty_like(mat)
            out[:, 0] = mat[:, 1]
            out[:, 1] = (q-energies)[:, None]*mat[:, 0]
            if not derivative:
                return out.ravel()
            # T^{-1} Y T, using det T = 1 to avoid cancellation
            a, b = mat[:, 0, :].T
            variation = np.array([-a*b, -b*b, a*a, a*b]).T
            return np.concatenate((out.ravel(), np.outer(variation.ravel(), bumps).ravel()))

        initial = np.tile(np.eye(2).ravel(), 3)
        if derivative:
            initial = np.concatenate((initial, np.zeros(12*n)))
        sol = solve_ivp(rhs, [0, 6], initial, method='DOP853',
                        rtol=2e-12, atol=2e-14, max_step=.08)
        assert sol.success
        transfer = sol.y[:12, -1].reshape(3, 2, 2)
        if derivative:
            return transfer, sol.y[12:, -1].reshape(3, 2, 2, n)
        return transfer

    weights = np.zeros(n)
    base = evaluate(weights)
    target = base @ np.array([expm([[step, 2*step*e], [-step, -step]]) for e in energies])
    inv = np.linalg.inv(target)
    # A frozen finite-difference Jacobian stalled at 2.4e-6 for the
    # negative-energy case. Update the exact first variation every step.
    for _ in range(10):
        mat, variation = evaluate(weights, True)
        relative = inv@mat
        error = relative-np.eye(2)
        jac = np.einsum('ijk,iklm->ijlm', relative, variation).reshape(3, 4, n)[:, :3].reshape(9, n)
        assert np.linalg.matrix_rank(jac) == 9
        if np.max(abs(error)) < 1e-9:
            break
        weights -= np.linalg.lstsq(jac, error.reshape(3, 4)[:, :3].ravel(), rcond=None)[0]
    # Final integration excludes the variational equations.
    err = np.max(abs(inv@evaluate(weights)-np.eye(2)))
    print('three smooth transfers, full matrix residual', err)
    assert err < 1e-7, (stress, err, np.linalg.cond(jac))


def main():
    exact()
    pulses()
    shooting()
    shooting(stress=True)
    print('ALL PASS')


if __name__ == '__main__':
    main()

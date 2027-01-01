"""Analytic two-torus trial for the finite prescription in notes/analytic-coexistence.md.

Use actual finite Fourier sums in both torus variables, including on the
buffers. A single set of nine real controls acts on every cell. Check
finite-window lines only. No finite computation certifies an eigenvalue.
"""

import numpy as np
from check_qp_operator import ALPHA, J, chart, free, local, profile
from scipy.integrate import solve_ivp

D = 10.
N = 24
FREQ = np.arange(-72, 73)
SITES = np.array([-3, 0, 3])
PHASES = SITES*ALPHA
ENERGIES = .04*np.sin(2*np.pi*PHASES)


def harmonics(t):
    return np.stack((np.ones_like(t), np.cos(2*np.pi*t), np.sin(2*np.pi*t)), axis=-1)


def fourier():
    # On each section the second angle is t + alpha*x/D. Approximate
    # the coefficient of exp(2*pi*i*t) by shifted spatial harmonics.
    x = D*(np.arange(2048)/2048-.5)
    g, dg, h = np.array([profile(y) for y in x]).T
    data = np.column_stack((1-2*dg-g*g, h, x*h))
    return np.array([np.exp(-2j*np.pi*np.outer(FREQ+j*ALPHA, x/D))@data/len(x)
                     for j in (0, 1)])


def transfers(coeff, grid):
    ts = np.arange(-N, N+1)*ALPHA
    phases = np.exp(2j*np.pi*ts)
    weights = np.linalg.solve(harmonics(PHASES), coeff)
    freq = np.stack([FREQ, FREQ+ALPHA])
    eye = np.tile(np.eye(3, dtype=complex), (len(ENERGIES), len(ts), 1, 1))

    def rhs(x, Y):
        modes = np.einsum("ij,ijk->ik", np.exp(2j*np.pi*x*freq/D), grid)
        field = phases[:, None]*modes[1, 1:]
        controls = (modes[0, 1:].real*weights[0, :, None]
                    + field.real[:, None, :]*weights[1, :, None]
                    + field.imag[:, None, :]*weights[2, :, None])
        q = -.5*(-1+modes[0, 0].real+controls[:, 0, 0])
        p = controls[:, 1, 0]+controls[:, 2, 1]
        u, v, w = np.moveaxis(Y.reshape(eye.shape), 2, 0)
        return np.stack((v, w+q[:, None]*u,
                         q[:, None]*v-1j*(ENERGIES[:, None]+p)[:, :, None]*u), axis=2).ravel()

    def half(a, b):
        sol = solve_ivp(rhs, (a, b), eye.ravel(), method="DOP853", rtol=2e-11, atol=2e-13,
                        max_step=D/180)
        assert sol.success
        return sol.y[:, -1].reshape(eye.shape)

    return half(-D/2, 0), half(D/2, 0)


def mismatch(pair, n, reference):
    values = []
    for k, site in enumerate(SITES):
        V, _ = free(ENERGIES[k])
        P, Q = (mat[k] for mat in pair)
        left, right = V[:, 0], V[:, 2]
        for i in range(N-n, N+site):
            left = np.linalg.solve(Q[i], P[i]@left)
            left /= np.linalg.norm(left)
        for i in range(N+n, N+site, -1):
            right = np.linalg.solve(P[i], Q[i]@right)
            right /= np.linalg.norm(right)
        i = N+site
        # Compare at x=1 by transporting both midpoint jets through
        # the original reference half-core. This is a fixed chart change.
        a, b = P[i]@left, Q[i]@right
        for w in (a, b):
            assert abs(w.conj()@J@w) < 1e-7*np.linalg.norm(w)**2
        values.append(chart(reference@a)-chart(reference@b))
    return np.array(values)


def main():
    jac, de = local()
    grid = fourier()

    def ref(x, y):
        g, dg, _ = profile(x)
        v = -.5*(-2*dg-g*g)
        return (np.array([[0, 1, 0], [v, 0, 1], [0, v, 0]])@y.reshape(3, 3)).ravel()

    sol = solve_ivp(ref, (0., 1.), np.eye(3).ravel(), method="DOP853",
                    rtol=1e-12, atol=1e-14)
    assert sol.success
    reference = np.linalg.solve(free(0.)[0], sol.y[:, -1].reshape(3, 3))
    coeff = -np.outer(ENERGIES, de)@np.linalg.inv(jac).T
    for iteration in range(12):
        pair = transfers(coeff, grid)
        err = mismatch(pair, N, reference)
        print("iteration", iteration, "matching error", np.max(abs(err)))
        if np.max(abs(err)) < 1e-9:
            break
        coeff -= err@np.linalg.inv(jac).T
    assert np.max(abs(err)) < 1e-8
    for n in (8, 16, 24):
        residual = np.max(abs(mismatch(pair, n, reference)))
        print(2*n+1, "cells, three targets", residual)
        assert residual < 1e-6
    print("ALL PASS")


if __name__ == "__main__":
    main()

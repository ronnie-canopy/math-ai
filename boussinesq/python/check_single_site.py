"""Part III. Test one scalar per cell, including cancellation on half the roots.

Check the free eigenbasis and Lie brackets exactly. Compare a free variation
with the predicted vanishing cycle, then integrate eight consecutive nonzero
cells and their variations. The word derivative needs conjugation by the
preceding transfers. These examples do not test spectral type.
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def symbolic():
    omega = (-1 + sp.I*sp.sqrt(3))/2
    roots = [1, omega, omega.conjugate()]
    v = sp.Matrix([[r**j for r in roots] for j in range(3)])
    inv = sp.Matrix([[r**2, r, 1] for r in roots])
    assert (inv*v - sp.diag(*(3*r**2 for r in roots))).expand().is_zero_matrix
    cycle = []
    for j, r in enumerate(roots):
        k = (j+1) % 3
        s = roots[k]
        assert sp.simplify((s+r)/(s-r) + sp.I/sp.sqrt(3)) == 0
        cycle.append(sp.eye(3)[:, j] * sp.eye(3)[k, :])
    for _ in range(2):
        cycle += [a*b-b*a for a in cycle for b in cycle]
    assert sp.Matrix.hstack(*(m.reshape(9, 1) for m in cycle)).rank() == 8


def transfer(energy, amplitude, kind):
    free = np.array([[0, 1, 0], [0, 0, 1], [-1j*energy, 0, 0]])

    def rhs(s, data):
        x = (s-.5)/.4
        beta = slope = 0.
        if abs(x) < 1:
            beta = np.exp(1-1/(1-x*x))
            slope = -5*x*beta/(1-x*x)**2
        q, p = {'Q': (beta, 0), 'P': (0, beta),
                'tuned': (beta, slope/(2*np.sqrt(3)))}[kind]
        gen = np.array([[0, 0, 0], [-q/2, 0, 0], [-1j*p, -q/2, 0]])
        f, df = data.reshape(2, 3, 3)
        m = free+amplitude*gen
        return np.stack([m@f, m@df+gen@f]).ravel()

    start = np.stack([np.eye(3), np.zeros((3, 3))]).astype(complex)
    sol = solve_ivp(rhs, (0, 1), start.ravel(), method='DOP853', max_step=.04,
                    rtol=2e-13, atol=2e-15)
    assert sol.success
    return sol.y[:, -1].reshape(2, 3, 3)


def main():
    symbolic()
    energy = .18
    roots = (-1j*energy)**(1/3)*np.exp(2j*np.pi*np.arange(3)/3)
    v = roots[None, :]**np.arange(3)[:, None]
    f, df = transfer(energy, 0, 'tuned')
    entries = abs(np.linalg.solve(f@v, df@v))
    j = np.arange(3)
    zero = max(entries[j, (j-1) % 3])
    assert zero < 1e-12 and min(entries[j, (j+1) % 3]) > .01
    print(f'Free cancelled cycle, maximum {zero:.2e}')
    for kind in ('Q', 'P', 'tuned'):
        prefix = np.eye(3)
        columns = []
        for amplitude in (-.7, .35, 1.1, -.43, -.91, .24, 1.3, -.57):
            f, df = transfer(energy, amplitude, kind)
            column = np.linalg.solve(f@prefix, df@prefix)
            columns.append(np.r_[column.real.ravel(), column.imag.ravel()])
            prefix = f@prefix
        sv = np.linalg.svd(np.array(columns), compute_uv=False)
        print(f'{kind} least singular value {sv[-1]:.3e}, ratio {sv[-1]/sv[0]:.3e}')
        assert sv[-1]/sv[0] > 1e-10
    print('ALL PASS')


if __name__ == '__main__':
    main()

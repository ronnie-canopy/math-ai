"""Part III, random smooth cells. Check the eight real endpoint directions,
the complex-ball sublevel volume, and the Green formula across a cell.
At zero energy the free conjugations are polynomials. For a nonzero bump
integrate the system and eight variations, and compare the Green kernel with
an independent matching solve in free tails. This does not simulate a proof
of the absence of singular spectrum. Never normalize a null vector by flux.
"""

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp


def symbolic() -> None:
    x = sp.Symbol("x", real=True)
    a = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    y = sp.zeros(3)
    y[2, 0] = sp.I
    u = sp.eye(3) + x * a + x**2 * a**2 / 2
    cols = []
    for gen, count in ((a.T, 3), (y, 5)):
        form = (u.subs(x, -x) * gen * u).expand()
        assert max(sp.degree(z, x) for z in form) == count - 1
        for j in range(count):
            v = form.applyfunc(lambda t, k=j: t.coeff(x, k)).reshape(9, 1)
            cols.append(v.as_real_imag()[0].col_join(v.as_real_imag()[1]))
    assert sp.Matrix.hstack(*cols).rank() == 8
    # Uniform probability on S^3 projects to uniform area on the unit disc.
    for r in (0.1, 0.01, 0.001):
        cap = quad(lambda t, radius=r: 2 * min(np.sqrt(1 - (1 - t)**2),
                                     np.sqrt(radius**2 - t**2)), 0, r,
                   points=[r**2 / 2], epsabs=1e-15)[0] / np.pi
        assert 0.48 < cap / r**2 < 0.501


def solve(z: complex):
    a = np.diag([1., 1.], 1).astype(complex)
    y = np.zeros_like(a)
    y[2, 0] = 1j
    coeff = np.array([0.5, -0.25, 0.15, -0.2, 0.6, 0.1, 0.2, -0.45])

    def ode(x, v):
        s = 2 * x - 1
        bump = np.exp(1 - 1 / (1 - s**2)) if abs(s) < 1 else 0.0
        basis = bump * np.array([s**j * gen for gen, n in ((a.T, 3), (y, 5)) for j in range(n)])
        jets = v.reshape(9, 3, 3)
        out = (a - z * y + np.einsum("i,ijk->jk", coeff, basis)) @ jets
        out[1:] += basis @ jets[0]
        return out.ravel()

    data = np.zeros((9, 3, 3), complex)
    data[0] = np.eye(3)
    sol = solve_ivp(ode, (0, 1), data.ravel(), method="DOP853", rtol=1e-12, atol=1e-14, dense_output=True)
    assert sol.success
    return lambda x: sol.sol(x).reshape(9, 3, 3)


def main() -> None:
    symbolic()
    b = np.array([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    for e in (0., -3., 2.):
        jet = solve(e)(1)
        assert np.linalg.norm(jet[0].conj().T @ b @ jet[0] - b) < 1e-10
        columns = jet[1:].reshape(8, 9)
        least = np.linalg.svd(np.hstack([columns.real, columns.imag]), compute_uv=False)[-1]
        assert least > 1e-7
        print(f"E={e}: least singular value {least:.3g}")
    worst = 0.
    for z in (0.1j, 0.2 + 0.02j, -2 + 0.005j):
        transfer = solve(z)
        roots = np.roots([1, 0, 0, 1j * z])
        modes = np.vstack([np.ones(3), roots, roots**2])
        left = modes[:, roots.real > 0][:, 0]
        right = modes[:, roots.real < 0]
        adj = np.cross(right[:, 0], right[:, 1]).conj()
        adj = b @ adj
        end = transfer(1)[0]
        pairing = adj.conj() @ b @ end @ left
        for x in (0., 0.33, 0.85, 1.):
            step = transfer(x)[0]
            v = step @ left
            restore = step @ np.linalg.inv(end)
            dual = b @ np.linalg.solve(restore.conj().T, b @ adj)
            green = 1j * v[0] * dual[0].conj() / pairing
            # Right minus left has a jump of -i in the third entry.
            amps = np.linalg.solve(np.column_stack((-v, restore @ right)), [0., 0., -1j])
            worst = max(worst, abs(green - amps[0] * v[0]))
    print(f"Green matching error {worst:.3g}")
    assert worst < 1e-9
    print("ALL PASS")


if __name__ == "__main__":
    main()

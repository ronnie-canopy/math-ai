"""Checks for the proposed Gordon estimate in notes/ergodic-reading.md.

Exact adjugate and shift identities for noncommuting factors, then an
independent ODE check of the inhomogeneous identity for translated jets.
Floating point comparisons use short blocks to limit exponential growth.
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def algebra(n):
    z = sp.Symbol("z")
    I = sp.eye(n)
    B, C = I, I
    for j in range(n):
        i = (j+1) % n
        B = B*(I+(j+1)*I[:, j]*I[i, :])
        C = (I-(j+2)*I[:, i]*I[j, :])*C
    A = B*C
    assert A.det() == 1 and B*C != C*B
    p = sp.Poly(A.charpoly(z).as_expr(), z)
    R = (z*B.inv()-C).adjugate().applyfunc(sp.expand)
    assert (R-(z*I-A).adjugate()*B).applyfunc(sp.expand) == sp.zeros(n)
    X = [sp.Matrix([1+j for j in range(n)])]
    errors = []
    for j in range(n):
        e = I[:, j]
        errors.append(e)
        X.append(A*X[-1]+B*e)
    lhs = sum((p.nth(j)*x for j, x in enumerate(X)), sp.zeros(n, 1))
    rhs = sum((R.applyfunc(lambda a, j=j: a.coeff(z, j))*e
               for j, e in enumerate(errors)), sp.zeros(n, 1))
    assert lhs == rhs and lhs != sp.zeros(n, 1)
    print("exact identities, dimension", n)


def ode(E):
    h = 0.8
    I = np.eye(3, dtype=complex)
    J = I[::-1].copy()
    J[1, 1] = -1

    def G(x):
        q = 0.7*np.cos(2*np.pi*x/h)+0.01*np.sin(x)
        p = 0.3*np.sin(2*np.pi*x/h)+0.005*np.cos(2*x)
        return np.array([[0, 1, 0], [-q/2, 0, 1], [-1j*(E+p), -q/2, 0]])

    def solve(fun, init):
        sol = solve_ivp(fun, (0, h), init, method="DOP853", dense_output=True,
                        rtol=2e-13, atol=2e-14, max_step=h/24)
        assert sol.success
        return sol.sol

    base = solve(lambda t, y: (G(t)@y.reshape(3, 3)).ravel(), I.ravel())
    A = base(h).reshape(3, 3)
    assert np.linalg.norm(A.conj().T@J@A-J) < 1e-11
    tr = A.trace()
    coeff = np.array([-1, tr.conjugate(), -tr, 1])
    X = [np.array([1., -0.5j, 0.25+0j])]
    rhs = np.zeros(3, dtype=complex)
    nodes, weights = np.polynomial.legendre.leggauss(48)
    for j in range(3):
        offset = (j-1)*h
        wave = solve(lambda t, y, offset=offset: G(t+offset)@y, X[-1])
        X.append(wave(h))
        for node, w in zip(nodes, weights, strict=True):
            t = (node+1)*h/2
            C = base(t).reshape(3, 3)
            B = A@np.linalg.inv(C)
            R = (np.linalg.inv(C), (A-tr*I)@B, B)[j]
            rhs += h*w/2 * R@(G(t+offset)-G(t))@wave(t)
    err = np.linalg.norm(coeff@np.array(X)-rhs)
    assert np.linalg.norm(rhs) > 1e-6 and err < 1e-10
    print("energy", E, "shift identity error", err)


def main():
    for n in (3, 5):
        algebra(n)
    for E in (-3., 0., 2.):
        ode(E)
    print("ALL PASS")


if __name__ == "__main__":
    main()

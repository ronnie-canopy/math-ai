"""Stress tests for the limiting equation in Theorem III.4.10.

Exact flux-orthogonal projections with arbitrarily large Euclidean norm check
the extra denominator term. For order five with one expanding pair, compute
the bounded quotient by QR, avoiding squared conditioning in the Gramian.
Compare both scaled half-line evolutions with the predicted exponentials at
integer physical distances. The free coefficients also give independent
velocities by differentiating the symbol. The periodic example has no input
Floquet formula. The numerical tolerances allow for accumulated ODE error.
"""

import numpy as np
import sympy as sp
from check_ergodic_odd import Bmat, rhs_factory, step
from scipy.integrate import solve_ivp


def oblique():
    # A boost in signature (1,1) with rational matrix entries.
    B = sp.diag(1, -1)
    eye = sp.eye(2)
    for scale in [10, 1000, 10**6]:
        t = sp.Integer(scale)
        u = sp.Matrix([(t + 1/t)/2, (t - 1/t)/2])
        P = u*u.T*B
        assert P*P == P and P.T*B == B*P
        assert P[0, 0] > scale**2/4
        # The positive remainder proves the bound for every input vector.
        assert 2*(eye + P.T*P) - (eye-P).T*(eye-P) == (eye+P).T*(eye+P)
    print("Exact bound for oblique projections with a diagonal entry above 2.5e11")


def example(amplitude):
    E = 2.5

    def coeffs(x):
        return [amplitude*np.cos(2*np.pi*x + 0.4), 4j, 0j, 5j, 0j, 1j], {}

    eye = np.eye(5, dtype=complex)
    B = Bmat(coeffs, 0)
    nodes, weights = np.polynomial.legendre.leggauss(16)
    sol = solve_ivp(rhs_factory(coeffs, E), (0, 1), eye.ravel(), method="DOP853",
                    rtol=2e-13, atol=2e-15, t_eval=np.r_[(nodes+1)/2, 1])
    assert sol.success
    A = sol.y[:, -1].reshape(5, 5)
    values, vectors = np.linalg.eig(A)
    mask = abs(abs(values)-1) < 1e-8
    assert sum(mask) == 3 and min(abs(abs(values[~mask])-1)) > 0.1
    rho, X = values[mask], vectors[:, mask]
    # Distinct phases kill cross terms in the long spatial mean.
    assert min(abs(rho[i]-rho[j]) for i in range(3) for j in range(i)) > 0.01
    X /= np.sqrt((weights/2) @ abs(sol.y[:5, :-1].T @ X)**2)
    J = X.conj().T @ B @ X
    b = np.diag(J).real
    assert np.linalg.norm(J - np.diag(b)) < 1e-9 and sum(b > 0) == 2
    if amplitude == 0:
        roots = np.roots([-1, 0, 5, 0, -4, -E])
        k = roots[abs(roots.imag) < 1e-8].real
        assert np.allclose(np.sort(b), np.sort(5*k**4-15*k**2+4), atol=1e-9, rtol=0)

    dual = np.linalg.solve(J, X.conj().T @ B)
    P = X @ dual
    ratios = []
    for N in [1, 4, 8, 16, 24]:
        stack = np.vstack([eye, P, np.linalg.matrix_power(A, N), np.linalg.matrix_power(A, -N)])
        R = np.linalg.qr(stack, mode="r")
        ratios.append(float(np.linalg.norm(np.linalg.solve(R.T, (eye-P).T), 2)**2))
    print(f"A={amplitude}, D_N at N=1,4,8,16,24:", ratios)
    assert max(ratios) <= 2 and ratios[-1] < 1e-5

    for sign in [1, -1]:
        errors = []
        for length in [25, 50, 100, 200]:
            eps = 1/length
            F = step(coeffs, E+sign*1j*eps, eye, 0, 1, rtol=2e-13)
            vals, vecs = np.linalg.eig(F)
            worst = 0
            for j in range(3):
                idx = np.argmin(abs(vals-rho[j]))
                mu, v = vals[idx], vecs[:, idx]
                assert (sign*np.log(abs(mu)) > 0) == (b[j] > 0)
                if b[j] < 0:
                    continue
                # Normalize the jth projected coordinate at t=0, keep all others.
                initial = dual @ v
                initial /= initial[j]
                t = np.arange(length+1)/length
                x = -sign*np.arange(length+1)
                a = initial[:, None]*(mu/rho[:, None])**x
                target = np.eye(3)[:, j, None]*np.exp(-t/b[j])
                worst = max(worst, float(np.max(np.linalg.norm(a-target, axis=0))))
            errors.append(worst)
        print(f"A={amplitude}, sign={sign}, scaled maximum errors:", errors)
        assert errors[-1] < 0.004 and errors[-1] < 0.2*errors[0]


def main():
    oblique()
    for amplitude in [0, 0.25]:
        example(amplitude)
    print("ALL PASS")


if __name__ == "__main__":
    main()

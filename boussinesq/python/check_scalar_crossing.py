"""#226. Scalar crossing formula for H=i d^3+i q d+i q'/2-p.

Check the matrix energy derivative against direct spatial integrals and
both frame corrections at noninteger lengths. Free speeds from the cubic,
periodic coefficients from the stationary ODE. Do not differentiate raw
eigenvectors before fixing a smooth gauge. Tolerances 3e-7 in double
precision. These tests cannot decide convergence in an aperiodic hull.
"""
import numpy as np
from check_right_limits import constant, periodic
from lax3 import b_matrix
from scipy.integrate import solve_ivp


def solve(E, pot, L):
    def rhs(x, y):
        q, dq, p = pot(x)
        A = np.array([[0, 1, 0], [0, 0, 1], [-1j*(E+p)-dq/2, -q, 0]])
        T = y[:9].reshape(3, 3)
        return np.stack((A@T, np.outer(T[0].conj(), T[0]))).ravel()

    initial = np.stack((np.eye(3), np.zeros((3, 3)))).astype(complex)
    sol = solve_ivp(rhs, (0, max(L, 1)), initial.ravel(), method="DOP853",
                    rtol=2e-13, atol=2e-15, dense_output=True)
    assert sol.success
    T, G = sol.sol(L).reshape(2, 3, 3)
    P = sol.sol(1)[:9].reshape(3, 3)
    val, vec = np.linalg.eig(P)
    assert max(abs(abs(val)-1)) < 1e-9
    V = vec[:, np.argsort(np.angle(val))][:, [0, 2]]
    V = V/V[0]

    def frame(x, W):
        J = -b_matrix(pot(x)[0])
        assert np.linalg.norm(W[0]) > .01
        W = W/W[0]
        Y = W / np.sqrt(np.diag(W.conj().T@J@W).real)
        # An energy-dependent, nondiagonal frame at both ends.
        a = .7*E+.3*np.sin(2*np.pi*x)
        R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
        Y = Y@R
        assert np.linalg.norm(Y.conj().T@J@Y-np.eye(2)) < 1e-9
        return Y, J

    X, J = frame(0, V)
    Y, K = frame(L, T@V)
    U = Y.conj().T@K@T@X
    M = X.conj().T@G@X/L
    return X, Y, U, J, K, M, np.angle(val)


def test(E, pot, L):
    X, Y, U, J, K, M, angles = solve(E, pot, L)
    step = 2e-5
    samples = [solve(E+j*step, pot, L) for j in (-2, -1, 1, 2)]

    def derivative(i):
        a, b, c, d = (z[i] for z in samples)
        return (a-8*b+8*c-d)/(12*step)

    W = -1j*U.conj().T@derivative(2)/L
    correction = 1j*(U.conj().T@Y.conj().T@K@derivative(1)@U-X.conj().T@J@derivative(0))/L
    error = np.linalg.norm(W-M-correction)
    assert error < 3e-7 and np.linalg.norm(U.conj().T@U-np.eye(2)) < 1e-9
    assert np.linalg.norm(W-M) > 1e-4
    if pot is constant:
        k = np.sort(angles)[[0, 2]]
        exact = np.sort(1/(3*k*k-1))
        a = .7*E
        R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
        observed = np.sort(np.diag(R@M@R.T).real)
        assert max(abs(observed-exact)) < 3e-7
    print(pot.__name__, E, L, "corrected error", error, "uncorrected", np.linalg.norm(W-M))


def main():
    for pot in [constant, periodic]:
        for E in [-.13, .071]:
            for L in [1.25, 12.4]:
                test(E, pot, L)
    print("ALL PASS")


if __name__ == "__main__":
    main()

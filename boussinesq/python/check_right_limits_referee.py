"""#220. Independent tests of the two graph estimates in #216.

Integrate raw jets with varying endpoint forms in orders 3 and 5. Compare
constant transfers to expm and the varying flux defect to an independently
integrated Gramian (absolute tolerance 2e-9). Include boundary graphs in the
complex estimate, never in a denominator in the real estimate. The small
eigenvalue bound is a numerical diagnostic, not a uniform compactness proof.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import expm


def form(n, q):
    B = np.diag((-1.)**np.arange(n))[:, ::-1].copy()
    B[0, 0] = q
    return B


def frame(n, q):
    S = np.eye(n)
    S[-1, 0] = -q/2
    eig, vec = np.linalg.eigh(form(n, 0))
    return S @ vec[:, ::-1], int(sum(eig > 0))


def step(n, z, start, varying):
    def q(x):
        return .7 + varying*np.sin(1.7*x)

    def generator(x):
        A = np.eye(n, k=1, dtype=complex)
        A[-1, 0] = -1j*(z+varying*np.cos(.8*x))-.85*varying*np.cos(1.7*x)
        A[-1, 1] = -q(x)
        return A

    def ode(x, data):
        T = data[:n*n].reshape(n, n)
        return np.stack((generator(x) @ T, np.outer(T[0].conj(), T[0]))).ravel()

    init = np.stack((np.eye(n), np.zeros((n, n)))).astype(complex)
    sol = solve_ivp(ode, (start, start+1), init.ravel(), method="DOP853", atol=1e-14, rtol=1e-13)
    assert sol.success
    T, G = sol.y[:, -1].reshape(2, n, n)
    if not varying:
        assert np.linalg.norm(T-expm(generator(start))) < 2e-9
    S, p = frame(n, q(start))
    R, _ = frame(n, q(start+1))
    M = np.linalg.solve(R, T @ S)
    J = np.diag([1]*p+[-1]*(n-p))
    defect = M.conj().T @ J @ M-J
    assert np.linalg.norm(defect-2*z.imag*S.T @ G @ S) < 2e-9
    return M, p, np.linalg.eigvalsh(2*z.imag*S.T @ G @ S)[0]


def graph(M, Z):
    p = Z.shape[1]
    Y = M @ np.vstack((np.eye(p), Z))
    return np.linalg.solve(Y[:p].T, Y[p:].T).T


def pairing():
    # Exact mixed pairing in signature (2,3), with noncommuting graph blocks.
    J = sp.diag(1, 1, -1, -1, -1)
    M = sp.eye(5)
    for i, j in [(0, 2), (1, 2), (0, 4), (1, 3)]:
        T = sp.eye(5)
        T[i, i] = T[j, j] = sp.Rational(5, 3)
        T[i, j], T[j, i] = 4*sp.I/3, -4*sp.I/3
        M = M*T
    assert M.H*J*M == J
    Z = sp.Matrix([[1, sp.I], [2, 0], [-sp.I, 1]])/6
    W = sp.Matrix([[2, 0], [sp.I, 1], [0, -1]])/5
    A = M*sp.eye(2).col_join(Z)
    B = M*W.H.col_join(sp.eye(3))
    X, Y = A[:2, :], B[2:, :]
    left = A[2:, :]*X.inv()
    right = (B[:2, :]*Y.inv()).H
    assert (Y.H*(right-left)*X-(W-Z)).applyfunc(sp.simplify) == sp.zeros(3, 2)


def norm(A):
    return np.linalg.norm(A, 2)


def rank_test():
    """Flux in nonorthogonal channel bases after a change to local tests."""
    rng = np.random.default_rng(216)
    for n in (3, 5, 7):
        J = np.diag((-1.)**np.arange(n))
        for d in range(1, n+1, 2):
            for _ in range(12):
                U, _ = np.linalg.qr(rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)))
                F = U @ np.diag(np.exp(rng.uniform(-2, 2, n))) @ U.conj().T
                X = np.eye(n)
                t = rng.uniform(.2, 3)
                X[:2, :2] = [[np.cosh(t), np.sinh(t)], [np.sinh(t), np.cosh(t)]]
                Z = F.conj().T @ X[:, :d]/np.sqrt(2)
                inv = np.linalg.inv(F)
                G = inv @ J @ inv.conj().T
                assert norm(Z.conj().T @ G @ Z-J[:d, :d]/2) < 2e-9
                D = Z @ Z.conj().T / np.pi
                eig = np.linalg.eigvalsh(D)
                assert eig[-1]*eig[-d]*(2*np.pi*norm(G))**2 >= 1-2e-8


def main():
    pairing()
    rank_test()
    rng = np.random.default_rng(220)
    for n in (3, 5):
        for varying in (0, 1):
            step(n, .3j, 0, varying)
            M, p, _ = step(n, .32, .5, varying)

            def sample(radius, p=p, n=n):
                W = rng.normal(size=(n-p, p))+1j*rng.normal(size=(n-p, p))
                return W*radius/norm(W)

            for _ in range(30):
                Z, W = sample(.98), sample(.8)
                assert norm(graph(M, Z)-graph(M, W)) <= norm(Z-W)/np.sqrt((1-.98**2)*(1-.8**2))+2e-9
            Z, W = sample(1.), sample(1.)
            gap = norm(Z-W)
            factor = 1.
            for j in range(30):
                M, p, c = step(n, .25+.7j, j, varying)
                assert c > 1e-10
                Z, W = graph(M, Z), graph(M, W)
                factor = c if j == 0 else factor*(1+c)
                assert max(norm(Z), norm(W)) < 1
                assert norm(Z-W) <= 2/np.sqrt(factor)+2e-9
            print(n, varying, gap, norm(Z-W))
            assert norm(Z-W) < .005*gap
    print("ALL PASS")


if __name__ == "__main__":
    main()

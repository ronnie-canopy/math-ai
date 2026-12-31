"""Part III, multichannel density from average mass and flux.

Compare the real-energy reconstruction to extrapolated nonreal Weyl data.
Test an exact ambiguity of flux alone, the constant-coefficient Fourier density, and an
order-five quasiperiodic equation without a closed form. Propagating a center
frame without removing the growing modes after every step is unstable.
"""

import numpy as np
import sympy as sp
from check_ergodic_odd import Bmat, K_matrix, dominant, family, rhs_factory
from lax3 import b_matrix, g0
from parallel import pmap
from scipy.integrate import solve_ivp
from scipy.linalg import eigh, null_space


def reconstruct(X, B, M):
    J = X.conj().T @ B @ X
    vals, basis = eigh(J, M)
    waves = X @ basis
    return (waves / (2 * abs(vals))) @ waves.conj().T


def exact():
    # Preserve the same indefinite form and change the positive mass.
    J = sp.diag(1, 1, -1)
    R = sp.Matrix([[sp.Rational(5, 3), 0, sp.Rational(4, 3)], [0, 1, 0],
                   [sp.Rational(4, 3), 0, sp.Rational(5, 3)]])
    assert R.T*J*R == J
    I = sp.eye(3)
    K = R*R.T/2
    assert K != I/2 and (2*K*J)**2 == I and (K*J).trace() == sp.Rational(1, 2)
    M = (R*R.T).inv()
    assert (J*M)**2 == I and (J*M)*J/2 == K
    print("Exact: same flux, distinct densities, same trace and involution")


def constant():
    # Free third order has the opposite sign of flux.
    X = (1j*np.array([2.0]))**np.arange(3)[:, None]
    K = reconstruct(X, b_matrix(0), np.eye(1))
    assert abs(K[0, 0] - g0(8+1e-12j).imag) < 1e-11
    # Negative and positive velocity, with a nonorthogonal change of frame.
    for E in [0.3, 2.5, 40]:
        roots = np.roots([-1, 0, 5, 0, -4, -E])
        k = roots[abs(roots.imag) < 1e-8].real
        X = (1j*k)**np.arange(5)[:, None]
        B = Bmat(lambda x: ([0, 4j, 0, 5j, 0, 1j], {}), 0)
        ref = (X / (2*abs(-5*k**4 + 15*k**2 - 4))) @ X.conj().T
        R = np.eye(len(k)) + 0.25j * np.triu(np.ones((len(k), len(k))))
        error = np.linalg.norm(reconstruct(X @ R, B, R.conj().T @ R) - ref)
        assert error < 1e-10
        print(f"Fourier, E={E}, error {error:.2e}")


def boundary(item):
    eps, direction = item
    return dominant(family("weak"), 2.5 - direction*1j*eps, direction*int(85/eps), 0, 3)


def mass_estimates():
    c = family("weak")
    rhs = rhs_factory(c, 2.5)
    nodes, weights = np.polynomial.legendre.leggauss(12)
    L, pad = 2048, 60
    matrices, grams = [], []
    for x in range(-L-pad, L+pad):
        ts = x + (nodes+1)/2
        sol = solve_ivp(rhs, (x, x+1), np.eye(5, dtype=complex).ravel(), method="DOP853",
                        rtol=2e-11, atol=2e-13, t_eval=np.r_[ts, x+1])
        assert sol.success
        matrices.append(sol.y[:, -1].reshape(5, 5))
        row = sol.y[:5, :-1]
        grams.append((row.conj() * (weights/2)) @ row.T)
    # Two one-dimensional dominant flags, computed in opposite directions.
    left = [np.ones(5)]
    right = [np.ones(5)]
    for A in matrices:
        v = A @ left[-1]
        left.append(v / np.linalg.norm(v))
    for A in matrices[::-1]:
        v = np.linalg.solve(A, right[-1])
        right.append(v / np.linalg.norm(v))
    right.reverse()

    def frame(x):
        h = np.stack([left[x+L+pad], right[x+L+pad]], axis=1)
        return null_space(h.conj().T @ Bmat(c, x))

    X0 = frame(0)
    B = Bmat(c, 0)
    J = X0.conj().T @ B @ X0
    def accumulate(direction):
        X = X0.copy()
        gram = np.zeros((3, 3), complex)
        averages = []
        for i in range(L):
            x = direction*(i+1)
            idx = min(x, x-direction) + L + pad
            Q = frame(x)
            if direction > 0:
                Y = Q @ (Q.conj().T @ matrices[idx] @ X)
                row = X
            else:
                Y = Q @ (Q.conj().T @ np.linalg.solve(matrices[idx], X))
                row = Y
            gram += row.conj().T @ grams[idx] @ row
            X = Y
            if i+1 in [128, 512, 2048]:
                drift = np.linalg.norm(X.conj().T @ Bmat(c, x) @ X - J)
                assert drift < 1e-6, drift
                averages.append(gram/(i+1))
                print(f"x={x}, flux drift {drift:.3g}", flush=True)
        return averages

    forward, backward = accumulate(1), accumulate(-1)
    gaps = [np.linalg.norm(m-n)/np.linalg.norm(m) for m, n in zip(forward, backward, strict=True)]
    print("Relative differences between average mass matrices", [float(g) for g in gaps])
    assert gaps[-1] < 0.01
    return [reconstruct(X0, B, m) for m in forward + backward]


def main():
    exact()
    constant()
    estimates = mass_estimates()
    B = Bmat(family("weak"), 0)
    heights = [0.08, 0.04, 0.02, 0.01]
    jobs = [(eps, direction) for eps in heights for direction in [-1, 1]]
    data = dict(zip(jobs, pmap(boundary, jobs), strict=True))
    raw = [K_matrix(data[e, -1], data[e, 1], B) for e in heights]
    coarse = (raw[0] - 6*raw[1] + 8*raw[2])/3
    K = (raw[1] - 6*raw[2] + 8*raw[3])/3
    change = np.linalg.norm(K - coarse)/np.linalg.norm(K)
    print("Relative change when halving all heights", change)
    assert change < 1e-4
    A = 2*K @ B
    defect = np.linalg.norm(A@A@A - A)/np.linalg.norm(A)
    errors = [np.linalg.norm(guess - K)/np.linalg.norm(K) for guess in estimates]
    spectrum = np.linalg.eigvals(A)
    print("Quasiperiodic: eigenvalues of 2KB", spectrum)
    assert np.max(abs(np.sort(spectrum.real) - [-1, 0, 0, 1, 1])) < 1e-4
    assert max(abs(spectrum.imag)) < 1e-6
    print("Cubic relative defect", defect, "relative reconstruction errors", errors)
    assert defect < 1e-3 and max(errors[2], errors[5]) < 0.005
    print("ALL PASS")


if __name__ == "__main__":
    main()

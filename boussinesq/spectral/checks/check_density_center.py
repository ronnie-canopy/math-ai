"""Part III. Check the integral bound in the alternative proof of 4.8 and Corollary 4.9.

For the fifth-order symbol -k^5 + 5k^3 - 4k and a nonconstant periodic perturbation,
compare the range of the boundary density from two nonreal Weyl spaces with the
unit-modulus eigenspace at real energy. Compare orthogonal projections, not bases:
the complex eigenvectors have arbitrary scalings. Extrapolate from two heights and
require a gap separating the selected multipliers from the unit circle at each height.
Check the one-dimensional formula independently against the flux of the real mode.
"""

import numpy as np
from check_ergodic_odd import Bmat, K_matrix, step
from scipy.integrate import quad


def log_kernel():
    errors = []
    for eta in (-2.0, 0.0, 0.3, 0.5, 0.8, 1.0, 3.0):
        # Rescale the vertical displacement to one. Split at the log singularity.
        def integrand(t, eta=eta):
            return abs(np.log1p((1 - 2 * eta) / (t*t + eta*eta)))

        integral = sum(quad(integrand, a, b, epsabs=1e-10)[0] for a, b in [(0, 1), (1, np.inf)])
        errors.append(abs(integral - np.pi * abs(abs(eta - 1) - abs(eta))))
    print(f"Log kernel, seven heights: max absolute error {max(errors):.2e}")
    assert max(errors) < 1e-8


def check_case(amp, energy, r):
    def coeffs(x):
        return [amp * np.cos(2*np.pi*x + 0.4), 4j, 0j, 5j, 0j, 1j], {}

    def modes(z):
        transfer = step(coeffs, z, np.eye(5, dtype=complex), 0, 1, rtol=2e-13)
        return np.linalg.eig(transfer)

    B = Bmat(coeffs, 0.0)
    multipliers, jets = modes(energy)
    center = jets[:, abs(abs(multipliers) - 1) < 1e-8]
    d = 5 - 2*r
    assert center.shape[1] == d
    Q, _ = np.linalg.qr(center)
    flux = Q.conj().T @ B @ Q
    inertia = np.linalg.eigvalsh(flux)
    assert (sum(inertia > 1e-6), sum(inertia < -1e-6)) == (3-r, 2-r)

    def density(eps):
        values, vectors = modes(energy + 1j*eps)
        conjugates, dual = modes(energy - 1j*eps)
        assert min(abs(abs(values)-1)) > 1e-8 and min(abs(abs(conjugates)-1)) > 1e-8
        V = vectors[:, abs(values) > 1]
        U = dual[:, abs(conjugates) < 1]
        assert V.shape[1] == U.shape[1] == 3
        return K_matrix(V, U, B)

    K = 2*density(1e-5) - density(2e-5)
    vals, vecs = np.linalg.eigh(K)
    assert np.all(vals[:5-d] > -1e-7) and sum(vals > 1e-7) == d
    A = vecs[:, -d:]
    distance = np.linalg.norm(A @ A.conj().T - Q @ Q.conj().T, 2)
    assert distance < 1e-7
    assert abs(np.trace(K @ B) - 0.5) < 1e-10
    if d == 1:
        assert np.linalg.norm(K - Q @ Q.conj().T / (2*abs(flux[0, 0]))) < 1e-7
    if amp == 0:
        roots = np.roots([-1, 0, 5, 0, -4, -energy])
        k = roots[abs(roots.imag) < 1e-9].real
        waves = (1j*k)**np.arange(5)[:, None]
        exact = (waves / (2*abs(-5*k**4 + 15*k**2 - 4))) @ waves.conj().T
        assert np.linalg.norm(exact - K) < 1e-7
    print(f"amplitude {amp}, E={energy}, dimension {d}, projection distance {distance:.2e}")


def main():
    log_kernel()
    for amp in (0, 0.25):
        for energy, r in [(0.3, 0), (2.5, 1), (40, 2)]:
            check_case(amp, energy, r)
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""Corollary III.4.11. Scaled Green function for a point source at the origin.

Integrate the squared error over *both entire half-lines* by geometric sums
over Floquet cells and Gauss quadrature within one cell. Compare the exact
nonreal jump solution with the real central waves dressed by exponential
envelopes. Check the tail mass at scaled distance 1 and the total by the
diagonal resolvent. Use the free symbol as a separate check of the weights.
Keeping the evanescent modes in the jump solution matters near the source.
"""

import numpy as np
from check_ergodic_odd import Bmat, rhs_factory
from scipy.integrate import solve_ivp


def example(amplitude, energy, dimension):
    def coeffs(x):
        return [amplitude*np.cos(2*np.pi*x+0.4), 4j, 0j, 5j, 0j, 1j], {}

    nodes, weights = np.polynomial.legendre.leggauss(20)
    s = (nodes+1)/2
    weights /= 2
    eye = np.eye(5, dtype=complex)

    def modes(z):
        sol = solve_ivp(rhs_factory(coeffs, z), (0, 1), eye.ravel(), method="DOP853",
                        rtol=2e-13, atol=2e-15, t_eval=np.r_[s, 1])
        assert sol.success
        rho, jets = np.linalg.eig(sol.y[:, -1].reshape(5, 5))
        return rho, jets, sol.y[:5, :-1].T @ jets

    roots, jets, wave = modes(energy)
    mask = abs(abs(roots)-1) < 1e-8
    assert sum(mask) == dimension
    rho = roots[mask]
    assert np.allclose(abs(rho), 1, rtol=0, atol=2e-11)
    rho /= abs(rho)
    norm = np.sqrt(weights @ abs(wave[:, mask])**2)
    X, psi = jets[:, mask]/norm, wave[:, mask]/norm
    J = X.conj().T @ Bmat(coeffs, 0) @ X
    b = np.diag(J).real
    assert np.linalg.norm(J-np.diag(b)) < 1e-8
    alpha = 1j*X[0].conj()/abs(b)
    target = abs(alpha)**2*abs(b)/2
    if amplitude == 0:
        k = np.roots([-1, 0, 5, 0, -4, -energy])
        k = k[abs(k.imag) < 1e-8].real
        exact_b = 5*k**4-15*k**2+4
        assert np.allclose(np.sort(b), np.sort(exact_b), atol=1e-8, rtol=0)
        assert abs(target.sum() - sum(0.5/abs(exact_b))) < 1e-10

    errors, tails = [], []
    for length in [25, 50, 100, 200, 400]:
        eps = 1/length
        mu, V, u = modes(energy+1j*eps)
        assert min(abs(abs(mu)-1)) > 1e-7
        jump = np.linalg.solve(V, -1j*eye[:, -1])
        right = abs(mu) < 1
        diagonal = V[0, right] @ jump[right]
        total = error = tail_error = 0
        for direction in [-1, 1]:
            # Cell k lies at direction*(k+r), 0<r<1, with k starting at zero.
            real = direction*b < 0
            decaying = abs(mu)**direction < 1
            offset = -1 if direction < 0 else 0
            r = direction*(s+offset)
            actual = u[:, decaying]*(direction*jump[decaying]*mu[decaying]**offset)
            model = psi[:, real]*(alpha[real]*rho[real]**offset)
            model *= np.exp(-eps*r[:, None]/abs(b[real]))
            m = mu[decaying]**direction
            p = rho[real]**direction*np.exp(-eps/abs(b[real]))

            def mass(waves, factors, start=0, eps=eps):
                # Integrate over the cell and sum cross terms from start to infinity.
                ratios = factors.conj()[:, None]*factors
                gram = waves.conj().T @ (weights[:, None]*waves)
                return eps*np.real(np.sum(gram*ratios**start/(1-ratios)))

            total += mass(actual, m)
            error += mass(np.column_stack([actual, -model]), np.r_[m, p])
            tail = mass(actual, m, length)
            prediction = np.sum(target[real]*np.exp(-2/abs(b[real])))
            tail_error = max(tail_error, abs(tail-prediction))
        assert abs(total - diagonal.imag) < 2e-9
        assert error > 0
        errors.append(float(np.sqrt(error)))
        tails.append(float(tail_error))
    print(f"A={amplitude}, E={energy}, scaled L2 errors", errors, "tail errors", tails)
    assert errors[-1] < 0.015 and errors[-1] < 0.35*errors[0]
    assert tails[-1] < 0.001 and tails[-1] < 0.15*tails[0]


def main():
    for amplitude in [0, 0.25]:
        for energy, dimension in [(0.3, 5), (2.5, 3), (40, 1)]:
            example(amplitude, energy, dimension)
    print("ALL PASS")


if __name__ == "__main__":
    main()

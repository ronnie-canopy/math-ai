"""Mixed flux and channel counts for three exactly solvable symbols (#227)."""

import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp


def check(coeff, channels):
    n = len(coeff) - 1
    # In coordinates D^j y, D = -i d/dx, the flux is a divided difference.
    x, y = sp.symbols("x y")
    b = np.array([[-coeff[i+j+1] if i+j < n else 0 for j in range(n)]
                  for i in range(n)])
    pair = sum(int(b[i, j])*x**i*y**j for i in range(n) for j in range(n))
    assert sp.expand((x-y)*pair + sum(c*(x**i-y**i) for i, c in enumerate(coeff))) == 0
    roots = np.polynomial.polynomial.polyroots(coeff)
    powers = np.arange(n)[:, None]
    inv = np.linalg.inv(roots**powers)
    nodes, weights = leggauss(128)
    for length in (4, 8, 14):
        zcoeff = np.array(coeff, dtype=complex)
        zcoeff[0] -= 1j/length
        waves = np.polynomial.polynomial.polyroots(zcoeff)
        samples = []
        carrier = np.zeros((n, n), complex)
        for side in (-1, 1):
            t = side*length*(nodes+1)/2
            rows = np.sqrt(weights[:, None]/2)*np.exp(1j*np.outer(t, roots)) @ inv
            samples.append(rows)
            _, s, vh = np.linalg.svd(rows, full_matrices=False)
            carrier += (vh.conj().T/(1+s*s)) @ vh
            assert sum(s < 4) == (n+channels)//2
            w = waves[side*waves.imag > 0]**powers
            flux = -side*w.conj().T @ b @ w
            # Optimize the mixed quotient over both initial vectors.
            dual = w.conj().T @ b @ (vh.conj().T/s)
            ratio = np.linalg.norm(np.linalg.solve(np.linalg.cholesky(flux), dual), 2)
            assert ratio < 20
        s = np.linalg.svd(np.vstack(samples), compute_uv=False)
        assert sum(s < 4) == channels and s[-1] > .1
        gap = np.linalg.eigvalsh(carrier)[0]
        assert gap > .01
        print(n, length, 'channels', channels, 'carrier min', round(gap, 4))


def embedded():
    """The sech example in check_embedded, mu=1/sqrt(3), in ordinary jets."""
    nodes, weights = leggauss(128)
    energy = 8/(3*np.sqrt(3))
    v = np.array([1, -1j/np.sqrt(3), -4/3])
    previous = np.inf

    def system(x, z):
        q = 3/np.cosh(x)**2
        return np.array([[0, 1, 0], [0, 0, 1],
                         [1j*(q/np.sqrt(3)-z)+q*np.tanh(x), -q, 0]])

    def integrate(rhs, interval, data, points=None):
        sol = solve_ivp(rhs, interval, data, method="DOP853", rtol=1e-12,
                        atol=1e-13, t_eval=points)
        assert sol.success
        return sol.y

    def projection(z, cutoff):
        # Left square-integrable column and annihilator of the right plane.
        k, = [x for x in np.roots([1, 0, 0, -z]) if x.imag < 0]
        w = integrate(lambda x, y: system(x, z)@y, [-cutoff, 0],
                      (1j*k)**np.arange(3))[:, -1]
        row = integrate(lambda x, y: -y@system(x, z), [cutoff, 0],
                        (1j*k)**np.arange(2, -1, -1))[:, -1]
        return np.outer(w, row)/(row@w)

    for length in (2, 4, 6, 8):
        carrier = np.zeros((3, 3), complex)
        for side in (-1, 1):
            t = side*length*(nodes+1)/2
            jets = integrate(lambda x, y: (system(x, energy)@y.reshape(3, 3)).ravel(),
                             [0, side*length], np.eye(3, dtype=complex).ravel(), t)
            values = jets[:3].T
            assert np.max(abs(values@v-np.exp(-1j*t/np.sqrt(3))/np.cosh(t))) < 1e-8
            rows = np.sqrt(weights[:, None]/2)*values
            _, s, vh = np.linalg.svd(rows, full_matrices=False)
            carrier += (vh.conj().T/(1+s*s))@vh
        gap = np.linalg.eigvalsh(carrier)[0]
        z = energy+1j/length
        p = projection(z, 18)
        assert np.linalg.norm(p-projection(z, 15)) < 1e-7
        norm = np.linalg.norm(p, 2)
        print('embedded', length, 'gap', gap, 'projection', norm, 'product', gap*norm)
        assert 0 < length*gap < previous and gap*norm < 20
        previous = length*gap
    assert previous < .001


if __name__ == "__main__":
    check([0, -1, 0, 1], 3)
    check([0, 1, 0, 1], 1)
    check([0, 1, 0, 0, 0, -1], 3)
    embedded()

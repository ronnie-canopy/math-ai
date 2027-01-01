"""#232. Check all spectral weights, including mixed source vectors.

Constant cubic: compare the exact three-root Fourier matrix to its limit.
Oscillating example: compute the scaled solution Gram matrix in a real
symmetric-power basis. These are finite diagnostics, not proofs of limits.
"""

import numpy as np
import sympy as sp
from check_upper_exponent import potential
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp


def dual_growth():
    """Exact inverse zero pattern with repeated exponents and complex flux."""
    for weights in ((-1, 0, 1), (-2, -1, 0, 1, 2), (-1, -1, 0, 0, 0, 1, 1)):
        n = len(weights)
        b = sp.zeros(n)
        for i in range(n):
            for j in range(n):
                if weights[i]+weights[j] >= 0:
                    b[i, j] = (i+1)**2+(j+1)**2 + sp.I*(i-j)
                    if i+j == n-1:
                        b[i, j] += 1000
        assert b == b.H
        inv = b.inv()
        assert all(inv[i, j] == 0 for i in range(n) for j in range(n)
                   if weights[i]+weights[j] > 0)


def fourier():
    # H = i(d^3 + 4d), symbol k^3-4k. Use the three test functions
    # 1, x, x^2 times the same compactly supported smooth bump.
    t, w = leggauss(96)
    tests = np.array([t**j for j in range(3)]) * (w*np.exp(-1/(1-t*t)))

    def density(e):
        k = np.sort(np.roots([1, 0, -4, -e]))
        assert np.isrealobj(k)
        a = (np.exp(-1j*np.outer(k, t)) @ tests.T)
        return a.conj().T @ (a/abs(3*k[:, None]**2-4))/(2*np.pi)

    lower = np.linalg.cholesky(density(0))
    inv = np.linalg.inv(lower)
    for radius in (.1, .01, .001):
        avg = sum(weight*density(radius*x) for x, weight in zip(t, w, strict=True))/2
        err = np.linalg.norm(inv@avg@inv.conj().T-np.eye(3), 2)
        assert err < radius**2
        print("free", radius, err)


def frame(alpha):
    # Basis columns are y^2, yv, v^2. Use a continuous integral, not
    # pointwise eigenvalues of the rank-one observation matrix.
    d = alpha/4

    def rhs(x, state):
        y, yp, v, vp = state[:4]
        q = potential(x, d)
        row = np.array([y*y, y*v, v*v])
        return np.r_[yp, -q*y, vp, -q*v, np.outer(row, row).ravel()]

    lengths = np.array([8., 32., 128.])
    sol = solve_ivp(rhs, (0, 128), np.r_[1., 0., 0., 1., np.zeros(9)], t_eval=lengths,
                    method="DOP853", rtol=1e-10, atol=1e-12)
    assert sol.success
    for length, state in zip(lengths, sol.y.T, strict=True):
        y, yp, v, vp = state[:4]
        assert abs(y*vp-yp*v-1) < 2e-7
        scale = np.diag(length**np.array([2*d, 0., -2*d]))
        gram = state[4:].reshape(3, 3)/length
        eig = np.linalg.eigvalsh(scale@gram@scale)
        assert eig[0] > .005 and eig[-1] < 20
        print("frame", alpha, length, eig)


def main():
    dual_growth()
    fourier()
    for alpha in (.25, .6, .9):
        frame(alpha)
    print("ALL PASS")


if __name__ == "__main__":
    main()

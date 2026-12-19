"""III.2.5(iv). Test fixed-energy Taylor expansions of the diagonal and
the local mass of asymmetric intervals. Use the inhomogeneous jet equations
and Floquet boundary conditions, independently comparing with direct transfers
and the rank-one density from the central mode. Includes the free closed form.
A periodic test cannot model nonuniform Oseledets constants. The intervals are
inside a one-channel band. All Taylor coefficients use ordinary powers.
"""

from itertools import pairwise

import numpy as np
from check_kotani import bform, monodromy
from check_thouless_real import periodic_pot
from lax3 import constant, g0
from scipy.integrate import solve_ivp


def series(e, pot, order):
    q1, dq, p, _ = pot

    def ode(x, mat):
        y = mat.reshape(-1, 3, 3)
        a = np.array([[0, 1, 0], [0, 0, 1], [-1j*(e+p(x))-dq(x)/2, -q1(x), 0]])
        out = a @ y
        out[1:, 2] -= 1j * y[:-1, 0]
        return out.ravel()

    initial = np.zeros((order+1, 3, 3), complex)
    initial[0] = np.eye(3)
    sol = solve_ivp(ode, (0., 1.), initial.ravel(), rtol=2e-13, atol=1e-15, method="DOP853")
    assert sol.success
    m = sol.y[:, -1].reshape(-1, 3, 3)
    vals, jets = np.linalg.eig(m[0])
    assert np.max(abs(vals)) > 1.1 and np.min(abs(vals)) < 0.91

    def line(j):
        w = [jets[:, j]]
        row = w[0].conj()
        alpha = [vals[j]]
        mat = np.block([[m[0] - vals[j]*np.eye(3), -w[0][:, None]], [row[None, :], np.zeros((1, 1))]])
        for a in range(1, order+1):
            rhs = -sum(m[b] @ w[a-b] for b in range(1, a+1))
            rhs += sum(alpha[b] * w[a-b] for b in range(1, a))
            z = np.linalg.solve(mat, np.r_[rhs, 0.])
            w.append(z[:3])
            alpha.append(z[3])
        return w

    v = line(np.argmax(abs(vals)))
    u = line(np.argmin(abs(vals)))
    numerator, den, g = [], [], []
    for j in range(order+1):
        numerator.append(1j*sum(v[a][0]*u[j-a][0].conjugate() for a in range(j+1)))
        den.append(sum(bform(v[a], u[j-a], q1(0)) for a in range(j+1)))
        g.append((numerator[j] - sum(den[b]*g[j-b] for b in range(1, j+1))) / den[0])
    return np.array(g)


def direct(z, pot):
    vals, vec = np.linalg.eig(monodromy(z, pot))
    j = np.argmax(abs(vals))
    return 1j * vec[0, j] * np.linalg.inv(vec)[j, 2]


def density(e, pot):
    vals, vec = np.linalg.eig(monodromy(e, pot))
    j = np.argmin(abs(abs(vals)-1))
    assert abs(abs(vals[j])-1) < 1e-8 and np.max(abs(vals)) > 1.05
    w = vec[:, j]
    return abs(w[0])**2 / (-2*np.pi*bform(w, w, pot[0](0)).real)


def main():
    # A positive exponent at zero: q_1 = -1, p = 0, dispersion k^3 + k.
    # The exact mass is k(h)/pi, where k(h) = h - h^3 + 3 h^5 + O(h^7).
    coeff = series(0., constant(-1, 0), 5)
    assert np.max(abs(coeff[1::2].imag)) < 1e-10
    assert np.max(abs(2*coeff[::2].imag - [1, -3, 15])) < 1e-9
    for h in [0.1, 0.05]:
        root = next(r.real for r in np.roots([1., 0., 1., -h]) if abs(r.imag) < 1e-12)
        assert abs(root - sum(2*coeff[j].imag*h**(j+1)/(j+1) for j in [0, 2, 4])) < 13*h**7
    print("p=0, q_1=-1: symmetric mass through h^5 agrees with the real dispersion root")
    nodes, weights = np.polynomial.legendre.leggauss(10)
    for e, pot in [(1., constant()), (25., periodic_pot(0.3, 12.0)), (-25., periodic_pot(0.3, 12.0))]:
        g = series(e, pot, 5)
        if e == 1.:
            exact = [g0(e)]
            for j in range(1, 6):
                exact.append(exact[-1] * (-2/3-j+1) / j)
            assert np.max(abs(g-exact)) < 1e-11
        errors, masses = [], []
        for h in [0.12, 0.06, 0.03]:
            step = h + 1j*h**4
            diff = abs(direct(e + step, pot) - np.polynomial.polynomial.polyval(step, g[:3]))
            errors.append(diff)
            a, b = -0.25*h, h
            samples = [density(e+(a+b)/2+(b-a)*s/2, pot) for s in nodes]
            mass = np.dot(weights, samples) * (b-a)/2
            pred = sum(g[j].imag * (b**(j+1)-a**(j+1))/(j+1) for j in range(3)) / np.pi
            masses.append(abs(pred-mass))
        print(f"E={e}: quadratic Green errors {errors}, interval errors {masses}")
        assert all(5 < a/b < 12 for a, b in pairwise(errors))
        assert all(10 < a/b < 24 for a, b in pairwise(masses))
    print("ALL PASS")


if __name__ == "__main__":
    main()

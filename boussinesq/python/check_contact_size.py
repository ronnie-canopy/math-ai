"""Dispersion 3.3. Test the modified jet and tangent determinant, not the universal constant.

For free odd orders check the order n zero at the horizontal tangent.
For nonconstant divergence form compare the jet monodromy against
Fourier eigenvalues and slopes, then check the second-order contact of
the tangent determinant. Coefficients with derivatives on both sides
exercise the lower triangular recursion. Use moderate energies to avoid
ill-conditioned growing modes.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh, expm

L = 2.4


def system(n, z, terms):
    # All input derivatives use the unmodified first half of the jet.
    unit = np.eye(n, dtype=complex)
    assert all(max(r, s) <= (n-1)//2 for r, s in terms)
    mat = []
    for j in range(n):
        row = unit[j+1].copy() if j+1 < n else z*unit[0]
        for (r, s), val in terms.items():
            if r == n-1-j:
                row -= val*unit[s]
        mat.append(row)
    return np.array(mat)


def wave_terms(n):
    h = (n-1)//2
    return {(h, h): (.23, .09), (1, 0): (.37, -.14), (0, 1): (.37, -.14),
            (0, 0): (-.18, .22)}


def transfer(n, z):
    terms = wave_terms(n)

    def rhs(x, flat):
        vals = {key: a+b*np.cos(2*np.pi*x/L) for key, (a, b) in terms.items()}
        return (1j*system(n, z, vals)@flat.reshape(n, n)).ravel()
    sol = solve_ivp(rhs, (0, L), np.eye(n, dtype=complex).ravel(), method='DOP853', rtol=1e-12, atol=2e-14)
    assert sol.success
    return sol.y[:, -1].reshape(n, n)


def band(n, k, size=7):
    x = k+2*np.pi/L*np.arange(-size, size+1)
    mat = np.diag(x**n)
    grad = np.diag(n*x**(n-1))
    for (r, s), (a, b) in wave_terms(n).items():
        v = a*np.eye(len(x))+b/2*(np.eye(len(x), k=1)+np.eye(len(x), k=-1))
        mat += x[:, None]**r*v*x[None, :]**s
        if r:
            grad += r*x[:, None]**(r-1)*v*x[None, :]**s
        if s:
            grad += s*x[:, None]**r*v*x[None, :]**(s-1)
    ev, u = eigh(mat)
    idx = np.argmin(abs(ev))
    return ev[idx], u[:, idx]@grad@u[:, idx]


def main():
    for n in (3, 5, 7):
        free = expm(1j*L*system(n, 0., {}))
        for z in (.04, .02j, -2j):
            det = np.linalg.det(free-np.exp(1j*z*L)*np.eye(n))
            assert abs(det/(1-np.exp(1j*z*L))**n-1) < 2e-11
    for n in (3, 5):
        k = .53
        e, v = band(n, k)
        assert abs(v-(band(n, k+1e-3)[0]-band(n, k-1e-3)[0])/2e-3) < 2e-5

        def test(t, n=n, e=e, v=v, k=k):
            return np.linalg.det(transfer(n, e+t*v)-np.exp(1j*L*(k+t))*np.eye(n))
        errors = [abs(test(d)) for d in (.02, .01, .005)]
        print(n, 'Floquet residual', abs(test(0)), 'tangent ratios', np.array(errors[:-1])/errors[1:])
        assert abs(test(0)) < 2e-7
        assert np.allclose(np.array(errors[:-1])/errors[1:], 4, rtol=.13)
    print('ALL PASS')


if __name__ == '__main__':
    main()

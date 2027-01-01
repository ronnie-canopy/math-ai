"""Finite-gap Jacobi velocity (VI). Check the differentiated Wronskian
against direct sums, first free and then on both sheets of a genus-one
Dirichlet orbit. Check the signed (1,0) entry against independent evolution
in a large box. A squared displacement alone cannot see a channel swap.
Test the bounded correction on the same orbit and in higher-genus Bloch
fibres, including band edges. The index convention is Q_n-Q_{n-1}=P_n-P_*.
Check the sharpness argument by exact local entries and Bloch increments.

The gap mean uses the zero-period integral, independent of the spatial
average. Propagate the signed ordinate through turning points, never take
a new principal square root there. The orbit uses 60 decimals, wave and
time tests double precision. Finite times and sites are diagnostics only.
"""

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply

EDGES = (-2, -0.6, 0.4, 2.4)
R = np.poly1d(np.poly(EDGES))
B = sum(EDGES) / 2
N = 1600


def orbit(mu0, sheet):
    """Factor H_n^2-R=4a_n^2 P_n P_{n+1}. Reflect the sheet to iterate left."""
    with mp.workdps(60):
        edges = list(map(mp.mpf, EDGES))
        half = sum(edges) / 2
        r2 = 2 * half**2 - sum(x*x for x in edges) / 2
        r1 = -sum(mp.fprod(edges) / x for x in edges)
        y0 = sheet * mp.sqrt(mp.fprod(mu0 - x for x in edges))

        def walk(y):
            u = mp.mpf(mu0)
            data = []
            for _ in range(N + 1):
                c = y - u*u + half*u
                lead = half**2 + 2*c - r2
                data.append((float(u), float(mp.sqrt(lead)/2), float(c)))
                u = (2*half*c + r1) / lead - u
                y = -(u*u - half*u + c)
            return np.array(data).T

        left, right = walk(-y0), walk(y0)
        mu = np.r_[left[0, :0:-1], right[0]]
        a, c = np.column_stack((left[1:, -2::-1], right[1:, :-1]))
        assert mu.min() >= EDGES[1] and mu.max() <= EDGES[2]
        return mu, a, c


def telescoping(phi, a, drho):
    """Compare every prefix starting one site inside the box."""
    endpoint = a * phi[:-1]**2 * drho
    sums = np.cumsum(phi[1:-1]**2)
    error = max(abs(sums - (endpoint[1:] - endpoint[0])))
    assert error < 2e-10
    assert max(abs(sums)) <= 2 * max(abs(endpoint)) + 2e-10
    return error


def gap_mean():
    mid = (EDGES[1] + EDGES[2]) / 2
    radius = (EDGES[2] - EDGES[1]) / 2

    def integral(power):
        def integrand(t):
            x = mid + radius*np.cos(t)
            return x**power / np.sqrt((x-EDGES[0])*(EDGES[-1]-x))
        return quad(integrand, 0, np.pi)[0]

    return integral(1) / integral(0)


def waves(mu, a, c, mean):
    assert abs(mu.mean() - mean) < 6e-4
    errors = []
    for e in (-1.75, -0.8, 0.5, 1.8):
        w = 1j * np.sign(e) * np.sqrt(-R(e))
        p = e - mu
        rho = (e*e - B*e + c - w) / (2*a*p[:-1])
        drho = ((2*e - B - R.deriv()(e)/(2*w))/(2*a) - rho) / p[:-1]
        density = (-p / w).imag
        phi = np.r_[1, np.cumprod(rho)] * np.sqrt(density[0])
        assert max(abs(abs(phi)**2 - density)) < 2e-10
        assert max(abs(2*a*(phi[:-1].conj()*phi[1:]).imag + 1)) < 2e-10
        residual = a[:-1]*phi[:-2] + (B - mu[1:-1] - e)*phi[1:-1] + a[1:]*phi[2:]
        assert max(abs(residual)) < 2e-12
        errors.append(telescoping(phi, a, drho))
        # Differentiate the product from site 0 and compare its logarithmic
        # derivative with i times the signed sum over (0,n] and two endpoints.
        logder = np.r_[0, np.cumsum(drho/rho)]
        logder -= logder[N]
        mass = np.cumsum(density)
        mass -= mass[N]
        endpoint = a * density[:-1] * drho
        diff = logder[:-1] - 1j*(mass[:-1] - endpoint + endpoint[N])
        errors.append(max(abs(diff)))
        assert errors[-1] < 2e-10
    return max(errors)


def drift(mu, a, mean):
    def speed(e):
        return np.sqrt(-R(e)) / abs(e - mean)

    integral = sum(quad(speed, lo, hi, epsabs=1e-11, epsrel=1e-11)[0]
                   for lo, hi in (EDGES[:2], EDGES[2:]))
    predicted = -1j * integral / (2*np.pi*a[N])
    jacobi = diags([a, B-mu, a], [-1, 0, 1], format="csr")
    f = np.zeros((len(mu), 2), complex)
    f[N:N+2] = np.eye(2)
    x = np.arange(-N, N+1)
    last = 0
    results = []
    for t in (100, 200, 400):
        f = expm_multiply((-1j*(t-last))*jacobi, f)
        assert np.linalg.norm(f[abs(x) > N-100]) < 1e-10
        assert abs(np.linalg.norm(f[:, 0]) - 1) < 1e-10
        results.append(np.vdot(f[:, 1], x*f[:, 0])/t)
        last = t
    error = abs(results[-1] - predicted)
    print(f"  V10 {predicted:.7f}, t=100,200,400", *(f"{z:.7f}" for z in results),
          f"final error {error:.3g}")
    assert error < 0.005


def one_gap_commutator(mu, a, c, mean):
    """On interior rows C = A P_*(J) - i[J,L] has eigenvalue -i w.
    Check against the independent transfer identity H-2a rho P = w.
    """
    j = diags([a, B-mu, a], [-1, 0, 1], format="csr")
    shift = diags(a, 1, shape=j.shape)
    current = 1j*(shift - shift.T)
    ident = diags(np.ones(len(mu)))
    q = np.cumsum(mean-mu)
    q -= q[N]
    ell = j - diags(q+B/2) - shift
    result = current @ (j-mean*ident) - 1j*(j@ell-ell@j)
    expected = -1j*(j@j - B*j + diags(np.r_[c, 0]) - 2*(shift@j-diags(mu)@shift))
    error = abs((result-expected).tocsr()[2:-2]).max()
    assert error < 2e-12
    print(f"  max gap discrepancy {max(abs(q)):.5f}, commutator error {error:.3g}")


def periodic_rate(a, b):
    """Build P,H from each monodromy. Compare the correction with a
    separate spectral decomposition of the Bloch current, including edges.
    """
    from numpy.polynomial import Polynomial as Poly

    period = len(a)
    p, h = [], []
    for n in range(period):
        x, y, z, w = Poly([1]), Poly([0]), Poly([0]), Poly([1])
        for step in range(1, period+1):
            k = (n+step) % period
            e = Poly([-b[k], 1])
            x, y, z, w = e*x-a[k-1]**2*z, e*y-a[k-1]**2*w, x, y
        # The propagated vector is (u_{k+1}, u_k/a_k) times the product
        # of hoppings, so the lower left entry is P_n.
        p.append(z)
        h.append(x-w)
    mean = sum(p)/period
    sums = [Poly([0])]
    for poly in p[1:]:
        sums.append(sums[-1] + poly - mean)

    def evaluate(poly, j):
        eye = np.eye(period)
        result = np.zeros_like(j)
        for coeff in poly.coef[::-1]:
            result = result @ j + coeff*eye
        return result

    worst = 0
    worst_time = 0
    for angle in (0, 0.02, 0.9, 2.7, np.pi):
        shift = np.diag(a[:-1], 1).astype(complex)
        shift[-1, 0] = a[-1]*np.exp(1j*angle)
        j = shift + shift.conj().T + np.diag(b)
        current = 1j*(shift-shift.conj().T)
        ell = np.array([evaluate(h[n].deriv()/2-sums[n], j)[n]
                        - shift[n] @ evaluate(p[n].deriv(), j) for n in range(period)])
        k = ell @ np.linalg.inv(evaluate(mean, j))
        k = (k+k.conj().T)/2
        energies, u = np.linalg.eigh(j)
        assert min(np.diff(energies)) > 1e-4
        ag = u.conj().T @ current @ u
        vg = np.diag(np.diag(ag))
        velocity = u @ vg @ u.conj().T
        worst = max(worst, np.linalg.norm(current-velocity-1j*(j@k-k@j), 2))
        for t in (-17, 1, 200):
            evolution = (u*np.exp(-1j*t*energies)) @ u.conj().T
            diff = energies[:, None]-energies[None, :]
            avg = ag * np.exp(0.5j*t*diff) * np.sinc(t*diff/(2*np.pi))
            remainder = t*(u @ (avg-vg) @ u.conj().T)
            residual = remainder - (evolution.conj().T @ k @ evolution-k)
            worst_time = max(worst_time, np.linalg.norm(residual, 2))
            assert np.linalg.norm(remainder, 2) <= 2*np.linalg.norm(k, 2) + 1e-10
        assert np.linalg.norm(ag-vg, 2) > 0.05
        if angle == 0:
            # The cocycle obstructing little-o(1/t) holds in every fibre.
            def remainder_at(t, gaps=diff, off_diag=ag-vg):
                omega = t*gaps
                return t*off_diag*np.exp(0.5j*omega)*np.sinc(omega/(2*np.pi))

            increment = remainder_at(201) - remainder_at(200)
            assert np.linalg.norm(increment - np.exp(200j*diff)*remainder_at(1), 2) < 1e-11
            assert np.linalg.norm(increment, 2) > 0.05
    print(f"  period {period}, commutator {worst:.3g}, time identity {worst_time:.3g}")
    assert max(worst, worst_time) < 1e-10


def main():
    import sympy as sp

    left, a0, right, b0, b1 = sp.symbols("l a r b c", real=True)
    upper = sp.diag(0, 0, 0, 0)
    upper[0, 1], upper[1, 2], upper[2, 3] = left, a0, right
    jacobi = upper + upper.T + sp.diag(0, b0, b1, 0)
    current = sp.I*(upper - upper.T)
    comm = jacobi*current-current*jacobi
    assert sp.expand(comm[1, 1] - 2*sp.I*(left**2-a0**2)) == 0
    assert sp.expand(comm[1, 2] - sp.I*a0*(b0-b1)) == 0
    theta = 0.91
    phi = np.exp(-1j*theta*np.arange(-N, N+1))/np.sqrt(2*np.sin(theta))
    print("free endpoint error", telescoping(phi, 1, 1j*np.exp(-1j*theta)/(2*np.sin(theta))))
    mean = gap_mean()
    for mu0, sheet in ((0., 1), (0., -1), (EDGES[1], 1)):
        mu, a, c = orbit(mu0, sheet)
        print("mu0, sheet", mu0, sheet, "mean error", abs(mu.mean()-mean),
              "endpoint error", waves(mu, a, c, mean))
        one_gap_commutator(mu, a, c, mean)
        drift(mu, a, mean)
    periodic_rate([1, 0.55, 1.4], [0.3, -0.5, 0.2])
    periodic_rate([0.7, 1.1, 0.85, 1, 0.65], [-0.2, 0.5, -1, 0.3, 0.6])
    print("ALL PASS")


if __name__ == "__main__":
    main()

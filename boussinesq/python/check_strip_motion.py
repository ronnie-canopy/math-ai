"""Part VII, corollary on strips (`cor:stripmotion`): a block Jacobi step is the flow of a first-order system with a
weight of rank d, and the channel velocities are -b_j.

Tested against: the free scalar chain (b = 2 sin k); the exact transfer of random blocks with complex hopping; band
slopes and direct time evolution for a coupled chain of period two with d = 2 and complex hopping, which has energies
with one positive exponent next to two zero ones. Published special case: periodic block Jacobi matrices (Damanik,
Lukic and Yessen, Theorem 1.6). Arithmetic: numpy in double precision; tolerances printed with the errors.
The mass integral has square root singularities at the band edges and is only a coarse test; the moments do not.
Not tested: aperiodic blocks at mixed multiplicity, the line, singular spectrum.
Run time: about 4 seconds on an M-series Mac.
"""

import numpy as np
from scipy.linalg import eigh, expm, polar

D = 2
I, O = np.eye(D), np.zeros((D, D))
J = np.block([[O, -1j * I], [1j * I, O]])


def herm_log_unitary(u):
    """Hermitian K with exp(iK) = u and spectrum in (-pi, pi]."""
    v, _ = np.linalg.qr(np.linalg.eig(u)[1])
    return v @ np.diag(np.angle(np.diag(v.conj().T @ u @ v))) @ v.conj().T


def pieces(a, b):
    """The four Hermitian coefficients R, each acting for a time 1/4, and the weight of the first."""
    u, p = polar(np.linalg.inv(a))
    w, v = np.linalg.eigh(p)
    ell = v @ np.diag(np.log(w)) @ v.conj().T
    k = herm_log_unitary(u)
    weight = 4 * np.block([[I, O], [O, O]])
    return [4 * np.block([[-b, O], [O, O]]), -2 * np.pi * np.eye(2 * D),
            4 * np.block([[O, -ell], [-ell, O]]), 4 * np.block([[O, 1j * k], [-1j * k, O]])], weight


def jacobi_step(a, b, z):
    """(u_n, -A_{n-1}^* u_{n-1}) to (u_{n+1}, -A_n^* u_n)."""
    ai = np.linalg.inv(a)
    return np.block([[ai @ (z * I - b), ai], [-a.conj().T, O]])


def reduction():
    rng = np.random.default_rng(3)
    worst = 0
    for _ in range(40):
        a = rng.normal(size=(D, D)) + 1j * rng.normal(size=(D, D))
        b = rng.normal(size=(D, D)) + 1j * rng.normal(size=(D, D))
        b = b + b.conj().T
        z = complex(*rng.normal(size=2))
        rs, weight = pieces(a, b)
        m = np.eye(2 * D)
        for i, r in enumerate(rs):
            assert np.allclose(r, r.conj().T, atol=1e-10)
            m = expm(-1j * J @ (r + (z * weight if i == 0 else 0)) / 4) @ m  # J^{-1} = J
        worst = max(worst, np.abs(m - jacobi_step(a, b, z)).max())
    assert worst < 1e-10, worst
    print(f"reduction: 40 random blocks, largest error {worst:.1e}")


A = [np.array([[1.0, 0.3 + 0.4j], [-0.2j, 0.7]]), np.array([[0.8, -0.3j], [0.5, 1.1 + 0.2j]])]
B = [np.array([[1.6, 0.5 - 0.2j], [0.5 + 0.2j, -0.9]]), np.array([[-0.4, 0.6j], [-0.6j, 1.3]])]


def bloch(theta):
    """theta is the phase per period."""
    e = np.exp(1j * theta)
    off = A[0] + A[1].conj().T / e
    return np.block([[B[0], off], [off.conj().T, B[1]]])


def channels(energy):
    """Exponents, and b_j with u-components at the two sites, normalized to unit mean square per site."""
    s0 = jacobi_step(A[0], B[0], energy)
    m = jacobi_step(A[1], B[1], energy) @ s0
    w, v = np.linalg.eig(m)
    out = []
    for i in range(2 * D):
        if abs(abs(w[i]) - 1) < 1e-7:
            y = v[:, i]
            u0, u1 = y[:D], (s0 @ y)[:D]
            mean = (np.vdot(u0, u0) + np.vdot(u1, u1)).real / 2
            b = np.vdot(y, J @ y).real / mean
            velocity = 1j * (np.vdot(u0, A[0] @ u1) - np.vdot(A[0] @ u1, u0)) / mean  # as displayed in the corollary
            assert abs(velocity + b) < 1e-9
            out.append((b, np.angle(w[i]), u0 / np.sqrt(mean)))
    return np.sort(np.log(np.abs(w))), out


def velocities():
    mixed = 0
    worst = 0
    for energy in np.linspace(-3.5, 3.9, 60):
        ch = channels(energy)[1]
        assert len(ch) % 2 == 0
        mixed += len(ch) == 2
        for b, theta, _ in ch:
            h = 1e-5
            es = np.linalg.eigvalsh(bloch(theta))
            i = np.argmin(abs(es - energy))
            slope = (np.linalg.eigvalsh(bloch(theta + h))[i] - np.linalg.eigvalsh(bloch(theta - h))[i]) / (2 * h)
            worst = max(worst, abs(2 * slope + b))  # two sites per period
    assert mixed > 10
    assert worst < 1e-6, worst
    print(f"velocity -b_j against band slopes: {mixed} of 60 energies have one positive exponent, error {worst:.1e}")


def motion():
    g = np.array([0.6, 0.8j])
    lo = min(np.linalg.eigvalsh(bloch(t))[0] for t in np.linspace(0, 2 * np.pi, 400)) - 0.01
    hi = max(np.linalg.eigvalsh(bloch(t))[-1] for t in np.linspace(0, 2 * np.pi, 400)) + 0.01
    es = lo + (hi - lo) * (np.arange(12000) + 0.5) / 12000
    mass = second = first = 0
    for energy in es:
        for b, _, u0 in channels(energy)[1]:
            c = abs(np.vdot(u0, g)) ** 2 / (2 * np.pi)
            mass += c / abs(b)
            first += -np.sign(b) * c
            second += c * abs(b)
    step = es[1] - es[0]
    mass, first, second = mass * step, first * step, second * step
    n = 500  # sites -n..n-1 with even n, so that site 0 has the block B[0]
    h = np.zeros((4 * n, 4 * n), complex)
    for j in range(2 * n):
        h[2 * j:2 * j + 2, 2 * j:2 * j + 2] = B[j % 2]
        if j + 1 < 2 * n:
            h[2 * j:2 * j + 2, 2 * j + 2:2 * j + 4] = A[j % 2]
            h[2 * j + 2:2 * j + 4, 2 * j:2 * j + 2] = A[j % 2].conj().T
    w, v = eigh(h)
    psi = np.zeros(4 * n, complex)
    psi[2 * n:2 * n + 2] = g
    c = v.conj().T @ psi
    x = np.repeat(np.arange(-n, n), 2)
    res = []
    for t in (60, 120):
        p = abs(v @ (np.exp(-1j * t * w) * c)) ** 2
        assert p[:20].sum() + p[-20:].sum() < 1e-12
        res.append(((x * p).sum() / t, (x**2 * p).sum() / t**2))
    x1 = 2 * res[1][0] - res[0][0]
    x2 = 2 * res[1][1] - res[0][1]
    print(f"mass {mass:.5f} (1); first moment {first:.5f} against evolution {x1:.5f}; second {second:.5f} against {x2:.5f}")
    assert abs(mass - 1) < 2e-2
    assert abs(first - x1) < 5e-3
    assert abs(second - x2) < 5e-3


def free():
    k = 0.7
    y = np.array([1, -np.exp(-1j * k)])
    b = np.vdot(y, np.array([[0, -1j], [1j, 0]]) @ y).real
    assert abs(b - 2 * np.sin(k)) < 1e-14
    print("free chain: b = 2 sin k, velocity -b = dE/dk")


def main():
    free()
    reduction()
    velocities()
    motion()
    print("ALL PASS")


if __name__ == "__main__":
    main()

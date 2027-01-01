"""Mixed block velocities in notes/strip-velocity.md. Test a direct sum with
known speeds and a coupled cell with no common eigenbasis. Recover flux from
complex transfer subspaces, compare it with differentiated Bloch bands, and
reconstruct the two-site resolvent from its projection. Sort by modulus
only off the real axis. The twist phase is per cell, position per site.
Added 2026-12-18 (Claude's audit): Section 1 of the note on random, non-periodic
symmetric blocks in a box of 601 sites at nonreal z: P = L - i R_10 B is a
projection, fixes the data of solutions decaying to the right, kills those
decaying to the left, and P(conj z) = I - P(z)^dagger with C^dagger = B C^* B.
"""

import numpy as np
from scipy.linalg import eigvalsh

I = np.eye(2)
O = np.zeros_like(I)
B = np.block([[O, -1j*I], [1j*I, O]])
L = np.block([[O, O], [O, I]])


def step(v, z):
    return np.block([[z*I-v, -I], [I, O]])


def transfer(pot, z):
    m = np.eye(4)
    for v in pot[1:] + pot[:1]:
        m = step(v, z) @ m
    return m


def projection(pot, z):
    values, y = np.linalg.eig(transfer(pot, z))
    keep = abs(values) < 1
    assert keep.sum() == 2
    return (y * keep) @ np.linalg.inv(y)


def bloch(pot, theta):
    h = np.kron(np.eye(len(pot), k=1) + np.eye(len(pot), k=-1), I).astype(complex)
    for j, v in enumerate(pot):
        h[2*j:2*j+2, 2*j:2*j+2] += v
    h[-2:, :2] += np.exp(1j*theta)*I
    h[:2, -2:] += np.exp(-1j*theta)*I
    return h


def random_box(z, n=300, seed=1):
    """Section 1 of the note for random symmetric 2 x 2 blocks, no periodicity."""
    rng = np.random.default_rng(seed)
    raw = 1.5 * rng.normal(size=(2 * n + 1, 2, 2))
    pot = list((raw + raw.transpose(0, 2, 1)) / 2)
    size = 2 * (2 * n + 1)
    h = np.zeros((size, size))
    for i, v in enumerate(pot):
        h[2 * i:2 * i + 2, 2 * i:2 * i + 2] = v
        if i < 2 * n:
            h[2 * i:2 * i + 2, 2 * i + 2:2 * i + 4] = I
            h[2 * i + 2:2 * i + 4, 2 * i:2 * i + 2] = I

    def site(k):
        return slice(2 * (k + n), 2 * (k + n) + 2)

    def proj(w):
        r = np.linalg.inv(h - w * np.eye(size))
        r10 = np.block([[r[site(1), site(1)], r[site(1), site(0)]], [r[site(0), site(1)], r[site(0), site(0)]]])
        return L - 1j * r10 @ B, r

    p, r = proj(z)
    pb, _ = proj(np.conj(z))

    def states(k):
        return np.vstack([r[site(1), site(k)], r[site(0), site(k)]])

    right, left = states(-5), states(6)  # sources left of 0 and right of 1
    errs = (np.abs(p @ p - p).max(), np.abs(p @ right - right).max(), np.abs(p @ left).max(),
            np.abs(pb - (np.eye(4) - B @ p.conj().T @ B)).max())
    print(f"random blocks, z = {z}: P^2 - P, P right - right, P left, P(conj z) - (I - P^dagger): "
          + ", ".join(f"{e:.1e}" for e in errs))
    assert max(errs) < 1e-12


def main() -> None:
    random_box(0.3 + 0.5j)
    random_box(-1.1 + 0.2j)
    direct = [np.diag([0., 5.])]
    coupled = [np.array([[0.2, 0.6], [0.6, 5.1]]), np.diag([-0.3, 4.6]), np.array([[0., -0.4], [-0.4, 5.]])]
    assert np.linalg.norm(coupled[0] @ coupled[1] - coupled[1] @ coupled[0]) > 1
    worst, kernel = 0., 0.
    for pot in (direct, coupled):
        for theta in (0.55, 1.2, 2.25):
            def energy(t, cell=pot):
                return np.linalg.eigvalsh(bloch(cell, t))[0]
            e = energy(theta)
            v = len(pot)*(energy(theta+1e-5)-energy(theta-1e-5))/2e-5
            if len(pot) == 1:
                assert abs(v + 2*np.sin(theta)) < 1e-8
            vals, y = np.linalg.eig(transfer(pot, e))
            center = abs(abs(vals)-1) < 1e-7
            assert center.sum() == 2 and max(abs(vals)) > 2
            y = y[:, center]
            # Distinct Floquet phases have vanishing cross means.
            w = y.copy()
            mass = np.zeros(2)
            for V in pot[1:] + pot[:1]:
                mass += np.sum(abs(w[2:])**2, axis=0)
                w = step(V, e) @ w
            y = y / np.sqrt(mass/len(pot))
            speed = eigvalsh(y.conj().T @ B @ y)
            worst = max(worst, max(abs(speed - np.array([-abs(v), abs(v)]))))
            # P = L - i R_pair B. Recover K = Im R_pair.

            def k(delta, cell=pot, energy0=e):
                r = 1j*(projection(cell, energy0+1j*delta)-L) @ B
                return (r-r.conj().T)/(2j)
            k0 = 2*k(1e-5)-k(2e-5)
            kernel = max(kernel, np.linalg.norm(k0 - y @ y.conj().T/(2*abs(v))))
            # Independent inverse from a Bloch integral on the coupled cell.
            if len(pot) == 3:
                z = e + 0.3j
                r = np.mean([np.linalg.inv(bloch(pot, t)-z*np.eye(6))
                             for t in np.arange(256)*2*np.pi/256], axis=0)
                idx = [2, 3, 0, 1]
                assert np.linalg.norm(projection(pot, z)-L+1j*r[np.ix_(idx, idx)] @ B) < 1e-9
    print(f"velocity error {worst:.3g}, two-site density error {kernel:.3g}")
    assert worst < 1e-7 and kernel < 1e-6
    print("ALL PASS")


if __name__ == "__main__":
    main()

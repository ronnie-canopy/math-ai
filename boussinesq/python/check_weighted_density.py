"""VII.4.12. Weighted normal derivative and trace correction in signature (2,1).

Compare finite differences of Floquet growth to cell integrals of the
Weyl density. Also test the endpoint term before averaging, using a
single nonperiodic defect between constant tails. The trace drift need
not vanish, even in a cell with a singular weight. Free propagation
checks normalization. No test of random infinite-volume limits.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import expm

J = np.diag([1., 1., -1.])
I = np.eye(3)
NODES, WEIGHTS = leggauss(16)


def transfer(cell, z):
    t = I
    for w, r in cell:
        t = expm(-1j*J@(r+z*w))@t
    return t


def graph_and_projection(t):
    d, u = np.linalg.eig(t)
    mask = abs(d) > 1
    assert mask.sum() == 2
    b = u[:, mask]@np.linalg.inv(u[:2, mask])
    p = (u*mask)@np.linalg.inv(u)
    return b, p


def mass(cell, z, p):
    total = 0.
    for w, r in cell:
        a = -1j*J@(r+z*w)
        for x, b in zip(NODES, WEIGHTS, strict=True):
            t = expm((1+x)*a/2)
            px = t@p@np.linalg.inv(t)
            k = (px@J+J@px.conj().T-J)/2
            total += b/2*np.trace(w@k).real
        t = expm(a)
        p = t@p@np.linalg.inv(t)
    return total


def growth(t):
    return np.linalg.slogdet(t)[1]


def derivative(f, z):
    h = 1e-5j
    return (f(z+h)-f(z-h))/(2*h.imag)


def check(cell, z, periodic):
    tau = sum(np.trace(J@w).real for w, _ in cell)
    if periodic:
        _, p = graph_and_projection(transfer(cell, z))

        def volume(lam):
            return sum(np.maximum(0., np.log(abs(np.linalg.eigvals(transfer(cell, lam))))))

        slope = derivative(volume, z)
        endpoint = 0.
    else:
        # Outside the defect R=0 and W=I, so the incoming left frame is
        # constant and the right square integrable line is the last axis.
        full = transfer(cell, z)
        cell = cell[:2]
        tau = sum(np.trace(J@w).real for w, _ in cell)

        def upper(lam):
            return transfer(cell, lam)[:2, :2]

        def frame(lam):
            return transfer(cell, lam)[:, :2]@np.linalg.inv(upper(lam))

        p = np.linalg.solve(full, full[:, :2]@np.linalg.inv(full[:2, :2])@I[:2]@full)
        t = transfer(cell, z)
        dual = (t@p@np.linalg.inv(t))[:2]
        slope = derivative(lambda lam: growth(upper(lam)), z)
        endpoint = np.trace(dual@derivative(frame, z)).real
        assert abs(endpoint) > 1e-7
    error = abs(slope-tau/2+endpoint-mass(cell, z, p))
    assert error < 2e-7, error
    return error


def main():
    rng = np.random.default_rng(181)
    z = .37+.24j
    assert abs(mass([(I, 0*I)], z, np.diag([1., 1., 0.]))-1.5) < 1e-12
    worst = 0.
    for _ in range(20):
        cell = []
        for w in [*map(np.diag, I), 0*I, np.diag([.4, .1, 0.])]:
            a = rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3))
            cell.append((w, .12*(a+a.conj().T)))
        for periodic in (True, False):
            worst = max(worst, check(cell, z, periodic))
    print(f"Maximum derivative discrepancy {worst:.2e}")
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""VII.4.11. Rank-one weights on successive unit intervals, signatures (2,1) and (1,1).

Compare spectral matrix rank against unit Floquet multipliers in the
coordinate cycle (explicit transfer) and noncommuting random periodic
cells. Check the observation Gramian and the smallest flux gains on
both half-lines by independent quadrature. A permanently missing
coordinate must fail the window test. Ranks use separated test cases,
not a threshold at a band edge. Compare the full free Schrödinger density
with the Fourier formula on either side of zero, allowing O(height) error. These are finite tests only.
"""
import numpy as np
from scipy.linalg import expm

J = np.diag([1., 1., -1.])


def transfer(blocks, z, observe=False, form=J):
    t = np.eye(len(form), dtype=complex)
    g = np.zeros_like(t)
    for w, r in blocks:
        a = -1j * form @ (r + z*w)
        if observe:
            nodes, weights = np.polynomial.legendre.leggauss(12)
            for x, b in zip(nodes, weights, strict=True):
                y = expm((1+x)*a/2) @ t
                g += b/2 * y.conj().T @ w @ y
        t = expm(a) @ t
    return t, g


def spaces(t, form=J):
    d, u = np.linalg.eig(t)
    grow = abs(d) > 1
    assert sum(grow) == len(form)-1
    p = (u * grow) @ np.linalg.inv(u)
    k = (p @ form + form @ p.conj().T - form)/2
    return u[:, grow], u[:, ~grow], k


def gains(u, sign, t, g, eps):
    # For the negative space t runs backward and g is the backward integral.
    l = np.linalg.cholesky(sign * u.conj().T @ J @ u)
    v = u @ np.linalg.inv(l.conj().T)
    y = t @ v
    flux = np.linalg.eigvalsh(sign * y.conj().T @ J @ y)
    gram = np.linalg.eigvalsh(v.conj().T @ g @ v)
    assert np.allclose(flux, 1 + 2*eps*gram, atol=2e-10, rtol=2e-10)
    assert gram.min() > 0


def free_schrodinger():
    # i J y' = (R + z W)y gives y = (u,u') and -u'' = z u.
    form = np.array([[0, 1j], [-1j, 0]])
    blocks = [(np.diag([1., 0.]), np.diag([0., 1.]))]
    at_zero = transfer(blocks, 0, True, form)[1]
    assert np.allclose(at_zero, [[1, .5], [.5, 1/3]], atol=1e-13, rtol=0)
    for e in (-2., -.4, .4, 2.):
        t = transfer(blocks, e+1j*1e-8, form=form)[0]
        k = spaces(t, form)[2]
        expected = np.diag([1, e])/(2*np.sqrt(e)) if e > 0 else np.zeros((2, 2))
        assert np.linalg.norm(k-expected) < 5e-8


def main():
    free_schrodinger()
    rng = np.random.default_rng(176)
    cycle = [(np.diag(e), np.zeros((3, 3))) for e in np.eye(3)]
    assert np.linalg.matrix_rank(transfer(cycle[:-1], 0, True)[1]) == 2
    eps = .06
    counts = {1: 0, 3: 0}
    for j in range(50):
        blocks = []
        for w, r in cycle:
            if j:
                a = rng.normal(size=(3, 3))
                r = .24*(a+a.T)
            blocks.append((w, r))
        e = .77
        t, g = transfer(blocks, e+1j*eps, True)
        if not j:
            assert np.allclose(t, expm((eps-1j*e)*J), atol=1e-13, rtol=0)
        assert np.linalg.eigvalsh(g).min() > 1e-6
        v, n, _ = spaces(t)
        gains(v, 1, t, g, eps)
        inv = np.linalg.inv(t)
        gains(n, -1, inv, inv.conj().T @ g @ inv, eps)
        eig = np.linalg.eigvals(transfer(blocks, e)[0])
        dist = abs(abs(eig)-1)
        assert np.all((dist < 1e-10) | (dist > 1e-4))
        rank = int(sum(dist < 1e-10))
        k = spaces(transfer(blocks, e+1j*1e-9)[0])[2]
        assert sum(np.linalg.eigvalsh(k) > 1e-5) == rank
        counts[rank] += 1
    assert min(counts.values()) > 0
    print("Periodic rank counts", counts)
    print("ALL PASS")


if __name__ == "__main__":
    main()

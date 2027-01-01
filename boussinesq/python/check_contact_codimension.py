"""Corollary X.4.4(iii): contact of two maximal semidefinite subspaces has codimension three in every odd order.

X = first k columns of a Haar unitary of size k+1, Y fixed isometry, S = 1 - Y^* X.
A. |X a - Y a|^2 <= 2 Re <a, S a> for contractions, so ||S^-1|| > 1/r gives a contact within sqrt(2 r).
B. P{min_a |(X - Y) a| < h} is of order h^3, while P{||S^-1|| > 1/h} is of order h^2 (exponents by Monte Carlo).
C. Dimension count: null lines form a manifold of dimension 4k - 1, isotropic k-spaces carry 2(k - 1) of them.
"""
import numpy as np
from parallel import pmap


def sample(job):
    k, seed = job
    rng = np.random.default_rng(seed)
    n = 100000
    g = rng.normal(size=(n, k+1, k+1))+1j*rng.normal(size=(n, k+1, k+1))
    q, r = np.linalg.qr(g)
    d = np.einsum('nii->ni', r)
    x = (q*(d/abs(d))[:, None, :])[:, :, :k]
    contact = np.linalg.svd(x-np.eye(k+1, k), compute_uv=False)[:, -1]
    match = np.linalg.svd(np.eye(k)-x[:, :k], compute_uv=False)[:, -1]
    assert np.all(contact**2 <= 2*match+1e-12)
    return np.array([[(contact < h).mean(), (match < h).mean()] for h in (.1, .2, .4)])


if __name__ == '__main__':
    for k in (1, 2, 3):
        assert 4*k-1-4*(k-1) == 3
        p = pmap(sample, [(k, 100*k+j) for j in range(24)]).mean(axis=0)
        rate = np.log2(p[1:]/p[:-1])
        print(f'order {2*k+1}: P(contact), P(match) at h = .1, .2, .4:', p.round(6).tolist(), ' exponents',
              rate.round(2).tolist())
        assert np.all(abs(rate[0]-[3, 2]) < .2)
    print('PASS')

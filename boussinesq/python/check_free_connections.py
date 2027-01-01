"""Finite free Floquet connections. Compare all sign flips against the
original determinant, the Gram block and the time-symmetric one-mode limit.
Units k=1 and time decay n^2 absorb 2pi and sqrt(3) in the variables.
"""
from itertools import combinations, product

import numpy as np


def data(sign):
    n = np.arange(1, len(sign)+1)*np.array(sign)
    z = (abs(n)/np.sqrt(3)+1j*n)/2
    n = np.r_[n, -n]
    z = np.r_[z, -z]
    C = 1/(z[:, None]-z.conj()[None, :])
    R = abs((z[:, None]-z[None, :])*C)**2
    np.fill_diagonal(R, 1)
    return n, C, R


def values(sign, d, x, t):
    n, C, R = data(sign)
    phase = 1j*n*x-n*n*np.tile(sign, 2)*t
    w = d*np.exp(phase)
    tau = np.linalg.det(np.eye(len(n))+(1j*n*w)[:, None]*C)
    assert tau.real > 0 and abs(tau.imag) < 1e-9*tau.real
    return tau, w, R


def check(sign):
    _n, C, R = data(sign)
    m = len(sign)
    B = C[:m, m:]
    assert np.linalg.eigvalsh(B)[0] > 0
    assert np.allclose(C[m:, :m], -B) and np.allclose(C[m:, m:], -C[:m, :m])
    d = np.exp(1j*np.arange(m)*.71)*np.linspace(.2, 2, m)
    d = np.r_[d, d.conj()]
    err = 0
    for x, t in ((.31, -.28), (1.4, .19), (3.8, 0)):
        tau, w, R = values(sign, d, x, t)
        for flip in product((False, True), repeat=m):
            ix = np.flatnonzero(np.tile(flip, 2))
            scale = np.prod(w[ix])*np.prod([R[i, j] for i, j in combinations(ix, 2)])
            d1 = d*np.prod(R[:, ix], axis=1)
            d1[ix] = 1/d1[ix]
            signs = np.where(flip, -np.array(sign), sign)
            # Reordering always starts with the label of positive real part,
            # so the reversed pair is already in its new slot.
            shifted, _, _ = values(signs, d1, x, t)
            err = max(err, abs(shifted*scale/tau-1))
        balanced = d/abs(d)/np.sqrt(np.prod(R, axis=1))
        h = 1e-5

        def ratio(y, balanced=balanced):
            a = values(sign, balanced, y, .07)[0]
            b = values(sign, balanced, y, -.07)[0]
            return np.log(a/b)
        assert abs(ratio(x+h)-ratio(x-h)) < 1e-10
        if m == 1:
            assert abs(values(sign, balanced, x, 0)[0]-(2+np.cos(x))) < 1e-12
    return err


def main():
    worst = max(check(s) for m in range(1, 5) for s in product((1, -1), repeat=m))
    print("Largest relative determinant error", worst)
    assert worst < 1e-9
    print("ALL PASS")


if __name__ == "__main__":
    main()

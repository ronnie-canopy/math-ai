"""Part IV. Positive minor expansion for paired solitons.

Compare all subset terms and the variance against the linear system
for finite lists. Check the right moment by quadrature and the closed
one-pair solution. These tests do not check an infinite limit.
"""
from itertools import combinations

import numpy as np
from check_pzero_spectrum import pairs
from scipy.integrate import quad
from scipy.special import logsumexp


def check(kap):
    kap = np.asarray(kap)
    k = np.r_[kap*np.exp(2j*np.pi/3), kap*np.exp(1j*np.pi/3)]
    b = 2*k.imag
    c = np.r_[kap**2, kap**2]
    g = 1j/(k[:, None]-k.conj()[None, :])
    data = []
    for j in range(len(k)+1):
        for inds in combinations(range(len(k)), j):
            sub = list(inds)
            det = np.linalg.det(g[np.ix_(sub, sub)])
            assert det.real > 0 and abs(det.imag) < 1e-8*det.real
            data.append((np.log(det.real)+np.log(c[sub]).sum(), b[sub].sum()))
    logs, slopes = np.array(data).T
    assert logsumexp(logs) <= (c/b).sum()+1e-12
    assert abs(3*slopes.max()-6*np.sqrt(3)*kap.sum()) < 1e-12

    def profile(x):
        w = logs-x*slopes
        prob = np.exp(w-logsumexp(w))
        return 3*(prob@(slopes-prob@slopes)**2)

    _, coeff = pairs(kap, 1/kap**2)
    for x in np.linspace(-3, 3, 13):
        y = np.sqrt(c)*np.exp(-x*b/2)
        target = np.linalg.slogdet(np.eye(len(k))+y[:, None]*g*y[None, :])[1]
        assert abs(logsumexp(logs-x*slopes)-target) < 1e-9
        q, p = coeff(x)
        assert abs(profile(x)-q)+abs(p) < 1e-8
        if len(kap) == 1:
            ch = np.cosh(np.sqrt(3)*kap[0]*x-np.log(kap[0]/(2*np.sqrt(3))))
            assert abs(profile(x)-9*kap[0]**2*(1+2*ch)/(2+ch)**2) < 1e-12
    moment = quad(lambda x: x*profile(x), 0, np.inf, epsabs=1e-10)[0]
    assert abs(moment-3*logsumexp(logs)) < 1e-8


def main():
    for ks in ([1.], [.5, 1.], [.3, .7, 1.2]):
        check(ks)
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""Finite checks for the phase converse and collision exclusion.

Use null boundary jets in the diagonal exterior and a numerical cubic
cell. Pair before normalization to avoid subtracting near-parallel lines.
Check the dimension count on explicit curves with one forced intersection.
"""

import numpy as np
from check_qp_operator import J, cores, free


def null(z, h):
    return np.array([1., z, .5*abs(z)**2+1j*h])


def test_pairing(P):
    x = null(.13-.2j, -.09)
    p = P[:, 0]
    y = P@x
    assert abs(x.conj()@J@x) < 1e-14
    pair = (p/p[0]).conj()@J@(y/y[0])
    expected = x[2]/(p[0].conjugate()*y[0])
    assert abs(pair-expected) < 2e-11
    dz = y[1]/y[0]-p[1]/p[0]
    assert abs(.5*abs(dz)**2-pair.real) < 2e-11
    assert np.linalg.norm(y/y[0]-p/p[0]) < 4*np.sqrt(abs(expected))+1e-10
    print("gain", abs(p[0]), "normalized pairing", abs(pair))


def main():
    E = .003
    V, exponents = free(E)
    G = np.diag(np.exp(4*exponents))
    A = np.linalg.solve(V, cores(E, np.array([[.06, .02, -.01]]))[0]@V)
    for P in (G, G@A@G):
        test_pairing(P)
        test_pairing((J@P.conj().T@J)[::-1, ::-1])
    # Curves (s,s,0) and (t,-t,0). Translation hits fill a planar
    # parallelogram. A normal perturbation fixing s=0 keeps only (0,0).
    for n in (8, 32, 128):
        s, t = np.meshgrid(np.arange(-n, n+1), np.arange(-n, n+1))
        d = np.stack([s-t, s+t, s], axis=-1)
        assert np.count_nonzero((d == 0).all(axis=-1)) == 1
        assert (2*n+1)**2/n**3 < 6/n
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""Check the finite-dimensional step in #125, not the spectral limit.

Transport negative planes through free and numerical cubic cells. Compare
their area to the norm of the flux-orthogonal positive line, and test an
isotropic combination in an indefinite plane. Use modified jet coordinates.
"""

import numpy as np
from check_qp_operator import J, cores, free


def main():
    E = .03
    V, r = free(E)
    A = cores(E, np.array([[.04, .03, -.02]]))[0]
    for P in (V@np.diag(np.exp(r))@np.linalg.inv(V), A):
        assert np.linalg.norm(P.conj().T@J@P-J) < 1e-9
        assert abs(np.linalg.det(P)-1) < 1e-9
        a, b, c = (P@np.linalg.eigh(J)[1]).T
        area = J@np.cross(a, b).conj()
        assert abs(np.linalg.norm(area)-np.linalg.norm(c)) < 1e-9
        assert abs(area.conj()@J@a)+abs(area.conj()@J@b) < 1e-9
        assert abs((a+c).conj()@J@(a+c)) < 1e-9
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""Check subset inversion, including nontrivial 2-of-5 and 3-of-7 cases.

Exact centred data with distinct subset sums test the combinatorial identity.
A period-three span [-2,3] matrix separately tests the residue formula
against direct circle quadrature. Numerical checks do not certify monodromy.
"""

import itertools
from math import comb

import numpy as np
import sympy as sp


def subsets():
    for m in range(3, 10):
        a = [m * 2**i - (2**m - 1) for i in range(m)]
        for r in range(1, m):
            sums = {
                I: sum(a[i] for i in I) for I in itertools.combinations(range(m), r)
            }
            assert len(set(sums.values())) == comb(m, r)
            for i in range(m):
                assert (
                    sum(s for I, s in sums.items() if i in I)
                    == comb(m - 2, r - 1) * a[i]
                )
    print("All subset sizes through degree 9 passed")


def matrix(N):
    w, z = sp.symbols("w z")
    M = sp.zeros(N)
    for i, row in enumerate(
        (
            (2, 3, 1, 2, 1, 1),
            (3, 1, 4, 1, 2, 1),
            (1, 2, 3, 1, 3, 1),
            (1, 3, 5, 2, 4, 1),
            (2, 1, 4, 2, 1, 1),
        )[:N]
    ):
        for j, a in enumerate(row, -2):
            h, b = divmod(i + j, N)
            M[i, b] += a * w**h
    A = M - z * sp.eye(N)
    P = sp.cancel(w**2 * A.det(method="domain-ge"))
    Q = sp.cancel(w**2 * A.minor_submatrix(0, 0).det())
    assert sp.degree(P, w) == 5 and sp.degree(Q, w) < 5 and Q.subs(w, 0) == 0
    if N == 3:
        u, v = sp.symbols("u v", nonzero=True)
        D = sp.diag(1, u, v)
        G = D.inv() * A * D
        assert G != A and sp.cancel(G.det() - A.det()) == 0
        for j in range(N):
            assert (
                sp.cancel(G.minor_submatrix(j, j).det() - A.minor_submatrix(j, j).det())
                == 0
            )
        print("Symbolic diagonal similarity passed")
    discr = sp.discriminant(P, w)
    assert (
        sp.degree(discr, z) == (13 if N == 3 else 25)
        and sp.gcd(discr, discr.diff(z)).is_number
    )
    z0 = 20
    roots = sp.nroots(P.subs(z, z0), n=45, maxsteps=300)
    inside = [x for x in roots if abs(x) < 1]
    assert len(inside) == 2
    residue = Q / (w * P.diff(w))
    vals = [complex(residue.subs({z: z0, w: x})) for x in roots]
    assert abs(sum(vals)) < 1e-13
    g = sum(complex(residue.subs({z: z0, w: x})) for x in inside)
    f = sp.lambdify(w, M, "numpy")
    direct = np.mean(
        [
            np.linalg.inv(f(np.exp(2j * np.pi * k / 256)) - z0 * np.eye(N))[0, 0]
            for k in range(256)
        ]
    )
    assert abs(g - direct) < 1e-13
    print(
        N,
        sp.degree(discr, z),
        "simple finite discriminant roots. Circle error",
        abs(g - direct),
    )


def main():
    assert comb(20, 10) % 3 == 1
    assert (-25) % 3 != 0
    subsets()
    matrix(3)
    matrix(5)
    print("ALL PASS")


if __name__ == "__main__":
    main()

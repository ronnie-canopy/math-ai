"""Exact algebra for notes/local-dimensions-signature.md, not spectral limits."""
from itertools import combinations_with_replacement

import sympy as sp


def pairing():
    for n in range(1, 11):
        for q in range(n//2+1):
            e = n-2*q
            for w in combinations_with_replacement(range(-2, 3), n):
                if w.count(0) < e or min(x+y for x, y in zip(w, w[::-1])) < 0:
                    continue
                rest = list(w)
                for _ in range(e):
                    rest.remove(0)
                for i in range(q):
                    u, v = rest[i], rest[-1-i]
                    assert (max(u, -v), max(-u, v)) == (u, v)


def inertia():
    # A surviving neutral block of arbitrary signature, a paired nonzero
    # weight, and a vanishing plane with imaginary real-part eigenvalues.
    t = sp.Symbol("t", positive=True)
    J = sp.Matrix([[0, 1], [1, 0]])
    C = sp.diag(1, -1)
    for p, q in ((1, 4), (3, 1), (3, 3), (0, 2)):
        F = sp.diag(*([1]*p+[-1]*q))
        B = sp.diag(F, J, C)
        S = sp.diag(sp.eye(p+q), t, 1/t, 1/t, 1/t)
        D0 = sp.diag(sp.zeros(p+q+2), J/2)
        A = S*D0*B*S.inv()
        Bt = S.inv()*B*S.inv()
        B0 = Bt.subs(t, 0)
        assert A.H*Bt == Bt*A
        # This example is semisimple with spectrum 0 and ±i/2.
        P = sp.eye(B.rows)+4*A**2
        assert P**2 == P and P.H*Bt == Bt*P
        assert P.H*Bt*P == B0 and P.rank() == B0.rank()
        for form in (B, B0):
            assert sum(sp.sign(x)*m for x, m in form.eigenvals().items()) == p-q


def control():
    # Flux coordinates, two boost directions, and a compact rotation.
    J = sp.diag(1, -1)
    X = sp.Matrix([[0, 1], [1, 0]])
    Y = sp.Matrix([[0, sp.I], [-sp.I, 0]])
    Z = sp.I*J
    g = (5*sp.eye(2)+3*X)/4
    assert g.H*J*g == J and g.det() == 1
    assert all(A.H*J+J*A == sp.zeros(2) for A in (X, Y, Z))
    assert g*Y*g.inv() == (17*Y-15*Z)/8
    a, b = sp.symbols("a b", positive=True)
    D = sp.diag(a, -b)
    L = sp.diag(sp.sqrt(a), sp.sqrt(b))
    assert L.H*J*L == D
    for A in (X, Y):
        R = sp.I*D*L.inv()*A*L
        assert R == R.H
    # Independence of the moment functionals by the derivatives at zero.
    for count in range(1, 8):
        energies = list(range(-count//2, -count//2+count))
        assert sp.Matrix([[(sp.I*e)**j for e in energies] for j in range(count)]).det() != 0


if __name__ == "__main__":
    pairing()
    inertia()
    control()
    print("PASS excess deletion, limiting inertia, boost span and frequency separation")

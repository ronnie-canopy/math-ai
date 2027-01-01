"""Local dimensions and one-sided determinants. Finite algebra for notes/local-dimensions-flux.md."""
from itertools import combinations_with_replacement, product

import numpy as np
import sympy as sp


def exact():
    # A hyperbolic plane, two ends with independent signed weights.
    x, y = sp.symbols("x y", positive=True)
    B = sp.Matrix([[0, 1], [1, 0]])
    P, Q = sp.diag(x, 1/x), sp.diag(y, 1/y)
    assert (B*(P.inv()+Q.inv()).inv()*B-(P+Q).inv()).applyfunc(sp.cancel).is_zero_matrix
    assert sp.factor((P+Q).det()-(2+x/y+y/x)) == 0
    for u, v in product(range(-4, 5), repeat=2):
        if u+v >= 0:
            assert (max(u, -v), max(-u, v)) == (u, v)
    # Deleting a neutral entry and pairing the remaining slopes.
    for k in range(1, 5):
        for a in combinations_with_replacement(range(-3, 4), 2*k+1):
            if 0 not in a or any(x+y < 0 for x, y in zip(a, a[::-1])):
                continue
            b = list(a)
            b.remove(0)
            assert all(x+y >= 0 for x, y in zip(b, b[::-1]))
            assert sum(abs(x-y) for x, y in zip(b[:k], [-u for u in b[::-1]])) == sum(a)
    # Free multiple roots: the scaled monomial Gram is positive definite.
    for m in range(1, 10):
        A = sp.Matrix(m, m, lambda i, j: sp.Rational(1+(-1)**(i+j), i+j+1))
        assert all(A[:i, :i].det() > 0 for i in range(1, m+1))
        assert sum(sp.Rational(2*j+1, m) for j in range(m)) == m


def adj(x):
    return x.conj().T


def random_tests():
    rng = np.random.default_rng(243)
    for n in (3, 5, 7):
        for _ in range(70):
            def random_matrix(n=n):
                return rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
            U = np.linalg.qr(random_matrix())[0]
            B = U @ np.diag([(-1)**i for i in range(n)]) @ adj(U)
            inv = np.linalg.inv
            # No commutation assumed. Test the minimizing split in source coordinates.
            G = [np.eye(n)+adj(T)@T for T in (random_matrix(), random_matrix())]
            D = [B@A@B for A in G]
            S = inv(inv(D[0])+inv(D[1]))
            split = [inv(A)@S for A in D]
            assert np.linalg.norm(sum(split)-np.eye(n)) < 1e-10
            assert np.linalg.norm(sum(adj(z)@a@z for a, z in zip(D, split))-S) < 1e-10
            k = max(max(abs(np.linalg.eigvals(A@B))) for A in G)
            assert np.linalg.eigvalsh(k*k*inv(sum(G))-S).min() > -1e-9
            # Singular-value pairing for the compressed flux.
            X = random_matrix()
            w = np.linalg.eigvalsh(X@adj(X))
            assert max(w*w[::-1]) <= np.linalg.norm(adj(X)@B@X, 2)**2 + 1e-8


if __name__ == "__main__":
    exact()
    random_tests()
    print("PASS two half-lines, flux pairs, signed weights and free multiple roots")

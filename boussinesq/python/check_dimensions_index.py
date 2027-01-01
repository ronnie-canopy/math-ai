"""Exact linear algebra behind the forced dimension one, notes/local-dimensions-index.md."""
from itertools import product

import sympy as s


def projection():
    # B-positive and B-negative graphs with distinct slopes.
    B = s.diag(1, -1, -1)
    V = s.Matrix([[1, s.I/5, s.Rational(1, 4)], [s.I/3, 1, 0], [s.Rational(1, 5), 0, 1]])
    P = V*s.diag(1, 0, 0)*V.inv()
    Q = s.eye(3)-P
    G = (s.I*(P-Q)*B/2).applyfunc(s.simplify)
    D, K = (G+G.H)/2, (G-G.H)/(2*s.I)
    assert K.is_positive_definite
    assert 2*B*K*B == P.H*B*P-Q.H*B*Q
    assert D*B*K == -K*B*D
    assert (D*B)**2-(K*B)**2 == -s.eye(3)/4
    assert all(abs(v) <= s.Rational(1, 2) for v in (K*B).eigenvals())


def radical():
    # A nonzero real boundary term on a fast pair is essential.
    # Pair one survives, pair two disappears. The real term rotates the radical.
    t = s.Symbol("t", positive=True)
    J = s.Matrix([[0, 1], [1, 0]])
    B = s.diag(J, 1, -1)
    S = s.diag(t, 1/t, 1/t, 1/t)
    K = s.diag(1/(2*t**2), t**2/2, t**2, t**2)
    D = s.diag(s.zeros(2), s.sqrt(s.Rational(1, 4)-t**4)*J)
    D0 = s.diag(s.zeros(2), J/2)
    assert D*B*K == -K*B*D
    assert ((D*B)**2-(K*B)**2+s.eye(4)/4).applyfunc(s.simplify).is_zero_matrix
    B0 = (S.inv()*B*S.inv()).subs(t, 0)
    A = (S*D0*B*S.inv()).subs(t, 0)
    assert B0*A == A.H*B0
    W = s.Matrix.hstack(*B0.nullspace())
    assert A**2*W == -W/4
    assert A.trace() == 0
    assert len(B0.nullspace()) == 2


def grading():
    for n in range(1, 6):
        for w in product((-2, -1, 1, 2), repeat=n):
            if sorted(w) != list(w):
                continue
            B = s.zeros(n)
            for j in range(n):
                B[j, n-1-j] = 1
            if any(x+y > 0 for x, y in zip(w, w[::-1])):
                continue
            B0 = s.Matrix(n, n, lambda i, j, B=B, w=w: B[i, j] if w[i]+w[j] == 0 else 0)
            assert B0.rank() % 2 == 0
            assert len(B0.nullspace()) % 2 == n % 2


if __name__ == "__main__":
    projection()
    radical()
    grading()
    print("PASS projection, skew identity, nonzero boundary term and radical parity")

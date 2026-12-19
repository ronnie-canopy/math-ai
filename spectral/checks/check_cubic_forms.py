"""I.4.8. Exact small certificates in modified jets. No optimizer is needed.

Each row gives C, a, the upper triangle of A in row order, and whether
the two reflected inequalities rule out a zero. Verify both energy signs
and both half-line directions directly at all four coefficient corners.
"""

from itertools import product

import sympy as sp

I = sp.I
Q = sp.Rational
J = sp.diag(1, -1, 1)
CASES = (
    (Q(281, 200), Q(1, 100), (0, 11, 221 + 15*I, -221, 10, 0), False),
    (Q(31, 20), Q(13, 50), (-1, 3 + 2*I, 1 + 3*I, -2, 3 + I, -1), False),
    (Q(17, 10), Q(3, 10), (19, 30 + 14*I, 18 + 33*I, 4, 22 + 5*I, 7), True),
    (Q(2), Q(11, 20), (2, 6 + 2*I, 3 + 7*I, 3, 4 + 3*I, 3), True),
)


TABLE_BOUNDS = {
    Q(281, 200): (1, 6, 2),
    Q(31, 20): (Q(4, 5), Q(1, 5), Q(2, 5)),
    Q(17, 10): (4, 38, 44),
    Q(2): (5, 3, 2),
}


def minors(matrix):
    assert matrix.is_hermitian
    return [sp.expand(matrix[:i, :i].det()) for i in (1, 2, 3)]


def check(c, a, entries, zero_free):
    d, e, f, g, h, k = entries
    A = sp.Matrix([[d, e, f], [sp.conjugate(e), g, h], [sp.conjugate(f), sp.conjugate(h), k]])
    values = []
    for sign, direction, q, p in product((1, -1), repeat=4):
        # y=(u,u',u''+qu/2) after dilation to |energy|=c.
        b = -Q(q, 2)
        N = sp.Matrix([[0, 1, 0], [b, 0, 1], [-I*(sign*c+p), b, 0]]) - direction*a*sp.eye(3)
        F = A if sign == 1 else A.conjugate()
        if direction < 0:
            F = -J*F.conjugate()*J
        m = minors(F*N + N.H*F)
        assert min(m) > 0, (sign, direction, q, p, m)
        if sign == direction == 1:
            assert all(x > bound for x, bound in zip(m, TABLE_BOUNDS[c], strict=True))
            values.append(m)
    L = (A + J*A.conjugate()*J)[1:, 1:]/2
    if zero_free:
        assert L[0, 0] >= 0 and L[1, 1] >= 0 and L.det() >= 0
    print(f"C={c}, a={a}, minimum leading minors:", [min(col) for col in zip(*values, strict=True)])
    print("  restricted half-sum:", L, "determinant", L.det())


if __name__ == "__main__":
    # Directly differentiate the change of jet, including the q' term.
    q, dq, p, energy = sp.symbols("q dq p energy", real=True)
    T = sp.eye(3)
    T[2, 0] = q/2
    raw = sp.Matrix([[0, 1, 0], [0, 0, 1], [-I*(energy+p)-dq/2, -q, 0]])
    assert (T*raw + T.diff(q)*dq)*T.inv() == sp.Matrix(
        [[0, 1, 0], [-q/2, 0, 1], [-I*(energy+p), -q/2, 0]]
    )
    for row in CASES:
        check(*row)
    # The last row attains the original rate, the second the former 0.22.
    assert (Q(11, 20) / (sp.sqrt(3)/4))**3 > 2
    assert (Q(13, 50) / Q(11, 50))**3 > Q(31, 20)
    print("ALL PASS")

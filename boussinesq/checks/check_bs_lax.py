"""Bernatska–Skrypnyk, JMP 67 (2026), (32), (44)–(70), and Paper 0.

Exact cofactor and elimination identities. Differentiate the monic polynomial
at fixed z before moving its roots. Use (57) with the journal's negative
leading cubic. PASS means the discrepancies in notes/skrypnyk-reading.md
were reproduced, not that the printed signs in (69) and (70) pass.
"""

import sympy as s


def separation(matrix, y):
    """The two left sides of (45), in printed order, and their eliminant."""
    a, b, c = matrix[0, :]
    d, e, f = matrix[1, :]
    first = f*y + d*c - a*f
    second = c*y + b*f - e*c
    return first, second, s.expand(f*second - c*first)


def main():
    z, y, h = s.symbols("z y h")
    a, b, c, d, e, f, g, k = s.symbols("a b c d e f g k")
    generic = s.Matrix([[a, b, c], [d, e, f], [g, k, -a-e]])
    adj = (y*s.eye(3) - generic).adjugate()
    first, second, poly = separation(generic, y)
    assert s.expand(first - adj[1, 2]) == s.expand(second - adj[0, 2]) == 0
    last = s.eye(3)[:, 2]
    krylov = s.Matrix.hstack(last, generic*last, generic**2*last)
    assert s.expand(poly + krylov.det()) == 0
    print("Journal (45) = (adj_23, adj_13), eliminant = -Delta*")

    # On c*f != 0 solve (45) for b,d. Only the last column of each
    # generator matters at a zero of the last adjugate column.
    at_root = {b: c*(e-y)/f, d: f*(a-y)/c}
    assert s.cancel((y*s.eye(3) - generic).det().subs(at_root)) == 0
    fy = adj.trace()
    for col, expected in [([0, 1, 0], c*fy), ([1, 0, h], -f*fy)]:
        generator = s.Matrix(3, 3, s.symbols("m0:9"))
        generator[:, 2] = s.Matrix(col)
        tangent = generator*generic - generic*generator
        step = s.Symbol("step")
        derivative = separation(generic + step*tangent, y)[2].coeff(step, 1)
        assert s.cancel((derivative - expected).subs(at_root)) == 0
    print("Generic root: B_x = c F_y and B_t = -f F_y")

    # N = 1. Initial data in (32) and the two gradients below (44).
    j = s.Matrix([[2, z, 1], [z, -2, z], [z**2+1, 1-2*z, 0]])
    u = s.Matrix([[0, 1, 0], [0, 0, 1], [z, -3, 0]])
    v = s.Matrix([[2, 0, 1], [z, -1, 0], [0, z, -1]])
    jx, jt = [(m*j - j*m).expand() for m in (u, v)]
    first, second, poly = separation(j, y)
    assert poly == z**3 + 3*z
    char = (y*s.eye(3) - j).det().expand()
    disc = s.discriminant(char, y)
    assert s.degree(disc, z) == 8 and s.gcd(disc, disc.diff(z)) == 1
    assert s.gcd(poly, disc) == s.gcd(poly, poly.diff(z)) == 1
    roots = [0, s.sqrt(-3), -s.sqrt(-3)]
    speeds = []
    evaluation = []
    for r in roots:
        w = -r**2 - 2
        point = {z: r, y: w}
        assert all(expr.subs(point).expand() == 0 for expr in (poly, first, second, char))
        fy = char.diff(y).subs(point).expand()
        dz = poly.diff(z).subs(z, r)
        # Differentiate entries of (45) independently of the root equations (69).
        dx, dt = [s.expand(-separation(j + h*m, y)[2].coeff(h, 1).subs(z, r)/dz)
                  for m in (jx, jt)]
        assert dx == s.expand(-fy/dz) and dt == s.expand(r*fy/dz)
        if r == 0:
            assert dx == -s.Rational(7, 3)
        evaluation.append([w, r, 1])
        speeds.append(s.Matrix([w, r, 1]) * s.Matrix([[dx, dt]]) / (-fy))
    assert s.Matrix(evaluation).det() != 0  # (57) has full rank at the divisor
    abel = sum(speeds, s.zeros(3, 2)).applyfunc(s.simplify)
    assert abel == s.Matrix([[-1, 0], [0, -1], [0, 0]])
    print("N = 1, roots simple and unramified. Abel velocities from (44), (57):", abel)

    # At this point (37d) gives beta_3;1,xx = beta_2;1,x - beta_1;1,x.
    w_t = 3*jt[0, 2]
    w_xx = 3*(jx[1, 2] - jx[0, 1])
    v_x = 3*jx[1, 2] - w_xx/2
    assert w_t == 2*v_x == 3 and w_xx == 9
    # With the positive arguments of (70), wp1111 = -w_xx/3.
    # Mixed derivatives give (wp12)_x = (wp11)_t = -w_t/3.
    printed_v_x = -2*w_xx/3 + w_t/2
    assert w_t - 2*printed_v_x == 12
    print("At the initial point, w_t - 2 v_x = 0 from (42), 12 using (70)")
    print("ALL PASS")


if __name__ == "__main__":
    main()

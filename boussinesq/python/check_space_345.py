"""Paper 0 frontier: exact fixed-divisor test on a smooth (3,4,5) curve.

Compare multiplication in a pole-adapted frame with interpolation and with
Matsutani-Komeda Definition 19 and Theorem 20, JGSP 30, pp. 86-87.
Also check the singular operator and limiting divisor velocity.
This tests no numerical sigma values and makes no choice of sigma gauge.
"""

import sympy as sp

z = sp.Symbol("z")


def check(points):
    (a, u, v), (b, r, s) = points
    # A=z and B monic quadratic. Fit B from the two unramified fibres.
    B = sp.expand(z**2 + sp.interpolate([(i, sp.Rational(j**3, i**2)-i**2)
                                          for i, j, _ in points], z))
    assert sp.discriminant(B, z) and B.subs(z, 0)
    for i, j, k in points:
        assert i*j*k and j*j == i*k and j*k == i*B.subs(z, i)
    # Multiplication on the column (1,y,w), y^2=zw, yw=zB, w^2=By.
    Y = sp.Matrix([[0, 1, 0], [0, 0, z], [z*B, 0, 0]])
    W = sp.Matrix([[0, 0, 1], [z*B, 0, 0], [0, B, 0]])
    assert (Y**2-z*W).applyfunc(sp.expand).is_zero_matrix
    assert (Y*W-z*B*sp.eye(3)).applyfunc(sp.expand).is_zero_matrix
    # Each numerator is 3*j*k times the fibre idempotent at (i,j,k).
    rows = []
    for i, j, k in points:
        row = sp.Matrix([[j*k, k, j]])
        assert row*Y.subs(z, i) == j*row and row*W.subs(z, i) == k*row
        rows.append(row/(z-i))
    C = sp.Matrix.vstack(sp.Matrix([[1, 0, 0]]), *rows)
    block = C[1:, 1:].subs(z, 0)  # coefficients of y,w after clearing poles
    block = sp.diag(-a, -b)*block
    C = sp.diag(1, block.inv())*C
    assert sp.cancel(C.det()*(z-a)*(z-b)) == 1
    J, K = [(C*T*C.inv()).applyfunc(sp.cancel) for T in (Y, W)]
    assert all(f.is_polynomial(z) for f in [*J, *K])
    assert (J**2-z*K).applyfunc(sp.expand).is_zero_matrix
    # Independently interpolate (z+d)y-cw. Compare both printed formulas.
    det = u*s-r*v
    c = sp.Rational(u*r*(b-a), det)
    d = sp.Rational(v*b*r-s*a*u, det)
    assert J[0, 2] == -c and K[0, 2] == z+d
    assert all((i+d)*j-c*k == 0 for i, j, k in points)
    residuals = [(i-c)*j+d*k for i, j, k in points]
    print(B, "corners", -c, z+d, "Theorem 20 combined residuals", residuals)
    return residuals


def cusp():
    # Rueda-Zurro (47)-(48), with t=-tau and z=lambda-1.
    x, t = sp.symbols("x t", nonzero=True)
    u = sp.Matrix([[0, 1, 0], [0, 0, 1], [z-12/x**3, 6/x**2, 0]])
    rows = [sp.Matrix([[1, 0, 0]])]
    for _ in range(5):
        rows.append(rows[-1].diff(x)+rows[-1]*u)

    def matrix(row):
        nxt = row.diff(x)+row*u
        return sp.Matrix.vstack(row, nxt, nxt.diff(x)+nxt*u).applyfunc(sp.cancel)

    j = matrix(rows[4]-8*rows[2]/x**2+24*rows[1]/x**3-24*rows[0]/x**4)
    k = matrix(rows[5]-10*rows[3]/x**2+40*rows[2]/x**3-80*rows[1]/x**4+80*rows[0]/x**5)
    assert (j**2-z*k).applyfunc(sp.cancel).is_zero_matrix
    assert (j*k-z**3*sp.eye(3)).applyfunc(sp.cancel).is_zero_matrix
    assert j[0, 2] == -2/x**2 and sp.cancel(k[0, 2]-z-4/x**3) == 0
    # Independent fundamental solution columns, with exponential divided out.
    a = 1-2/(t*x)+2/(t*x)**2
    # The moving frame limits to the logarithmic derivative on the cusp.
    roots = [(1+sp.I)/x, (1-sp.I)/x]
    weights = sp.Matrix([[q**5, q**4] for q in roots]).inv()[0, :]
    frame = 0
    for weight, q in zip(weights, roots, strict=True):
        frame += weight*(q**9+q**5*t**4+q**4*t**5)/(t**3-q**3)
        assert sp.simplify(3*weight*q**9+(q**3).diff(x)) == 0
    assert sp.cancel(frame-t-a.diff(x)/a) == 0
    b = a.diff(x)+t*a
    v = sp.Matrix([a, b, b.diff(x)+t*b])
    for mat, rhs in [(u, v.diff(x)+t*v), (j, t**4*v), (k, t**5*v)]:
        assert (mat.subs(z, t**3)*v-rhs).applyfunc(sp.cancel).is_zero_matrix
    # Evaluate the projector with a left inverse row via a Vandermonde basis.
    coeff = sp.zeros(3)
    for i, entry in enumerate(v):
        for (power,), val in sp.Poly(sp.expand(entry*t**3), t).terms():
            coeff[i, power % 3] += val*z**(power//3-1)
    inverse = sp.Matrix([[1, 1/t, 1/t**2]])*coeff.inv().subs(z, t**3)/3
    omega = sp.factor(3*t**2*a*inverse[2])
    assert sp.cancel(omega-(1-2/(t*x)**2+4/(t*x)**3)) == 0
    print("cusp differential / dt", omega)


def main():
    cusp()
    assert check([(1, 2, 4), (2, 6, 18)]) == [4, 24]
    assert any(check([(1, 2, 4), (3, 15, 75)]))
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""Trace recovery, Paper 0, Section 9. Exact tests in Dickson-Gesztesy-Unterkofler notation.

Compare the actual jet determinant and cofactor with the two leading
coefficients and divisor sum. Check a rational 1999 example, three smooth
stationary spectral curves (two with coincident projections), and the
unscaled eigenvalue of Brezhnev's bundle by reduction modulo the divisor.
The constant term in the interpolation polynomial matters for this last
test, even though it cancels from recovery. No numerical root matching.
"""
import sympy as sp
from jetlib import dx, jet, jet_matrix, y, z

u, q = jet('u', 0), jet('q', 0)
v = q+dx(u)/2
c, d, h = sp.symbols('c d h')


def matrix(f, g):
    return jet_matrix([dx(f, 2)/6+2*u*f/3-dx(g), g-dx(f)/2, f], [v, u, 0])


def data(j):
    # Delta is det(rows e1, e1 J, e1 J^2). Use the cofactor, not alpha.
    a, b = j[0, 1], j[0, 2]
    delta = sp.expand(a*a*j[1, 2]+a*b*(j[2, 2]-j[1, 1])-b*b*j[2, 1])
    row = sp.expand((y*sp.eye(3)-j).minor_submatrix(2, 0).det())
    return delta, row


def leading():
    # Lower terms are arbitrary polynomials with nonconstant coefficients.
    for n in (1, 2, 3):
        ff = sum(jet('a'+str(i), 0)*z**i for i in range(n-1))
        gg = sum(jet('b'+str(i), 0)*z**i for i in range(n-1))
        for eps in (1, 2):
            if eps == 1:
                f = (u/3+c)*z**(n-1)+ff
                g = z**n+(q/3+d)*z**(n-1)+gg
            else:
                f = z**n+((2*q+h*u)/3+c)*z**(n-1)+ff
                g = h*z**n+jet('e', 0)*z**(n-1)+gg
            det, row = data(matrix(f, g))
            genus = 3*n+eps-1
            sign = 1 if eps == 1 else -1
            assert det.coeff(z, genus) == sign and sp.degree(det, z) == genus
            s = -sign*det.coeff(z, genus-1)
            if eps == 1:
                a = row.coeff(y).coeff(z, n-1)
                b = row.coeff(z, 2*n-1)
                recovered = 6*b+3*s-3*d
                assert sp.expand(3*(a-c)-u) == 0
            else:
                a = row.coeff(z, 2*n)
                b = row.coeff(y).coeff(z, n-1)
                recovered = 6*(b-h*a)+3*s+3*h**3+3*c
                assert sp.expand(3*(a-h*h)-u) == 0
            assert sp.expand(recovered-v) == 0, (n, eps, recovered)
    print('symbolic leading data: m=4,5,7,8,10,11')


def stationary():
    j = matrix(u/3+c, z+q/3+d)
    companion = sp.Matrix([[0, 1, 0], [0, 0, 1], [z-v, -u, 0]])
    # The stationary equations must have analytic normal form with freely
    # prescribed initial derivatives up to orders four and two respectively.
    eq = (j.applyfunc(dx)-companion*j+j*companion).applyfunc(sp.expand)
    sol = sp.solve([eq[2, 1], eq[2, 0]], [dx(q, 3), dx(u, 5)], dict=True)[0]
    assert not any(term.has(z) for term in sol.values())
    assert eq.subs(sol).applyfunc(sp.expand).is_zero_matrix
    assert all(sp.denom(sp.together(term)).is_number for term in sol.values())
    return j.subs(sol).applyfunc(sp.expand)


def rational(j):
    # DGU, Example 8.3(ii), x=1. The rational curve y^3=z^4 is singular.
    x = sp.Symbol('x')
    subs = {jet('u', k): sp.diff(-15/x**2, x, k).subs(x, 1) for k in range(5)}
    subs.update({jet('q', k): 0 for k in range(3)})
    mat = j.subs(subs).subs({c: 0, d: 0})
    det, row = data(mat)
    assert det == z**3-5*z**2-200*z-1000
    assert row == z**2-5*y-100
    assert sp.expand(mat.charpoly(y).as_expr()) == y**3-z**4
    assert 3*(-det.coeff(z, 2))+6*row.coeff(z) == 15


def example(j, position):
    # Each set of initial jets supplies a local stationary solution.
    operator = {c: 0, d: 2, u: position, dx(u): 3, dx(u, 2): -1,
                dx(u, 3): 4, dx(u, 4): 1, q: 2, dx(q): -2, dx(q, 2): 1}
    mat = j.subs(operator)
    det, row = data(mat)
    curve = mat.charpoly(y).as_expr().expand()
    disc = sp.Poly(sp.discriminant(curve, y), z)
    assert disc.degree() == 8 and disc.is_sqf
    assert sp.gcd(disc.as_expr(), det) == 1
    assert sp.expand(6*row.coeff(z)-3*det.coeff(z, 2)-6) == v.subs(operator)
    if not position:
        assert sp.degree(sp.gcd(det, det.diff(z)), z) == 1
        assert row.coeff(y) == 0 and sp.rem(det, row, z) == 0
        # Verify two independent fibre points at the double projection:
        # the invariant plane with first coordinate zero has simple spectrum.
        root = sp.solve(sp.gcd(det, det.diff(z)), z)[0]
        at_root = mat.subs(z, root)
        assert at_root[0, 1:] == sp.zeros(1, 2)
        assert sp.discriminant(at_root[1:, 1:].charpoly(y).as_expr(), y) != 0
        print('smooth collision', sp.factor(det), row)
        return
    assert sp.Poly(det, z).is_sqf
    # Brezhnev's eigenvalue is 3y. Obtain it from the common eigenvector,
    # independently of the cofactor expression and the trace relation.
    scaled = 3*mat
    w = sp.Matrix([0, 1, -scaled[0, 1]/scaled[0, 2]])
    mu = sp.expand((scaled*w)[1])
    assert all(sp.rem(r, det, z) == 0 for r in (scaled-mu*sp.eye(3))*w)
    assert sp.rem(curve.subs(y, mu/3), det, z) == 0
    assert sp.expand(row.subs(y, mu/3)) == 0
    a, b = mu.coeff(z, 2), mu.coeff(z, 1)
    assert 6*b/a-3*det.coeff(z, 2)-6 == v.subs(operator)
    assert a == -sp.Rational(9, position)
    # Determine the constant term from P psi = mu psi differentiated
    # before setting psi=0. Compare with the sign-restored 2002 expression.
    t = v+3*d
    direct = -(u*dx(u, 2)+u**3+3*(3*z+t)*(3*z+t-dx(u)))/(3*u)
    printed = direct + 2*t*dx(u)/u
    assert sp.expand(direct.subs(operator)-mu) == 0
    assert sp.expand(printed.subs(operator)-mu) == sp.Rational(57, 2)
    assert mu == -sp.Rational(9, 2)*z**2-24*z-sp.Rational(255, 8)
    print('smooth simple', det, mu, 'v', v.subs(operator))


def same_row(j):
    # Identical smooth trigonal curve, identical normalized first row.
    # Reverse u' to change v, or q0' to change the spatial derivatives
    # while leaving both the inversion polynomial and the sum fixed.
    curve = y**3-y-z**4+z
    assert sp.Poly(sp.discriminant(curve, y), z).is_sqf
    delta, first = data(j)
    for sign, slope in ((-1, 1), (1, 1), (-1, -1)):
        jets = {c: 0, d: 0, u: 0, dx(u): 3*sign, dx(u, 2): 0,
                dx(u, 3): 0, dx(u, 4): 0, q: -sp.Rational(3, 2), dx(q): 3*slope, dx(q, 2): 0}
        mat = j.subs(jets)
        det, row = data(mat)
        assert mat.charpoly(y).as_expr().expand() == curve
        assert row == z**2-z
        assert det == sp.expand(z*(z-1)*(z-(sign+1)//2))
        points = set()
        for x in (0, 1):
            for eigen in (-1, 0, 1):
                basis = (mat.subs(z, x)-eigen*sp.eye(3)).nullspace()
                assert len(basis) == 1
                if basis[0][0] == 0:
                    points.add((x, eigen))
        assert points == {(0, slope), (1, slope), ((sign+1)//2, 0)}
        total = sum(x for x, _ in points)
        assert total == (3+sign)//2
        if sign == -1:
            assert sp.expand(dx(first).subs(jets)) == slope*(2*z-1)-y
            assert -dx(delta.coeff(z, 2)).subs(jets) == -3*slope
        assert v.subs(jets) == -6+3*total == (-3 if sign == -1 else 0)


def main():
    leading()
    j = stationary()
    rational(j)
    same_row(j)
    example(j, 2)
    example(j, 0)
    print('ALL PASS: rational DGU, three smooth quartics, six symbolic orders')


if __name__ == '__main__':
    main()

"""#373. Local simple branch points of the three resonant modes at two scales.

Exact leading determinants with arbitrary O(epsilon^2) matrix correction.
The proof in notes/review-373.md controls the complement and global count.
"""
import sympy as sp


def leading_det(k, energy, eps, t, order):
    a = sp.diag(*[(k+j)**3-(k+j)-energy for j in (-1, 0, 1)])
    for i in (0, 1):
        a[i, i+1] = a[i+1, i] = -eps*(k+i-sp.Rational(1, 2))/2
    a += eps**2*sp.Matrix(3, 3, sp.symbols("r:9"))
    pol = sp.Poly(a.det(), t)
    assert min(pol.monoms()) == (order,)
    return sp.factor(pol.nth(order))


def closure():
    # At mode separation n the third root is -2 i b.
    n, b, j, z = sp.symbols('n b j z')
    p = -n/2+sp.I*b

    def poly(u):
        return u**3-u

    en = 2*sp.I*b*(n**2-1)/3
    assert sp.expand(poly(p+j)-en-j*(j-n)*(p+j+2*sp.I*b)).subs(
        b**3, b*(n**2-4)/12).subs(b**2, (n**2-4)/12).expand() == 0
    # Scaled diagonal equations in the shifts X,Y and off-diagonal in h_n.
    deriv = sp.diff(poly(z), z)
    jac = sp.Matrix([[deriv.subs(z, p)/n**2, -1, 0],
                     [deriv.subs(z, p+n)/n**2, -1, 0],
                     [0, 0, -sp.I*b/n]])
    assert sp.simplify(jac.det()-6*b**2/n**2) == 0
    print('closure Jacobian determinant:', jac.det())


def main():
    closure()
    t, x, y = sp.symbols('t x y')
    # E = eps y, k = eps x
    inner = leading_det(t*x, t*y, t, t, 3)
    q = (y-2*x)*(y+x)-sp.Rational(1, 8)
    assert sp.expand(inner-(2*x-y)*q) == 0
    assert sp.expand(sp.discriminant(q, x)) == 9*y**2-1
    assert sp.resultant(2*x-y, q, x) == -sp.Rational(1, 2)
    # E = 2 t^2 y, k = t^2 y + t^4 x, eps = t^3
    outer = leading_det(t**2*y+t**4*x, 2*t**2*y, t**3, t, 10)
    assert sp.expand(outer+3*y*(4*x**2-9*y**4)+x/4) == 0
    d = sp.expand(sp.discriminant(outer, x))
    assert d == (20736*y**6+1)/16
    assert sp.gcd(d, d.diff(y)) == 1 and d.subs(y, 0) != 0
    print('inner:', inner, 'outer:', outer)
    print('PASS: two inner and six outer simple discriminant roots')


if __name__ == '__main__':
    main()

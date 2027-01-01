"""Paper 0, 4.3-5 and 5.1. Exact local matrix and reconstruction tests.

The eigenline frames must stay nonzero at a branch point. Inverse
Wronskian rows may have poles there. Orders of the norms below count
each upstairs zero once. The matrices test local algebra, not existence
of commuting differential operators for arbitrary matrix data.
"""

import sympy as sp

x, y, z = sp.symbols("x y z")


def krylov(j):
    p = j.rows
    powers = [j**k for k in range(p)]
    left = sp.Matrix.vstack(*(a[:1, :] for a in powers))
    right = sp.Matrix.hstack(*(a[:, -1:] for a in powers))
    phi = (y*sp.eye(p)-j).adjugate()[0, -1]
    curve = j.charpoly(y).as_expr()
    assert sp.expand(sp.resultant(curve, phi, y)
                     - (-1)**(p*(p-1)//2)*left.det()*right.det()) == 0
    return left.det(), right.det(), phi


def divisors():
    for p in range(2, 7):
        # Reverse the basis of the companion of y^p-z.
        j = sp.zeros(p)
        j[0, -1] = z
        for k in range(1, p):
            j[k, k-1] = 1
        w = sp.Matrix([y**k for k in reversed(range(p))])
        v = sp.Matrix([[y**k for k in range(p)]])
        m = j.subs(z, y**p)
        assert m*w == y*w and v*m == y*v
        a, b, phi = krylov(j)
        assert sp.expand(phi.subs(z, y**p)-w[0]*v[-1]) == 0
        assert sp.expand(a**2-z**(2*p-2)) == sp.expand(b**2-z**(2*p-2)) == 0
    # Three simple sheets above zero, two distinct zeros in one fibre.
    c = sp.Matrix([[0, 1, 0], [0, 0, 1], [z, 1, 0]])
    s = sp.Matrix([[-1, 0, 1], [0, 1, 0], [0, 0, 1]])
    a, _, _ = krylov(s*c*s.inv())
    assert sp.expand(a**2-z**4) == 0
    assert (s*sp.Matrix([1, y, y**2]))[0] == y**2-1
    # A node with phi a unit and one with a two-dimensional eigenspace.
    assert krylov(sp.Matrix([[0, 1], [z**2*(1+z), 0]])) == (1, -1, 1)
    assert krylov(sp.Matrix([[0, z], [z*(1+z), 0]])) == (z, -z, z)
    print("Krylov orders, norms and two node types exact")


def nonlinear():
    def d(u, k=1):
        return sp.diff(u, x, k)
    for a, b, q in ((x, 1-x, 0), (1, 1+x**2/2, 0), (x, -x, 0),
                    (sp.exp(x), sp.exp(x), sp.exp(-2*x)-1)):
        for u in (a, b):
            assert sp.simplify(d(u, 3)+q*d(u)+d(q)*u/2) == 0
        f, h = a*b, (d(a)*b-a*d(b))/2
        assert sp.simplify(d(a, 2)*b-d(a)*d(b)+a*d(b, 2)+q*f-1) == 0
        assert sp.simplify(h**2+q*f**2/3+f*d(f, 2)/3-d(f)**2/4-f/3) == 0
        val = (-d(f, 4)*f/6+d(f, 3)*d(f)/6-d(f, 2)**2/12-5*q*d(f, 2)*f/6
               - 5*d(q)*d(f)*f/12+5*q*d(f)**2/12-(d(q, 2)/2+q**2)*f**2/3
               + 2*d(h, 2)*h-d(h)**2+q*h**2)
        assert sp.simplify(val+sp.Rational(1, 3)) == 0
    # q1=3, q0=0, z=1. The scalar constraints hold, but the proposed
    # projector has full rank: J=(2I+U^2)/3 in constant jets.
    f = sp.Rational(1, 3)
    assert f**2 == f/3 and -3*f**2 == -sp.Rational(1, 3)
    u = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, -3, 0]])
    assert (sp.eye(3)+u**2/3).rank() == 3
    print("four normalized pairs and the spurious constant solution exact")


def main():
    divisors()
    nonlinear()
    print("ALL PASS")


if __name__ == "__main__":
    main()

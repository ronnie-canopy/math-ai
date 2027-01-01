"""X.4.1. Exact checks for single-energy variations and the three real cap coordinates."""
import sympy as sp


def variations():
    # Derivatives at x=0 of the two conjugated inputs, arbitrary smooth background.
    t = sp.Symbol('t', real=True)
    a, b = (sum(c*t**j for j, c in enumerate(sp.symbols(name+'0:4', real=True)))
            for name in ['a', 'b'])
    x = sp.Matrix([[0, 0, 0], [1, 0, 0], [0, 1, 0]])
    y = sp.I*sp.eye(3)[:, 2]*sp.eye(3)[0, :]
    h = x.T+a*x+b*y
    form = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    cols = []
    for v, n in [(x, 3), (y, 5)]:
        for _ in range(n):
            assert (v.H*form+form*v).expand() == sp.zeros(3)
            assert v.trace() == 0
            cols.append(v.subs(t, 0).reshape(9, 1))
            v = (v.diff(t)+v*h-h*v).expand()
    det = sp.Matrix.hstack(*cols)[:8, :].det(method='domain-ge')
    assert det.is_number and det != 0
    return det


def cap():
    # Rotations of the output at the common null line e_1.
    a, b, c = sp.symbols('a b c', real=True)
    generator = sp.Matrix([[sp.I*a, -b+sp.I*c], [b+sp.I*c, -sp.I*a]])
    assert generator.H == -generator and generator.trace() == 0
    tangent = generator[:, 0]
    coords = sp.Matrix([sp.im(tangent[0]), sp.re(tangent[1]), sp.im(tangent[1])])
    assert coords.jacobian([a, b, c]) == sp.eye(3)
    # The Haar sphere projects to the uniform unit disk in the first coordinate.
    # In polar coordinates about 1 the angular width at radius r is 2 acos(r/2).
    r, t = sp.symbols('r t', positive=True)
    area = sp.integrate(2*r*sp.acos(r/2), (r, 0, t))
    assert sp.limit(area/t**2, t, 0, dir='+') == sp.pi/2
    assert sp.simplify(area.subs(t, 2)) == sp.pi


if __name__ == '__main__':
    determinant = variations()
    cap()
    print('ALL PASS transfer minor', determinant, 'tangent rank 3, cap probability asymptotic t^2/2')

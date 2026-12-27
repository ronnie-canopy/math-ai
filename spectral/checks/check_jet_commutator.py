"""Exact local identities for the jet commutator in notes/jet-commutator.md.

Test the two arbitrary-order cancellations on dense integer matrices and
defective Jordan blocks. Use independent data for J_z. Right substitution
matters even though scalar coefficients commute with the matrix.
Check the spectral differentiation formula on free curves, including
a regular vertical tangent and singular cusps.
"""

from random import Random

import sympy as sp


def check(j, d, e):
    y = sp.Symbol("y")
    n = j.rows
    pencil = y * sp.eye(n) - j
    adj = pencil.adjugate(method="berkowitz")
    fy = sp.diff(j.charpoly(y).as_expr(), y)
    fz = -sp.trace(adj * d)
    b = adj.diff(y)

    def right(mat):
        polys = [sp.Poly(v, y) for v in mat]
        out = sp.zeros(n)
        for k in reversed(range(n + 1)):
            out = out * j + sp.Matrix(n, n, [p.nth(k) for p in polys])
        return out

    a = sp.trace(adj * e)
    r = right(b * d)
    speed = right(fy * sp.eye(n))
    assert right(a * sp.eye(n) + b * (e*j - j*e)) == e * speed
    assert j*r - r*j + d*speed == -right(fz * sp.eye(n))
    return r != right(d * b)


def pole():
    # Logarithmic second derivative at an orbit zero, including tangency.
    t = sp.Symbol("t")
    for order in (1, 2, 5):
        f = t**order * (2 + 3*t + t**2)
        assert sp.limit(t**2 * sp.diff(f.diff(t)/f, t), t, 0) == -order


def spectral_derivative():
    # H = D^n, Q = D^m, D = -i d/dx, F = y^n - z^m.
    # M in momentum space is -k^((m-1)(n-1)) d/dk.
    k, z, y = sp.symbols("k z y", real=True)
    for n, m in ((3, 1), (3, 2), (5, 3), (7, 4)):
        curve = y**n - z**m
        branch = {z: k**n, y: k**m}
        speed = k**((n-1)*(m-1))
        test = z**2 + 3*z*y - y
        density = (1+k)**2 * sp.exp(-k**2)
        for _ in range(3):
            tangent = sp.diff(curve, y)*sp.diff(test, z) - sp.diff(curve, z)*sp.diff(test, y)
            assert sp.expand(tangent.subs(branch) - speed*sp.diff(test.subs(branch), k)) == 0
            test = sp.expand(tangent)
        # Integration by parts in the momentum coordinate, with formal adjoint.
        f = test.subs(branch)
        assert sp.expand(speed*sp.diff(f, k)*density + f*sp.diff(speed*density, k)
                         - sp.diff(speed*f*density, k)) == 0


def main():
    spectral_derivative()
    pole()
    rng = Random(149)
    for n in range(2, 7):
        e = sp.zeros(n)
        e[n-1, 0] = 1
        d = sp.Matrix(n, n, lambda i, k: rng.randint(-4, 4))
        j = sp.Matrix(n, n, lambda i, k: rng.randint(-4, 4))
        differs = check(j, d, e)
        if n >= 3:
            assert differs
        check(sp.Matrix.jordan_block(n, 2), d, e)
        check(2 * sp.eye(n), d, e)
    print("ALL PASS")


if __name__ == "__main__":
    main()

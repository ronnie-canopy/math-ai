"""Part V.2.9: ordinary jets, reflection and the last matrix entry.

Check the curve perturbation on an exact stationary elliptic jet, then
recover q and p derivatives for the two perturbed curves from divisor
ODEs with no formula for the potential. Check the triangular coefficient
recurrence separately. Use a turning point, not an arbitrary translate.
"""
import sympy as sp
from check_commuting import EX1, eta, exact_part, g2, g3, lam, red, w, wp
from check_divisor_slopes import roots
from check_many_fibres import derivatives, small, x
from flint import acb, ctx


def recurrence():
    a, b = [-sp.Rational(1, 3), sp.Rational(1, 6)], [sp.S.Zero, -sp.Rational(1, 3)]
    for row in (a, b):
        for _ in range(48):
            row.append(-row[-1]-row[-2]/3)
        assert all(row[j+6] == -row[j]/27 for j in range(44))
    for n in range(1, 49):
        assert a[n-1]*b[n] != a[n]*b[n-1]
        if n % 6 == 0:
            assert a[n] != 0
        if n % 6 == 4:
            assert a[n-1]+2*a[n] != 0
    print("48 independent coefficient pairs, six-step recurrence")


def turning_point():
    jet, f = exact_part(EX1)
    data = {g2: sp.Rational(124, 25), g3: sp.Rational(24, 25), w: -1, wp: 0}
    assert (4*w**3-g2*w-g3).subs(data) == 0
    mat = jet.applyfunc(red).subs(data)
    assert mat == sp.diag(1, -1, 1)*mat.conjugate()*sp.diag(1, -1, 1)
    t = sp.Symbol("t", real=True)
    e = sp.Matrix([[0, 0, 0], [1, 0, 0], [0, -1, 0]])
    j = mat+t*e
    b = sp.Matrix([[24, 0, 1], [0, -1, 0], [1, 0, 0]])
    assert (j.conjugate().T*b-b*j).applyfunc(sp.expand) == sp.zeros(3)
    curve = (eta*sp.eye(3)-j).det().expand()
    assert (curve-f.subs(data)-t**2*lam).expand() == 0
    adj = (eta*sp.eye(3)-j).adjugate()
    n = adj[0, 2].expand()
    assert not n.has(t) and n.coeff(eta) == lam
    assert adj[1, 2].diff(t).expand() == lam
    assert adj[2, 2].diff(t).expand() == -mat[1, 2].expand()
    disc = sp.discriminant(curve, eta)
    # In this example the discriminant is a quintic in lambda^2.
    u = sp.Symbol("u")
    q = sp.Poly(sum(sp.Poly(disc, lam).nth(2*i)*u**i for i in range(6)), u)
    assert (q.as_expr().subs(u, lam**2)-disc).expand() == 0
    assert not q.nth(0).has(t) and q.nth(0) != 0
    assert sp.Poly(q.discriminant(), t).count_roots(-1, 1) == 0
    row = sp.eye(3).row(0)
    left = sp.Matrix.vstack(row, row*j, row*j*j).det().expand()
    print("exact perturbation, invariant numerator and smooth for -1 <= t <= 1")
    return curve.subs(t, 1), n, left, t


def main():
    ctx.prec, ctx.cap = 384, 5
    recurrence()
    curve, n, left, t = turning_point()
    # derivatives() uses velocities divided by sqrt(2), so undo that
    # scaling at each order. The energy coordinate here is lambda.
    s = curve.coeff(eta, 1).subs(lam, x)
    h = curve.subs({eta: 0, lam: x})
    c = sp.Poly(n.subs(eta, 0), lam)
    assert c.nth(0) != 0 and c.nth(1) == 0
    results = []
    for sign in [1, -1]:
        # Isolate both conjugate quartics together, then select by evaluation.
        poly = left.subs(t, sign)
        all_z = roots((poly*poly.conjugate()).expand(), lam)
        terms = sp.Poly(poly, lam).all_coeffs()

        def belongs(z, terms=terms):
            value = 0
            for coef in terms:
                a, b = coef.as_real_imag()
                value = value*z+acb(int(a.p))/int(a.q)+1j*acb(int(b.p))/int(b.q)
            return value.contains(0)
        zs = [z for z in all_z if belongs(z)]
        assert len(zs) == 4
        pts = [(z, -(int(c.nth(2))*z*z+acb(int(c.nth(0).p))/int(c.nth(0).q))/z) for z in zs]
        assert c.nth(2) == int(c.nth(2))
        rows = derivatives(1, pts, s, h, 3)
        results.append([(3*r[0]*acb(2).sqrt()**i, -1.5*r[3]*acb(2).sqrt()**i)
                        for i, r in enumerate(rows)])
    for j in range(3):
        for a, b in zip(results[0][j], results[1][j], strict=True):
            small(a-b)
    gap = results[0][3][1]-results[1][3][1]
    assert abs(gap) > 1
    print(f"ALL PASS: genus four, equality through order 2, p third derivative gap {float(abs(gap)):.8f}")


if __name__ == "__main__":
    main()

"""Part V.2.8. One-point Green derivatives and the exceptional real fibre.

Check the two determinant identities on an arbitrary trace-free matrix
and the quadratic jet identity on a closed elliptic example.
Certify a different, exceptional numerator on that curve by Sturm counts.
Independently propagate all eight choices with truncated divisor ODEs in
ball arithmetic. Inclusion of zero is a consistency check, not an equality
proof. Disjoint intervals certify separation. Never divide by the difference
of projected coordinates: two points of each divisor project to the same a.
"""
from itertools import combinations, product
from math import factorial

import sympy as sp
from check_commuting import EX1, d, eta, exact_part, g2, g3, lam, red, w
from check_divisor_slopes import roots
from flint import acb, acb_mat, acb_series, ctx


def determinants():
    j = sp.Matrix(3, 3, sp.symbols("b:9"))
    j[2, 2] = -j[0, 0]-j[1, 1]
    jl, jr = sp.eye(3).row(0), sp.eye(3).col(2)
    left = sp.Matrix.vstack(jl, jl*j, jl*j**2).det()
    right = sp.Matrix.hstack(jr, j*jr, j**2*jr).det()
    adj = (eta*sp.eye(3)-j).adjugate()
    n, nx = adj[0, 2], adj[1, 2]-adj[0, 1]
    a, c = n.coeff(eta), n.subs(eta, 0)
    assert (a*nx.subs(eta, 0)-c*nx.coeff(eta)-left-right).expand() == 0
    assert (sp.resultant((eta*sp.eye(3)-j).det(), n, eta)
            + left*right).expand() == 0
    for m in [4, 5, 7, 8, 10, 11]:
        u = sp.Matrix([[0, 1, 0], [0, 0, 1], [-sp.I*lam, 0, 0]])
        base = sp.I**m*u**m
        sign = 1 if m % 3 == 1 else -1
        target = sign*sp.I**(2*m+1)*lam**(m-1)
        assert sp.Matrix.vstack(jl, jl*base, jl*base**2).det() == target
        assert sp.Matrix.hstack(jr, base*jr, base**2*jr).det() == -target
    print("exact determinant sum and product, both leading signs for six orders")


def closed_case():
    jet, f = exact_part(EX1)
    adj = (eta*sp.eye(3)-jet).adjugate().applyfunc(red)
    n, h = adj[0, 2], (adj[1, 2]+adj[0, 1])/2
    assert red(d(n)-adj[1, 2]+adj[0, 1]) == 0
    identity = 12*h**2-4*n*(f.diff(eta)-EX1.q1*n-d(d(n)))-3*d(n)**2
    assert sp.rem(red(identity), f, eta) == 0
    assert sp.expand(h).coeff(lam, 3) == -sp.I
    values = {g2: sp.Rational(124, 25), g3: sp.Rational(24, 25), w: -sp.Rational(1, 2)}
    original = lam*eta+4*lam**2-sp.Rational(1920996, 625)
    assert (n.subs(values)-original).expand() == 0
    curve = f.subs(values)
    assert sp.Poly(sp.resultant(curve, original, eta), lam).count_roots(-sp.oo, sp.oo) == 0
    print("exact quadratic identity on the elliptic solution")
    return curve


def geometry(f):
    disc = sp.Poly(sp.discriminant(f, eta), lam)
    assert disc.sqf_part().degree() == 10 and disc.count_roots(-sp.oo, sp.oo) == 6
    assert disc.eval(0) > 0 and disc.eval(10) < 0 and disc.eval(22) > 0
    for lo, hi in [(1, 2), (20, 21), (24, 25)]:
        for sign in [1, -1]:
            assert disc.count_roots(*sorted([sign*lo, sign*hi])) == 1
    assert f.subs({lam: -lam, eta: -eta}) == -f
    for x, intervals in [(0, [(-123, 123)]), (22, [(-401, -400), (183, 184), (216, 217)])]:
        poly = sp.Poly(f.subs(lam, x), eta)
        for lo, hi in intervals:
            assert poly.count_roots(lo, hi) == 3//len(intervals)
            for v, s in product([lo, hi], [1, -1]):
                for a in [10, 11]:
                    assert (625*(x*v+4*x*x)-1920996)*(s*x-a)*(s*v+6*s*x+180) > 0
    line = sp.Poly(f.subs(eta, -6*lam-180), lam)
    assert line.sqf_part().degree() == 5
    assert line.count_roots(-sp.oo, sp.oo) == line.count_roots(10, 11) == 1
    vals = roots(line.as_expr(), lam)
    a, = [x for x in vals if x.imag.contains(0)]
    assert a.real > 10 and a.real < 11
    pairs = [(x, -6*x-180) for x in vals if x.imag > 0]
    assert len(pairs) == 2
    # Factor the cubic at a using its known real root b.
    b = -6*a-180
    degree_one = sp.Poly(f, eta).nth(1)
    c = -acb(5456)/25*a**2-acb(9332736)/625
    assert sp.expand(degree_one+(sp.Rational(5456, 25)*lam**2+sp.Rational(9332736, 625))) == 0
    other = (-b+1j*(3*b*b+4*c).sqrt())/2
    assert other.imag > 0
    print(f"one real line intersection a={float(a.real):.12f}, Im eta+={float(other.imag):.10f}")
    return (a, b), pairs, other


def solve(series, target, order):
    """Solve M(t) v(t) = target(t) through degree order by coefficient matching."""
    def matrix(j):
        return acb_mat([[s[j] for s in row] for row in series])
    base = matrix(0)
    assert not base.det().contains(0)
    cols = []
    for i in range(order+1):
        rem = acb_mat([[s[i]] for s in target])
        for j in range(1, i+1):
            rem -= matrix(j)*cols[i-j]
        cols.append(base.solve(rem))
    return [acb_series([c[k, 0] for c in cols]) for k in range(4)]


def evolve(points):
    x = [acb_series([u]) for u, v in points]
    y = [acb_series([v]) for u, v in points]
    constant = [acb_series([1]) for _ in points]
    for j in range(4):
        mat = [[u**2 for u in x], y, x, constant]
        if j == 3:
            break
        rates = solve(mat, [acb_series([-1j])]+[acb_series([0])]*3, j)
        for k, (u, v, r) in enumerate(zip(x, y, rates, strict=True)):
            fy = 3*v**2-acb(5456)/25*u**2-acb(9332736)/625
            fx = 5*u**4+acb(14976)/25*u**2+acb(6159806464)/15625-acb(10912)/25*u*v
            dx, dy = fy*r, -fx*r
            x[k][j+1], y[k][j+1] = dx[j]/(j+1), dy[j]/(j+1)
    # Ordinary transpose, with rows indexed by points.
    b = solve(list(zip(*mat, strict=True)), [-u*v for u, v in zip(x, y, strict=True)], 3)
    return [[s[j]*factorial(j) for s in b] for j in range(4)]


def tiny(x):
    assert x.contains(0) and abs(x) < 1e-40, x


def projected(points, rates):
    # At m=5 the left determinant has leading coefficient +i.
    # Compare at nine distinct values (degree at most four for the sum,
    # at most eight for the product).
    for x in range(9):
        det = acb(1j)
        for u, _ in points:
            det *= x-u
        a = x+rates[0][1]
        c = rates[0][0]*x*x+rates[0][2]*x+rates[0][3]
        cx = rates[1][0]*x*x+rates[1][2]*x+rates[1][3]
        tiny(det+det.conjugate()-a*cx+c*rates[1][1])
        f1 = -acb(5456)/25*x**2-acb(9332736)/625
        f0 = x**5+acb(4992)/25*x**3+acb(6159806464)/15625*x
        tiny(det*det.conjugate()-(-c**3-f1*c*a**2+f0*a**3))


def test_choices(real, pairs, other):
    a, _ = real
    rows = []
    for bits in product([False, True], repeat=2):
        chosen = [real]+[(u.conjugate(), v.conjugate()) if bit else (u, v)
                         for bit, (u, v) in zip(bits, pairs, strict=True)]
        up, down = [evolve([*chosen, (a, v)]) for v in (other, other.conjugate())]
        projected([*chosen, (a, other)], up)
        projected([*chosen, (a, other.conjugate())], down)
        for x, y in zip(up[0], [6, -a, 180-6*a, -180*a], strict=True):
            tiny(x-y)
        for j in range(3):
            for x, y in zip(up[j], down[j], strict=True):
                tiny(x-y)
        # Delta N_xxx = -6 h (eta+ - eta-)/(lambda-a), h ~ -i lambda^3.
        gap = 3*(up[3][0]-down[3][0])
        tiny(gap+36*other.imag)
        assert abs(gap) > 1
        rows.extend([up, down])
    for i, j in combinations(range(8), 2):
        if i//2 != j//2:
            assert any(abs(x-y) > 1e-8 for x, y in zip(rows[i][1], rows[j][1], strict=True))
    print(f"4 ties through order two, |change in q1,xxx|={float(abs(gap)):.9f}")


def main():
    ctx.prec, ctx.cap = 320, 4
    determinants()
    test_choices(*geometry(closed_case()))
    print("ALL PASS: 8 choices, 4 pairs, third derivative separates")


if __name__ == "__main__":
    main()

"""V.2.5. Test both slopes, their fixed combinations and exceptional data.

At m=5 in this example s_*=0, so p_x=3 b_{2,x}/(2i). Ordinary
transpose in the inverse interpolation formula is essential.

Work with the polynomial of the differential. At ramification a scalar Green
function can have different orders. Use ball arithmetic for the roots, for all
subset interpolation solves and for separating slopes. The genus-four example
uses the commuting matrix of check_commuting, and a direct derivative of its
Weierstrass potential. The additional genus-three test is complex algebra only.
"""
from itertools import combinations, product
from math import comb

import numpy as np
import sympy as sp
from check_commuting import EX1, eta, exact_part, g2, g3, lam, red, w, wp
from check_divisor import Curve, coefficients, rhs
from flint import acb, acb_mat, arb, ctx, fmpq, fmpq_poly
from scipy.integrate import solve_ivp


def roots(poly, x):
    p = sp.Poly(poly, x, domain=sp.QQ)
    cs = [fmpq(int(a.p), int(a.q)) for a in reversed(p.all_coeffs())]
    out = fmpq_poly(cs).complex_roots()
    assert all(m == 1 for _, m in out)
    return [z for z, _ in out]


def motion(points, weights, subset):
    """Vector of b derivatives. Solve Phi^T b_x = diag(Delta) Phi^-1 e_1."""
    g = len(subset)
    mat = acb_mat([[points[j][k] for j in subset] for k in range(g)])
    assert not mat.det().contains(0)
    r = mat.solve(acb_mat([[int(i == 0)] for i in range(g)]))
    rhs_col = acb_mat([[weights[j]*r[i, 0]] for i, j in enumerate(subset)])
    v = mat.transpose().solve(rhs_col)
    assert (v[0, 0]-sum(weights[j]*r[i, 0]**2 for i, j in enumerate(subset))).contains(0)
    return tuple(v[i, 0] for i in range(g))


def gaps(values):
    rows = list(values)
    return [min(float(abs(x-y).lower()) for x, y in combinations(column, 2))
            for column in zip(*rows, strict=True)]


def observations(row):
    qx = 3*row[0]
    px = -1.5j*row[1]
    return qx, px, qx+2*px


def separate(points, weights):
    g = len(points[0])
    ids = set(range(2*g))
    rates = {s: motion(points, weights, s) for s in combinations(range(2*g), g)}
    assert len(rates) == comb(2*g, g)
    for s, v in rates.items():
        other = rates[tuple(sorted(ids.difference(s)))]
        assert all((x+y).contains(0) for x, y in zip(v, other, strict=True))
    assert min(gaps(rates.values())) > 1e-10
    if g == 3:
        return 3*gaps(rates.values())[0]
    return gaps(observations(v) for v in rates.values())


def genus_three():
    # z,y coordinates. F=y^3-z^4-6z^2-1, R=z^2-y+2z+3.
    z = sp.Symbol("z")
    curve = z**4+6*z**2+1
    assert sp.gcd(curve, curve.diff(z)) == 1
    zs = roots((z*z+2*z+3)**3-curve, z)
    points, weights = [], []
    for x in zs:
        y = x*x+2*x+3
        assert (y**3-x**4-6*x**2-1).contains(0)
        points.append([y, x, acb(1)])
        weights.append(3*y*y*(2*x+2)-4*x**3-12*x)
    return separate(points, weights)


def real_splits(values):
    positive = [i for i, x in enumerate(values) if x.imag > 0]
    assert len(positive) == 4
    mate = []
    for i in positive:
        j, = [j for j, x in enumerate(values) if x.overlaps(values[i].conjugate())]
        mate.append(j)
    return [tuple(sorted(s)) for s in product(*zip(positive, mate, strict=True))]


def check_motion(values, slopes):
    """Compare against symmetric differences of q1 and p along the old divisor ODE."""
    curve = Curve()
    lams = np.array([complex(x) for x in values])
    etas = 1920996/625/lams - 4*lams - 1
    step = 1e-4
    worst = 0.
    for s, exact in slopes.items():
        data = np.r_[lams[list(s)], etas[list(s)]]

        def sample(time, initial=data):
            path = solve_ivp(rhs, (0., time), initial, args=(curve, (), 0., 0.),
                             method="DOP853", rtol=2e-13, atol=1e-14)
            assert path.success
            return np.array(coefficients(path.y[:, -1].reshape(2, 4)))

        approx = (sample(-2*step)-8*sample(-step)+8*sample(step)-sample(2*step))/(12*step)
        worst = max(worst, *abs(approx-np.array([complex(x) for x in exact[:2]])))
    assert worst < 1e-7, worst
    return worst


def genus_four():
    jet, char = exact_part(EX1)
    data = {g2: sp.Rational(124, 25), g3: sp.Rational(24, 25), w: sp.Rational(-1, 2)}
    f = sp.expand(char.subs(data))
    assert sp.Poly(sp.discriminant(f, eta), lam).sqf_part().degree() == 10
    raw = jet[0, 2]*eta + red(jet[0, 1]*jet[1, 2]-jet[0, 2]*jet[1, 1])
    a = sp.Rational(1920996, 625)
    assert sp.expand(raw.subs(data)-lam*eta-4*lam**2+a) == 0
    assert (4*w**3-g2*w-g3).subs(data) == sp.Rational(51, 50)
    t = sp.Symbol("t")
    n = lam*eta+4*lam**2+t*lam-a
    p = sp.resultant(n, f, eta)
    assert sp.degree(p, lam) == 8 and not sp.LC(p, lam).has(t) and p.subs(lam, 0) != 0
    assert sp.Poly(p.subs(t, 0), lam).count_roots(-sp.oo, sp.oo) == 0
    assert sp.Poly(p.subs({t: 0, lam: sp.I*lam}), lam).count_roots(-sp.oo, sp.oo) == 4
    assert sp.Poly(sp.discriminant(p, lam), t).count_roots(0, 1) == 0
    for u in [0, 1]:
        values = roots(p.subs(t, u), lam)
        points, weights = [], []
        for x in values:
            y = acb(1920996)/625/x - 4*x - u
            fy = 3*y**2 - acb(5456)/25*x**2 - acb(9332736)/625
            fx = 5*x**4+acb(14976)/25*x**2+acb(6159806464)/15625-acb(10912)/25*x*y
            assert (y**3 - (acb(5456)/25*x**2+acb(9332736)/625)*y + x**5
                    + acb(4992)/25*x**3 + acb(6159806464)/15625*x).contains(0)
            # z = -i lambda, y_paper = -i eta. Thus F = i char, R = -n.
            points.append([-x*x, -1j*y, -1j*x, acb(1)])
            weights.append(1j*(fy*(y+8*x+u)-fx*x))
        splits = real_splits(values)
        slopes = {s: observations(motion(points, weights, s)) for s in splits}
        assert all(d.imag.contains(0) for row in slopes.values() for d in row)
        if u == 0:
            # Recover the actual Dirichlet divisor from the cyclic rows of the jet.
            # The positive wp' branch fixes the sign of q_1' = -24 wp'.
            j = jet.subs(data)
            matrix = sp.Matrix.vstack(sp.eye(3).row(0), j.row(0), (j*j).row(0))
            parts = sp.Poly(matrix.det(), wp)
            target = (arb(51)/50).sqrt()
            indices = []
            for i, x in enumerate(values):
                res = acb(0)
                for (power,), term in parts.terms():
                    coeff = acb(0)
                    for c in sp.Poly(term, lam).all_coeffs():
                        re, im = c.as_real_imag()
                        coeff = x*coeff + acb(int(re.p), 0)/int(re.q) + 1j*acb(int(im.p), 0)/int(im.q)
                    res += coeff*target**power
                if res.contains(0):
                    indices.append(i)
            assert len(indices) == 4 and (slopes[tuple(indices)][0]+24*target).contains(0)
            assert slopes[tuple(indices)][1].contains(0)
            involution = []
            for x in values:
                k, = [k for k, y in enumerate(values) if y.overlaps(-x.conjugate())]
                involution.append(k)
            moved = 0
            for s in splits:
                image = tuple(sorted(involution[k] for k in s))
                assert (slopes[image][0]-slopes[s][0]).contains(0)
                assert (slopes[image][1]+slopes[s][1]).contains(0)
                moved += int(s != image)
            assert moved == 8 and gaps(slopes.values())[2] > 2.37
        else:
            assert len(slopes) == 16
            return separate(points, weights), gaps(slopes.values()), check_motion(values, slopes)
    raise AssertionError


def main():
    with ctx.workprec(200):
        a = genus_three()
        b, c, err = genus_four()
        assert a > 1.86 and b[0] > .048 and c[0] > .093
        assert b[1] > .100 and b[2] > .79 and c[1] > .100 and c[2] > .80
        for count, row in [(70, b), (16, c)]:
            print(f"{count} gaps qx {row[0]:.6g}, px {row[1]:.6g}, mixed {row[2]:.6g}")
        print(f"ALL PASS: qx gap (20) {a:.6g}, mixed gap at t=0 > 2.37, flow error {err:.3g}")


if __name__ == "__main__":
    main()

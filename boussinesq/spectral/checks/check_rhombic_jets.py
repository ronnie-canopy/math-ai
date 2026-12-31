"""#381, independent contact-seven proof via the first three velocity jets.

Use period pi, Q = -exp(-2*pi*h) and K = kappa/pi^2 in terms of the
period-one kappa. Differentiate the divisor sums directly. Everything
after taking rational midpoints is bounded with Arb enclosures.
"""
import sympy as sp
from flint import arb, arb_mat, ctx

ctx.dps = 60


def invariants(q):
    assert abs(q) < arb(1)/30
    # sigma_j(m) <= m^6. From m=60, both tails are bounded by
    # sum m^7/30^(m-1) <= 2*60^7/30^59, before normalization.
    assert 2*60**7*10**70 < 30**59
    err = arb(0, arb(10)**-70)
    values, derivatives = [], []
    for j, scale, mult in [(1, arb(1)/3, -24), (3, arb(4)/3, 240), (5, arb(8)/27, -504)]:
        coeff = [int(sp.divisor_sigma(m, j)) for m in range(1, 60)]
        values.append(scale*(1+mult*(sum(a*q**m for m, a in enumerate(coeff, 1))+err)))
        derivatives.append(scale*mult*(sum(m*a*q**(m-1) for m, a in enumerate(coeff, 1))+err))
    return values, derivatives


def jets():
    k, c, g, b = args = sp.symbols('K c g2 g3')
    # s=1/y, u=s^2, W=w*s^3. W(0)=-2. Solve W^2 = -s^6 C(K-y^2).
    rhs = [4, -12*k, 12*k*k-g, -4*k**3+g*k+b, 0, 0]
    w = [-2]
    for m in range(1, 6):
        w.append((sum(w[j]*w[m-j] for j in range(1, m))-rhs[m])/sp.Integer(4))
    assert w[1] == 3*k
    # A*W*(lambda_s - slope*momentum_s), slope = 4 W_2/A.
    a = k-2*c
    cols = []
    for m in range(4):
        jet = a*sum(2*(2*j+1)*w[j+2]*w[m-j] for j in range(m+1))
        jet += 4*w[2]*(w[m+1]-(2*(k+c) if m == 0 else 0))
        cols.append(sp.expand(64*jet))
    assert cols[0] == 0
    polys = cols[1:]
    deriv = sp.Matrix(polys[:2]).jacobian(args)
    assert all(sp.Poly(p, *args).domain == sp.ZZ for p in polys+list(deriv))
    return sp.lambdify(args, polys, 'math'), sp.lambdify(args, deriv.tolist(), 'math')


def main():
    val, grad = jets()
    q, k = arb('-0.02909587975578381337'), arb('-1.71074987844539892043')
    radius = arb(10)**-12
    x, z = q+arb(0, radius), k+arb(0, radius)
    (c, g, b), dv = invariants(x)
    assert g**3 < 27*b*b and 4*z**3-g*z-b < 0 and z-2*c < 0
    # II.4.6: all four coefficients of Delta(t) are strictly negative
    # throughout this box. This is independent of the general root count.
    assert 3*z*z-g > 0 and 3*z**3+g*z+2*b < 0
    assert g**3-18*g*g*z*z+108*g*b*z-27*g*z**4+108*b*b-540*b*z**3+324*z**6 > 0
    rows = grad(z, c, g, b)
    jac = arb_mat([[sum(a*t for a, t in zip(row[1:], dv)), row[0]] for row in rows])
    assert not jac.det().contains(0)
    inv = jac.inv()
    pre = arb_mat([[inv[i, j].mid() for j in range(2)] for i in range(2)])
    assert not pre.det().contains(0)
    center = val(k, *invariants(q)[0])
    offset = pre*arb_mat([[center[0]], [center[1]]])
    error = arb_mat([[1, 0], [0, 1]])-pre*jac
    for i in range(2):
        norm = sum(abs(error[i, j]) for j in range(2))
        assert abs(offset[i, 0])/radius+norm < arb(1)/2
        print('row', i, 'offset/radius and derivative norm', abs(offset[i, 0])/radius, norm)
    lead = val(z, c, g, b)[2]
    assert not lead.contains(0)
    # Physical period 1. The seventh coefficient converts via lambda_1=pi^3 lambda, k_1=pi k.
    slope = arb.pi()**2*(g-3*z*z)/(z-2*c)
    seventh = lead/(-128*(z-2*c)*7*((z-2*c)/2)**7*arb.pi()**4)
    print('slope and seventh coefficient', slope, seventh)
    print('determinant', jac.det(), 'sixth jet', lead)
    assert 51 < slope < 52 and arb(1)/1000 < seventh < arb(2)/1000
    print('PASS. slope', slope.str(8), 'seventh', seventh.str(8), 'det', jac.det().str(5))


if __name__ == '__main__':
    main()

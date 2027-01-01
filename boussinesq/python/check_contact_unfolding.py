"""#392. The four independent parameters at genus-two contact seven.

Exact reduction on the second elliptic quotient and determinants, followed
by a separate numerical differentiation on the original genus-two curve.
The coefficient called v here is for twice the normalized energy. Compare
a second symmetric sample by reflection. The periods have to be followed
on a fixed homology basis, not sorted by absolute size.
"""
import mpmath as mp
import sympy as sp
from check_contact_six import band, normalize, seventh

x, t, u, c, e, h = sp.symbols('x t u c e h')
b = sp.Rational(3, 2)
d = (9-t**2)/4
f = (3-t)*(t+3)**2/16
a = (t*t-9)/(6*(t-1))
v = -d/a
F = 1+2*b*x+(b*b+d)*x*x+f*x**3
G = (1+(b+a)*x)*(c+(b*c+e/2)*x)
P = 11*t*t+12*t-99


def zero(expr):
    assert sp.cancel(expr) == 0, sp.factor(expr)


def normal_form():
    # Translate a monic sextic, then match its polynomial square root.
    a5, a4, a3, a2, a1, a0, scale = sp.symbols('a5 a4 a3 a2 a1 a0 scale')
    y = x-a5/6
    sextic = sp.Poly(y**6+a5*y**5+a4*y**4+a3*y**3+a2*y*y+a1*y+a0, x)
    assert sextic.nth(5) == 0
    H = x**3+sextic.nth(4)*x/2+sextic.nth(3)/2
    assert (sextic-sp.Poly(H**2, x)).degree() == 2
    zero(scale**3*H.subs(x, x/scale)-x**3-scale**2*sextic.nth(4)*x/2
         - scale**3*sextic.nth(3)/2)


def reduction():
    A, B, r0, r1, r2 = sp.symbols('A B r0 r1 r2')
    r = r0+r1*x+r2*x*x
    M = (A+B*x)*F+r.diff(x)*F-r*F.diff(x)/2-G
    res = sp.solve(sp.Poly(M, x).all_coeffs(), [A, B, r0, r1, r2], simplify=False)
    zero(M.subs(res))
    zero(sp.discriminant(F, x)+(t-3)**3*(t+3)*P/256)
    zero(res[B]-(t-3)*(t+3)**2*((t-9)*c-5*e)/(2*(t-1)*P))
    # A tangent change of the local equation, reduced before series expansion.
    # s=1/y, W=-sqrt(F)/s^3. F varies by 2s^3(c+(bc+e/2)s^2).
    s = sp.Symbol('s')
    L2 = -e/2-v*(h-c)/4
    L4 = (d*c+b*e)/2-v*(-e/2-(h-c)*b-a*c)/8
    ds = c-(c+(b*c+e/2)*s*s)/sp.sqrt(F.subs(x, s*s))
    dk = (h-G.subs(x, s*s)/F.subs(x, s*s))*s/(2*sp.sqrt(F.subs(x, s*s)))
    tangent = sp.series(ds.diff(s)-v*dk, s, 0, 5).removeO()
    zero(tangent-2*L2*s-4*L4*s**3)
    sub = {h: res[A]+res[B]*u}
    J = sp.Matrix([L2.subs(sub), L4.subs(sub), res[B]]).jacobian([c, e])
    zero(J[:2, :].det()-9*(t-3)*(t+3)**2*((2*t**2+3*t-9)*u-2*t+18)/(256*P))
    zero(J[::2, :].det()+3*(t-3)*(t+3)**3/(8*(t-1)*P))
    # 3/2 < t < 9/4. Test the signs for the upper endpoint and
    # the worst-case estimates on the regularized mean.
    end = sp.Rational(9, 4)
    X, Y = t*t-6, -(t**3-t**2-9*t+13)/4
    R = -(t*t+3*t-12)/(6*(t-1))
    assert P.subs(t, end) < 0 and (4*(2*R)**3-X*2*R-Y).subs(t, end) < 0
    zero(f.diff(t)+3*(t+3)*(t-1)/16)
    assert f.subs(t, end) > sp.Rational(5, 4) and (b*b+d).subs(t, sp.Rational(3, 2)) < 4
    assert ((2*t**2+3*t-9)*(-sp.Rational(8, 5))-2*t+18).subs(t, end) > 0
    return sp.factor(res[A]), sp.factor(res[B])


def numerical(A, B):
    mp.mp.dps = 37
    y = mp.mpf('2.00931931442')
    start = seventh()
    # Rescale y to kappa=-1 and recover the crossing from the sextic.
    scale = mp.sqrt(start[0]*2/3)
    p = [z/scale**i for z, i in zip(start, (2, 3, 4, 5, 6))]
    z = mp.sqrt(9-4*p[2])
    assert abs(z-y) < 1e-10
    root = mp.findroot(lambda q: 1+3*q+(mp.mpf('2.25')+p[2])*q*q+p[4]*q**3, -.9)
    mean = (-(mp.mpf('2.25')+p[2])/p[4]-root)/2
    spread = -1/(p[4]*root)-mean**2

    def rad(r):
        return mp.sqrt((r*r+mean-root)**2+spread)

    # Integrate the finite part using a rationalized numerator.
    avg = mean+mp.quad(lambda r: spread/(rad(r)*(rad(r)+r*r+mean-root)), [0, 1, mp.inf])/mp.quad(
        lambda r: 1/rad(r), [0, 1, mp.inf])
    assert avg > mean
    rate = sp.lambdify((t, u, c, e), A+B*u, 'mpmath')
    err = 0
    for j in (1, 3):
        step = mp.mpf('1e-9')
        pts = [[val+(s*step if i == j else 0) for i, val in enumerate(p)] for s in (-1, 1)]
        lo, hi = [normalize(pt) for pt in pts]
        assert abs(lo[2][0]-hi[2][1]) < 1e-21
        err = max(err, abs((hi[1]-lo[1])/(2*step)-rate(z, avg, int(j == 1), int(j == 3))))
    assert err < 1e-11, err
    # Independent Jacobian of the full normalized Taylor map and log ratio.
    J = mp.matrix(5, 4)
    for j in range(4):
        rows = []
        for s in (-1, 1):
            jets, periods = band([val+(s*step if i == j+1 else 0) for i, val in enumerate(p)], 0)
            rows.append(jets[1:5]+[mp.log(periods[0]/periods[1])])
        for i in range(5):
            J[i, j] = (rows[1][i]-rows[0][i])/(2*step)
    det = mp.det(J[:4, :])
    slope = (J[4:, :]*J[:4, :]**-1)[0, 2]
    assert abs(det) > 1e-9 and abs(slope) > 1e-6
    print('ALL PASS mean, error, determinant, period slope', *(mp.nstr(y, 7) for y in (avg, err, det, slope)))


def splitting():
    k, q = sp.symbols('k q')
    for i, values in enumerate([[-4, -2, -1, 2, 5], [-3, -3, 0, 1, 5], [-1, -1, -1, 0, 3], [1, 1, 1, 1, -4]], 1):
        assert sum(values) == 0 and max(values.count(v) for v in values) == i
        poly = sp.Poly(sp.prod(k-v*q for v in values), k)
        assert poly.nth(2) == -sum(v**3 for v in values)*q**3/3 != 0
    # First-order variation of a centered factor, evaluated at a
    # multiple root of the full polynomial. Division by the nonvanishing
    # factor at the root is a triangular isomorphism on truncated jets.
    for m, other in [(4, k+4), (6, (k+1)*(k+2)*(k+3))]:
        mat = sp.Matrix([[(other*(k-1)**j).diff(k, i).subs(k, 1)/sp.factorial(i)
                          for j in range(m-1)] for i in range(m-1)])
        assert mat.det() == other.subs(k, 1)**(m-1) != 0


def main():
    normal_form()
    splitting()
    numerical(*reduction())


if __name__ == '__main__':
    main()

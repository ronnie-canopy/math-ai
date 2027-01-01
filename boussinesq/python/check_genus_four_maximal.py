"""Contact of order eleven in genus four, with the symmetry of p = 0 (#383, notes/genus-four-maximal.md).

Curve: A r^3 + B r^2 + C r + D = 0 with A = z^2 + a0, B = b1 z, C = z^2 + c0, D = z^3 + d1 z, energy z,
involution (z, r) -> (-z, -r), dk = (z^2 + alpha + beta z r) dz / F_r,
real parameters x = (a0, b1, c0, d1, alpha, beta).

With interval arithmetic (python-flint) the script proves, for one x in a box of radius 1e-34 around X0:
  1. the discriminant in z has ten distinct zeros, none real, so the curve is smooth of genus four;
  2. at all five branch points in the upper half plane the same two sheets meet, so the real points separate the curve;
  3. dk has real periods, and the velocity F_r/(z^2 + alpha + beta z r) at (0, 0) is v0 + v10 z^10 + ..., v0 v10 != 0;
  4. the six equations are independent there, and the ratio of the two real periods of dk is not constant along the
     curve on which only v2 = v4 = v6 = 0 is required;
  5. on the real curve the velocity increases from (0, 0) to infinity, so the point (0, 0) is the only inflection.
Existence is by Krawczyk's test. The Jacobian comes from central differences,
with the error bounded by Cauchy's estimate on a polydisc of radius RR. One control must fail.
About 12 s on eight processes."""
import sys
from decimal import Decimal, localcontext
from multiprocessing import Pool

import numpy as np
from flint import acb, acb_poly, arb, arb_mat, ctx

ctx.prec = 260
X0 = ['-0.0078240638153390591695178448722172301416066010480987181228',
      '-0.11624834158260709349777581384379056233752539660413481128',
      '-0.0063055952415156062759263714867564366351452556947571080906',
      '-0.10381467002118310750824361030109601504470978607464854762',
      '-0.017465458193942107097695274141506215192278361163346151854',
      '0.31891000402301359716447628397740595759892989117513199270']
HH, RR, DEL = arb('1e-25'), 1e-9, arb('1e-34')          # difference step, polydisc, box
NODES = [arb.legendre_p_root(44, i, weight=True) for i in range(44)]
IU = acb(0, 1)


def need(ok, text):
    if not ok:
        raise ArithmeticError(text)


def snap(t):
    """Ends of cells are multiples of 2^-30, so that centres and half-lengths are exact in floating point."""
    return round(t * 2**30) / 2**30


def mid(z):
    return acb(z.real.mid(), z.imag.mid())


def ball(c, r):
    return acb(arb(c.real.mid(), r), arb(c.imag.mid(), r))


def up(z):
    return float(abs(z).upper()) * 1.0000001


def krawczyk(f, df, x0, r0):
    """Enclosure of a zero of f near x0, unique in the ball where the test succeeds; f may have ball coefficients."""
    y = 1 / mid(df(x0))
    r = up(y * f(x0)) * 1.2 + r0
    for _ in range(40):
        X = ball(x0, r)
        k = x0 - y * f(x0) + (1 - y * df(X)) * (X - x0)
        if abs((k - x0).real).upper() < arb(r) and abs((k - x0).imag).upper() < arb(r):
            return k, X
        r *= 1.35
        if r > 1e3:
            break
    raise ArithmeticError('no isolation')


def newton(f, df, x):
    for _ in range(8):
        x = mid(x - f(x) / df(x))
    return x


def coef(p, z):
    a0, b1, c0, d1 = p
    return z * z + a0, b1 * z, z * z + c0, z * (z * z + d1)


def cubic(p, z):
    A, B, C, D = coef(p, z)
    return (lambda t: ((A * t + B) * t + C) * t + D), (lambda t: (3 * A * t + 2 * B) * t + C)


def near(p, z, t):
    """The root near t, at the midpoints, without a guarantee."""
    return newton(*cubic([mid(q) for q in p], mid(z)), t)


def disc(p):
    """Discriminant as a polynomial in u = z^2, degree five."""
    a0, b1, c0, d1 = p
    A, B2, C, D2, BD = (acb_poly(c)
                        for c in ([a0, 1], [0, b1 * b1], [c0, 1], [0, d1 * d1, 2 * d1, 1], [0, b1 * d1, b1]))
    return B2 * C * C - 4 * A * C * C * C - 4 * BD * B2 - 27 * A * A * D2 + 18 * A * BD * C


def branch_values(p):
    P, M = disc(p), disc([mid(x) for x in p])
    M = acb_poly([mid(c) for c in M.coeffs()])
    g = np.roots([complex(c) for c in M.coeffs()][::-1])
    real = [u for u in g if abs(u.imag) < 1e-9]
    pos = sorted((u for u in g if u.imag > 1e-9), key=abs)
    need(len(real) == 1 and real[0].real < 0 and len(pos) == 2, 'pattern of the discriminant')
    out = [krawczyk(P, P.derivative(), newton(M, M.derivative(), acb(complex(u))), 1e-70)
           for u in (real[0], pos[0], pos[0].conjugate(), pos[1], pos[1].conjugate())]
    for i in range(5):
        for j in range(i):
            need(not out[i][1].overlaps(out[j][1]), 'branch values not distinct')
    need(P.degree() == 5 and not P.coeffs()[5].contains(0), 'degree')
    roots = [k for k, _ in out]
    # The initial guesses are floating point. Certify the pattern on the
    # enclosures. For real parameters the solitary remaining root is real.
    need(roots[0].real < 0, 'negative real discriminant root')
    for i in (1, 3):
        need(roots[i].imag > 0 and roots[i+1].imag < 0, 'off-axis pair')
    need(not (roots[1] / roots[3]).imag.contains(0), 'distinct radial paths')
    return P, roots


def segment(p, us, i, P0, quad, variation=None):
    """Integrals of z^2 g1, g1, z g2 from 0 to e_i = sqrt(u_i), Im e_i > 0,
    for the difference of the two sheets other than t.

    g1 = -(3At + B)/sqrt(Disc), g2 = (2C + 3Bt + 3At^2)/sqrt(Disc). z = e(1 - s^2).
    The root t starts at +i sqrt(c0/a0) and is continued through overlapping discs.
    In each cell f is analytic and |f| <= M in a disc of 2.6 half-lengths, which
    contains the ellipse with foci at the ends and sum of semiaxes q = 2.6 + sqrt(2.6^2 - 1).
    Its Chebyshev coefficients are at most 2M q^-k, and the Gauss rule with n = 44 points is exact up to degree 2n - 1,
    so the error is at most 4 * 2M q^(-2n)/(1 - 1/q) for the interval [-1, 1].
    quad=False bounds the integrals instead."""
    e, start = IU * (-us[i]).sqrt(), IU * (p[2] / p[0]).sqrt()
    root = IU * (-P0).sqrt()

    def data(s, T0, r0, parent=None):
        z = e * (1 - s * s)
        T, X = krawczyk(*cubic(p, z), T0, r0)
        need(parent is None or parent.contains(T), 'quadrature node left the continued sheet')
        A, B, C, _ = coef(p, z)
        need((2 - s * s).real > 0, 'root of 2 - s^2')
        g = 2 * e / (root * (2 - s * s).sqrt())
        for j, u in enumerate(us):
            if j != i:
                a = 1 - z * z / u
                need(a.real > 0 or not a.imag.contains(0), 'cut')
                g /= a.sqrt()
        if variation is not None:
            return X, variation(z, T, g)
        g1, g2 = -(3 * A * T + B) * g, (2 * C + 3 * T * (B + A * T)) * g
        return X, (z * z * g1, g1, z * g2)

    def point(s):
        return e * (1 - arb(s) * arb(s))

    count = 3 if variation is None else 6
    tot, prev, hi, lo, tc = [acb(0)] * count, None, 1.0, 0.9375, near(p, acb(0), mid(start))
    while hi > 0:
        c, h = (hi + lo) / 2, (hi - lo) / 2
        t = tc
        for k in range(1, 9):
            t = near(p, point(hi - (hi - c) * k / 8), t)
        try:
            X, g = data(ball(acb(c), 2.6 * h), t, 1e-60)
        except ArithmeticError:
            lo = snap((hi + lo) / 2)
            need(hi - lo > 1e-4, f'cell at {c}')
            continue
        first = krawczyk(*cubic(p, point(hi)), tc, 1e-70)[0]
        need(X.contains(first) and (prev is None or prev.contains(first)), 'continuation')
        need(prev is not None or X.contains(start), 'start')
        prev = X
        q = arb('2.6') + (arb('2.6') ** 2 - 1).sqrt() - arb('1e-9')
        for m in range(count):
            bound = arb(up(g[m])) * h
            tot[m] += ball(acb(0), float((bound * (8 * q ** -88 / (1 - 1 / q) if quad else 2)).upper()) * 1.0001)
        for x, w in NODES if quad else []:
            s = c + h * x
            gg = data(acb(s), near(p, point(s), mid(X)), 1e-70, X)[1]
            tot = [a + b * w * h for a, b in zip(tot, gg)]
        tc = near(p, point(lo), t)
        hi, lo = lo, max(0.0, snap(lo - 1.5 * (hi - lo)))
    T = krawczyk(*cubic(p, e), tc, 1e-70)[0]
    need(prev.contains(T) and not cubic(p, e)[1](T).contains(0), 'the continued root is not the simple one')
    return tot


def velocity(x, n=6):
    """v0, v2, ..., v_{2n-2} in the coordinate z at the point (0, 0)."""
    a0, b1, c0, d1, al, be = x

    def mul(a, b):
        return [sum((a[i] * b[k - i] for i in range(k + 1)), acb(0)) for k in range(n)]

    def sh(a, m=1):
        return [acb(0)] * m + a[:n - m]
    R = [acb(0)] * n                                      # r = z R(z^2)
    for _ in range(n):
        R2 = mul(R, R)
        R3 = mul(R2, R)
        S = [a0 * a + b + b1 * c + d for a, b, c, d in zip(sh(R3), sh(R3, 2), sh(R2), sh(R))]
        S[0] += d1
        S[1] += 1
        R = [-s / c0 for s in S]
    R2 = mul(R, R)
    G = [3 * (a0 * a + b) + 2 * b1 * c for a, b, c in zip(sh(R2), sh(R2, 2), sh(R))]
    G[0] += c0
    G[1] += 1
    H = [be * w for w in sh(R)]
    H[0] += al
    H[1] += 1
    v = []
    for i in range(n):
        v.append((G[i] - sum((v[j] * H[i - j] for j in range(i)), acb(0))) / H[0])
    return v


def task(a):
    xs, quad = a
    p = [acb(arb(s)) if quad else ball(acb(arb(s)), RR) for s in xs[:4]]
    P, us = branch_values(p)
    J = [segment(p, us, i, P.coeffs()[0], quad) for i in (0, 1, 3)]
    return [[(z.real.str(70, more=True), z.imag.str(70, more=True)) for z in row] for row in J]


def load(J):
    return [[acb(arb(a), arb(b)) for a, b in row] for row in J]


def outputs(x, J):
    """K1 - K0, K2 - K0, v2, v4, v6, v8, v10, v0."""
    K = [a + x[4] * b + x[5] * c for a, b, c in J]
    v = velocity(x)
    return [K[1] - K[0], K[2] - K[0]] + v[1:] + [v[0]]


def real_rows(f):
    """Six equations, then the two real periods, v10 and v0."""
    return [f[0].imag, f[1].imag] + [f[k].real for k in (2, 3, 4, 5)] + [f[0].real, f[1].real, f[6].real, f[7].real]


def monotone(x, v):
    """The velocity increases on the real curve from z = 0 to infinity. x encloses the parameters,
    v its even series at 0.

    Charts: r and w = 1/r, changed when the coordinate exceeds 1.5, up to z = 1000, and (s, r s) with
    z = s^-3 beyond. In a cell the Taylor polynomial of degree 40 at the centre is used,
    with Cauchy's bound for the rest on a disc on which the root is isolated."""
    a0, b1, c0, d1, al, be = x
    eps, R, n = arb('0.001'), arb('0.004'), len(v)

    def parts(z, y, chart):
        one = 1 if isinstance(z, acb) else acb_poly([1])
        A, B, C, D = z * z + a0 * one, b1 * z, z * z + c0 * one, z * (z * z + d1 * one)
        if chart == 'r':
            return (((A * y + B) * y + C) * y + D, (3 * A * y + 2 * B) * y + C, (3 * A * y + 2 * B) * y + C,
                    z * z + al * one + be * z * y)
        return (((D * y + C) * y + B) * y + A, (3 * D * y + 2 * C) * y + B, -((3 * D * y + 2 * C) * y + B),
                (z * z + al * one) * y + be * z)

    def eqs(z, chart):
        return (lambda t: parts(z, t, chart)[0]), (lambda t: parts(z, t, chart)[1])

    def bound(c, rad, y0, chart):
        z = ball(acb(c), rad)
        X = krawczyk(*eqs(z, chart), y0, 1e-60)[1]
        q = parts(z, X, chart)
        need(not q[3].contains(0), 'zero of dk')
        return X, arb(up(q[2] / q[3]))
    # near 0: v' = z^9 (10 v10 + 12 v12 z^2 + ...), v2 = v4 = v6 = v8 = 0
    X0disc, M = bound(0.0, 0.004, acb(0), 'r')
    low = 10 * v[5].real - sum((2 * j * abs(v[j]) * eps**(2 * j - 10) for j in range(6, n)), arb(0))
    m = 2 * n
    low -= m * M * R**-10 * (eps / R)**(m - 10) / (1 - eps / R)**2
    need(low > 0, 'near zero')
    lo, y, chart, cells, last = 0.00099, None, 'r', 0, X0disc
    y = newton(*eqs(acb(lo), 'r'), acb(-lo * d1.mid() / c0.mid()))
    fac = 0.03
    while lo < 1000:
        if abs(y) > 1.5:
            y, chart, last = 1 / y, 'w' if chart == 'r' else 'r', 1 / last
        c, dl = lo * (1 + fac), lo * fac * 1.0000001
        start = krawczyk(*eqs(acb(lo), chart), mid(y), 1e-60)[0]
        need(last.contains(start), 'chain')
        yc = mid(y)
        for k in range(1, 5):
            z = acb(lo + (c - lo) * k / 4)
            yc = newton(*eqs(z, chart), yc)
        try:
            X, M = bound(c, 7 * dl, yc, chart)
        except ArithmeticError:
            fac /= 2
            need(fac > 1e-4, 'cells')
            continue
        need(X.contains(start), 'start of the cell')
        N, z = 41, acb_poly([c, 1])
        centre = krawczyk(*eqs(acb(c), chart), yc, 1e-70)[0]
        need(X.contains(centre), 'Taylor centre left the continued sheet')
        Y = acb_poly([centre])
        for _ in range(6):
            q = parts(z, Y, chart)
            Y = acb_poly((Y - trunc(q[0], N) * inverse(trunc(q[1], N), N)).coeffs()[:N])
        q = parts(z, Y, chart)
        V = trunc(trunc(q[2], N) * inverse(trunc(q[3], N), N), N).coeffs()
        t, slope = arb(0, dl), arb(0)
        for j in range(N - 1, 0, -1):
            slope = slope * t + j * V[j].real
        # rest: sum_{j >= N} j M (7 dl)^-j dl^(j-1)
        slope -= M / arb(dl) * N * arb(7)**-N / (1 - arb(1) / 7)**2
        need(slope > 0, f'velocity not increasing near {c}')
        last, cells = X, cells + 1
        hi = lo * (1 + 2 * fac)
        need(c + dl >= hi and c - dl <= lo, 'cover')
        y = newton(*eqs(acb(hi), chart), yc)
        lo, fac = hi, min(0.03, fac * 1.5)
    # beyond: v = h/s^2, v_s = -(2h - s h')/s^3, h analytic for |s| < 0.2
    s0 = arb(1000)**(arb(-1) / 3)
    z = ball(acb(0), 0.2)
    s2, s4 = z * z, z**4
    s6 = z**6

    def F(t, s2=s2, s4=s4, s6=s6):
        return (((1 + a0 * s6) * t + b1 * s4) * t + s2 * (1 + c0 * s6)) * t + 1 + d1 * s6

    def G(t):
        return (3 * (1 + a0 * s6) * t + 2 * b1 * s4) * t + s2 * (1 + c0 * s6)
    X = krawczyk(F, G, acb(-1), 1e-60)[1]
    dev = arb(up(G(X) / (1 + al * s6 + be * s2 * X) - 3))
    need(2 * (3 - dev) - s0 * dev / (arb('0.2') - s0) > 0, 'near infinity')
    end = krawczyk(*eqs(acb(lo), chart), y, 1e-60)[0]
    end = end if chart == 'r' else 1 / end
    need(X.contains(end * arb(lo)**(arb(-1) / 3)), 'the same real root near infinity')
    return cells


def trunc(P, n):
    return acb_poly(P.coeffs()[:n])


def inverse(P, n):
    """Power series 1/P up to degree n - 1."""
    Q, m = acb_poly([1 / P.coeffs()[0]]), 1
    while m < n:
        m = min(2 * m, n)
        Q = trunc(Q * (2 - trunc(trunc(P, m) * Q, m)), m)
    return Q


def algebra():
    """The formula for the difference of two sheets, against the roots, and the genus-independent series."""
    rng, worst = np.random.default_rng(3), 0
    for _ in range(200):
        a0, b1, c0, d1, al, be = rng.normal(size=6)
        z = complex(*rng.normal(size=2))
        A, B, C, D = z * z + a0, b1 * z, z * z + c0, z**3 + d1 * z
        r, a, t = np.roots([A, B, C, D])

        s = (r - a) * A * (3 * A * t * t + 2 * B * t + C)       # a square root of the discriminant
        Q = B * B * C * C - 4 * A * C**3 - 4 * D * B**3 - 27 * A * A * D * D + 18 * A * B * C * D
        two = [(z * z + al + be * z * q) / (3 * A * q * q + 2 * B * q + C) for q in (r, a)]
        val = (-(z * z + al) * (3 * A * t + B) + be * z * (2 * C + 3 * B * t + 3 * A * t * t)) / s
        worst = max(worst, abs(two[0] - two[1] - val) / (1 + abs(val)), abs(s * s - Q) / (1 + abs(Q)))
    return worst


def main():
    ok = True

    def report(name, good, text=''):
        nonlocal ok
        ok &= bool(good)
        print(('ok    ' if good else 'FAIL  ') + name, text, flush=True)
    w = algebra()
    report('difference of two sheets by the third root', w < 1e-8, f'{w:.1e}')
    x0 = [arb(s) for s in X0]
    # Enclose the intended decimal points, without rounding the centre
    # before dividing the finite differences by twice the step.
    with localcontext() as decimal_context:
        decimal_context.prec = 100
        pts = [X0] + [[str(Decimal(v) + (s * Decimal('1e-25') if i == j else 0)) for j, v in enumerate(X0)]
                      for i in range(4) for s in (1, -1)]
        bad = list(X0)
        bad[1] = str(Decimal(X0[1]) * Decimal('1.0001'))
    with Pool(8) as po:
        R = po.map(task, [(X0, False)] + [(q, True) for q in pts] + [(bad, True)], chunksize=1)
    report('branch pattern in the polydisc, dividing on its real slice', True)
    big, J, Jbad = load(R[0]), [load(r) for r in R[1:10]], load(R[10])
    xc = [acb(a) for a in x0]
    # a polydisc in all six variables, and bounds there
    XB = [ball(a, RR) for a in xc]
    M = [arb(up(f)) for f in outputs(XB, big)]
    M = [M[0], M[1], M[2], M[3], M[4], M[5], M[0], M[1], M[6], M[7]]
    f0 = real_rows(outputs(xc, J[0]))
    D = []
    for i in range(6):
        row = []
        for k, s in enumerate((1, -1)):
            y = [acb(arb(pts[1 + 2 * i + k][j])) if i < 4 else acb(x0[j] + (s * HH if i == j else 0)) for j in range(6)]
            row.append(real_rows(outputs(y, J[1 + 2 * i + k] if i < 4 else J[0])))
        D.append([(a - b) / (2 * HH) for a, b in zip(*row)])
    rr = arb("9.9e-10")  # strict interior of the evaluated polydisc
    # difference error 2 M h^2/R^3, and variation over the box: 6 DEL * 8 M/R^2
    err = [m * (2 * HH**2 / rr**3 + 48 * DEL / rr**2) for m in M]
    Jx = [[D[i][k] + arb(0, float(err[k].upper()) * 1.0001) for i in range(6)] for k in range(10)]
    A = arb_mat(Jx[:6])
    Y = arb_mat([[A[a, b].mid() for b in range(6)] for a in range(6)]).inv()
    Y = arb_mat([[Y[a, b].mid() for b in range(6)] for a in range(6)])

    def test(f):
        shift = Y * arb_mat([[a] for a in f[:6]])
        E = arb_mat([[int(a == b) for b in range(6)] for a in range(6)]) - Y * A
        return max((abs(shift[a, 0]) + DEL * sum((abs(E[a, b]) for b in range(6)), arb(0))).upper() for a in range(6))
    radius = t = test(f0)
    need(radius < arb('9e-47'), 'row bound in IV')
    report('Krawczyk test in the box of radius 1e-34', t < DEL, f'image radius {t.str(5)}')
    t = test(real_rows(outputs([acb(arb(s)) for s in bad], Jbad)))
    report('control: the test fails at a perturbed point', t > DEL, t.str(5))
    var = [6 * DEL * 2 * m / rr for m in M]
    val = [a + arb(0, float(b.upper()) * 1.0001) for a, b in zip(f0, var)]
    report('v0 and v10 are not zero', val[9] > 0 and val[8] > 0, f'v0 = {val[9].str(15)}, v10 = {val[8].str(15)}')
    report('hence contact eleven, a11', True, (val[8] * val[9]**10 / 11).str(12))
    e6 = arb_mat([[int(a == 5)] for a in range(6)])
    w = A.solve(e6)
    d = [sum((Jx[k][i] * w[i, 0] for i in range(6)), arb(0)) for k in (6, 7)]
    slope = d[1] / val[7] - d[0] / val[6]
    report('period ratio varies along v2 = v4 = v6 = 0', not slope.contains(0),
           f'ratio {(val[7] / val[6]).str(15)}, d log(ratio)/dv8 = {slope.str(10)}')
    need(arb('1e-8') < slope < arb('2e-8'), 'logarithmic slope in IV')
    need(arb('.36') < val[9] < arb('.37') and 5e8 < val[8] < 6e8, 'bounds for v')
    need(arb('3.68') < val[7]/val[6] < arb('3.69'), 'period ratio')
    box = [acb(a + arb(0, DEL)) for a in x0]
    cells = monotone(box, velocity(box, 32))
    report('the velocity has no other critical point', True, f'{cells} cells')
    print(f'ALL PASS radius {radius.str(4)}, log slope {slope.str(6)}, {cells} cells' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())

"""#393. Interval variational equations at the contact-eleven curve of Dispersion 6.3.

Add (l*z, m, n*z, o) to the four polynomial coefficients A,B,C,D
and (eta*z+theta*r) to the numerator of dk. All six columns break
the symmetry. Differentiate along the moving branch paths, factoring
out the endpoint before division. At the real point use z as parameter,
and the reciprocal of dk/dz for velocity. All six inputs to Dispersion 6.3
range over its whole certified box. No finite differences in the proof.
"""
from multiprocessing import Pool

import numpy as np
import sympy as sp
from check_genus_four_maximal import (
    IU,
    X0,
    branch_values,
    coef,
    inverse,
    need,
    segment,
    trunc,
)
from flint import acb, acb_poly, arb, arb_mat
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss


def box():
    return [acb(arb(s)+arb(0, arb('1e-34'))) for s in X0]


def variation(x, us, i, disc):
    p, alpha, beta = x[:4], x[4], x[5]
    upper = [IU*(-u).sqrt() for u in us]
    roots = upper+[-y for y in upper]
    speed = []
    for y in roots:
        a, b, c, d = coef(p, y)
        # Partial derivatives of the discriminant, times the perturbation.
        cols = [y*(-4*c**3-54*a*d*d+18*b*c*d), 2*b*c*c-12*b*b*d+18*a*c*d,
                y*(2*b*b*c-12*a*c*c+18*a*b*d), -4*b**3-54*a*a*d+18*a*b*c]
        denom = 2*y*disc.derivative()(y*y)
        need(not denom.contains(0), 'branch derivative')
        speed.append([-v/denom for v in cols])

    def values(z, t, g):
        a, b, c, _ = coef(p, z)
        fr = (3*a*t+2*b)*t+c
        fz = 2*z*(t**3+t)+p[1]*t*t+3*z*z+p[3]
        need(not fr.contains(0), 'third root derivative')
        U, V = -3*a*t-b, 2*c+3*t*(b+a*t)
        N = (z*z+alpha)*U+beta*z*V
        change = []
        for j in range(4):
            scale = speed[i][j]/roots[i]
            dz = z*scale
            # Delta(0) has zero first derivative in all four directions.
            # The factor 1-z/e_i stays constant at fixed s.
            log = scale
            for k, y in enumerate(roots):
                if k != i:
                    need(not (y-z).contains(0), 'other branch')
                    log += (dz-z*speed[k][j]/y)/(2*(y-z))
            da = 2*z*dz+(z if j == 0 else 0)
            db = p[1]*dz+int(j == 1)
            dc = 2*z*dz+(z if j == 2 else 0)
            dt = -(fz*dz+[z*t**3, t*t, z*t, 1][j])/fr
            dU = -3*(da*t+a*dt)-db
            dV = 2*dc+3*t*(db+da*t)+3*dt*(b+2*a*t)
            change.append(g*(log*N+2*z*dz*U+(z*z+alpha)*dU+beta*(dz*V+z*dV)))
        return change+[g*z*U, g*V]
    return values


def periods(i):
    x = box()
    disc, us = branch_values(x[:4])
    vals = segment(x[:4], us, i, disc.coeffs()[0], True, variation(x, us, i, disc))

    def encode(ball):
        result = ball.str(60)
        need(arb(result).contains(ball), 'outward rounding in worker transfer')
        return result
    return [(encode(z.real), encode(z.imag)) for z in vals]


def jets(x):
    a, b, c, d, alpha, beta = x
    z = acb_poly([0, 1])
    one = acb_poly([1])
    A, B, C, D = z*z+a, b*z, z*z+c, z*(z*z+d)
    r = acb_poly([0])
    # C(0) is a unit. Formal Newton doubles the order from one,
    # with inclusion arithmetic at each step. The residual is a sanity check.
    for _ in range(4):
        fr = (3*A*r+2*B)*r+C
        r = trunc(r-trunc(((A*r+B)*r+C)*r+D, 8)*inverse(fr, 8), 8)
    need(all(t.contains(0) for t in trunc(((A*r+B)*r+C)*r+D, 8).coeffs()), 'real root series')
    fr = (3*A*r+2*B)*r+C
    inv = inverse(z*z+alpha+beta*z*r, 8)
    out = []
    for j, term in enumerate([z*r**3, r*r, z*r, one, 0*one, 0*one]):
        dr = trunc(-term*inverse(fr, 8), 8)
        dfr = (6*A*r+2*B)*dr+[3*z*r*r, 2*r, z, 0, 0, 0][j]
        dn = beta*z*dr+[0, 0, 0, 0, z, r][j]
        dv = trunc((dfr-fr*inv*dn)*inv, 8)
        out.append([dv[i].real for i in (1, 3, 5, 7)])
    return [list(row) for row in zip(*out)]


def sampled(params):
    """Independent direct integration on the nonsymmetric curve, and a
    Cauchy circle for the Taylor coefficients. No derivative formulas."""
    a, b, c, d, alpha, beta = map(float, X0)
    l, m, n, o, eta, theta = params

    def coeff(z):
        return z*z+l*z+a, b*z+m, z*z+n*z+c, z**3+d*z+o

    def follow(z, root):
        for frac in np.arange(1, 25)/24:
            A, B, C, D = coeff(frac*z)
            for _ in range(6):
                root = root-(((A*root+B)*root+C)*root+D)/((3*A*root+2*B)*root+C)
        assert np.max(abs(((A*root+B)*root+C)*root+D)) < 1e-13
        return root

    A, B, C, D = coeff(Polynomial([0, 1]))
    delta = B**2*C**2-4*A*C**3-4*B**3*D-27*A**2*D**2+18*A*B*C*D
    roots = delta.roots()
    upper = sorted((e for e in roots if e.imag > 0), key=lambda e: e.real)
    assert len(upper) == 5
    points, weights = leggauss(80)
    s = (1+points)/2
    values = []
    for e in upper:
        z = e*(1-s*s)
        t = follow(z, 1j*np.sqrt(c/a))
        A, B, C, D = coeff(z)
        sqrt = 1j*np.sqrt(-delta(0))*s
        for y in roots:
            if y != e:
                sqrt *= np.sqrt(1-z/y)
        N = -(z*z+alpha+eta*z)*(3*A*t+B)+(beta*z+theta)*(2*C+3*t*(B+A*t))
        values.append(weights@(N*e*s/sqrt))
    diffs = np.array(values)[[3, 4, 1, 0]]-values[2]
    circle = .04*np.exp(2j*np.pi*np.arange(128)/128)
    r = follow(circle, 0.)
    A, B, C, D = coeff(circle)
    v = ((3*A*r+2*B)*r+C)/(circle**2+alpha+beta*circle*r+eta*circle+theta*r)
    coeffs = [np.mean(v/circle**j).real for j in (1, 3, 5, 7)]
    return np.r_[diffs[:2].imag, coeffs, diffs[:2].real, diffs[2:].imag, diffs[2:].real]


def crosscheck(intervals):
    step = 1e-8
    cols = [(sampled(h)-sampled(-h))/(2*step) for h in step*np.eye(6)]
    J = np.array(cols).T
    assert np.max(abs(J[8:10]+J[:2])) < 1e-4
    assert np.max(abs(J[10:]-J[6:8])) < 1e-4
    approx = np.array([[float(z.mid()) for z in row] for row in intervals])
    err = np.max(abs((approx-J[:8])/(1+abs(approx))))
    dets = [np.linalg.det(J[:6]), np.linalg.det(J[[0, 1, 2, 3, 6, 7]])]
    print('finite differences', err, dets)
    assert err < .001, (err, dets)
    assert max(abs(dets[0]/(-5.598130e25)-1), abs(dets[1]/3.271244e13-1)) < .001
    # Degree nine, coefficient of degree eight removed. At a sixfold
    # root the tangent polynomials are (k-h)^5 times degrees 0,1,2.
    k, h = sp.symbols('k h')
    cols = [sp.Poly((k-h)**5*k**j, k) for j in (2, 1, 0)]
    coeff = sp.Matrix([[p.nth(i) for p in cols] for i in (7, 6, 4)])
    assert coeff.det() == -5*h and coeff.subs(h, 0).det() == 0
    roots = [1]*6+[-1, -2, -3]
    assert sum(roots) == 0 and max(roots.count(j) for j in roots) == 6
    assert sp.Poly((k-h)**8*(k+8*h), k).nth(7) == -36*h**2


def main():
    with Pool(3) as po:
        data = po.map(periods, (0, 1, 3))
    k0, k1, k2 = [[acb(arb(a), arb(b)) for a, b in row] for row in data]
    delta = [[v-u for u, v in zip(k0, k)] for k in (k1, k2)]
    P = [[z.imag for z in row] for row in delta]
    Q = [[z.real for z in row] for row in delta]
    V = jets(box())
    det = arb_mat(P+V).det()
    minor = arb_mat(P+V[:2]+Q).det()
    print('det', det, 'minor', minor)
    need(not det.contains(0) and not minor.contains(0), 'period or velocity rank')
    need(arb('-5.60e25') < det < arb('-5.59e25'), 'determinant enclosure')
    need(arb('3.27e13') < minor < arb('3.28e13'), 'minor enclosure')
    crosscheck(P+V+Q)
    print(f'ALL PASS determinant {det.str(7)}, minor {minor.str(7)}')


if __name__ == '__main__':
    main()

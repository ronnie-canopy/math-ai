"""#376. Quartic contact at genus two, and the transition in curvature.

Exact two-mode expansion with an arbitrary second harmonic of q, closure
Jacobian, four simple branch values and transition curvature. Numerically
close harmonics 2 to 5 in symmetric Fourier sections, tune with analytic
eigenvector derivatives, compare lax3 monodromy. A finite residual alone
does not prove closure at all indices or the global maximum.
"""
import math

import numpy as np
import sympy as sp
from lax3 import monodromy
from scipy.optimize import root


def exact():
    e, s, eta, h, z, y, t, b, m, j = sp.symbols('e s eta h z y t b m j')
    k = -m/2+sp.I*b
    p = k+j
    eq = sp.expand(p**3-p/4-sp.I*b*(4*m**2-1)/6-j*(j-m)*(p+2*sp.I*b))
    assert sp.rem(eq, b**2-(m**2-1)/12, b) == 0
    jac = sp.Matrix([[(3*k**2-sp.Rational(1, 4))/m**2, -1, 0, 0],
                     [(3*(k+m)**2-sp.Rational(1, 4))/m**2, -1, 0, 0],
                     [0, 0, -sp.I*b/m, -1], [0, 0, sp.I*b/m, -1]])
    assert sp.simplify(jac.det()+12*b**2/m**2) == 0
    x = [e*s+sp.Rational(i, 2) for i in (-3, -1, 1, 3)]
    a = sp.diag(*(v**3-(sp.Rational(1, 4)-eta*e**2)*v for v in x))
    for i in range(3):
        a[i, i+1] = a[i+1, i] = -e/2
    for i in range(2):
        a[i, i+2] = a[i+2, i] = -h*e**2*(x[i]+x[i+2])/2
    for sign in (1, -1):
        en = e*(s+sign)/2+e**3*z
        det = sp.Poly((a-en*sp.eye(4)).det(method='berkowitz'), e)
        assert min(det.monoms()) == (4,)
        f = sp.solve(det.nth(4), z)[0]
        g = s**3+sign*(3*s**2+eta-sp.Rational(1, 6))**2/4
        assert sp.diff(f-g, s, 2).expand() == 0
        pt = {s: -sp.Rational(sign, 9), eta: sp.Rational(5, 18)}
        assert all(sp.diff(f, s, n).subs(pt) == 0 for n in (2, 3))
        assert sp.diff(f, s, 4) == 54*sign
        assert sp.Matrix([sp.diff(f, s, n) for n in (2, 3)]).jacobian([s, eta]).det() == -162
    branch = s**2/4-(9*y**4+1)/4
    assert sp.discriminant(branch, s) == (9*y**4+1)/4
    g = sp.sqrt(1+9*t**4)/2
    assert sp.simplify(sp.diff(g, t, 2)-27*t**2*(1+3*t**4)/(1+9*t**4)**sp.Rational(3, 2)) == 0
    print('Exact closure, tuning, fourth derivative, curvature and branch values OK')


def matrix(x, e, eta, tail):
    a = np.diag(x**3-(.25-eta*e**2)*x)
    d = np.diag(3*x**2-(.25-eta*e**2))
    for j, v in enumerate([e/2, *tail], 1):
        i = np.arange(len(x)-j)
        vq, vp = (v, 0.) if j % 2 == 0 else (0., v)
        a[i, i+j] = a[i+j, i] = -vp-vq*(x[i]+j/2)
        d[i, i+j] = d[i+j, i] = -vq
    return a, d


def derivatives(k, e, eta, tail, size=10):
    x = np.arange(-size, size)+.5+k
    a, d = matrix(x, e, eta, tail)
    w, v = np.linalg.eigh(a)
    # Taylor recursion in the gauge of fixed projection onto v[:, size].
    diag = w[size]-w
    diag[size] = np.inf
    q = [v[:, size]]
    coeff = []
    for n in range(1, 5):
        r = d@q[n-1]
        if n >= 2:
            r += 3*x*q[n-2]
        if n >= 3:
            r += q[n-3]
        coeff.append(q[0]@r)
        for i in range(1, n+1):
            r -= coeff[i-1]*q[n-i]
        q.append(v@((v.T@r)/diag))
    return np.array([w[size], *(math.factorial(i)*c for i, c in enumerate(coeff, 1))])


def block(m, e, eta, tail, dx, dy):
    b = np.sqrt((m*m-1)/12)
    j = np.arange(-9, m+10)
    x = j-m/2+1j*(b+dx/m)
    a, _ = matrix(x, e, eta, tail)
    a -= np.eye(len(x))*1j*(b*(4*m*m-1)/6+m*dy)
    keep = (j == 0) | (j == m)
    cross = a[keep][:, ~keep]
    return (a[keep][:, keep]-cross@np.linalg.solve(a[~keep][:, ~keep], cross.T))/m


def tune(e):
    def equations(v, full=False):
        s, eta = v[:2]
        tail = v[2:6]
        vals = derivatives(e*s, e, eta, tail)
        out = [vals[2]/e, vals[3]]
        matrices = []
        for m in range(2, 6):
            a = block(m, e, eta, tail, *v[2*m+2:2*m+4])
            matrices.append(a)
            out.extend([a[0, 0].real, a[0, 0].imag, a[0, 1].real if m % 2 else a[0, 1].imag])
        return (vals, np.max(np.abs(matrices))) if full else out
    start = np.zeros(14)
    start[:3] = [-1/9, 5/18, -e**2/3]
    sol = root(equations, start, tol=1e-9)
    vals, err = equations(sol.x, True)
    s, eta = sol.x[:2]
    tail = sol.x[2:6]
    assert err < 2e-10 and max(abs(vals[2:4])) < 2e-7
    assert max(abs(s+1/9), abs(eta-5/18), abs(tail[0]/e**2+1/3)) < 4*e**2
    assert abs(e*vals[4]-54) < 500*e**2
    assert np.max(abs(vals[2:4]-derivatives(e*s, e, eta, tail, 12)[2:4])) < 4e-7
    a, b, c, d = tail
    pot = (lambda x: .25-eta*e**2+2*a*np.cos(2*x)+2*c*np.cos(4*x),
           lambda x: -4*a*np.sin(2*x)-8*c*np.sin(4*x),
           lambda x: e*np.cos(x)+2*b*np.cos(3*x)+2*d*np.cos(5*x), lambda x: 0.)
    mult = np.linalg.eigvals(monodromy(vals[0], 0., pot, period=2*np.pi))
    assert np.min(abs(mult+np.exp(2j*np.pi*e*s))) < 2e-8
    print(f'eps={e} s={s:.7f} eta={eta:.7f} scaled fourth={e*vals[4]:.6f} residual={err:.2g}')


def main():
    exact()
    assert abs(derivatives(.1, 0., 0., [])[3]-6) < 1e-12
    for e in (.08, .04, .02):
        tune(e)
    print('ALL PASS')


if __name__ == '__main__':
    main()

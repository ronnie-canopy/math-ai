"""Exact tests for discrete_2_return_moments.tex.

Compare lattice paths, a Laurent recurrence from Bloch determinants and
the finite inverse. No finite ring, which could falsely count winding paths.
Use centered moments only in the scalar inverse. The two-site inverse uses
the original generator, including its holding rates. Check all real examples
by sign brackets and a polynomial calculation, without rounded roots.
Separately sample the stability estimates on homogeneous walks using FFTs
on a periodic ring and the one-step contraction on a nonconstant cell.
"""

from collections import defaultdict

import numpy as np
import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx
from scipy.linalg import expm

z, w, x = sp.symbols("z w x")
R = sp.Rational
ONE = [1, 1, 1]


def paths(b, c, d, forward=ONE, n=11):
    """Entry (0,j) of each power as a finite support row."""
    row = defaultdict(int, {0: 1})
    rows = [row]
    for _ in range(n):
        new = defaultdict(int)
        for j, value in row.items():
            for shift, rates in [(1, forward), (0, b), (-1, c), (-2, d)]:
                new[j+shift] += value*rates[j % 3]
        rows.append(new)
        row = new
    return rows


def invariants(b, c, d):
    cell = sp.Matrix([[b[0], 1+d[0]/w, c[0]/w], [c[1], b[1], 1+d[1]/w],
                      [w+d[2], c[2], b[2]]])
    H = z*sp.eye(3)-cell
    F = sp.expand(-w**2*H.det())
    A = sp.expand(w*H[1:, 1:].det())
    _, u, v, l = sp.Poly(-F.coeff(w, 2), z).all_coeffs()
    _, a, r = sp.Poly(A.coeff(w, 1), z).all_coeffs()
    return (u, v, l, a, r, F.coeff(w, 1).coeff(z, 1),
            F.coeff(w, 1).subs(z, 0), -A.subs(w, 0), F.subs(w, 0))


def laurent(data, n=11):
    """Multiply out the entire denominator, avoiding a truncated inverse formula."""
    u, v, l, a, r, d, e, k, W = data
    rows = []
    for i in range(n+1):
        row = defaultdict(int)
        if i < 3:
            row[0] = [1, a, r][i]
        if i == 2:
            row[-1] = -k
        for step, shift, coef in [(1, 0, -u), (2, 0, -v), (3, 0, -l),
                                  (3, 1, 1), (2, -1, d), (3, -1, e), (3, -2, W)]:
            if step <= i:
                for j, value in rows[i-step].items():
                    row[j+shift] += value*coef
        rows.append(row)
    return rows


def compressed(rows, walk):
    b = rows[3][3] if walk else 1
    _, m, n, q, r = [sp.sympify(row[0]) for row in rows[:5]]
    u = m-R(rows[4][3], b)
    v = (m*(q+u*n)-r-u*q)/(n-m*m)
    l = -q-u*n-v*m
    a, h = m+u, n+u*m+v
    y0, y1, y2 = [b*row[-3] for row in rows[2:5]]
    mat = sp.Matrix([[1, 0, -1], [a, 1, -u], [h, a, -v]])
    assert mat.det() == n-m*m
    d, e, k = mat.inv()*sp.Matrix([y0, y1+2*u*y0, y2+2*u*y1+(u*u+2*v)*y0])
    W = l*b*b-e*b-b**3 if walk else rows[3][-6]
    return u, v, l, a, h, d, e, k, W


def check_compressed():
    for b, c, d in [([0, 1, 1], [6, 6, 5], [6, 3, 3]),
                    ([-4, -3, 2], [5, 5, 4], [1, 3, 2]),
                    ([1, 1, 1], ONE, ONE), ([2, 5, -3], [1, -4, 0], [2, -3, 1])]:
        rows = paths(b, c, d)
        data = invariants(b, c, d)
        assert compressed(rows, False) == data
        verify(rows, data, sp.Integer(1))
        if c == d == ONE:
            for n, row in enumerate(rows):
                assert row[0] == sp.expand((w+1+1/w+1/w**2)**n).coeff(w, 0)
    for f, c, d in [(ONE, ONE, ONE), ([3, 1, 2], [2, 5, 3], [7, 4, 2]),
                    ([5, 2, 1], [6, 3, 2], [2, 3, 1])]:
        b = [-f[i]-c[i]-d[i] for i in range(3)]
        rows = paths(b, c, d, f)
        data = invariants(b, [c[i]*f[i-1] for i in range(3)],
                          [d[i]*f[i-1]*f[i-2] for i in range(3)])
        assert compressed(rows, True) == data
        verify(rows, data, sp.Integer(sp.prod(f)))
    print("compressed: 4 monic arrays and 3 walks through order 11")


def verify(rows, data, multiplier):
    for n, cell in enumerate(laurent(data)):
        for j in range(-2*n//3, n//3+1):
            assert rows[n][3*j] == cell[j]*multiplier**j


def check_rank():
    """Nine selected data have rank nine. All data of order <=3 have rank <=7."""
    var = sp.symbols("r:9")
    c, d = var[3:6], var[6:]
    for walk in (False, True):
        f = var[:3] if walk else ONE
        b = [-f[i]-c[i]-d[i] for i in range(3)] if walk else var[:3]
        rows = paths(b, c, d, f, n=4)
        selected = [(n, 0) for n in range(1, 5)] + [(4, 3), (3, 3 if walk else -6)]
        selected += [(n, -3) for n in range(2, 5)]
        low = [(n, j) for n in range(1, 4) for j in range(-6, 4, 3) if j in rows[n]]
        point = dict(zip(var, range(1, 10), strict=True))
        for indices, rank in [(selected, 9), (low, 7 if walk else 6)]:
            mat = sp.Matrix([rows[n][j] for n, j in indices]).jacobian(var)
            assert mat.subs(point).rank() == rank


def eliminant(data):
    """Keep both successive resultants in the same exact ring QQ[w,x,z]."""
    w, x, z = fmpq_mpoly_ctx.get(("w", "x", "z")).gens()
    u, v, l, a, r, d, e, k, W = (fmpq(int(c.p), int(c.q)) for c in map(sp.Rational, data))
    F = w**3-(z**3+u*z**2+v*z+l)*w**2+(d*z+e)*w+W
    P = F.resultant(x*F.derivative("w")-(w*(z**2+a*z+r)-k), "w")
    assert P.degrees() == (0, 3, 9)
    return P


def scalar(ms):
    """Input m0,...,m9. Return the quadratic and both invariant tuples."""
    _, m1, p, q, r = ms[:5]
    assert m1 == 0 and p
    v, l = -(r+x*q)/p, -q-p*x
    T = [1, x, v, l]
    B = [sum(t*ms[i-j] for j, t in enumerate(T)) for i in range(5, 10)]
    L = [sp.expand(sum(t*B[i-j] for j, t in enumerate(T[:i+1]))) for i in range(5)]
    d, e = L[2]/(2*p), L[1]/2
    k = 2*d-L[0]
    eq = sp.factor(L[3]-2*q*d-2*p*e)
    W = (L[4]-2*d*r-2*e*q)/3
    data = [x, v, l, x, v+p, d, e, k, W]
    return eq, [tuple(sp.cancel(y.subs(x, root)) for y in data) for root in sp.solve(eq, x)]


def signs(data):
    u, v, l, a, h, d, e, k, W = data
    U, A = z**3+u*z**2+v*z+l, z*z+a*z+h
    T = k*k-k*U*A+(d*z+e)*A**2+(W/k)*A**3
    assert W > 0 and k > 0
    for i, point in enumerate([-12, -4, R(-5, 2), R(-7, 4), R(-7, 5), R(49, 16), R(31, 10)]):
        assert (-1)**i*T.subs(z, point) > 0
    assert A.subs(z, R(-7, 5)) > 0 > A.subs(z, 0) and A.subs(z, R(31, 10)) < 0
    # The shifted operator at w=1 has all eigenvalues below 12 in real
    # part by Perron positivity and lack of a real root >=12.
    assert all(y > 0 for y in sp.Poly((U-d*z-e-W-1).subs(z, z+12), z).all_coeffs())
    cubic = w**3-U.subs(z, 12)*w**2+(12*d+e)*w+W
    assert sp.Poly(cubic, w).count_roots(0, sp.oo) == 2


def check_scalar():
    args = ([0, 1, 1], [6, 6, 5], [6, 3, 3])
    ms = [sp.Integer(row[0]) for row in paths(*args)]
    assert ms[:11] == [1, 0, 12, 24, 240, 987, 6402, 33396, 195648, 1096770, 6316065]
    for shift in [sp.Integer(0), -R(5885, 288)]:
        given = ms[:10]
        given[9] += shift
        eq, solutions = scalar(given)
        assert sp.expand(eq+24*(x+2)*(12*x+25)) == 0
        first, second = sorted(solutions, reverse=True)
        if not shift:
            assert first == invariants(*args)
        assert first == (-2, -16, 0, -2, -4, 69, 171, 15, 54+sp.sympify(shift)/3)
        assert second == (R(-25, 12), R(-95, 6), 1, R(-25, 12), R(-23, 6),
                          R(76793, 1152), R(1931, 12), R(8249, 576), R(1943, 36)+shift/3)
        moments = []
        for data in (first, second):
            signs(data)
            m = [row[0] for row in laurent(data)]
            assert m[:10] == given
            u, v, l, _, _, d, e, k, W = data
            T = [1, u, v, l]
            lhs = sum(y*t*m[10-i-j] for i, y in enumerate(T) for j, t in enumerate(T))
            assert lhs == 2*d*m[5]+2*e*m[4]-3*u*W+d*(2*d-k)
            moments.append(m)
        diff = [moments[1][i]-moments[0][i] for i in (10, 11)]
        assert diff[0] == R(5885, 1152)+R(shift, 4)
        if shift:
            assert diff[1] == R(118169, 3456)
        common = eliminant(first).resultant(eliminant(second), "x")
        assert common.degrees()[2] == 42-(10 if shift else 9)
        print(f"shift {shift}: differences at 10 and 11 = {diff}")
    # The bound also covers vanishing k and vanishing centered second moment.
    degenerate = invariants([1, 0, 3], [1, -1, 0], [1, 2, 2])
    assert degenerate[-2] == 0
    assert eliminant(degenerate).resultant(eliminant(first), "x") != 0


def stability():
    # The no-jump and three-forward-jump paths end at the same residue.
    rates = [(1.1, 0.9, 0.6), (1.2, 1.5, 1.), (0.8, 1., 1.3)]
    lower = np.exp(-max(map(sum, rates)))*min(1., np.prod([r[0] for r in rates])/6)
    for theta in np.linspace(0, np.pi, 31):
        cell = np.zeros((3, 3), complex)
        for i, row in enumerate(rates):
            cell[i, i] = -sum(row)
            for shift, rate in zip((1, -1, -2), row, strict=True):
                q, j = divmod(i+shift, 3)
                cell[i, j] += rate*np.exp(1j*q*theta)
        assert np.linalg.norm(expm(cell), np.inf) <= 1-lower*(1-np.cos(theta))/2+1e-13

    # Exact cyclic Fourier symbol. Use a multiple of three and track the
    # moving mean to avoid splitting the packet at the cut.
    n = 3*8192
    wgrid = np.exp(2j*np.pi*np.arange(n)/n)
    symbol = wgrid+1/wgrid+1/wgrid**2-3
    for eps in [1/8, 1/16, 1/32]:
        for time in [1, 16, 256, round(144/eps**2)]:
            def packet(delta, time=time):
                coeff = np.fft.fft(np.exp(time*(symbol+delta*(wgrid-1))))/n
                assert np.max(np.abs(coeff.imag)) < 1e-10
                return np.roll(coeff.real, 2*time)
            start, end = packet(0), packet(eps)
            assert np.max(abs(start-end)) < eps
        visible = (np.arange(n)+time) % 3 == 0
        window = (np.abs(np.fft.fftfreq(n)*n) < eps*time/2) & visible
        mass_gap = sum(start[window]-end[window])
        assert mass_gap > 0.29
        print(f"eps {eps}: peak gap {np.max(abs(start-end)):.5g}, visible window gap {mass_gap:.4g}")


def main():
    check_compressed()
    check_rank()
    check_scalar()
    stability()
    print("ALL PASS")


if __name__ == "__main__":
    main()

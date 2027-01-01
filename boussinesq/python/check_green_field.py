"""Exact tests for notes/three-sheets.md, including reconstruction from truncated data."""
from itertools import accumulate, pairwise, product

import sympy as sp
from flint import ctx, fmpq_series

z, y, w, u = sp.symbols("z y w u")


def test_weyl_phases():
    # A physical root cannot be real on any complementary interval.
    # Use phase exponents modulo six in units of pi/3.
    for length in range(1, 11):
        for multiplicities in product([1, 2], repeat=length):
            shifts = list(accumulate(multiplicities, initial=0))
            choices = [k for k in range(3) if all((2*k+j) % 3 for j in shifts)]
            alternating = all(a != b for a, b in pairwise(multiplicities))
            assert len(choices) == int(alternating)
            if length >= 2 and set(multiplicities) == {1}:
                assert not choices


def scaled(poly, weight):
    """t^weight poly(t^-3)."""
    coefficients = [0] * (weight + 1)
    for (j,), c in sp.Poly(poly, z).terms():
        assert 3*j <= weight
        coefficients[weight - 3*j] = int(c)
    return fmpq_series(coefficients)


def recover(data, d):
    # Multiply the known series by 1+q1*u+...+qd*u^d, u=1/z.
    # Require vanishing at orders d+1 through 2d. Allow common factors.
    a = sp.Matrix(d, d, lambda i, j: data[d+i-j])
    q, params = a.gauss_jordan_solve(-sp.Matrix(data[d+1:]))
    q = [1, *q.subs(dict.fromkeys(params, 0))]
    num = sum(sum(q[j]*data[i-j] for j in range(i+1))*u**i for i in range(d+1))
    return sp.cancel(num / sum(c*u**j for j, c in enumerate(q))).subs(u, 1/z)


def test_model(m, s, t_poly, f_poly, alpha, bound):
    disc = sp.Poly(-4*s**3 - 27*t_poly**2, z)
    assert disc.degree() == 2*m
    assert disc.is_sqf if s != 0 else sp.Poly(t_poly, z).is_sqf
    p = y**3 + s*y - t_poly
    resultant = sp.resultant(p, (3*y**2+s)*w-f_poly*y-alpha, y)
    cubic = sp.Poly(resultant, w)
    assert cubic.LC() == -disc.as_expr() and cubic.nth(2) == 0

    # Compare the discriminants including square factors. The resultant
    # cubic has leading coefficient -disc, hence the fourth power scaling.
    h = 3*alpha*y - f_poly*(2*s+3*y**2)
    norm = sp.resultant(p, h, y)
    assert norm != 0
    assert sp.expand(cubic.discriminant() - disc.as_expr()*norm**2) == 0

    ctx.cap = 12*bound+1
    a, b = scaled(s, 2*m), scaled(t_poly, 3*m)
    root = fmpq_series([1])
    for _ in range(ctx.cap.bit_length()):
        root -= (root**3 + a*root - b)/(3*root**2+a)
    assert not (root**3+a*root-b).coeffs()
    f = (scaled(f_poly, m)*root + scaled(alpha, 2*m))/(3*root**2+a)
    assert f[0] == f[1] == 0 and 3*f[2] == 1
    jet = fmpq_series([f[i] for i in range(12*bound-1)])
    assert all(jet[i] == 0 for i in range(0, 12*bound-1, 3))
    for j, series in [(1, -3*jet**2/2), (0, -jet**3)]:
        data = [sp.Rational(str(series[3*i])) for i in range(4*bound+1)]
        assert sp.cancel(recover(data, 2*bound)*cubic.LC() - cubic.nth(j)) == 0
    print(f"m={m}, S={s}, M={bound}: both rational coefficients recovered")


if __name__ == "__main__":
    test_weyl_phases()
    example = 4*(8*z+238)**3 - 27*(z**4-192*z**2-836*z+680)**2
    assert sp.Poly(example, z).count_roots() == 8
    assert sp.expand((u+u**2)**3 - 3*u**3*(u+u**2) - (u**3+u**6)) == 0
    for m, f_poly, alpha in [(2, 1, 0), (4, 1, z**2), (5, z, 1)]:
        for s in (0, z+1):
            test_model(m, s, z**m+z+1, f_poly, alpha, m)
    test_model(4, -8*z-238, z**4-192*z**2-836*z+680, 1, z**2, 5)

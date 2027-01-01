"""Paper 0, 12.5. Test the shortest terminal row segment for transported matrices.

Use exact free propagation and variable companion Taylor coefficients.
A vanishing entry at one point is insufficient. Check the entire polynomial
in x for the free obstruction, and truncate products only after convolution.
"""

import sympy as sp

x, t = sp.symbols("x t")


def product(a, b, k):
    return sum((a[i]*b[k-i] for i in range(k+1)), sp.zeros(a[0].rows))


def free(p):
    u = sp.Matrix(p, p, lambda i, j: int(j == i+1))
    n = sp.Matrix(p, p, lambda i, j: i if j == i+1 else 0)
    h = sp.zeros(p)
    for _ in range(p-2):
        h = h*h-n
    assert h*h-h == n
    e = sp.diag(1, *([0]*(p-1)))
    f = sp.eye(p)
    for i in range(1, p):
        f += x**i*u**i/sp.factorial(i)
    m = (f*(e+h)*f.subs(x, -x)).applyfunc(sp.expand)
    assert m.charpoly(t).as_expr().expand() == t**p-t**(p-1)
    assert (m.diff(x)-u*m+m*u).applyfunc(sp.expand).is_zero_matrix
    defect = (m*m-m).applyfunc(sp.expand)
    assert defect == n+x*u**2
    assert n.rank() == p-2
    if p >= 3:
        assert defect[0, 2] == x and defect[0, 3:].is_zero_matrix
        assert h.rank() == p-2


def variable(p):
    # Direct and dual fundamental solutions from different recurrences.
    u = sp.zeros(p)
    for i in range(p-1):
        u[i, i+1] = 1
    for j in range(p):
        u[-1, j] = (j+1)*(x**2-j*x+2)
    coeff = [u.applyfunc(lambda a, k=k: a.coeff(x, k)) for k in range(3)]
    f, g = [sp.eye(p)], [sp.eye(p)]
    for k in range(2*p):
        if k >= len(coeff):
            coeff.append(sp.zeros(p))
        f.append(product(coeff, f, k)/(k+1))
        g.append(-product(g, coeff, k)/(k+1))
    for k in range(2*p+1):
        assert product(g, f, k) == (sp.eye(p) if k == 0 else sp.zeros(p))
    # Middle coordinate projector has simultaneous scalar zeros for p >= 3.
    e = sp.zeros(p)
    e[1, 1] = 1
    m = [product([a*e for a in f], g, k) for k in range(2*p+1)]
    for k, a in enumerate(m):
        assert product(m, m, k) == a
    if p >= 3:
        assert f[0][0, 1] == g[0][1, -1] == 0
        # A rank-one nilpotent defect with a high-order zero in the corner.
        n = sp.zeros(p)
        n[-1, 0] = 1
        assert (e-n)**2-(e-n) == n
        rows = [product([a*n for a in f], g, k)[0, 2:] for k in range(2*p)]
        for j in range(3, p+1):
            order = p+j-2
            assert all(a[j-3] == 0 for a in rows[:order])
            assert rows[order][j-3] != 0


def moments(p):
    # All supports of a lowest nonzero homogeneous term of rank <= p-2.
    from itertools import combinations

    for d in range(2*p-1):
        js = range(max(0, d-p+1), min(d+1, p))
        k = max(0, d-p-1)
        r = min(p-2, len(js))
        for support in combinations(js, r):
            a = sp.Matrix([[sp.binomial(j, k+i) for j in support] for i in range(r)])
            assert k+r-1 <= min(p-3, d)
            assert a.det() != 0


def main():
    for p in range(2, 9):
        free(p)
        variable(p)
        if p >= 3:
            moments(p)
    print("p=2..8 free and variable jets, p=3..8 sharp examples and delayed detection")
    print("ALL PASS")


if __name__ == "__main__":
    main()

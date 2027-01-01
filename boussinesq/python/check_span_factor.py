"""Compare the full jet block with its reduced determinant and leading monomial.

The small symbolic checks extract the leading term independently. Larger
Toeplitz minors test the proposed coefficient ratio by exact integers.
"""

from itertools import pairwise
from math import comb, factorial, prod

import sympy as sp
from check_span_block_factor import block as claude_block
from check_span_block_factor import product as claude_product
from check_span_blocks import block, cross_check
from flint import fmpz_mat


def h(n, i):
    return comb(n-2+i, i) if i >= 0 else 0


def b(n, ell, i):
    return h(n, i)-ell*h(n, i-1)


def minor(n, ell, k):
    return int(fmpz_mat([[b(n, ell, n-k+i-j) for j in range(k)] for i in range(k)]).det())


def schur(n, k, t):
    a = n-k
    lam = [a]*(k-t)+[a-1]*t
    return int(fmpz_mat([[h(n, lam[i]-i+j) for j in range(k)] for i in range(k)]).det())


def ratios(n):
    for k in range(1, n):
        a = n-k
        c = [schur(n, k, t) for t in range(k+1)]
        for t in range(1, k+1):
            assert 0 < c[t-1] <= (n-1)*c[t]
            assert c[t-1]*(k-t+1)*(a+t-1) == c[t]*t*(2*a+t-2)
        assert sum(v*(-(n+1))**i for i, v in enumerate(c)) == minor(n, n+1, k)


def reduced(n, ell, weights, first_only):
    # Column polynomials y^f and row powers u after projecting out the numerator.
    def entry(l, u, k, f):
        if l < k or u < f:
            return 0
        if first_only:
            return weights[l-k]*b(n, ell, u-f) if l > k else 0
        if l == k:
            return -ell**(u-f)
        return weights[l-k]*sum(h(n, j)*ell**(u-f-j) for j in range(u-f+1))

    v = int(first_only)
    return [[entry(l, u, k, f) for k in range(1, n+1) for f in range(n-k+1-v)]
            for l in range(1, n+1) for u in range(n-l+v, n)]


def compare(n, e, q, weight=factorial):
    ell = n*e+1
    weights = [0]+[weight(i) for i in range(1, n)]
    scale = prod((q+1+e*i)**(i+1) for i in range(n))
    direct = int(block(n, e, q, weight).det())
    simpler = int(fmpz_mat(reduced(n, ell, weights, False)).det())
    assert abs(direct) == abs(scale*simpler)
    # Compare the coefficient of the lowest common scaling power.
    count = n*(n+1)//2
    vals = [int(fmpz_mat(reduced(n, ell, [v*w for w in weights], False)).det())
            for v in range(count+1)]
    t = sp.Symbol("t")
    poly = sp.Poly(sp.interpolate(list(enumerate(vals)), t), t)
    low = count-n
    assert all(poly.nth(i) == 0 for i in range(low))
    assert abs(poly.nth(low)) == abs(int(fmpz_mat(reduced(n, ell, weights, True)).det()))


def leading(n):
    ell = n+1
    w = sp.symbols(f"w0:{n}")
    det = sp.Matrix(reduced(n, ell, w, True)).det(method="domain-ge")
    power, coeff = sp.Poly(det, *w[:0:-1]).terms()[0]
    expected = [0]*n
    for k in range(1, (n+1)//2):
        expected[n+1-2*k] += n-2*k
        expected[1] += 2*k
    if n % 2 == 0:
        expected[1] += n//2
    assert tuple(expected[:0:-1]) == power
    assert abs(coeff) == abs(prod(minor(n, ell, k) for k in range(1, n)))
    print(f"N={n} leading powers {power}, coefficient {coeff}")


def tensor(n, e):
    ell = n*e+1
    weights = [0]+[factorial(n-2)//factorial(i-1) for i in range(1, n)]
    actual = int(fmpz_mat(reduced(n, ell, weights, True)).det())
    predicted = 1
    for k in range(1, n):
        corner = [[weights[max(0, n-1-i-j)] for j in range(k)] for i in range(k)]
        x = int(fmpz_mat(corner).det())
        assert abs(x) == prod(weights[n-1-i]*factorial(i) for i in range(k))
        predicted *= x*minor(n, ell, k)
    assert actual and abs(actual) == abs(predicted)
    if n <= 6:
        compare(n, e, e-1, weights.__getitem__)


def factorial_certificate(n):
    """Signed Euler reduction and all Newton coefficients starting at e=1."""
    d = n*(n-1)//2
    weights = [0]+[factorial(i) for i in range(1, n)]

    def coefficient(e):
        return int(fmpz_mat(reduced(n, n*e+1, weights, False)).det())

    assert int(claude_block(n, 2, 3).det()) == coefficient(2)*claude_product(n, 2, 3)
    if n <= 12:
        vals = [coefficient(e) for e in range(1, d+3)]
        sign = 1 if vals[0] > 0 else -1
        for _ in range(d+1):
            assert sign*vals[0] > 0
            vals = [b-a for a, b in pairwise(vals)]
        assert vals == [0]
        print(f"N={n}: {d+1} strict Newton coefficients of sign {sign:+d}")


def main():
    for n in range(3, 15):
        factorial_certificate(n)
    for n in range(3, 19):
        ratios(n)
        tensor(n, 1)
        tensor(n, 3)
    for n in range(3, 7):
        compare(n, 2, 1)
        leading(n)
        weights = [0]+[7*factorial(n-2)//factorial(i-1) for i in range(1, n)]
        cross_check(n, 1, weights.__getitem__)
    print("ALL PASS")


if __name__ == "__main__":
    main()

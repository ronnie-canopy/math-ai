"""#238. Real Green kernel and finite count for the prescribed odd-order law.
Exact causal vs split kernels, separated observation matrix and truncation.
"""
from itertools import product
from math import comb, factorial

import sympy as sp


def kernel(m):
    z = sp.symbols("z", positive=True)
    r = m//2
    raw = (z-1)**m / z**r
    removed = sum((-1)**j*comb(m, j)*z**(j-r) for j in range(r+1, m+1))
    causal = sum((-1)**j*comb(m, j)*z**(j-r) for j in range(r+1))
    assert sp.expand(raw-removed-causal) == 0
    assert sp.limit(causal, z, sp.oo) == (-1)**r*comb(m, r)
    # Smooth nonconstant test y1=exp(x+x^2), y2=y1 int 1/y1^2 via series.
    x = sp.symbols("x")
    y = sp.exp(x+x*x)
    integral = sp.integrate(sp.series(1/y**2, x, 0, m+1).removeO(), (x, 0, x))
    result = sp.series((y*integral)**m/factorial(m), x, 0, m+1).removeO()
    assert result == x**m/factorial(m)


def package(m):
    r = m//2
    N = m+2
    step = 2**(m+6)*N

    def entry(i, j):
        z = sp.Integer(step)**(2*i+1-2*j)
        return sum((-1)**k*comb(m, k)*z**(k-r)*(int(bool(i >= j))-int(k > r)) for k in range(m+1))
    T = sp.Matrix(N, N, entry)
    L = sp.Matrix(N, N, lambda i, j: int(bool(i >= j)))
    err = T-(-1)**r*comb(m, r)*L
    assert N*max(map(abs, err)) < sp.Rational(1, 4)
    # Endpoint constraints have a nonzero kernel, visible on observation rows.
    end = sp.Matrix(m+1, N, lambda i, j: sp.Integer(step)**(2*j*(i-r)))
    vec, = end.nullspace()
    assert end*vec == sp.zeros(m+1, 1)
    assert T*vec == sp.Matrix(N, 1, lambda i, _: sum(
        vec[j]*((sp.Integer(step)**(2*i+1-2*j)-1)**m) /
        sp.Integer(step)**((2*i+1-2*j)*r) for j in range(i+1)))
    assert 16*(T*vec).dot(T*vec) >= vec.dot(vec)


def groups():
    for seq in product((1, 2, 9, 60), repeat=7):
        total = subtotal = count = 0
        for x in seq:
            total += min(10, x)
            subtotal += min(10, x)
            if subtotal >= 20:
                assert subtotal < 30
                subtotal = 0
                count += 1
        assert total < 30*count+20
        # A fixed residue may miss all large blocks for a periodic ergodic law.
        for D in (2, 3, 5):
            parts = [sum(min(10, x) for x in seq[j::D]) for j in range(D)]
            assert sum(parts) == total and D*max(parts) >= total


def main():
    for m in (2, 4, 6, 8):
        kernel(m)
        package(m)
    groups()
    print("ALL PASS")


if __name__ == "__main__":
    main()

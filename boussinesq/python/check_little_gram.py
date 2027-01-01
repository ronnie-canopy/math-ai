"""The two-cusp determinant of notes/little.md (#105) is a constant times a known Gram determinant
(notes/little-gram.md).

Exact rational arithmetic, Z and its conjugate treated as independent rationals z, w (the identity is polynomial).
det[L_(a,j)(z^k)] = (-1)^N 2^(2 N^2) det[ [s^(2j-1) r^(2k-1)] g(s) g(r) exp(z s + t s^3 + w r + t r^3)/(2 + s + r) ],
g(s) = (1 + s/2)^N. Also with arbitrary extra odd phases at each cusp. Controls: g with exponent N - 1 and N + 1.
The columns of the Gram matrix are also compared with polynomials in the kernel of the rows at the cusp -1.
"""

import random
from fractions import Fraction as Q
from math import comb


def det(m):
    m, out = [list(r) for r in m], Q(1)
    for i in range(len(m)):
        p = next((r for r in range(i, len(m)) if m[r][i]), None)
        if p is None:
            return Q(0)
        if p != i:
            m[i], m[p], out = m[p], m[i], -out
        out *= m[i][i]
        for r in range(i+1, len(m)):
            f = m[r][i]/m[i][i]
            m[r] = [a-f*b for a, b in zip(m[r], m[i])]
    return out


def mul(a, b):
    return [sum(a[i]*b[m-i] for i in range(m+1)) for m in range(len(a))]


def exponential(odd, size):
    """exp(sum odd[k] s^k), odd = {k: coefficient}."""
    e = [Q(1)]
    for m in range(1, size):
        e.append(sum(k*c*e[m-k] for k, c in odd.items() if k <= m)/m)
    return e


def power(slope, n, size):
    """(1 + slope*s)^n for an integer n of either sign."""
    out, c = [], Q(1)
    for m in range(size):
        out.append(c*slope**m)
        c = c*(n-m)/(m+1)
    return out


def cusp_rows(n, a, odd):
    size = 2*n
    g = mul(power(Q(a, 2), -n, size), exponential(odd, size))
    return [[sum(g[m-i]*comb(k, i)*Q(a)**(k-i) for i in range(min(k, m)+1)) for k in range(size)]
            for m in range(1, size, 2)]


def gram(n, plus, minus, exponent):
    size = 2*n
    g = power(Q(1, 2), exponent, size)
    a, b = mul(g, exponential(plus, size)), mul(g, exponential(minus, size))
    ker = [[Q((-1)**(i+j)*comb(i+j, i), 2**(i+j+1)) for j in range(size)] for i in range(size)]
    return [[sum(a[j-i]*b[k-h]*ker[i][h] for i in range(j+1) for h in range(k+1)) for k in range(1, size, 2)]
            for j in range(1, size, 2)]


def kernel_poly(n, k, minus):
    """Coefficients in z of P, P(z)/(z+1)^(2n) = [r^(2k-1)] g(r) exp(minus)(r)/(z+1+r)."""
    size = 2*n
    b = mul(power(Q(1, 2), n, size), exponential(minus, size))
    shifted = [Q(0)]*size                              # powers of z+1
    for i in range(2*k):
        shifted[size-(2*k-1-i)-1] += b[i]*(-1)**(2*k-1-i)
    return [sum(shifted[m]*comb(m, p) for m in range(p, size)) for p in range(size)]


def main():
    rng = random.Random(1)

    def rational():
        return Q(rng.randint(-30, 30), rng.randint(1, 9))
    for n in range(1, 8):
        for generic in (False, True):
            z, w, t = rational(), rational(), rational()
            plus, minus = {1: z, 3: t}, {1: w, 3: t}
            if generic:
                plus, minus = ({k: rational() for k in range(1, 2*n, 2)} for _ in range(2))
            low = cusp_rows(n, -1, minus)
            left = det(cusp_rows(n, 1, plus)+low)
            assert left == (-1)**n*2**(2*n*n)*det(gram(n, plus, minus, n))
            assert all(left != (-1)**n*2**(2*n*n)*det(gram(n, plus, minus, c)) for c in (n-1, n+1))
            high, g = cusp_rows(n, 1, plus), gram(n, plus, minus, n)
            for k in range(1, n+1):
                poly = kernel_poly(n, k, minus)
                assert all(sum(x*y for x, y in zip(row, poly)) == 0 for row in low)
                assert all(sum(x*y for x, y in zip(high[j], poly)) == 4**n*g[j][k-1] for j in range(n))
        print(f"N={n}: identity, kernel polynomials and controls exact")
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""Integer Newton certificates for the first N(r+1) jets with r=N*e.

See notes/span-minimal.md. Every determinant has a proved bidegree bound.
The grid computes all binomial-basis coefficients, not a sample of signs.
Matrices below store the transposed blocks. No floating-point operations.
"""

from math import comb, factorial

from check_span_uniform import P, rank
from flint import fmpz_mat


def block(n, e, q, weight=factorial):
    """Ordinary block for period n, backward span n*e and block index q."""
    r = n*e
    # D = (r+1)^2 - n*e^2*(T+(n-1)*T^2), T = 1+x.
    d = [2*r+1, -n*e**2*(2*n-1), -n*e**2*(n-1)]

    def product(t, a, c):
        # x^a T^t times a quadratic c, modulo x^n.
        w = [0]*a+[comb(t, i) for i in range(n-a)]
        return [c[0]*w[i]+(c[1]*w[i-1] if i else 0)+(c[2]*w[i-2] if i >= 2 else 0)
                for i in range(n)]

    def minus(i, j):
        # D - (1-r*x)*(i+j*x).
        return [d[0]-i, d[1]-j+r*i, d[2]+r*j]

    cols = []
    for k in range(1, n+1):
        for f in range(n-k+1):
            i = r-q-e*f
            v = [0]*(n*(k-1))
            v += [-z for z in product(n-k-f+1, f, minus(i+r, e*(n-1)))]
            for j in range(k+1, n+1):
                v += [weight(j-k)*c for c in product(2*n-j-f, f, minus(i+r, 0))]
            cols.append(v)
        for f in range(n-k):
            cols.append([0]*(n*(k-1))+product(n-k-f, f, [1, -2*r, r*r])+[0]*(n*(n-k)))
    return fmpz_mat(cols)


def differences(values):
    out = []
    while values:
        out.append(values[0])
        values = [a-b for a, b in zip(values[1:], values)]
    return out


def certify(n):
    # Entries are linear combinations of 1,e,e^2,q,e*q.
    a = block(n, 0, 0)
    b = block(n, 1, 0)
    c = block(n, 2, 0)-b-b+a
    d = block(n, 0, 1)-a
    g = block(n, 1, 1)-b-d
    table = []
    for e in range(1, 2*n*n+2):
        matrix = a+(b-a)*e+c*comb(e, 2)
        step = d+g*e
        row = []
        for _ in range(n*(n+1)//2+1):
            row.append(matrix.det())
            matrix += step
        table.append(differences(row))
    coeff = [v for col in zip(*table) for v in differences(list(col)) if v]
    assert table[0][0] != 0
    assert min(coeff) > 0 or max(coeff) < 0
    print(f"N={n}: {len(coeff)} nonzero coefficients, sign {1 if min(coeff) > 0 else -1}")


def cross_check(n, e, weight=factorial):
    # Interpolate the unsplit physical Jacobian in epsilon modulo P.
    # Only F-parameter columns can involve epsilon.
    r = n*e
    degree = (n-1)*(e*n*(n+1)//2+n)
    power = e*comb(n+1, 3)
    vals = [rank(n, r, [n-1], epsilon=k, weight=weight) for k in range(degree+1)]
    coeff = [0]*(degree+1)
    basis = [1]
    for k, delta in enumerate(differences(vals)):
        for i, c in enumerate(basis):
            coeff[i] = (coeff[i]+c*delta) % P
        inv = pow(k+1, -1, P)
        basis = [((a-k*b)*inv) % P for a, b in zip([0]+basis, basis+[0])]
    predicted = factorial(n)*e**(n-1)*(r+1)
    for q in range(e):
        predicted *= int(block(n, e, q, weight).det())
    assert not any(coeff[:power])
    assert coeff[power] and (coeff[power]**2-predicted**2) % P == 0
    print(f"Direct physical series matches at N={n}, r={r}, first power {power}")


def main():
    for n, e in ((3, 1), (3, 2), (4, 1), (5, 1)):
        cross_check(n, e)
    for n in range(3, 9):
        certify(n)
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""VII.2.3. Exact cross-check of the fifth-order diagonal coefficients.

Use the invariant projector in scaled jets directly, independently of the
formal Fourier diagonalization and integer-relation guesses. Check the
commutator, idempotence, the free term and the logarithm for symbolic
functions, including all derivative terms. For n=3,5,7 also test the
rank-one sum cancellation in the first forbidden order after the leading term.
"""

import sympy as sp


def projector(n, coeffs, x, order):
    # Scaled system zeta*C + sum_m zeta^(-m) R[m].
    cyclic = sp.eye(n).extract(list(range(1, n)) + [0], list(range(n)))
    p = sp.ones(n) / n
    q = sp.eye(n) - p
    reduced = (sp.eye(n) - cyclic + p).inv() * q
    rem = {}
    for j, h in coeffs.items():
        r = sp.zeros(n)
        r[n-1, j] = sp.I * h
        rem[n-1-j] = r
    terms = [p]
    for j in range(1, order+1):
        rhs = terms[j-1].diff(x)
        for m, r in rem.items():
            if m < j:
                y = terms[j-1-m]
                rhs -= r*y - y*r
        prod = sum((terms[t]*terms[j-t] for t in range(1, j)), sp.zeros(n))
        u = (q*prod*q - p*prod*p + p*rhs*reduced - reduced*rhs*p).expand()
        assert (cyclic*u - u*cyclic - rhs).expand().is_zero_matrix
        assert (p*u + u*p + prod - u).expand().is_zero_matrix
        assert sp.expand(sp.trace(u)) == 0
        terms.append(u)
    return [u[0, n-1] for u in terms]


def main():
    x = sp.Symbol("x")
    a, b, c, e = (sp.Function(name)(x) for name in "abce")
    h = {3: sp.I*a, 2: 3*sp.I*a.diff(x)/2 + b, 1: 3*sp.I*a.diff(x, 2)/2 + b.diff(x) + sp.I*c,
         0: sp.I*(a.diff(x, 3) + c.diff(x))/2 + e}
    rho = projector(5, h, x, 5)
    assert rho == [sp.Rational(1, 5), 0, a/25, -2*sp.I*b/25,
                   -3*a**2/125 + a.diff(x, 2)/25 + 3*c/25,
                   4*sp.I*a*b/125 + 2*sp.I*b.diff(x, 2)/25 - 4*sp.I*e/25]
    sums = [2*sp.cos(4*sp.pi*(1-j)/5) for j in range(6)]
    g = [5*r*s/sums[0] for r, s in zip(rho, sums, strict=True)]
    logs = [g[2], g[3], g[4] - g[2]**2/2, g[5] - g[2]*g[3]]
    t = sp.sqrt(5)
    want = [a/5, (3-t)*sp.I*b/5, (8-3*t)*a**2/50 - (3-t)*(a.diff(x, 2)+3*c)/10,
            sp.I*((1+t)*a*b/25 + 2*b.diff(x, 2)/5 - 4*e/5)]
    assert all(sp.simplify(v-w) == 0 for v, w in zip(logs, want, strict=True))
    print("n=5: all symbolic rho and log coefficients through order 5 exact")
    for n in (3, 5, 7):
        # Constant scalar and leading perturbations. Order n+1 is forbidden.
        coeffs = {0: sp.Integer(3), n-2: 2*sp.I}
        r = projector(n, coeffs, x, n+1)
        assert r[0] == sp.Rational(1, n) and r[1] == r[n+1] == 0 and r[2] != 0
        print("n =", n, "constant example, first omitted powers checked")
    print("ALL PASS")


if __name__ == "__main__":
    main()

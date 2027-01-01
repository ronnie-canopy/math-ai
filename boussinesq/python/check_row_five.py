"""Fourth combination for L_5. Compare the coefficient matrix from both
jet recursions against the predicted two diagonals and corner, keeping all
coefficients as functions. Check the polynomial derivative rule separately
on the closed-form rational dressing, including s>p and powers divisible by p.
"""

import sympy as sp
from check_higher_order import coeff, rf_series, t, trunc, x


def formal():
    u = [sp.Function(f"u{j}")(x) for j in range(4)]+[0, 1]
    a, b = u[3], u[2]
    r, K = rf_series(u, 5, 3)
    assert sp.expand(K[3]-(2*b-3*a.diff(x))/5) == 0
    # First column of the jet frame, scaled by t^i. Last-to-first
    # entries of the projector's top row, scaled by 5 t^(j-4).
    W = [sp.Integer(1)]
    M = [sum(K[i]*t**i for i in range(4))]
    for j in range(4):
        W.append(trunc(t*(r*W[-1]+W[-1].diff(x)), 3))
        M.append(trunc(t*(r*M[-1]-M[-1].diff(x))+t**(j+1)*u[4-j]*M[0], 3))
    c4 = sp.Matrix(5, 5, lambda i, j: coeff(t**(4+j-i)*W[i]*M[4-j], 3))
    expected = sp.zeros(5)
    for i in range(1, 5):
        expected[i, i-1] = 1
    expected[3, 0] = expected[4, 1] = -a/5
    expected[4, 0] = -(b+a.diff(x))/5
    assert (c4-expected).applyfunc(sp.expand).is_zero_matrix, c4
    print("L_5 arbitrary coefficients: C4 correction", c4[3, 0], c4[4, 0])


def rational():
    # L_5 (d-1/x)=(d-1/x)d^5. Strip the cancelling exponentials.
    k, z = sp.symbols("k z")
    u = [sp.Integer((-1)**(j-1)*5)*sp.factorial(3)/sp.factorial(5-j)/x**j for j in range(2, 6)]
    w = [k-1/x]
    v = [(k+1/x)/(5*k**6)]
    for j, c in enumerate([0]+u[:3]):
        w.append(sp.expand(k*w[j]+w[j].diff(x)))
        v.append(sp.expand(k*v[j]-v[j].diff(x)+c*v[0]))
    P = (sp.Matrix(w)*sp.Matrix([v[::-1]])).applyfunc(sp.expand)
    assert sp.expand(P.trace()) == 1
    for s in range(1, 13):
        # Sum over the fifth roots: only k^(5j) survives.
        poly = P.applyfunc(lambda e, s=s: sum(5*e.coeff(k, 5*j-s)*z**j for j in range(5)))

        def entry(e, s=s):
            num = sp.expand(5*t**4*e.subs(k, 1/t))
            return sum((j+1)*z**j*num.coeff(t, s-1-5*j) for j in range((s-1)//5+1))
        C = P.applyfunc(entry)
        assert (poly.diff(z)-C).applyfunc(sp.expand).is_zero_matrix
        if s % 5 == 0:
            assert C == (s//5)*z**(s//5-1)*sp.eye(5)
    print("rational dressing: polynomial derivative and extraction match for s=1..12")


def main():
    formal()
    rational()
    print("ALL PASS")


if __name__ == "__main__":
    main()

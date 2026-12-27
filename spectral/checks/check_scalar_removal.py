"""X.4.1, #273. Only vary p. Check the full polynomial in arbitrary jets.

Columns are derivatives of the conjugated input, in row-major order without
entry (3,3). Taylor coefficients of order one equal derivatives without a
factorial. The second calculation expands the transfer itself.
"""
import sympy as sp

N = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
Y = sp.I*N.T**2


def jets():
    a = sp.symbols('a0:7')
    b = sp.symbols('b0:7')
    t = sp.Symbol('t')
    A = N-sum(v*t**i for i, v in enumerate(a))*N.T-sum(v*t**i for i, v in enumerate(b))*Y
    v, cols = Y, []
    for k in range(8):
        cols.append(v.subs(t, 0).reshape(9, 1))
        if k < 7:
            v = (v.diff(t)+v*A-A*v).applyfunc(
                lambda e, stop=7-k: sp.Poly(e, t).slice(0, stop).as_expr())
    det = sp.Matrix.hstack(*cols)[:8, :].det(method='domain-ge').expand()
    assert det.coeff(b[1], 3) == -108864*sp.I
    assert det.as_poly(b[1]).degree() == 3
    return det


def linear_model():
    # T' = (N-tY)T, U' = -U(N-tY), U=T^{-1}.
    T, U = [sp.eye(3)], [sp.eye(3)]
    for j in range(7):
        T.append((N*T[j]-(Y*T[j-1] if j else sp.zeros(3)))/(j+1))
        U.append((-U[j]*N+(U[j-1]*Y if j else sp.zeros(3)))/(j+1))
    cols = []
    for j in range(8):
        w = sum((U[i]*Y*T[j-i] for i in range(j+1)), sp.zeros(3))
        cols.append(sp.factorial(j)*w.reshape(9, 1))
    return sp.Matrix.hstack(*cols)[:8, :].det()


def main():
    assert linear_model() == -108864*sp.I
    det = jets()
    print(sp.factor(det))
    print('ALL PASS two transfer calculations, universal cubic coefficient -108864 i')


if __name__ == '__main__':
    main()

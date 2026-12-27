"""IX.6.2 (prop:oddcone). Scalar transfers satisfy a displacement bound.

SymPy checks the flux, time reversal, null coordinates and strict exclusion
even modulo the centre. Test the bound on the free transfer and by DOP853
on a variable scalar potential. The sign of p in lax3 is opposite to r.
Tolerance 1e-9 allows accumulated integration error at rtol 1e-12.
"""
import numpy as np
import sympy as sp
from lax3 import b_matrix, constant, monodromy


def main():
    a, x, y, t = sp.symbols("a x y t", real=True)
    J = sp.Matrix(b_matrix(0).real.astype(int))
    D = sp.diag(1, -1, 1)
    S = sp.Matrix([[1, 0, 0], [a, 1, 0], [a**2/2, a, 1]])
    T = S * sp.Matrix([[0, 0, -2], [0, -1, 0], [-sp.Rational(1, 2), 0, 0]]) * S
    assert T.det().expand() == 1 and (T.T*J*T).expand() == J
    assert (D*T*D*T).expand() == sp.eye(3)
    z = x + sp.I*y
    p = sp.Matrix([1, z, (x*x+y*y)/2 + sp.I*t])
    u, v, _ = T*p
    assert (sp.re(u)+(x+a)**2+y*y).expand() == 0
    assert (v-a*u+z+a).expand() == 0
    # Strict polynomial lower bound with r >= a+x, x >= 0, a > 1.
    h, d = sp.symbols("h d")
    r = 1+h+x+d
    assert min(sp.Poly(r**3*((1+h)*r-1)-x, h, x, d).coeffs()) > 0
    assert (T[0, 0]+a*a).expand() == 0
    assert (2*T[0, 0]*T[1, 0]-2*a**3*(a*a+1)).expand() == 0
    A = 1 + sp.Rational(1, 1000)
    bound = sp.Rational(16, 9)*(A**4-1)*((A+1)**4-1)/2 * 2*A**3*(A*A+1)
    assert bound < sp.Rational(1, 4) and (A**4-A**2+1)**2 > 1
    print("exact exclusion, upper bound", float(bound))
    free = monodromy(0, 0, constant())
    assert np.max(abs(free-np.array([[1, 1, .5], [0, 1, 1], [0, 0, 1]]))) < 1e-9
    pot = (*constant()[:2], lambda s: -7*np.sin(4*s*s), lambda s: -56*s*np.cos(4*s*s))
    for M in (free, monodromy(2, 0, pot)):
        assert np.max(abs(M.conj().T@b_matrix(0)@M-b_matrix(0))) < 1e-9
        for z0 in (0, 1, 2j, 1+2j):
            for tau in (0, 1, -3):
                u, v, _ = M @ [1, z0, abs(z0)**2/2+1j*tau]
                assert abs(u-1)**4 <= 16/9*(abs(u)**2-1)*2*(u.conjugate()*v).real + 1e-9
    print("ALL PASS")


if __name__ == "__main__":
    main()

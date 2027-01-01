"""XI.5.1-2. Exact regular fibres in a joint eigenbasis.

V and W are complementary upper limits. U is the opposite boundary value
on the right and W = U-perp. Test the kernel matrix in odd and even order,
including definite real lines, nonreal pairs and zero spectral density.
"""
import sympy as sp


def main():
    tested = 0
    for n in range(2, 13):
        k = n//2
        plus = k+int(n % 4 == 1)
        minus = n-plus
        for pairs in range(k+1):
            a, b = plus-pairs, minus-pairs
            B = sp.diag(*([1]*a+[-1]*b+[sp.Matrix([[0, 1], [1, 0]])]*pairs))
            y = sp.diag(*([j+1 for j in range(a+b)]
                          + [s*sp.I*(j+1) for j in range(pairs) for s in (1, -1)]))
            assert y.H*B == B*y
            ident = sp.eye(n)
            P = sp.diag(*([1]*a+[0]*b+[1, 0]*pairs))
            adj = B.inv()*P.H*B
            V, W, U = [sp.Matrix.hstack(*p.columnspace()) for p in (P, ident-P, adj)]
            assert U.H*B*W == sp.zeros(plus, minus)
            assert (V.H*B*U).rank() == plus
            for space, sign in [(V, 1), (W, -1), (U, 1)]:
                gram = sign*space.H*B*space
                assert gram.is_positive_semidefinite
                assert gram.rank() == space.cols-pairs
            assert ((P+adj-ident)*B.inv()).rank() == n-2*pairs
            if n == 3 and pairs == 0:
                assert U == V and U.cols != W.cols
            tested += 1
    print('ALL PASS', tested, 'regular fibre models, orders 2 through 12')


if __name__ == '__main__':
    main()

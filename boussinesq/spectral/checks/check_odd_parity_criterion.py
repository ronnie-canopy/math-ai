"""X.5.2. Test the local rank by exact solution jets and parity by graphs.

Use u^(n) + u' = 0 (constant polynomials survive) and the variable
u^(n) + 2 x u' + u = 0 (none survive). Choose u^(m)(0)=1. Stopping
before rows involving the equation can give spurious polynomial kernels.
one_sided: a null polynomial direction e in L, orthogonal to R but not in R.
Then the radical of W is larger than L cap R, and the parity is that of the
images in P^perp/N, N the radical of P.
"""
from itertools import product
from math import comb

import sympy as sp


def rank_test(n, m, variable):
    jets = list(sp.eye(n).tolist())
    for k in range(n):
        jets.append([-(2*k+1)*x for x in jets[k]] if variable else [-x for x in jets[k+1]])
    rows = []
    for k in range(n):
        rows.append([sum(comb(k, a)*(jets[m+a][b]*jets[m+1+k-a][m] - jets[m+a][m]*jets[m+1+k-a][b])
                         for a in range(k+1)) for b in range(n)])
    mat = sp.Matrix(rows)
    assert mat[:, m].is_zero_matrix
    assert mat[:, 0].is_zero_matrix == (not variable)
    assert n - mat.rank() == (1 if variable else 2)


def graph_test(k, d):
    # Both graphs contain d fixed coordinate directions. Vary the other
    # signs in a single determinant component. Count intersections directly.
    identity = sp.eye(k)
    left = identity.col_join(identity)
    minima = {-1: k+1, 1: k+1}
    for signs in product((-1, 1), repeat=k-d):
        b = sp.diag(*([1]*d + list(signs)))
        right = identity.col_join(b)
        r = 2*k - left.row_join(right).rank()
        minima[b.det()] = min(minima[b.det()], r)
        assert (r-d) % 2 == int(b.det() != (-1)**(k-d))
    assert minima[(-1)**(k-d)] == d and minima[-(-1)**(k-d)] == d+1


def one_sided(k):
    """Signature (k+1,k). P = span(e,v), e in L, W = P + C for every R below."""
    # coordinates: hyperbolic pair e,f; v; split space of dimension 2q
    q = k-1
    n = 2*q+3
    form = sp.diag(sp.Matrix([[0, 1], [1, 0]]), 1, *([1]*q + [-1]*q))
    e, v = sp.eye(n)[:, 0], sp.eye(n)[:, 2]
    identity = sp.eye(q)
    left = e.row_join(sp.zeros(3, q).col_join(identity).col_join(identity))
    seen = set()
    for signs in product((-1, 1), repeat=q):
        # R is a graph with an arbitrary component along e
        right = sp.zeros(3, q).col_join(identity).col_join(sp.diag(*signs))
        for i in range(q):
            right[0, i] = i+1
        assert (right.T*form*right).is_zero_matrix and (left.T*form*left).is_zero_matrix
        both = left.row_join(right)
        c = both.cols - both.rank()
        w = (both.T*form).nullspace()
        gram = sp.Matrix.hstack(*w)
        radical = len(w) - (gram.T*form*gram).rank()
        assert radical == c+1                       # not equal to dim(L cap R)
        common = left*sp.Matrix.hstack(*[z[:left.cols, :] for z in both.nullspace()]) if c else sp.zeros(n, 0)
        assert common.row_join(e).row_join(v).rank() == len(w)    # W = C + P
        assert common.row_join(e).row_join(v).rank() == c+2       # C cap P = 0
        assert (-1)**(q-c) == sp.prod(signs)
        seen.add((c % 2, int(sp.prod(signs))))
    assert len(seen) == 2


def main():
    for k in range(3, 7):
        one_sided(k)
    print('one-sided null polynomial direction: radical larger than C, parity unchanged')
    for n in range(5, 16, 2):
        k = n//2
        for m in range(1, k):
            for variable in (False, True):
                rank_test(n, m, variable)
        for d in range(k):
            graph_test(k, d)
        print(f'n={n}: Wronskian nullities 2 and 1, parity minima d and d+1')
    print('ALL PASS')


if __name__ == '__main__':
    main()

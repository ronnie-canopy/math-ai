"""X.5.2, smooth coefficients. Verify the transfer dimension estimate.

Use the split flux plus one direction, real and complex isotropic spaces
of different dimensions, and degenerate low-jet planes. Test sharpness
when the common space is one null line. Separately test the Wronskian
on a smooth flat model and finite-order monomials using exact arithmetic.
"""
import sympy as sp


def kernel(mat):
    basis = mat.nullspace()
    return sp.Matrix.hstack(*basis) if basis else sp.zeros(mat.cols, 0)


def meet(a, b):
    return a * kernel(a.row_join(-b))[:a.cols, :]


def check(form, a, left, right):
    assert (left.H*form*left).is_zero_matrix and (right.H*form*right).is_zero_matrix
    z = kernel(a.H*form)
    t = meet(right, a)
    b = meet(a, kernel(left.H*form))
    base = left.row_join(t)
    rank = base.row_join(z).rank() - base.rank()
    assert rank >= form.rows - left.cols - b.cols - t.cols + meet(left, t).cols
    assert rank >= form.rows//2 + 1 - a.cols >= 2
    return rank


def main():
    x = sp.Symbol('x', positive=True)
    for k in range(2, 8):
        n = 2*k+1
        form = sp.diag(*([1]*(k+1) + [-1]*k))
        e = sp.eye(n)
        p, q = e[:, :k], e[:, k+1:]
        left = p+q
        right = p+q*sp.diag(1, *([-1]*(k-1)))
        complex_right = p+q*sp.diag(1, *([sp.I]*(k-1)))
        for m in range(1, k):
            a = left[:, :m]
            assert check(form, a, left, right) == k+1-m
            check(form, a, left[:, :k-1], complex_right)
            check(form, p[:, :m], complex_right, right[:, :k-1])
            check(form, a, right, left)
        for y in (x**n, sp.exp(-1/x**2)):
            for i in range(n-1):
                v = x**i
                wr = sp.expand((v*y.diff(x) - v.diff(x)*y)/y)
                assert wr != 0
        print(f'n={n}: real and complex ranks pass, sharp at m={k-1}')
    print('ALL PASS')


if __name__ == '__main__':
    main()

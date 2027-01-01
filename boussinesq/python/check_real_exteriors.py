"""X.5.3. Test the real transfer derivative on one solution.

For the equation u^(n) + u' + (b u'')' + (b u')'' = 0,
the constant solution has nonzero flux. Use constant and variable b.
The annihilator of the transfer variations on u should consist of u
and the constant. Compute jets of the integrated variation directly.
Check the dimension loss for complex exterior planes in the split form.
"""
from math import comb

import sympy as sp


def derivative(n, b):
    jets = sp.eye(n).tolist()
    # b(x) = b*x
    for k in range(n):
        jets.append([-jets[k+1][a] - b*(2*k+3)*jets[k+2][a] for a in range(n)])
    # u has initial jet e_1, direction density v' u'' - v'' u'
    mat = sp.Matrix(n, n, lambda k, a: sum(comb(k, r) * (
        jets[r+1][a]*jets[k-r+2][1] - jets[r+2][a]*jets[k-r+1][1]) for r in range(k+1)))
    assert mat.rank() == n-2
    assert mat[:, :2].is_zero_matrix


def exterior(k):
    # One common real line. A nonreal phase destroys one real direction.
    identity = sp.eye(k)
    left = identity.col_join(identity)
    for phase in (-1, sp.I):
        right = identity.col_join(sp.diag(1, phase, *([-1]*(k-2))))
        assert (right.H * sp.diag(*([1]*k + [-1]*k)) * right).is_zero_matrix
        assert left.row_join(right).rank() == 2*k-1
        combined = left.row_join(right)
        real_span = combined * sp.Matrix.hstack(*combined.as_real_imag()[1].nullspace())
        assert real_span.rank() == 2*k-1-int(phase == sp.I)


def main():
    for n in range(5, 16, 2):
        for b in (0, 2):
            derivative(n, b)
        exterior(n//2)
        print(f'n={n}: rank {n-2}, loss of one for a complex phase')
    print('ALL PASS')


if __name__ == '__main__':
    main()

"""X.5.1(ii). Exact jets of the first variation on free and variable backgrounds.

For u(0)=1, take w = conjugate(v) with w(0)=0. Compute Taylor solutions
from the equation, then compare the normalized derivatives of
i(w u' - w' u) + a w u against the triangular first-order recursion.
Use enough extra rows to see the background. Conjugate the equation for w.
"""
import sympy as sp


def solution(n, data, variable, unit):
    # i u^(n) + i (2 x^2 u' + 2 x u) + (1+x)u = 0 in the variable case
    b = [x / sp.factorial(j) for j, x in enumerate(data)]
    for j in range(n):
        prev = b[j - 1] if j else 0
        b.append(variable * (unit * (b[j] + prev) - 2 * j * prev)
                 * sp.factorial(j) / sp.factorial(n + j))
    return b


def main():
    for n in range(3, 16, 2):
        for variable in (0, 1):
            u = solution(n, [1] + [variable * j for j in range(1, n)], variable, sp.I)
            columns = []
            for k in range(1, n):
                w = solution(n, [int(j == k) for j in range(n)], variable, -sp.I)
                # a(x) = 1+x or zero
                rows = []
                for j in range(n + 2):
                    val = sum(sp.I * (j + 1 - 2 * r) * w[r] * u[j + 1 - r] for r in range(j + 2))
                    val += variable * sum(w[r] * u[d - r] for d in (j, j - 1) for r in range(d + 1))
                    rows.append(sp.expand(val * sp.factorial(j)))
                columns.append(rows)
            mat = sp.Matrix(columns).T
            assert mat[:n - 1, :].is_lower and set(mat.diagonal()) == {-sp.I}
            if variable:
                assert any(mat[n - 1:, :])
            else:
                assert mat[:n - 1, :] == -sp.I * sp.eye(n - 1)
        print(f'n={n}: rank {n - 1} on vanishing jets, free and variable')
    print('ALL PASS')


if __name__ == '__main__':
    main()

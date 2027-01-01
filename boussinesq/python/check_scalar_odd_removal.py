"""#273. Single scalar variations at a linear potential, odd orders.

The Taylor coefficients are computed by an integer recurrence with the
energy shifted to zero. A nonzero determinant modulo 65537 certifies a
nonzero complex determinant by reducing Gaussian integers with i -> 256.
No numerical conditioning or generic rank assumption enters this check.
"""
import numpy as np

P = 65537
I = 256


def test(n):
    # u^(n) = i*x*u. Recurrence for derivatives at zero of T and T^{-1}.
    a = np.eye(n, k=1, dtype=np.int64)
    b = np.zeros_like(a)
    b[-1, 0] = I
    eye = np.eye(n, dtype=np.int64)
    t, u = [eye], [eye]
    basis = {}
    for j in range(2*n*n):
        if j:
            t.append((a@t[-1]+(j-1)*b@t[max(0, j-2)]) % P)
            u.append((-u[-1]@a-(j-1)*u[max(0, j-2)]@b) % P)
        v = np.zeros_like(a)
        choose = 1
        for k in range(j+1):
            v += choose*(u[k]@b@t[j-k] % P)
            choose = choose*(j-k)*pow(k+1, -1, P) % P
        assert v.trace() % P == 0
        v = v.ravel()[:-1] % P
        for pivot, row in basis.items():
            v = (v-v[pivot]*row) % P
        if np.any(v):
            key = int(np.flatnonzero(v)[0])
            basis[key] = v*pow(int(v[key]), -1, P) % P
        if len(basis) == n*n-1:
            return j
    raise AssertionError((n, len(basis)))


def main():
    assert I*I % P == P-1
    print('ALL PASS final derivative orders', [(n, test(n)) for n in (3, 5, 7, 9, 11)])


if __name__ == '__main__':
    main()

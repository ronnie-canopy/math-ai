"""Finite-dimensional part of VII.3.2. No spectral limit is simulated."""
import numpy as np


def main():
    rng = np.random.default_rng(1711)
    for n in range(3, 12, 2):
        k = n//2
        for p in (k, k+1):
            b = np.diag([1]*p+[-1]*(n-p))
            eye = np.eye(n)
            for s in range(k+1):
                d = n-2*s
                w = eye[:, :s]+eye[:, p:p+s]
                u = np.column_stack((w, eye[:, s:p], eye[:, p+s:]))
                u = u @ (np.eye(n-s)+0.1j*rng.normal(size=(n-s, n-s)))
                c = np.linalg.svd(u.conj().T@b@u, compute_uv=False)
                assert (c > 1e-9).sum() == d
                for t in (0, 1, 4, 7):
                    a = eye.copy()
                    a[0, 0] = a[p, p] = np.cosh(t)
                    a[0, p] = a[p, 0] = np.sinh(t)
                    f = eye+0.1j*rng.normal(size=(n, n))
                    z = f.conj().T@a@u
                    g = np.linalg.inv(f)
                    h = g@b@g.conj().T
                    assert np.linalg.norm(z.conj().T@h@z-u.conj().T@b@u) < 1e-7
                    lam = np.linalg.eigvalsh(z@z.conj().T)
                    assert lam[-d]*lam.sum()*np.linalg.norm(h, 2)**2 >= c[d-1]**2-1e-8
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""Periodic correction for odd orders. Test the first off-diagonal
constant, double commutator formula, and counts on high frequency blocks.
Keep away from the Fourier cutoff. Simple high bands alone are needed.
"""
import numpy as np


def check(n, r, k):
    modes = np.arange(-60, 61)
    x = k + 2*np.pi*modes
    # b = 2 cos(2 pi x), symmetrize b D^r. Its first Fourier coefficient is 1.
    b = (abs(modes[:, None] - modes[None, :]) == 1).astype(float)
    h = np.diag(x**n) + b*(x[:, None]**r + x[None, :]**r)/2
    a = np.diag(n*x**(n-1))
    if r:
        a += r*b*(x[:, None]**(r-1) + x[None, :]**(r-1))/2
    ev, u = np.linalg.eigh(h)
    ix = (modes >= 16) & (modes <= 48)
    v = u[:, ix]
    den = ev[ix][None, :] - ev[ix][:, None]
    np.fill_diagonal(den, np.inf)
    mat = (v.T @ a @ v)/den
    double = (v.T @ (a@h - h@a) @ v)/den**2
    assert np.linalg.norm(mat-double) < 1e-4*np.linalg.norm(double)
    const = (n-1-r)/(2*np.pi*n)
    scaled = abs(np.diag(mat, -1)) * x[ix][:-1]**(n-r)/const
    assert np.max(abs(scaled-1)) < 0.14
    for start in (16, 24):
        block = mat[start-16:2*start-16, start-16:2*start-16]
        # Separated rows and columns eliminate any diagonal change.
        sparse = block[1::4, ::4]
        assert np.linalg.svd(sparse, compute_uv=False)[-1] > 0.25*const/(4*np.pi*start+k)**(n-r)
        sv = np.linalg.svd(block, compute_uv=False)
        assert np.count_nonzero(sv > 0.25*const/(4*np.pi*start+k)**(n-r)) >= start//2
    print(n, r, k, "last scaled entry", round(scaled[-1], 4))


def main():
    for n, r in ((3, 1), (3, 0), (5, 3), (5, 2)):
        for k in (-np.pi, 0.0, 0.73, np.pi):
            check(n, r, k)
    print("ALL PASS")


if __name__ == "__main__":
    main()

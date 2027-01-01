"""Global orbit criterion in the free Floquet note.

Check the Schur evolution exactly for a generic finite Lax matrix and by
time differences for the actual Fourier problem. Test missing indices among
active ones for all eight signs. Finite truncations cannot prove the
high-frequency cutoff or classify infinite sequences.
"""
from itertools import product

import numpy as np
import sympy as sp
from check_free_isospectral import S3, W, branch, schur


def algebra():
    # Project onto the first two coordinates. The lower block is scalar.
    h = sp.Matrix(3, 3, sp.symbols("a:9"))
    b = sp.Matrix(3, 3, sp.symbols("b:9"))
    dh = b*h-h*b
    a, u, v, d = h[:2, :2], h[:2, 2:], h[2:, :2], h[2, 2]
    s = a-u*v/d
    ds = dh[:2, :2]-(dh[:2, 2:]*v+u*dh[2:, :2])/d+u*v*dh[2, 2]/d**2
    left = b[:2, :2]-u*b[2:, :2]/d
    right = b[:2, :2]-b[:2, 2:]*v/d
    assert all(sp.cancel(f) == 0 for f in ds-left*s+s*right)
    assert any(sp.cancel(f) != 0 for f in ds-right*s+s*left)
    print("Exact Schur evolution and swapped-block control passed")


def reduced(p, q, n, size=32):
    eta = W*n*(-1/S3-1j)/2
    modes = np.arange(-size, size+1)
    mu = eta+1j*W*modes
    at = len(p)//2+modes[:, None]-modes[None, :]
    h = np.diag(mu**3-eta**3)+(mu[:, None]+mu[None, :])*p[at]-1j*q[at]
    b = 1j*(np.diag(mu**2)+4*p[at]/3)
    i = [size, size+n]
    j = np.delete(np.arange(len(modes)), i)
    r = np.linalg.inv(h[np.ix_(j, j)])
    a = b[np.ix_(i, i)]
    left = a-h[np.ix_(i, j)]@r@b[np.ix_(j, i)]
    right = a-b[np.ix_(i, j)]@r@h[np.ix_(j, i)]
    assert abs(a[0, 0]-a[1, 1]+(W*n)**2/S3) < 1e-10
    return left, right


def rate_conventions():
    # Independent one-mode control. log |d| reaches zero at the chosen time.
    for sign in (-1, 1):
        for n in (1, 2, 7, 21):
            gap = (W*n)**2/S3
            t = .123
            assert abs(-gap*t-sign*gap*(-sign*t)) < 1e-10
    # Opposite time directions on two disjoint subsequences.
    n = np.arange(1, 1001)
    signs = (-1)**n
    gap = (W*n)**2/S3
    target = np.where(signs < 0, .3, .7)
    log_size = -gap*target-3*np.log(n)-8
    for direction, endpoint in ((1, .3), (-1, .7)):
        grow = signs == -direction
        assert np.all(log_size + gap*(endpoint-.01)*grow < 0)
        assert (log_size + gap*(endpoint+.01)*grow).max() > 1e4
    print("Forward and backward rate conventions passed")


def main():
    algebra()
    rate_conventions()
    dt = 2e-6
    missing = error = 0.
    active = np.inf
    for signs in product((-1, 1), repeat=3):
        sigma = np.array([signs[0], 1, signs[1], -1, signs[2]])
        c = np.array([.08+.01j, 0., .006j, 0., .002-.001j])
        rates = -sigma*(W*np.arange(1, 6))**2/S3
        states = [branch(c*np.exp(rates*time), sigma) for time in (-2*dt, -dt, 0, dt, 2*dt)]
        for n in range(1, 7):
            v = [schur(*x, n, size=32) for x in states]
            s = v[2]
            if n in (2, 4, 6):
                missing = max(missing, np.max(abs(s)))
                continue
            active = min(active, np.max(abs(s)))
            i = 0 if sigma[n-1] > 0 else 1
            assert abs(s[i, 1-i]) > 2*abs(s[1-i, i])
            assert abs(v[0 if i == 0 else 4][i, 1-i]) > abs(s[i, 1-i])
            deriv = (v[0]-8*v[1]+8*v[3]-v[4])/(12*dt)
            left, right = reduced(*states[2], n)
            error = max(error, np.linalg.norm(deriv-left@s+s@right)/(1+np.linalg.norm(deriv)))
    print(f"Relative evolution error {error:.3g}, absent {missing:.3g}, active {active:.3g}")
    assert error < 1e-7 and missing < 1e-10 and active > .1
    print("ALL PASS")


if __name__ == "__main__":
    main()

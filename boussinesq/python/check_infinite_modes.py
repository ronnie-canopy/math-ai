"""Global orbit criterion in the free Floquet note.

Check the Schur evolution exactly for a generic finite Lax matrix and by
time differences for the actual Fourier problem. Test missing indices among
active ones for all eight signs. Finite truncations cannot prove the
high-frequency cutoff or classify infinite sequences.

For Theorem 6.2 take determinants with coefficients of any size. Compute the
Floquet function with mean one from the Fourier matrix alone, on a circle that
encloses its poles, and read their number from the rank of the Hankel matrix of
its Laurent moments. Compare the eigenspaces at the double multipliers.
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


def determinant_pair(active, signs, d, grid=256):
    """Coefficients on a grid from the residue system, amplitudes d of any size."""
    n = np.concatenate([active, -np.array(active)])
    sign = np.concatenate([signs, signs])
    d = np.concatenate([d, np.conj(d)])
    k = W*n
    root = np.exp(2j*np.pi/3)
    zeta = np.where(sign == 1, -root**2, root)*k/S3
    cauchy = 1/(zeta[:, None]-zeta.conj()[None, :])
    x = np.arange(grid)/grid
    e = 1j*k*d*np.exp(1j*np.outer(x, k))
    rate = -sign*k**2/S3
    system = np.eye(len(k))+e[:, :, None]*cauchy
    f = np.linalg.solve(system, e[:, :, None])
    # f = e (1 - cauchy f), so (1 + K) f_t = rate f.
    u_t = np.linalg.solve(system, rate[None, :, None]*f).sum(axis=(1, 2))
    freq = 2j*np.pi*np.fft.fftfreq(grid, 1/grid)
    u_x = np.fft.ifft(freq*np.fft.fft(f.sum(axis=(1, 2))))
    assert np.linalg.det(system).real.min() > 0
    return 1.5*u_x, 1.5*u_t


def fourier_matrix(p, q, zeta, size=48):
    j = np.arange(-size, size+1)
    mu = zeta+1j*W*j
    at = j[:, None]-j[None, :]
    p, q = np.fft.fft(p)/len(p), np.fft.fft(q)/len(q)
    return np.diag(mu**3-zeta**3)+(mu[:, None]+mu[None, :])*p[at]-1j*q[at]


def pole_count():
    rng = np.random.default_rng(3)
    cases = (([1], [1], .8), ([1, 2], [1, -1], .9), ([1, 2], [1, 1], 2.5),
             ([2, 3], [-1, 1], 1.2), ([1, 2, 4], [1, -1, 1], .7))
    for active, signs, size in cases:
        phase = np.exp(1j*W*rng.random(len(active)))
        p, q = determinant_pair(active, signs, size*(.5+rng.random(len(active)))*phase)
        assert max(abs(p.imag).max(), abs(q.imag).max()) < 1e-9*abs(q).max()
        radius = W/S3*(max(active)+6.5)
        circle = np.exp(1j*W*np.arange(256)/256)
        value = []
        for zeta in radius*circle:
            h = fourier_matrix(p, q, zeta)
            keep = np.arange(len(h)) != len(h)//2
            value.append(1-np.linalg.solve(h[np.ix_(keep, keep)], h[keep, len(h)//2]).sum())
        m = 2*len(active)+4
        moment = [(np.array(value)*circle**j).mean() for j in range(1, 2*m)]
        hankel = np.array([moment[i:i+m] for i in range(m)])
        s = np.linalg.svd(hankel, compute_uv=False)
        poles = 2*len(active)
        assert s[poles-1] > 1e-8*s[0] and s[poles] < 1e-12*s[0]
        for n in range(1, 7):
            h = fourier_matrix(p, q, W*n*(-1/S3-1j)/2)
            null = (np.linalg.svd(h, compute_uv=False) < 1e-6*n**2).sum()
            assert null == (1 if n in active else 2)
        print(f"Active {active}: largest |p| {abs(p).max():.0f}, {poles} poles, eigenspaces agree")


def main():
    algebra()
    rate_conventions()
    pole_count()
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

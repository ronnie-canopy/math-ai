"""Proposition IV.3.1(iv) with algebraic tails.

Compare D' from two inward integrations with the exact L2 mass of an
embedded state. Never propagate the decaying state past the matching point.
Independently compare a Fourier box evolution with the phase from D for
unrelated coefficients. Test two times before the packet wraps around.
These finite-box checks cannot establish completeness of the wave operators.
"""

import numpy as np
from check_decay import d_numeric
from lax3 import zeta_plus
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh
from scipy.special import k1


def derivative() -> None:
    # s=-x/hypot(1,x), t=nu+b/(1+x^2) in IV.2.3. The two normalizations
    # of exp(-hypot(1,x)+i nu x+i b atan x) differ by exp(i pi b).
    nu, b = 1 / np.sqrt(3), 0.23
    lam = -8 * nu**3

    def q(x):
        r = 1 / (1 + x*x)
        return (1 + 6*nu*b)*r + 3*b*b*r*r + 2*r**1.5

    def p(x):
        r = 1 / (1 + x*x)
        t = nu + b*r
        return (-lam - 2*(1-r)*t - 2*t**3 - 6*b*x*x*r**2.5
                + r**1.5*t + 2*b*r*r - 8*b*x*x*r**3)

    exact = -1j * np.exp(1j*np.pi*b) * 2*k1(2) / (3*zeta_plus(lam)**2)
    errors = []
    for length in (40, 80, 160, 320):
        h = 1e-4
        val = d_numeric(lam, q, p, length)
        diff = (d_numeric(lam+h, q, p, length) - d_numeric(lam-h, q, p, length))/(2*h)
        errors.append(abs(diff/exact-1))
        print(f"L={length}  abs(D)={abs(val):.2e}  D' relative error {errors[-1]:.3e}")
        assert abs(val) < 1e-9
    assert errors[-1] < 0.01 and np.all(np.diff(errors) < 0)


def packet() -> None:
    length, n = 160, 1024
    x = np.arange(n)*length/n - length/2
    k = np.fft.fftfreq(n, length/n)*2*np.pi

    def q(x):
        return 2/(1+x*x)

    def p(x):
        return 1.5/(1+x*x) + 0.8*x/(1+x*x)**2

    # Matrix in Fourier coordinates, with x=-length/2 at grid point zero.
    j = np.arange(n)
    idx = (j[:, None]-j) % n
    h = np.diag(k**3) - (k[:, None]+k)*np.fft.fft(q(x))[idx]/(2*n) - np.fft.fft(p(x))[idx]/n
    w, v = eigh(h)
    grid = np.linspace(1, 3, 21)
    ds = np.array([2*d_numeric(z**3, q, p, 160) - d_numeric(z**3, q, p, 80) for z in grid])
    mask = (k >= 1) & (k <= 3)
    d = CubicSpline(grid, ds)(k[mask])
    g = np.zeros(n, complex)
    g[mask] = np.exp(-0.5*((k[mask]-2)/0.22)**2 - 0.5j*length*k[mask])
    g /= np.linalg.norm(g)
    target = g.copy()
    target[mask] *= d.conj()/d
    errors = []
    for t in (1, 2.5):
        phase = np.exp(1j*t*k**3)
        out = phase*(v @ (np.exp(-2j*t*w)*(v.conj().T @ (phase*g))))
        errors.append(np.linalg.norm(out-target))
        print(f"t={t}  error {errors[-1]:.4g}  free comparison {np.linalg.norm(out-g):.4g}")
    assert errors[1] < 0.04 and errors[1] < 0.6*errors[0] and np.linalg.norm(target-g) > 0.5


def main() -> None:
    derivative()
    packet()
    print("ALL PASS")


if __name__ == "__main__":
    main()

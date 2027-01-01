"""Christoffel III, Lemma 4.1 and research notes §§19–20.

Exact rectangle barrier and negative control. Test the half-turn determinant
bound on real transfers, also with rank-one pieces. Compare normalized counts,
complex growth and real kernels by independent formulas for a changed time,
Hermite and Laguerre. Floating point checks are finite diagnostics. We count
tridiagonal eigenvalues by inertia, not diagonalization of large matrices.
"""

from fractions import Fraction

import numpy as np
from scipy.linalg import expm

J = np.array([[0., -1.], [1., 0.]])


def rectangle():
    # At height H the old coefficient H vanishes on top at the evaluation
    # abscissa. The corrected polynomial has top minimum H^2.
    for h in (1, 2):
        assert -h*h+h*h == 0
        for j in range(33):
            u = Fraction(h*j, 32)
            for i in range(-16, 17):
                dx = Fraction(i, 8)
                barrier = dx**2+u*(2*h-u)
                assert barrier >= dx**2
                if u == h:
                    assert barrier >= h*h
                if dx == 0:
                    assert barrier <= 2*h*u


def windings():
    # Use the left edge of the first cell beyond each half turn. Because
    # the end can overshoot, restart the angle there. Each interval still
    # traverses at least pi before the restart.
    rng = np.random.default_rng(424)
    turns = 0
    for rank in (1, 2):
        for energy in (-3., -1.5, 1.5, 3.):
            v = np.array([.8, .6])
            omega = np.zeros((2, 2))
            phase = 0.
            for _ in range(400):
                g = rng.normal(size=(2, rank))
                h = g@g.T
                h *= .65/(abs(energy)*np.trace(h))
                v1 = expm(energy*J@h)@v
                delta = np.arctan2(v1@J@v, v1@v)
                assert -1e-13 <= np.sign(energy)*delta <= .65+1e-13
                phase += abs(delta)
                omega += h
                v = v1/np.linalg.norm(v1)
                if phase >= np.pi:
                    assert 2*abs(energy)*np.sqrt(np.linalg.det(omega)) >= np.pi-1e-10
                    turns += 1
                    phase = 0.
                    omega[:] = 0.
    assert turns > 200
    print(f"{turns} half-turn intervals satisfy the determinant bound")


def changed_time():
    # t=integral a, A=aI, B=0. Three rates give zero, finite and infinite
    # counts at physical length L. Use log sinh to avoid overflow.
    length = 10**6
    for t in (1000., length, length**2):
        def log_kernel(y, t=t):
            return 2*y*t+np.log1p(-np.exp(-4*y*t))-np.log(4*y)
        scale = log_kernel(1.)/2
        for y in (.15, .6, 1.5):
            assert abs(log_kernel(y)/(2*scale)-y) < .002
        count = 2*int(t/np.pi+.5)
        assert abs(count/scale-2/np.pi) < .002
        assert abs(t/scale-1) < .001
    assert 1000./length < .01 and length**2/length > 100.


def inertia(a, b, x):
    """LDL pivots of the Jacobi truncation minus x. Avoid near-zero pivots."""
    pivot = b[0]-x
    count = int(pivot < 0)
    for aj, bj in zip(a[:-1], b[1:], strict=True):
        assert abs(pivot) > 1e-11
        pivot = bj-x-aj**2/pivot
        count += int(pivot < 0)
    return count


def polynomials(laguerre):
    n = 16384
    j = np.arange(1., n+1)
    a, b = (j, 2*j-1) if laguerre else (np.sqrt(j/2), 0*j)
    x = np.array([.4, 1., 2.])
    z = np.r_[x, 1j, .7+.6j, -.8+.45j]
    w = np.exp(-x) if laguerre else np.exp(-x*x)/np.sqrt(np.pi)
    rho = 1/(np.pi*np.sqrt(2*x)) if laguerre else 1/np.pi
    growth = np.sqrt(2)*np.sqrt(-z[4:]).real if laguerre else z[4:].imag
    lo, hi = .21, 3.37
    mass = (np.sqrt(2*hi)-np.sqrt(2*lo))/np.pi if laguerre else (hi-lo)/np.pi
    pm, p = np.zeros_like(z), np.ones_like(z)
    kernel = np.zeros(z.size)
    for i in range(n):
        kernel += abs(p)**2
        pm, p = p, ((z-b[i])*p-a[i-1]*pm)/a[i]
        size = i+1
        if size not in (1024, 4096, n):
            continue
        scale = .5*np.log(kernel[3])
        count = inertia(a[:size], b[:size], hi)-inertia(a[:size], b[:size], lo)
        errors = [max(abs(w*kernel[:3]/(scale*rho)-1)),
                  abs(count/(scale*mass)-1),
                  max(abs(.5*np.log(kernel[4:])/scale-growth))]
        assert max(errors) < 3/np.sqrt(size), (size, errors)
    name = "Laguerre" if laguerre else "Hermite"
    print(f"{name} n={n}, scale={scale:.4f}, relative diagonal/count errors "
          f"{errors[0]:.4%}, {errors[1]:.4%}, absolute growth error {errors[2]:.4f}")


def main():
    rectangle()
    windings()
    changed_time()
    for laguerre in (False, True):
        polynomials(laguerre)
    print("ALL PASS")


if __name__ == "__main__":
    main()

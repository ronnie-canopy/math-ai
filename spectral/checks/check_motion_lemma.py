"""Lemma VI.5.2 (from the resolvent to the motion): hypotheses, constants and time kernels.

(A) Hypothesis (a) for free operators, where the resolvent is explicit in Fourier space:
      delta <u, k(delta X) u> -> 2 pi sum_j |f_j(E)|^2 int_0^inf exp(-2 s) k(sigma s v_j(E)) ds,
    u = (H - E - i sigma delta)^{-1} f, with f_j the transform normalized to |f_j|^2 = |fhat|^2 / |v_j|.
    Z with H = shift + shift*, R with -d^2, R with i d^3 (one channel, velocity 3 xi^2).
    k(y) = 1/(1 + exp(-3 y + 1)) is not even, so a wrong sign of the velocity is seen.
(B) The substitution of Step 1: the limit of I_T is int_0^inf exp(-2 a s) h(s v) ds, for several a, v, sigma.
(C) The kernels k_j = p^j / int p^j, p = 2^-s - 4^-s: finite sums of exponentials, mass one, concentration at s = 1.
(D) The cutoffs: A - A_L has no coefficient at sites below L in modulus, L >= 1 (lattice).
(E) The conclusion on the lattice: <U_t f, h(X/t) U_t f> against <f, h(V) f> for both signs of t, and X/t.
(F) Opposite lattice velocities agree in law at the origin but differ on its vector and on a polarized test.
Finite computations. They do not prove the limits.
"""
from itertools import pairwise, product

import numpy as np
from scipy.integrate import quad


def k(y):
    return 0.5*(1+np.tanh((3*y-1)/2))


def law(v, sigma):
    return quad(lambda s: np.exp(-2*s)*k(sigma*s*v), 0, np.inf)[0]


def resolvent_mass(kind, energy, sigma, delta, size, step):
    # periodic box of length size*step; the resolvent decays on the scale v/delta, far below the box
    x = (np.arange(size)-size//2)*step
    f = np.exp(-(x-1)**2/2+0.4j*x)
    xi = 2*np.pi*np.fft.fftfreq(size, step)
    symbol = {"Z": 2*np.cos(xi), "R2": xi**2, "R3": xi**3}[kind]
    fhat = np.fft.fft(np.fft.ifftshift(f))
    u = np.fft.fftshift(np.fft.ifft(fhat/(symbol-energy-1j*sigma*delta)))
    return delta*np.sum(np.abs(u)**2*k(delta*x))*step


def prediction(kind, energy, sigma):
    if kind == "Z":
        r = np.arccos(energy/2)
        roots, vel = [r, -r], [-2*np.sin(r), 2*np.sin(r)]
    elif kind == "R2":
        r = np.sqrt(energy)
        roots, vel = [r, -r], [2*r, -2*r]
    else:
        r = np.cbrt(energy)
        roots, vel = [r], [3*r*r]
    n = np.arange(-60, 61)
    total = 0
    for r, v in zip(roots, vel):
        if kind == "Z":
            amp = np.sum(np.exp(-(n-1)**2/2+0.4j*n-1j*r*n))/np.sqrt(2*np.pi)
        else:
            amp = np.exp(-(r-0.4)**2/2-1j*(r-0.4))
        total += abs(amp)**2/abs(v)*2*np.pi*law(v, sigma)
    return total


def part_a():
    worst = 0
    for kind, energy, step in (("Z", 0.7, 1.), ("Z", -1.2, 1.), ("R2", 1.3, .25), ("R3", 0.8, .25), ("R3", -0.5, .25)):
        for sigma in (1, -1):
            want = prediction(kind, energy, sigma)
            wrong = prediction(kind, energy, -sigma)
            err = [abs(resolvent_mass(kind, energy, sigma, d, 2**20, step)-want)/want for d in (1e-3, 2.5e-4)]
            assert err[1] < 0.01 and err[1] < 0.5*err[0]+1e-6, (kind, energy, sigma, err)
            if kind == "R3":     # one channel: the sign of the velocity matters
                assert abs(wrong-want)/want > 0.2
            worst = max(worst, err[1])
    print(f"(A) relative error of (a) at delta = 0.00025: at most {worst:.1e}")


def weight(x):
    return 0.5*(1-np.tanh(x-0.15))


def part_b():
    for a, v, sigma in product((0.3, 1., 2.5), (-1.7, 0.6), (1, -1)):
        left = quad(lambda s, a, v, c: np.exp(-2*s)*weight(c*(c*s*v)/a), 0, np.inf, args=(a, v, sigma))[0]/a
        right = quad(lambda s, a, v: np.exp(-2*a*s)*weight(s*v), 0, np.inf, args=(a, v))[0]
        assert abs(left-right) < 1e-7
    print("(B) substitution OK")


def part_c():
    s = np.linspace(0, 60, 600001)
    p = 2.0**-s-4.0**-s
    assert abs(s[np.argmax(p)]-1) < 1e-4 and abs(p.max()-0.25) < 1e-9
    dist = []
    for j in (1, 4, 16, 64, 256):
        w = p**j
        w /= np.trapezoid(w, s)
        dist.append(np.trapezoid(w*abs(s-1), s))
    assert all(b < a for a, b in pairwise(dist)) and dist[-1] < 0.08
    print("(C) mean distance from 1:", " ".join(f"{d:.3f}" for d in dist))


def bump(x):
    # smooth step: 0 for x <= 0, 1 for x >= 1
    with np.errstate(divide="ignore", over="ignore"):
        a = np.where(x > 0, np.exp(-1/np.maximum(x, 1e-300)), 0)
        b = np.where(x < 1, np.exp(-1/np.maximum(1-x, 1e-300)), 0)
    return a/(a+b)


def part_d():
    n = np.arange(-4000, 4001)
    bound = 0
    for size in (1, 1.3, 2, 7.7, 50, 400):
        xl = n*(1-bump((np.abs(n)/size-2)/2))      # chi = 1 on [-2, 2], 0 outside [-4, 4]
        c = 1-np.diff(xl)
        bad = np.abs(c) > 1e-14
        assert np.min(np.abs(n[:-1][bad])) >= size and np.min(np.abs(n[1:][bad])) >= size
        bound = max(bound, np.abs(c).max())
    assert bound < 12
    print(f"(D) coefficients of A - A_L at most {bound:.2f}, none below L")


def part_e():
    size = 2**15
    x = np.arange(size)-size//2
    f = np.exp(-(x-1)**2/2+0.4j*x)
    f /= np.linalg.norm(f)
    xi = 2*np.pi*np.fft.fftfreq(size)
    fhat = np.fft.fft(np.fft.ifftshift(f))
    vel = -2*np.sin(xi)
    mass = np.abs(fhat)**2/size
    want, mean, square = np.sum(mass*k(vel)), np.sum(mass*vel), np.sum(mass*vel**2)
    for sign in (1, -1):
        err = []
        for t in (sign*500., sign*4000.):
            u = np.fft.fftshift(np.fft.ifft(fhat*np.exp(-2j*t*np.cos(xi))))
            d = np.abs(u)**2
            err.append(max(abs(np.sum(d*k(x/t))-want), abs(np.sum(d*x/t)-mean), abs(np.sum(d*(x/t)**2)-square)))
        assert err[1] < 1e-3 and err[1] < err[0]
    print(f"(E) error at |t| = 4000: {err[1]:.1e}")


def part_f():
    # Fourier transform of delta_0 is constant. Modulation by (-1)^n
    # fixes it and conjugates the free hopping operator to its negative.
    xi = 2*np.pi*np.fft.fftfreq(512)
    v = -2*np.sin(xi)
    diff = np.tanh(v)-np.tanh(-v)
    assert abs(diff.mean()) < 1e-14
    assert np.mean(diff**2) > 1
    weight = abs(1+1j*np.exp(-1j*xi))**2
    assert abs(np.mean(weight*diff)) > 1
    print("(F) scalar agreement at delta_0 fails on delta_0 + i delta_1")


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    part_f()
    print("ALL PASS")

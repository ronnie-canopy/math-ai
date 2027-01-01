"""Part II.5.5. Check the high-index pair of discriminant zeros for fixed coefficients.

Exact change of basis and constants, free and constant transfer against lax3.
For nested step potentials use the quasi-derivative, continuous at each jump.
Multiply BACKWARDS with the free growth removed at each step. The forward
product buries the small pair. Two finite resolutions probe the L1 example,
without certifying its infinite tail or any uniform asymptotic estimate.
"""

import lax3
import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.optimize import brentq


def exact():
    w = (-1+sp.I*sp.sqrt(3))/2
    roots = (1, w, sp.conjugate(w))
    u = sp.Matrix([[d**j for d in roots] for j in range(3)])
    v = sp.Matrix([[0, 0, 0], [-1, 0, 0], [0, -1, 0]])
    free = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    assert (free*u-u*sp.diag(*roots)).applyfunc(sp.simplify).is_zero_matrix
    b = (u.inv()*v*u).applyfunc(sp.simplify)
    m, z, a, c = sp.symbols("m z a c")
    f = sp.Matrix([[m, a], [c, m]])
    pair = sp.diag(*roots[1:])*(z-2*m/3) + b[1:, 1:].multiply_elementwise(f)
    disc = sp.expand(pair.trace()**2-4*pair.det())
    assert sp.simplify(disc+3*z**2-4*a*c/9) == 0
    n = sp.symbols("n", positive=True)
    t = 2*sp.pi*n/sp.sqrt(3)
    assert sp.simplify(3*t*2/(3*sp.sqrt(3))-4*sp.pi*n/3) == 0


def transfer(t, zeta, steps):
    # Coordinates (y, y'/t, (y''+p y)/t^2), lambda = i zeta^3.
    result = np.eye(3)
    for length, p, q in steps:  # from x=1 back to 0
        mat = np.array([[0, t, 0], [-p/t, 0, t], [(zeta**3+1j*q)/t**2, -p/t, 0]])
        result = expm(-length*(mat+np.eye(3)*t/2))@result
    return np.real_if_close(result)


def constant_check():
    t = 2*np.pi/np.sqrt(3)
    for p, q in [(0., 0.), (0.6, -0.35)]:
        zeta = t-0.08
        m = lax3.monodromy(1j*zeta**3, 0., lax3.constant(2*p, -q), period=-1., rtol=1e-13)
        s = np.array([[1., 0., 0.], [0., 1/t, 0.], [p/t**2, 0., 1/t**2]])
        direct = np.exp(-t/2)*s@m@np.linalg.inv(s)
        assert np.max(abs(transfer(t, zeta, [(1., p, q)])-direct)) < 2e-12

    # The other two exponents are -k/2 +/- i*pi*n. Their multipliers coincide.
    p, q = 0.6, -0.35
    for n in (2, 8, 32):
        t = 2*np.pi*n/np.sqrt(3)
        k = np.sqrt(t**2-8*p/3)
        lam = 1j*(k**3+2*p*k)+q
        assert abs(lam-1j*(t**3-2*t*p)) < 0.4
        pair = transfer(t, (-1j*lam)**(1/3), [(1., p, q)])
        expected = (-1)**n*np.exp((k-t)/2)
        assert abs(np.trace(pair)-2*expected-np.exp(-k-t/2)) < 2e-12


def boxes(n, depth):
    # Weights telescope. Put all remaining mass on the last box.
    steps = []
    p = -1.
    phat = 0j
    for j in range(1, depth+1):
        length = 2.**(-j)
        steps.append((length, p, 0.))
        mass = 1/np.sqrt(j)-(1/np.sqrt(j+1) if j < depth else 0.)
        p += mass/length
        x = n*length
        phat += mass*np.exp(-1j*np.pi*x)*np.sinc(x)
    steps.append((length, p, 0.))
    assert abs(sum(h*v for h, v, _ in steps)) < 2e-15
    return steps, abs(phat)


def splitting(n, depth, mean=0.):
    steps, a = boxes(n, depth)
    steps = [(h, p+mean, q) for h, p, q in steps]
    t = 2*np.pi*n/np.sqrt(3)

    def disc(z):
        # Cubic discriminant of the full scaled inverse, real on this line.
        b = transfer(t, t+(z-2*mean/3)/t, steps)
        tr = np.trace(b)
        s = (tr**2-np.trace(b@b))/2
        d = np.linalg.det(b)
        return t**2*(tr**2*s**2-4*s**3-4*tr**3*d+18*tr*s*d-27*d**2)

    radius = 2*a/(3*np.sqrt(3))
    assert disc(0) > 0 and disc(-2*radius) < 0 and disc(2*radius) < 0
    z1 = brentq(disc, -2*radius, 0.)
    z2 = brentq(disc, 0., 2*radius)
    # Factor the difference of cubes to avoid losing the small separation.
    u, v = t+(z1-2*mean/3)/t, t+(z2-2*mean/3)/t
    assert abs((u**3+v**3)/2-(t**3-2*t*mean)) < 1.
    gap = (z2-z1)*(u*u+u*v+v*v)/t
    return gap/(8*np.pi*n*a/3), a


def main():
    exact()
    constant_check()
    for n in (4, 9, 16, 37, 64, 128):
        r, a = splitting(n, 36)
        s, b = splitting(n, 48)
        assert abs(r-s)+abs(a-b) < 5e-7
        print(f"n={n:3d}  Fourier={b:.6f}  gap/prediction={s:.8f}  gap/(1.15)={s/np.sqrt(3):.8f}")
        assert abs(s-1) < 0.2/n
        shifted, _ = splitting(n, 36, mean=0.7)
        assert abs(shifted-1) < 0.3/n
    print("ALL PASS")


if __name__ == "__main__":
    main()

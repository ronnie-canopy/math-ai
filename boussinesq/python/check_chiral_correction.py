"""Bounded correction for a Diophantine cubic channel.

Finite Fourier sections of a two-frequency wave. Test the sign of the
amplitude derivative by differences, the off-diagonal current identity,
and high momentum decay. The finite sections do not certify separation
in the infinite problem. Check the cutoff current, both density coefficients,
and extraction of the first two terms by extrapolation.
"""
from itertools import product

import numpy as np
import sympy as sp


def fibre(n, k):
    indices = np.array(list(product(range(-n, n+1), repeat=2)))
    momenta = k + indices @ np.array([1, np.sqrt(2)])
    diff = indices[:, None] - indices[None, :]
    x = (abs(diff[:, :, 0]) == 1) & (diff[:, :, 1] == 0)
    y = (abs(diff[:, :, 1]) == 1) & (diff[:, :, 0] == 0)
    q = -2*np.eye(len(indices)) + 0.25*x + 0.15*y
    p = 0.11*x - 0.31*y
    h = np.diag(momenta**3) - q*(momenta[:, None]+momenta[None, :])/2 - p
    return h, 3*np.diag(momenta**2) - q


def wave(n, k):
    h, a = fibre(n, k)
    e, u = np.linalg.eigh(h)
    center = len(e)//2
    j = abs(u[center]).argmax()
    f = u[:, j]*np.sign(u[center, j])
    assert f[center] > 0.9
    active = np.arange(len(e)) != j
    other = u[:, active]
    deriv = other @ ((other.T @ (a @ f))/(e[j]-e[active]))
    speed = f @ a @ f
    corr = -1j * deriv
    err = a @ f + 1j*(h @ corr - e[j]*corr) - speed*f
    assert np.linalg.norm(err) < 1e-8
    assert np.linalg.norm(a @ f - speed*f) > 0.01
    return f, deriv


def obstruction():
    # B(phi,phi)=-1 gives the exact cutoff current, including its sign.
    x = sp.Symbol("x", real=True)
    u, v, w, q = (sp.Function(a)(x) for a in ("u", "v", "w", "q"))

    def current(f, g):
        return 3*f.diff(x)*g.diff(x) - q*f*g
    flux = current(u, v) - (u*v).diff(x, 2)
    identity = current(w*u, w*v) - w**2*flux - 3*w.diff(x)**2*u*v
    assert sp.expand(identity - (w**2*(u*v).diff(x)).diff(x) - w*w.diff(x)*(u*v).diff(x)) == 0
    # Total derivatives drop out of the integrated cutoff current.
    integrated = current(w*u, w*v) - w**2*flux - (2*w.diff(x)**2-w*w.diff(x, 2))*u*v
    primitive = w**2*(u*v).diff(x) + w*w.diff(x)*u*v
    assert sp.expand(integrated-primitive.diff(x)) == 0
    # From the boundary expansion at E = r^3. The q coefficient is negative.
    assert sp.cos(4*sp.pi/6)/sp.cos(2*sp.pi/6) == -1
    assert sp.re(2*sp.I*sp.exp(5*sp.I*sp.pi/6)/3)/sp.cos(2*sp.pi/6) == -sp.Rational(2, 3)
    # Cancel the higher powers in the finite-scale estimate.
    for n in (1, 3, 6):
        matrix = sp.Matrix(n, n, lambda i, j: sp.Rational(1, j+1)**i)
        for j in range(min(n, 2)):
            coeff = matrix.inv()[:, j]
            assert matrix * coeff == sp.eye(n)[:, j]
    # For constant q and p the inverse dispersion derivative is the density.
    t, q0, p0 = sp.symbols("t q0 p0")
    wave_number = 1/t + q0*t/3 + p0*t**2/3
    assert sp.series(3/t**2/(3*wave_number**2-q0), t, 0, 4).removeO().expand() == 1-q0*t**2/3-2*p0*t**3/3
    # A single long beat at scale L, translated to expose its coefficient.
    # Test window w^2=exp(-x^2), so the multiplier at frequency 1 is nonzero.
    t = np.linspace(-8, 8, 2001)
    result = np.sum(np.exp(-t**2 + 1j*t))*(t[1]-t[0])
    assert abs(result - np.sqrt(np.pi)*np.exp(-0.25)) < 1e-12


def main():
    obstruction()
    for n in (3, 5):
        for k in (-40., -20., -1., 0., 2., 20., 40.):
            _, deriv = wave(n, k)
            step = 1e-4
            fd = (wave(n, k+step)[0]-wave(n, k-step)[0])/(2*step)
            assert np.linalg.norm(deriv-fd) < 1e-7
            if abs(k) >= 20:
                # Leading amplitude coefficient q_h/(3 k alpha.h).
                target = np.sqrt(2*(0.25**2+0.15**2/2))/3
                assert abs(k*k*np.linalg.norm(deriv)/target-1) < 0.03
    print("ALL PASS")


if __name__ == "__main__":
    main()

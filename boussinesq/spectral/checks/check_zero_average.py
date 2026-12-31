"""Part III, one-cell averaging in Theorem 2.9.

Check the identities and limiting constants exactly. Test the conditional
integral with smooth transitions to constant exteriors, one varied full
cell, and the observation inside the next cell. Independent second-order
solutions predict the mass of the narrow peak of the cubic Green function.
Quadrature on a fixed amplitude mesh misses the peak. A change of variable
resolves its width. This deterministic check does not test random limits.
"""

import numpy as np
import sympy as sp
from check_cell_stress import B0, bump, cells, taylor
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import expit, roots_legendre

B = .045
OBS = 1.37


def symbolic():
    h, n, k, m, r = sp.symbols('h n k m r', real=True)
    form = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    v = sp.Matrix([1, 2*m, 2*m**2+h*n])
    w = sp.Matrix([1, 2*r, 2*r**2+h*k])
    assert sp.expand((v.T*form*w)[0]-2*(m-r)**2-h*(n+k)) == 0
    x = sp.Symbol('x', positive=True)
    # Substitute t = x^2 in the Poisson integral of the even limit measure.
    assert sp.simplify(sp.integrate(2/(1+x**4), (x, 0, sp.oo))-sp.pi/sp.sqrt(2)) == 0
    # Under constant q=-4 B^2 the incoming root satisfies r^3-4 B^2 r=h.
    # With first component 1 the squared half-line norm is 1/(2r).
    assert sp.cancel(2*(r*r-2*m*m)-r*r-(r**3-4*m*m*r)/r) == 0


def profile(x, a):
    if x < 0 or x > 2:
        t = -x if x < 0 else x-2
        return -4*B**2*(expit(1/(1-t)-1/t) if t < 1 else 1.)
    return a*bump(x) if x <= 1 else .14*bump(x-1)


def solve(rhs, start, stop, initial):
    sol = solve_ivp(rhs, (start, stop), initial, method="DOP853",
                    rtol=4e-13, atol=1e-15, max_step=.025)
    assert sol.success
    return sol.y[:, -1]


def schrodinger(a, side):
    # side = +1 for forward propagation from the left.
    def rhs(x, v):
        y, dy = v[:2]
        return [dy, -profile(x, a)*y/4, side*y**4, bump(x)*y**2/4]

    initial = [1, side*B, 1/(4*B), 0]
    y, dy, mass, weight = solve(rhs, -1 if side == 1 else 3, OBS, initial)
    return dy/y, mass/y**4, -weight/y**2


def propagate(start, stop, h, initial):
    def rhs(x, v):
        u, du, jet = v.reshape(3, -1)
        q = profile(x, 0)
        return np.array([du, jet-q*u/2, h*u-q*du/2]).ravel()

    return solve(rhs, start, stop, np.asarray(initial).ravel()).reshape(3, -1)


def conditional(h, root, slope, mass, count):
    r = brentq(lambda t: t**3-4*B**2*t-h, 2*B, 1., xtol=1e-16)
    left = propagate(-1., 0., h, [1., r, r*r-2*B**2])[:, 0]
    mid = propagate(1., OBS, h, np.eye(3))
    right = propagate(3., OBS, -h, [1., -r, r*r-2*B**2])[:, 0]
    width = np.sqrt(h*mass/2)/abs(slope)
    lo, hi = np.arctan((np.array([-1., 1.])-root)/width)
    x, weights = roots_legendre(count)
    angle = (hi+lo)/2+(hi-lo)*x/2
    amplitudes = root+width*np.tan(angle)
    coeff = taylor(1j*h, "Q").real
    v = (cells(coeff, amplitudes) @ left) @ mid.T
    imag = (v[:, 0]*right[0]/(v @ (B0.real @ right)))
    # Uniform law on [-1,1].
    integral = np.sqrt(h)*width*(hi-lo)/4*np.dot(weights, imag/np.cos(angle)**2)
    return integral


def main():
    symbolic()
    m, n, _ = schrodinger(0., -1)
    root = brentq(lambda a: schrodinger(a, 1)[0]-m, -1., 1.)
    _, left_mass, slope = schrodinger(root, 1)
    mass = n+left_mass
    target = np.pi/(2*np.sqrt(2*mass)*abs(slope))
    print(f'Matching amplitude {root:.8f}, N {mass:.6f}, target {target:.8f}')
    errors = []
    for h in [1e-5, 1e-7, 1e-9]:
        coarse, fine = [conditional(h, root, slope, mass, count) for count in (160, 320)]
        errors.append(abs(fine/target-1))
        print(f'h={h:g}, average {fine:.8f}, relative error {errors[-1]:.2e}, mesh change {abs(fine-coarse):.2e}')
        assert abs(fine-coarse) < 2e-6
    assert errors[2] < errors[1] < errors[0] and errors[2] < .002
    print('ALL PASS')


if __name__ == '__main__':
    main()

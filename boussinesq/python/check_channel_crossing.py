"""#223. Test position versus time of passage in a two-speed system.

For free and smooth coupled coefficients integrate the stationary ODE
and construct a Gaussian packet by Fourier quadrature. Integrate position
density on the right of a cut and compare with time-integrated current
at the cut. Check the first time moment against the energy derivative
computed from a spatial Gram integral. Absolute tolerance 3e-8, comparing
two quadrature orders. This does not simulate an infinite hierarchy.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp

D = np.array([1., 2.])
CUT = 2.0


def quadrature(n, a, b):
    z, w = leggauss(n)
    return (b+a)/2+z*(b-a)/2, w*(b-a)/2


def packet(gain, n):
    e, w = quadrature(n, -5., 7.)
    amp = np.exp(-2*(e-1)**2)*(4/np.pi)**.25

    def ode(x, y):
        f = y.reshape(-1, 2)
        return (1j*(e[:, None]*D*f-gain*np.cos(1.2*x)*f[:, ::-1])).ravel()

    y0 = np.column_stack((amp, np.zeros_like(e))).astype(complex)
    sol = solve_ivp(ode, (0., 16.), y0.ravel(), method="DOP853",
                    atol=1e-14, rtol=3e-12, dense_output=True)
    assert sol.success
    f = sol.sol(CUT).reshape(-1, 2)
    assert np.max(abs(np.sum(abs(f)**2, axis=1)-amp**2)) < 1e-9

    def current(t):
        y = np.exp(-1j*np.outer(t, e)) @ (w[:, None]*f)
        return np.sum(abs(y)**2, axis=1)/(2*np.pi)

    def spatial(x):
        return sol.sol(x).reshape(n, 2, -1)

    x, dx = quadrature(60, 0., CUT)
    mean = np.einsum("e,ecx,c,x->", w, abs(spatial(x))**2, D, dx)
    t, dt = quadrature(150, -13., 17.)
    first = (dt*t) @ current(t)
    errors = [abs(first-mean), abs(dt@current(t)-1)]
    x, dx = quadrature(140, CUT, 16.)
    samples = spatial(x)
    for time in [1., 3., 5.]:
        t, dt = quadrature(110, -13., time)
        phi = np.einsum("e,ecx->cx", w*np.exp(-1j*e*time), samples)
        mass = np.einsum("cx,c,x->", abs(phi)**2, D, dx)/(2*np.pi)
        errors.append(abs(mass-dt@current(t)))
    if not gain:
        errors.append(abs(mean-CUT))
    print("gain", gain, "nodes", n, "mean", mean, "largest error", max(errors))
    assert max(errors) < 3e-8
    return mean


def smooth_train(n):
    """One finite stage at the proof scaling using smooth, finite-width pulses.

    Integrate the cell transfer and its first 8 Taylor coefficients in
    pulse amplitude. Check against a direct solve at maximal amplitude.
    The length-n train contributes at most 2*n to the unnormalized Gram.
    """
    E = 1.43
    a = n**(-.4)
    order = 8

    def bump(x):
        if x <= 0 or x >= 1:
            return 0.
        return np.exp(4-1/(x*(1-x)))

    # Normalize the pulse area so the asymptotic transition is visible.
    from scipy.integrate import quad
    mass = quad(bump, 0, 1, epsabs=1e-14)[0]

    def rhs(x, flat):
        y = flat.reshape(-1, 2, 2)
        d = 1j*E*D[None, :, None]*y
        d[1:-1] -= 1j*bump(x)/mass*y[:-2, ::-1]
        d[-1] -= 1j*a*bump(x)/mass*y[-1, ::-1]
        return d.ravel()

    init = np.zeros((order+2, 2, 2), complex)
    init[0] = init[-1] = np.eye(2)
    sol = solve_ivp(rhs, (0, 1), init.ravel(), method="DOP853", atol=2e-15, rtol=2e-13)
    assert sol.success
    coeff = sol.y[:, -1].reshape(-1, 2, 2)

    def cell(z):
        return np.polynomial.polynomial.polyval(z, coeff[:-1])

    assert np.linalg.norm(cell(a)-coeff[-1]) < 3e-12
    m = np.arange(n)
    y = np.minimum(m, n-m)/(.08*n)
    y = np.clip(2*y-1, 1e-8, 1-1e-8)
    chi = np.exp(-np.logaddexp(0., 1/y-1/(1-y)))
    cells = np.moveaxis(cell(a*chi*np.cos(np.pi*m*(m-1)/(2*n))), -1, 0)
    T = np.eye(2)
    for step in cells:
        T = step @ T
    stay = abs(T[0, 0])**2
    assert np.linalg.norm(T.conj().T@T-np.eye(2)) < 2e-8
    C = np.diag(D-1.5)
    mixed = (C+T.conj().T@C@T)/2
    assert np.linalg.norm(mixed@mixed-stay*np.eye(2)/4) < 2e-8
    print("N", n, "stay", stay, "centered square", np.linalg.norm(mixed, 2)**2)
    return stay


def main():
    for gain in [0., 1.7]:
        assert abs(packet(gain, 192)-packet(gain, 220)) < 3e-8
    assert smooth_train(16384) < smooth_train(2048) < .2
    print("ALL PASS")


if __name__ == "__main__":
    main()

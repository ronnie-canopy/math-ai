"""Interior triple multipliers at energy zero for notes/two-pole-collisions.md.

Locate the phase by the spectral curve, then integrate the full 3x3 equation
independently. Compare matrices in scaled jet coordinates because extracting
individual eigenvalues near a multiple eigenvalue can be misleading.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def main():
    p = sp.Symbol("p")
    Y, D = (p+1/p)/2, (p-1/p)/2
    L = p**3-3*p
    assert sp.expand(4*Y**3-6*Y+4*D**3-L) == 0
    assert sp.expand(-8*L*Y**3-12*Y**2+12*L*Y+L**2+16) == 0
    pi = np.pi
    tau = 1.1j
    j = np.arange(1, 40)
    q = np.exp(2j*pi*tau*j).real
    a = q/(1-q)
    eta = pi**2/3*(1-24*(j*a).sum())
    g2 = 4*pi**4/3*(1+240*(j**3*a).sum())
    g3 = 8*pi**6/27*(1-504*(j**5*a).sum())

    def wp(z):
        val = -eta + (pi/np.sin(pi*z))**2-8*pi**2*(j*a*np.cos(2*pi*j*z)).sum()
        der = -2*pi**3*np.cos(pi*z)/np.sin(pi*z)**3+16*pi**3*(j**2*a*np.sin(2*pi*j*z)).sum()
        return val, der

    def phase(k):
        y = np.sqrt((4*k**3-g2*k-g3)/(3*k**2-g2))
        t = brentq(lambda t: wp(-1j*t)[0].real-k+y*y, 1e-5, 0.54, xtol=1e-15)
        z = -1j*t
        assert abs(wp(z)[1]/(1j*y*(3*k-2*y*y))-1) < 1e-10
        return y+(pi/np.tan(pi*z)+4*pi*(a*np.sin(2*pi*j*z)).sum()).imag

    s = 0.21
    for m in (2, 3, 5, 10, 20):
        approx = (2*pi*m)**2/3-2*eta
        k = brentq(lambda k, m=m: phase(k)-2*pi*m, approx-3, approx+3, xtol=1e-13)
        assert abs(k-approx)*m**2 < 20
        print(m, k, (k-approx)*m**2)
        if m > 5:
            continue
        b = 3j*np.sqrt(k-wp(2*s)[0].real)
        scale = np.sqrt(3*k)

        def rhs(x, data, k=k, b=b, scale=scale):
            (u, du), (v, dv) = wp(x+tau/2-s), wp(x+tau/2+s)
            r = b*(u-v)-1.5*(du+dv)
            f, g, h = data.reshape(3, 3)
            return np.array([scale*g, scale*h, -r*f/scale**2-3*(k-u-v)*g/scale]).ravel()

        sol = solve_ivp(rhs, (0, 1), np.eye(3, dtype=complex).ravel(),
                        method="DOP853", rtol=2e-12, atol=1e-13)
        error = np.linalg.norm(sol.y[:, -1].reshape(3, 3)-np.eye(3))
        assert sol.success and error < 1e-9, error
        print("  scaled monodromy defect", error)
    # Compare lifted phases at two interior energies to the limiting cubic.
    for k in (400, 1600, 6400):
        gaps = []
        for energy in (0.2, 1.8):
            e = k**1.5*energy
            roots = np.roots([-8*e, -4*(3*k*k-g2), 12*k*e, e**2+4*(4*k**3-g2*k-g3)])
            assert np.isreal(roots).all()
            phases = []
            for y in roots:
                W = e/2-2*y**3+3*k*y
                t = brentq(lambda t, y=y, k=k: wp(-1j*t)[0].real-k+y*y, 1e-6, 0.54, xtol=1e-15)
                z = -1j*np.sign(W)*t
                assert abs(wp(z)[1]/(1j*W)-1) < 1e-7
                phases.append(y+(pi/np.tan(pi*z)+4*pi*(a*np.sin(2*pi*j*z)).sum()).imag)
            expected = np.sort(np.roots([1, 0, -3, -energy]))
            assert np.max(abs(np.sort(phases)/np.sqrt(k)-expected)) < 50/k
            gaps.append(np.diff(np.sort(phases))[0]/(2*pi))
        print(k, "interior crossings at least", int(np.floor(gaps[0])-np.ceil(gaps[1])+1))
        assert gaps[0]-gaps[1] > 0.1*np.sqrt(k)
    print("ALL PASS phase crossings, scaled cubic and independent full monodromy at zero")


if __name__ == "__main__":
    main()

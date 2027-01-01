"""#215. IV.3.1 versus arXiv:2511.01516v1 (1.57), (2.1), (2.16).

Check the free Vandermonde, signed minors and flux derivative exactly.
Compare a solve in the three right free columns against the two Jost
solutions at interior sections for a compact smooth pair, at both signs.
Boundary-centered jets need two exponential factors. ODE tolerance 1e-12,
comparison tolerance 2e-8 including a fourth-order numerical derivative.
"""
import numpy as np
import sympy as sp
from check_embedded import Prescribed
from check_scattering import A_SUPPORT, d_prime, jost, jost_right
from lax3 import monodromy, rhs, zeta_plus
from scipy.integrate import solve_ivp


def exact():
    k = sp.Symbol("k", nonzero=True)
    omega = (-1+sp.I*sp.sqrt(3))/2
    roots = [-sp.I*k*r for r in (1, omega, omega**2)]
    V = sp.Matrix([[r**j for r in roots] for j in range(3)])
    assert sp.simplify(V.det()-3*sp.sqrt(3)*k**3) == 0
    z = roots[0]
    assert (sp.Matrix([[z*z, z, 1]])*V).applyfunc(sp.simplify) == sp.Matrix([[3*z*z, 0, 0]])
    # The last two columns are solutions with y''' = 2p y' + a y.
    y, yp, ypp, w, wp, wpp, p, a = sp.symbols("y yp ypp w wp wpp p a")
    W = y*wp-yp*w
    Wp = y*wpp-ypp*w
    Wpp = yp*wpp-ypp*wp+y*(2*p*wp+a*w)-(2*p*yp+a*y)*w
    u, up, upp = sp.symbols("u up upp")
    det = sp.Matrix([[u, y, w], [up, yp, wp], [upp, ypp, wpp]]).det()
    assert sp.expand(det-u*(Wpp-2*p*W)+up*Wp-upp*W) == 0
    dp, b = sp.symbols("dp b")
    dflux = ((2*p*up+(dp+b)*u)*y+u*(2*p*yp+(dp-b)*y)
             - 2*dp*u*y-2*p*(up*y+u*yp))
    assert sp.expand(dflux) == 0


def check(E, pot):
    z = zeta_plus(E)
    k = 1j*z
    assert abs(-k**3-E) < 1e-12
    rates = z*np.exp(2j*np.pi*np.arange(3)/3)
    V = np.vander(rates, 3, increasing=True).T
    a = A_SUPPORT
    M = monodromy(E, -a, pot, 2*a)
    amps = np.linalg.solve(V*np.exp(a*rates), M @ (V[:, 0]*np.exp(-a*z)))
    grid = np.linspace(-a, a, 17)
    D, u = jost(E, grid, pot)
    f = jost_right(E, grid, pot).conjugate()
    bare = u[2]*f[0]-u[1]*f[1]+u[0]*f[2]
    flux = bare+np.array([pot[0](x) for x in grid])*u[0]*f[0]
    scale = np.exp(-2*a*z)/(3*z*z)
    assert max(abs(flux*scale-D)) < 2e-8
    assert abs(amps[0]-D) < 2e-8
    assert max(abs(bare*scale-D)) > 1e-5
    return D


def radial(E, pot):
    """Differentiate the jet and both free normalizations at fixed potential."""
    a, z = A_SUPPORT, zeta_plus(E)
    powers = np.arange(3)
    left = z**powers*np.exp(-a*z)
    right = z**(-powers)*np.exp(-a*z)/3

    def system(x, pair):
        jets = pair.reshape(3, 2)
        out = rhs(x, jets, -1j*E, pot).reshape(3, 2)
        out[2, 1] -= 3j*E*jets[0, 0]
        return out.ravel()

    initial = np.column_stack((left, (powers-a*z)*left))
    sol = solve_ivp(system, (-a, a), initial.ravel(), method="DOP853", rtol=1e-12, atol=1e-13)
    assert sol.success
    u, du = sol.y[:, -1].reshape(3, 2).T
    return right @ (du-(powers+a*z)*u)


def main():
    exact()
    for E in (1., -1.):
        pot = Prescribed(E, .12, -.2).potential()
        assert abs(check(E, pot)) < 2e-8
        assert abs(check(E*1.1, pot)) > 1e-5
        k = 1j*zeta_plus(E)
        h = 2e-5
        slope = (jost(-((1+h)*k)**3, pot=pot)[0]-jost(-((1-h)*k)**3, pot=pot)[0])/(2*h)
        assert abs(slope-3*E*d_prime(E, pot)) < 2e-8 and abs(slope) > 1e-4
        assert abs(slope-radial(E, pot)) < 2e-8
        print("energy", E, "radial derivative modulus", abs(slope))
    print("ALL PASS")


if __name__ == "__main__":
    main()

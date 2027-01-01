"""#320. Sample nonlinear cubic Weyl differences on short blocks with gaps.

Use a wedge product propagated separately to avoid catastrophic cancellation.
The oblique cancellation concerns the differential only. Test both signs of
the angle, including the sign reversal in integrating q' by parts.
Compare constant-layer propagation in each mode with a jet matrix
exponential. This checks the exchange of slow modes, not continuation.
"""

import numpy as np
import sympy as sp
from check_local_bm import fit, rate, weyl_pair
from scipy.integrate import quad
from scipy.linalg import expm


def paired_rays():
    omega = np.exp(2j*np.pi/3)
    for q, p in [(0., 0.), (1.2, -0.7)]:
        for angle, slow in [(0.32, 2), (-0.17, 1)]:
            z = 12*np.exp(1j*angle)
            roots = np.roots([1, 0, q, 1j*p-z**3])
            r = np.array([min(roots, key=lambda x: abs(x-z*w)) for w in (1, omega, omega**2)])
            assert r[0].real > r[slow].real > r[3-slow].real
            basis = np.vstack([np.ones(3), r, r**2])
            jet = np.array([[0, 1, 0], [0, 0, 1], [z**3-1j*p, -q, 0]])
            length = 0.25
            for mode in (1, 2):
                line = np.array([1., 0., 0.])
                line[mode] = 0.01
                out = np.linalg.solve(basis, expm(length*jet)@(basis@line))
                ratios = out/out[0]
                assert abs(ratios[mode]-0.01*np.exp(length*(r[mode]-r[0]))) < 1e-13
                assert abs(ratios[3-mode]) < 1e-13


def cancellation():
    for sign in (-1, 1):
        alpha = (-1+sign*sp.I*sp.sqrt(3))/2
        c = sign/(2*sp.sqrt(3))
        assert sp.simplify((1-alpha)*(sp.Rational(1, 2)+sp.I*c)-1) == 0
        z = 3*np.exp(-sign*0.3j)
        gap = z*(1-complex(alpha))
        other = z*(1-complex(sp.conjugate(alpha)))
        assert gap.real < other.real
        for s, slow in [(gap, True), (other, False)]:
            def integrand(y, s=s, z=z, c=complex(c)):
                q = (y+2)**2*(y+0.5)**2
                dq = 2*(y+2)*(y+0.5)*(2*y+2.5)
                return np.exp(s*y)*(z*q+(0.5+1j*c)*dq)
            value = quad(integrand, -2, -0.5, complex_func=True, epsabs=1e-14)[0]
            assert abs(value) < 1e-13 if slow else abs(value) > 1e-6


def blocks():
    radii = [k for lo in (12, 24, 48) for k in range(lo, lo+5)]
    for depth in (0.5, 1.25):
        for drift in (0., 1.):
            logs, gaps = [], []
            for k in radii:
                z = k+1j*drift*np.log(k)
                u, v, wedge, root = weyl_pair(1j*z**3, depth)
                assert abs(root-z) < 1e-11
                logs.append(np.log((abs(wedge[2])/abs(z)+abs(wedge[1])/abs(z)**2)/abs(u[0]*v[0])))
                gaps.append(rate(z))
            estimate = fit(radii, logs, gaps)[2]
            print("depth, drift, fitted depth", depth, drift, estimate)
            assert abs(estimate-depth) < 0.025


def main():
    paired_rays()
    cancellation()
    blocks()
    print("ALL PASS")


if __name__ == "__main__":
    main()

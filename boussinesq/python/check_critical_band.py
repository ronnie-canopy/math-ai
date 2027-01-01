"""II.4.4. Critical splitting of the central band when the BK quadratic vanishes.

Exact perturbation in the Fourier basis, including arbitrary phase. Compare
against Hermitian fibers, their turning points and ODE multipliers from lax3.
Widths of order eps^(9/2) and eps^6 cannot be resolved by a fixed energy
mesh. The inner products here use wave numbers n+k, energy in units (2pi)^3.
"""

import numpy as np
import sympy as s
from lax3 import TWO_PI as d
from lax3 import floquet
from scipy.optimize import brentq


def slopes(p, q, order):
    # Fourier perturbation recurrence differentiated at k=0, in scaled units
    step = set(p) | set(q)
    waves = [{0: (s.S.One, s.S.Zero)}]
    coeff = [(0, 0)]
    for j in range(1, order+1):
        rhs = {}
        for n, (a, b) in waves[-1].items():
            for l in step:
                m = n + l
                w = q.get(l, 0) - (m+n)*p.get(l, 0)
                c, e = rhs.get(m, (0, 0))
                rhs[m] = (c+w*a, e+w*b-2*p.get(l, 0)*a)
        coeff.append(tuple(map(s.expand, rhs.pop(0, (0, 0)))))
        for t in range(1, j):
            h, g = coeff[t]
            for m, (a, b) in waves[j-t].items():
                c, e = rhs.get(m, (0, 0))
                rhs[m] = (c-h*a, e-h*b-g*a)
        waves.append({m: (s.expand(-c/m**3), s.expand(3*c/m**4-e/m**3)) for m, (c, e) in rhs.items() if m})
    return coeff


def exact():
    z = s.Symbol("z", nonzero=True)
    c = (z + 1/z)/2
    p = {1: 1, -1: 1}
    q = {1: z/s.sqrt(3), -1: 1/z/s.sqrt(3)}
    a = slopes(p, q, 6)
    assert all(a[j][1] == 0 for j in (1, 2, 3, 5))
    assert s.expand(a[4][1] - (10-33*c**2/2)) == 0
    assert s.expand(a[6][1] - 2*(15396*c**2-560)/729) == 0
    assert 2*(15396*s.Rational(20, 33)-560)/729 == s.Rational(21440, 891)
    p2 = {n: 1 for n in (-2, -1, 1, 2)}
    a = slopes(p2, {n: abs(n)/s.sqrt(3) for n in p2}, 3)
    assert [a[j][1] for j in (1, 2, 3)] == [0, 0, 11]
    # BK's sign on either side with P/d^2=2 cos, Q/d^3=2 b cos.
    b = s.Symbol("b", real=True)
    assert s.expand(slopes(p, {1: b, -1: b}, 2)[2][1]) == 6*b**2-2
    print("exact: v3=11, v4=10-33 cos^2/2, v6 at equality=21440/891")


def data(two, phase):
    amps = {1: np.exp(1j*phase)/np.sqrt(3)}
    if two:
        amps[2] = 2/np.sqrt(3)
    return amps


def band(amps, eps, k, n):
    modes = np.arange(-n, n+1)
    j = modes[:, None]-modes
    w = modes+k
    p = np.zeros_like(j, dtype=float)
    q = np.zeros_like(j, dtype=complex)
    for l, a in amps.items():
        p[abs(j) == l] = 1
        q[j == l], q[j == -l] = a, np.conj(a)
    h = np.diag(w**3)+eps*(q-(w[:, None]+w)*p)
    vals, vecs = np.linalg.eigh(h)
    u = vecs[:, n]
    return vals[n], np.vdot(u, (3*w**2)*u-2*eps*(p@u)).real


def ode(amps, eps, energy, count):
    def poly(x, derivative=False):
        return sum(2*((1j*d*l if derivative else 1)*np.exp(1j*d*l*x)).real for l in amps)

    pot = (lambda x: 2*eps*d**2*poly(x), lambda x: 2*eps*d**2*poly(x, True),
           lambda x: -eps*d**3*sum(2*(a*np.exp(1j*d*l*x)).real for l, a in amps.items()),
           lambda x: 2*eps*d**5*sum(l*l*(a*np.exp(1j*d*l*x)).real for l, a in amps.items()))
    rho, _ = floquet(d**3*energy, 0., pot)
    assert sum(abs(abs(rho)-1) < 1e-6) == count, rho
    assert min(abs(rho[j]-rho[i]) for i in range(3) for j in range(i)) > 1e-4


def test_case(amps, eps, order, coeff):
    e, v = band(amps, eps, 0., 12)
    assert abs(v-band(amps, eps, 0., 8)[1]) < 1e-12
    assert abs(v/(coeff*eps**order)-1) < .06
    ode(amps, eps, e, 3 if v < 0 else 1)
    print(f"eps={eps:+.4g}, v/eps^{order}={v/eps**order:.8g}")
    if v < 0:
        def slope(k):
            return band(amps, eps, k, 12)[1]

        r = 2*np.sqrt(-v/3)
        a, b = brentq(slope, -r, 0), brentq(slope, 0, r)
        top, bottom = (band(amps, eps, k, 12)[0] for k in (a, b))
        width = top-bottom
        ratio = width/(4*(-v/3)**1.5)
        assert abs(ratio-1) < .005
        ode(amps, eps, top+width/2, 1)
        print(f"  width in physical energy={width*d**3:.8g}, scaled ratio={ratio:.8g}")


def main():
    exact()
    assert band({}, 0., .125, 5) == (.125**3, 3*.125**2)
    for eps in (-.01, .01):
        test_case(data(True, 0.), eps, 3, 11)
    test_case(data(False, 0.), .02, 4, -6.5)
    test_case(data(False, np.pi/2), .02, 4, 10)
    test_case(data(False, np.arccos(np.sqrt(20/33))), .04, 6, 21440/891)
    print("ALL PASS")


if __name__ == "__main__":
    main()

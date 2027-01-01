"""Finite checks for #325. No numerical test certifies Banach-space bounds.

Check the exact edge scaling, strip inversion, reflected product, and sign
of the inverse contour correction on a test with a nonzero jump.
"""

import numpy as np
import sympy as sp
from scipy.integrate import quad_vec, solve_ivp


def weights():
    # Hundredths, kept integral to check the strict losses in V.5.9.
    split = 99
    assert split < 100
    assert 145*split**2 > 140*100**2
    assert 2*90*split**2 > 170*100**2
    assert 90*split**2 > 85*100**2
    assert 140-100 > 39 and 39+85 > 100
    assert 32+1 > 16  # integrable power on the vertical line
    assert 100*15 > 90*16 and 170*15 > 145*16


def edge():
    r = sp.sqrt(3)
    i = sp.I
    a = (-1-i*r)/2
    z = (r-i)/2
    s = (1-a)*z
    k = 3*(1+i*r)/2
    assert sp.simplify(-k*a*s*s/(9*z*z)) == -1
    b, d, m, n, delta = sp.symbols("b d m n delta", real=True)
    v, w = b+i*d, m+i*n
    odd, even = delta*v/(3*z), delta*w/(3*z)
    diff = (odd+even)*sp.conjugate(odd+even)-(even-odd)*sp.conjugate(even-odd)
    assert sp.simplify(s*s*diff/(4*delta)-delta*(b*m+d*n)/3) == 0


def strip():
    # A real Fourier polynomial has both signs of the frequency.
    k = np.arange(-4, 5)
    h = (1+0.3j*k)*np.exp(-0.5*k*k)
    x = np.linspace(1, 6, 61)
    e = np.exp(1j*x[:, None]*k)
    b = np.pi/3
    assert np.max(abs((e@(h/np.cosh(b*k))).imag)) < 1e-13
    assert np.max(abs((e@(h*np.exp(b*k)/np.cosh(b*k))).real-e@h)) < 1e-13
    rng = np.random.default_rng(324)
    for _ in range(50):
        e, o, m, u, t = rng.normal(size=5)+1j*rng.normal(size=5)
        g = u/e+np.conj(o/e)*(m+u)/e
        t = -g.real+1j*t.imag
        assert abs((np.conj(e+o)*(m+u)).real - abs(e)**2*(m/e+g).real) < 1e-12
        reflected = -e*np.conj(t)-u-e*np.conj(u/e)-np.conj(o/e)*(m+u)-o*np.conj((m+u)/e)
        assert abs(e*t-reflected) < 1e-12
    for theta in np.linspace(-np.pi/2, -np.pi/3, 31):
        mirror = -2*np.pi/3-theta
        for radius in (2.0, 20.0, 1e6):
            ratio = np.exp(-(np.log(radius)+1j*theta)**2+(np.log(radius)-1j*mirror)**2)
            assert abs(abs(ratio)-np.exp(theta**2-mirror**2)) < 1e-11


def jump():
    # H = integral J(r)/(r-s) dr, J=e^(-4r), r>=2. Its inverse on
    # Re s=1 equals j(y) on y<0 and zero on y>0. Subtract j on [0,1].
    errors = []
    for radius in (4, 8, 16):
        s = radius*(1+0.5j)
        target = quad_vec(lambda r, s=s: np.exp(-4*r)/(r-s), 2, np.inf, epsabs=1e-17)[0]
        approx = -quad_vec(lambda y, s=s: np.exp(-s*y-2*(4-y))/(4-y), 0, 1, epsabs=1e-17)[0]
        errors.append(abs(target-approx))
        assert errors[-1] < 0.01*np.exp(-radius)
    assert errors[2] < errors[1] < errors[0]


def finite_amplitude():
    """Compare ordinary jets and the transformed Riccati system at nonzero amplitude."""
    a = np.exp(-2j*np.pi/3)
    g = a.conjugate()
    kappa = 3*np.exp(1j*np.pi/3)
    delta = 0.23
    for radius in (3.0, 5.0, 9.0):
        z = radius/(1-a)
        modes = np.array([1, a, g])
        basis = (modes*z)[None, :]**np.arange(3)[:, None]
        m = np.array([[-1, g, 0], [0, -g, a], [1, 0, -a]])
        values = []
        for sign in (1, -1):
            def rhs(y, w, sign=sign, z=z, modes=modes, m=m):
                if 0 < y < 1:
                    h = y*(1-y)
                    f = np.exp(4-1/h)
                    df = f*(1-2*y)/h**2
                else:
                    f = df = 0.
                q = delta*(y+sign)*f
                qx = -delta*(f+(y+sign)*df)
                extra = sign*delta*f*y*y
                p = extra-qx/(2*np.sqrt(3))
                # Ordinary jet multiplied by exp(-zx), y=-x.
                left = z*w[:3]-np.array([w[1], w[2], (z**3-1j*p-qx/2)*w[0]-q*w[1]])
                mat = z*np.diag(modes)+q*m/(3*z)-1j*extra*modes[:, None]/(3*z*z)
                line = np.r_[1, w[3:]]
                flow = mat@line
                return np.r_[left, w[3:]*flow[0]-flow[1:]]

            sol = solve_ivp(rhs, (1., 0.), np.r_[basis[:, 0], 0, 0], method="DOP853",
                            rtol=1e-12, atol=1e-14, max_step=0.01)
            assert sol.success and sol.t[-1] == 0.
            coeff = np.linalg.solve(basis, sol.y[:3, -1])
            ratios = coeff[1:]/coeff[0]
            assert np.max(abs(ratios-sol.y[3:, -1])) < 1e-11
            values.append(ratios)
        odd = (values[0]-values[1])/2
        even = (values[0]+values[1])/2
        lhs = (radius**2*kappa*odd[0]/(3j*delta)).imag
        rhs_flux = -delta/3*((odd[1]*3*z/delta).conjugate()*(even[1]*3*z/delta)).real
        assert abs(rhs_flux) > 1e-8 and abs(lhs-rhs_flux) < 1e-11


def main():
    weights()
    edge()
    finite_amplitude()
    strip()
    jump()
    print("ALL PASS")


if __name__ == "__main__":
    main()

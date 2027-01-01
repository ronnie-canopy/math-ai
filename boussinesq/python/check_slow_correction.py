"""Referee tests for notes/slow-correction.md.

Compare an exact gamma quotient with backward integration of pure powers.
On logarithmic tails compare the leading and corrected boundary densities
against a scaled ODE. No constants recovered from numerical fitting.
"""

import numpy as np
from check_slow_density import K, ell, endpoint
from scipy.integrate import quad
from scipy.special import gamma

COEFF = (1-2*K-np.pi/2)/2


def exact(a, phase):
    return gamma(-1/a)/gamma(2/a)*(phase/a**3)**(1/a)


def powers():
    for a in (1.6, 1.9, 2., 2.1, 2.4):
        def weight(s, a=a):
            return np.exp((a-2)*s)

        for phase in (1., 1j, np.exp(-.9j)):
            r, _ = endpoint(0., 0., phase, 350., weight)
            err = abs(r-exact(a, phase))
            print("power", a, "phase", phase, "absolute slope error", err)
            assert err < 2e-8
    h = 1e-5
    for phase in (1., 1j, np.exp(-.9j)):
        diff = (exact(2+h, phase)-exact(2-h, phase))/(2*h*exact(2, phase))
        assert abs(diff-(2*K-1-np.log(phase))/4) < 1e-9


def density(s, beta):
    b = ell(s, beta)
    mass = quad(ell, -42., s, args=(beta,), points=[0.], epsabs=1e-12, epsrel=1e-12)[0]
    r, z = endpoint(s, beta, 1j, 240.)
    high = endpoint(s, beta, 1j, 360.)
    assert abs(r-high[0]) < 2e-8
    # Work with E times the local density. The slope form avoids
    # cancellation in the real part of the inverse Green function.
    bracket = b*np.conj(2*z+r*r)
    assert abs(2*z.real-abs(r)**2) < 1e-7
    measured = (1/bracket).real/np.pi
    leading = b/(8*mass**2)
    h = beta/(1+s)
    correction = h*COEFF-2*(K+np.pi/4)*b/mass
    relative = abs(leading/measured-1)
    improved = abs(leading*(1+correction)/measured-1)
    slope0 = exact(2, 1j)
    slope1 = slope0*(1+h*(1-2*K+np.log(1j))/4)
    print(f"beta {beta:4.1f} log R {s:3d} relative errors {relative:.7g} -> {improved:.7g}")
    if beta:
        assert abs(r-slope1) < abs(r-slope0)
    return relative, improved


def smooth_power(a, log_r):
    # Q(T)=(1+T^2)^((a-3)/2). The energy is 1/(R^3 Q(R)).
    def weight(s):
        return np.exp(s+(a-3)*.5*np.logaddexp(0., 2*s))

    r, z = endpoint(log_r, 0., 1j, 1200. if a <= 1 else 320., weight)
    r0 = -np.pi/2 if a == 1 else exact(a, 1j)
    numerator = 2*r0.real**2/np.pi
    actual = 2*r.real**2/np.pi/abs(2*z+r*r)**2
    if a > 2:
        z0 = (2*gamma(-2/a)*gamma(-1/a)/(gamma(1/a)*gamma(2/a))
              * (1j/a**3)**(2/a))
        expected = numerator/abs(2*z0+r0*r0)**2
    else:
        mass = np.sqrt(np.pi)*gamma((2-a)/2)/gamma((3-a)/2)
        expected = numerator*(weight(log_r)/mass)**2
    print("smooth power", a, "log R", log_r, "density ratio", actual/expected)
    return abs(actual/expected-1)


def physical_one():
    # alpha=1 gives T=x+x^3/3 and Q=(1+x^2)^(-3).
    def weight(s):
        x = 2*np.sinh(np.arcsinh(1.5*np.exp(s))/3)
        return np.exp(s)/(1+x*x)**3

    for log_r in (12., 24., 36.):
        r, z = endpoint(log_r, 0., 1j, 1200., weight)
        density0 = 2*r.real**2/np.pi*(np.exp(log_r)/abs(2*z+r*r))**2
        print("alpha=1", log_r, r, density0)
        if log_r == 36.:
            assert abs(density0/(2/(81*np.pi))-1) < 1e-7


def main():
    powers()
    physical_one()
    for a in (.8, 1., 1.4, 1.7, 2.3, 2.6):
        errors = [smooth_power(a, s) for s in (8., 16., 32.)]
        assert errors[-1] < min(errors[0], .002)
    for beta in (-1., 0., .5, 1., 2.):
        results = [density(s, beta) for s in (36, 108, 324)]
        assert results[-1][1] < results[0][1]/10
        assert results[-1][1] < results[-1][0]/5
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""#385. Seventh-order transition profile and a localized Bloch kernel.

Test the exponents and the free profile with the gamma integral, then
compare two contours and a real truncation with an explicit tail bound.
A separate Fourier calculation uses the actual nonconstant period-one
potential of Dispersion 5.3 on a shrinking window in momentum. It tests the
velocity, periodic factor and normalization. It cannot prove a global
kernel estimate. Subtract the linear phase before multiplying by time.
"""
from fractions import Fraction
from math import gamma

import mpmath as mp
import numpy as np
import sympy as sp
from check_rhombic_bands import lattice
from check_rhombic_contact import H0, K0, fourier_coeffs, zero_p
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.optimize import root


def profile(xi, a, b, angle=np.pi/14):
    w = np.exp(-1j*angle)

    def integrand(r):
        s = w*r
        return (w*np.exp(1j*(xi*s-a*s**3-b*s**5-s**7))).real

    return quad(integrand, 0, 4, epsabs=1e-12, epsrel=1e-12)[0]/np.pi


def free():
    h = Fraction(1, 7)
    split = 2*h/9
    assert h+split*Fraction(5, 2) == Fraction(2, 9)
    assert 2*h-split*Fraction(13, 2) == split*Fraction(5, 2)
    assert 2*h-3*split == 6*split > h  # one integration on bounded rays
    assert 13*split > 2*h and h+12*split > 2*h  # two integrations
    # Completion of the square in the norm estimate.
    r, d, m = sp.symbols('r d m')
    assert sp.expand(m*r*r-d*r+d**2/(4*m)-m*(r-d/(2*m))**2) == 0
    assert 1-3*h == 4*h and 1-5*h == 2*h
    assert abs(profile(0, 0, 0)-gamma(8/7)*np.cos(np.pi/14)/np.pi) < 1e-13
    for xi, a, b in [(0, 0, 0), (-3, -.4, .8), (1.5, .8, -.9), (4, -1, -1)]:
        val = profile(xi, a, b)
        assert abs(val-profile(xi, a, b, np.pi/24)) < 1e-11
        r = 2.5
        approx = quad(lambda x, xi=xi, a=a, b=b: np.cos(xi*x-a*x**3-b*x**5-x**7), 0, r,
                      epsabs=1e-11, epsrel=1e-11, limit=600)[0]/np.pi
        # The negative phase derivative has positive derivative for x >= r.
        tail = 2/(np.pi*(7*r**6+5*b*r**4+3*a*r**2-xi))
        assert abs(val-approx) < tail
    print('Exponents, free constant, contours and real integrals OK')


def coefficients(h, k):
    # Expand both lambda and momentum in s=1/y at the second infinity.
    c, g, b = lattice(h)
    rhs = [4, -12*k, 12*k*k-g, -4*k**3+g*k+b, 0, 0]
    w, dk = [-2], []
    for j in range(1, 6):
        w.append((sum(w[i]*w[j-i] for i in range(1, j))-rhs[j])/4)
    for j in range(4):
        dk.append((w[j+1]-(2*(k+c) if j == 0 else 0)+sum(w[i]*dk[j-i] for i in range(1, j+1)))/2)
    mom = np.array(dk)/np.arange(1, 8, 2)
    matrix = np.zeros((4, 4))
    for j in range(4):
        matrix[j:, j] = np.polynomial.polynomial.polypow(mom, 2*j+1)[:4-j]
    return np.linalg.solve(matrix, 2*np.array(w[2:]))


def fiber(h0, kappa):
    h0, kappa = mp.mpf(float(h0)), mp.mpf(float(kappa))
    size = 32
    up, dn, const = fourier_coeffs(h0, zero_p(h0, kappa), 2*size)
    q = np.array([float(3*(kappa-2*const))]+[float(-3*(up[j]+dn[j])) for j in range(1, 2*size+1)])
    modes = np.arange(-size, size+1)
    mult = q[abs(modes[:, None]-modes)]
    freq = 2*np.pi*modes

    def band(k):
        p = freq+k
        op = np.diag(p**3)-mult*(p[:, None]+p)/2
        _, vec = eigh(op, subset_by_index=[size, size])
        # Recompute the small eigenvalue before multiplying by large times.
        return vec[:, 0]@(op@vec[:, 0]), vec[:, 0]

    energy, center = band(0.)
    speed = center@(3*freq**2*center-mult@center)
    assert abs(energy) < 2e-8

    def centered(k):
        # The band is odd. Antisymmetrize to remove spurious constant shifts.
        value, vec = band(k)
        return (value-band(-k)[0])/2, vec

    return center, speed, freq, centered


def localized(a, b):
    base = [float(H0), float(K0)]
    v, alpha, beta, coeff = coefficients(*base)
    assert abs(v-51.125327) < 1e-5 and abs(coeff-.0011547054) < 1e-10
    assert abs(alpha)+abs(beta) < 1e-10
    points, weights = leggauss(52)
    errors = []
    widths = (1., .65, .4)
    for width in widths:
        time = 1/(coeff*width**7)

        def residual(params, width=width):
            return coefficients(*params)[1:3]/coeff - [a*width**4, b*width**2]

        params = base if a == b == 0 else root(residual, base, tol=1e-11).x
        assert np.linalg.norm(residual(params)) < 1e-9, (params, residual(params))
        center, speed, freq, band = fiber(*params)
        velocity, _, _, seventh = coefficients(*params)
        assert abs(velocity-speed) < 1e-8, (velocity, speed)
        # Sampling positions are on the ray up to a bounded periodic shift.
        y = .23
        x = round(time*speed+(1.25 if a else 0)/width)+.41
        xi = width*((x-y)-time*speed)
        left, right = np.exp(1j*freq*.41), np.exp(-1j*freq*y)
        actual = 0j
        for s, weight in zip(points, weights):
            k = width*s
            value, vec = band(k)
            actual += weight*(left@vec)*(right@vec)*np.exp(1j*(s*xi-time*(value-speed*k)))
        model = (left@center)*(right@center)*np.dot(weights, np.exp(1j*(xi*points-a*points**3-b*points**5
                                                                        - seventh/coeff*points**7)))
        errors.append(abs(actual-model)/(2*np.pi))
    print('Scaled errors with |k| <= width', errors)
    # The leading periodic-amplitude correction is O(width) with a
    # coefficient depending on the ray. A fixed ratio of errors is not implied.
    assert max(e/w for e, w in zip(errors, widths)) < .02, errors
    assert errors[-1] < .01 and errors[-1] < errors[0]/2, errors
    return errors


def grid_norm(count, nodes):
    # Compare like windows |k| <= width and |s| <= 1. Restrict both
    # spatial factors to count points per period and the relative translation
    # to a neighborhood of the maximum of the truncated profile.
    base = [float(H0), float(K0)]
    coeff = coefficients(*base)[3]
    center, speed, freq, band = fiber(*base)
    points, weights = leggauss(nodes)
    weights /= 2*np.pi
    xi = root(lambda x: np.dot(weights*points, np.sin(x*points-points**7)), .3).x[0]
    assert 0 < xi < .5
    # Strict concavity on [-.5,1.5] since cos(rs-s^7) > 0 there.
    x = np.arange(count)/count
    basis = np.exp(1j*x[:, None]*freq)
    peak = max(abs(basis@center))**2*np.dot(weights, np.cos(xi*points-points**7))
    scaled = []
    for width in (.8, .6, .45, .35):
        time = 1/(coeff*width**7)
        modes, phases = [], []
        for k in width*points:
            energy, vec = band(k)
            modes.append(np.exp(1j*k*x)*(basis@vec))
            phases.append(time*(energy-speed*k))
        modes = np.array(modes).T
        diff = x[:, None]-x
        best = 0.
        for shift in range(-5, 6):
            gap = round(time*speed+xi/width)-time*speed+shift
            mask = np.abs(width*(gap+diff)-xi) <= .5
            kernel = (modes*(weights*np.exp(1j*(width*gap*points-phases))))@modes.conj().T
            best = max(best, np.max(abs(kernel)*mask))
        scaled.append(float(time**(3/7)*width*abs(best-peak)))
    assert max(scaled) < 1.2, scaled
    return scaled


def ninth():
    # Use the arc of Dispersion 5.2 at kappa = -1. Expand lambda and k up
    # to s^9 with s = 1/y. The coefficient of k^9 includes k(s)^7.
    t = sp.Symbol('t')
    x, y = t*t-6, -(t**3-t**2-9*t+13)/4
    c = -(t*t+3*t-12)/(6*(t-1))
    rhs = [4, 12, 12-x, 4-x+y, 0, 0, 0]
    w, m = [-2], []
    for j in range(1, 7):
        w.append(sp.factor((sum(w[i]*w[j-i] for i in range(1, j))-rhs[j])/sp.Integer(4)))
    for j in range(5):
        rest = sum(w[i]*m[j-i]*(2*(j-i)+1) for i in range(1, j+1))
        m.append(sp.factor((w[j+1]-(2*(c-1) if j == 0 else 0)+rest)/(2*(2*j+1))))
    v = 3*(t-1)
    sev = 6561*(t-1)**7/(7*(t-3)**4*(t+3)**5)
    nine = -26244*(t-1)**9*(2*t-3)/((t-3)**6*(t+3)**7)
    correction = [0, 0, 0, sev*m[0]**7, nine*m[0]**9+7*sev*m[0]**6*m[1]]
    for j in range(5):
        assert sp.factor(2*w[j+2]-v*m[j]-correction[j]) == 0
    assert nine.subs(t, 2) < 0 and nine.subs(t, sp.Rational(3, 2)) == 0
    # The two stationary points have conjugate phases. A bounded
    # position shift can align the real part as the large phase varies.
    for phase in np.arange(0, 16, .5):
        delta = np.exp(.7j)-1
        shift = -(phase+np.angle(delta)) % (2*np.pi)
        assert abs((np.exp(1j*(phase+shift))*delta).real-abs(delta)) < 1e-13


def moving_ray():
    # The two-saddle integral in Dispersion 5.7 with the scale set by the
    # exact coefficients at the numerically located crossing. Restrict to
    # |z| <= 1.35*a by an even cutoff, equal to one near both saddles.
    u = 2.00931931442
    g = 6561*(u-1)**7/(7*(u-3)**4*(u+3)**5)
    eta = -26244*(u-1)**9*(2*u-3)/((u-3)**6*(u+3)**7)
    a = (-.7/eta)**(1/9)
    delta = np.exp(-1j*eta*a**9)-1
    target = 2*abs(delta)/np.sqrt(2*np.pi*42*g*a**5)
    nodes, weights = leggauss(12)
    errors = []
    for big in (32, 128, 512):
        scale = big/(g*a**7)
        shift = -(6*big-np.pi/4+np.angle(delta)) % (2*np.pi)
        step = 1.35*a/(20*big)
        z = (np.arange(20*big)[:, None]+.5+nodes/2)*step
        window = .5+.5*np.cos(np.pi*np.clip((z/a-1.1)/.25, 0, 1))
        phase = scale*g*(7*a**6*z-z**7)+shift*z/a
        integrand = window*np.exp(1j*phase)*np.expm1(-1j*eta*z**9)
        val = np.sqrt(scale)*step/(2*np.pi)*np.sum(integrand.real*weights)
        errors.append(abs(val/target-1))
    assert errors[-1] < .01 and errors[-1] < errors[1] < errors[0], errors
    return errors[-1]


def main():
    free()
    ninth()
    err = moving_ray()
    coarse, fine = grid_norm(32, 64), grid_norm(64, 96)
    print('Windowed grid norm, scaled errors', fine)
    assert np.allclose(coarse, fine, atol=5e-5, rtol=0)
    errors = localized(0., 0.)+localized(.3, -.15)
    print(f'ALL PASS ray={err:.3g}', ' '.join(f'{e:.2g}' for e in errors))


if __name__ == '__main__':
    main()

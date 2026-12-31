"""#386. Reconstruct the coefficients for IV, genus four, without theta functions.

Start from the four zeros of dk in the positive half. Evolve the divisor
by Abel inversion, interpolate the diagonal differential and recover q1
at infinity. Move the line up to avoid divisor collisions, then invert
the real part of the strip shift by FFT. This is a floating point test.
Compare at contact eleven with the two Weyl solutions, and at a nearby
periodic point with the dominant multiplier and a Hermitian Bloch matrix.
A growing multiplier above 1e19 rules out direct extraction of the unit
multiplier in double precision. The control deliberately changes q1.
"""
import numpy as np
from check_genus_four_maximal import X0
from lax3 import constant, g0, green_dominant, monodromy
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.interpolate import make_interp_spline
from scipy.linalg import eigvalsh

# Claude's nearby Newton point, ratio 11/3. No interval assertion here.
PER = np.array([-.007891206187866374, -.1167006219807274, -.006356216320654311,
                -.10417195035460159, -.0175648845653489, .31958635840289156])


def divisor(params):
    a, b, c, d, alpha, beta = params
    u = Polynomial([0, 1])
    n = -(u+alpha)
    # Clear (beta*z)^3 after substituting r = -(u+alpha)/(beta*z).
    poly = (u+a)*n**3 + b*beta*u*n**2 + (u+c)*n*beta**2*u + (u+d)*beta**3*u**2
    z = np.sqrt(poly.roots().astype(complex))
    z = np.where(z.imag > 0, z, -z)
    r = -(z*z+alpha)/(beta*z)
    assert len(z) == 4 and min(z.imag) > .1 and max(r.imag) < -.7
    assert max(abs((z*z+a)*r**3+b*z*r**2+(z*z+c)*r+z*(z*z+d))) < 1e-13
    return np.r_[z, r]


def periods(params):
    """Separate Gaussian quadrature, following the simple root by Newton iteration."""
    a, b, c, d, alpha, beta = params
    u = Polynomial([0, 1])
    disc = (b*b*u*(u+c)**2 - 4*(u+a)*(u+c)**3 - 4*b**3*u**2*(u+d)
            - 27*(u+a)**2*u*(u+d)**2 + 18*b*u*(u+a)*(u+c)*(u+d))
    roots = disc.roots()
    es = np.sqrt(roots.astype(complex))
    es = sorted((e for e in es if e.real >= 0 and e.imag > 0), key=lambda e: e.real)
    nodes, wt = leggauss(100)
    vals = []
    for e in es:
        s = (1-nodes)*.5
        z = e*(1-s**2)
        t = np.full_like(z, 1j*np.sqrt(c/a))
        for j in range(1, 31):
            x = z*j/30
            for _ in range(6):
                t -= (((x*x+a)*t+b*x)*t*t+(x*x+c)*t+x*(x*x+d))/((3*(x*x+a)*t+2*b*x)*t+x*x+c)
        sq = 1j*np.sqrt(-disc(0))*s*np.sqrt(2-s*s)
        for y in roots:
            if abs(y-e**2) > 1e-10:
                sq *= np.sqrt(1-z*z/y)
        A, B, C = z*z+a, b*z, z*z+c
        assert max(abs(((A*t+B)*t+C)*t+z*(z*z+d))) < 1e-13
        vals.append(wt@(s*e*(-(z*z+alpha)*(3*A*t+B)+beta*z*(2*C+3*B*t+3*A*t*t))/sq))
    assert len(vals) == 3 and np.ptp(np.imag(vals)) < 2e-12
    return np.array(vals)


def reconstruct(params, length, cells, periodic, shift=.14):
    a, b, c, d, _, beta = params

    def basis(z, r):
        return np.array([np.ones_like(z), r, z, z*r])

    def flow(y):
        z, r = y.reshape(2, 4)
        u = np.linalg.solve(basis(z, r), [0, 0, 0, 1j])
        fr = (3*(z*z+a)*r+2*b*z)*r+z*z+c
        fz = 2*z*r**3+b*r**2+2*z*r+3*z*z+d
        return np.array([u*fr, -u*fz]).ravel()

    def step(y, delta, count):
        res = solve_ivp(lambda x, v: delta*flow(v), (0, 1), y, rtol=4e-13, atol=1e-15,
                        method='DOP853', t_eval=np.linspace(0, 1, count+1), max_step=min(1, .09/abs(delta)))
        assert res.success and res.t[-1] == 1
        return res.y.T

    initial = step(divisor(params), 1j*shift, 1)[-1]
    ys = step(initial, length, cells)
    if not periodic:
        ys = np.vstack([step(initial, -length, cells)[:0:-1], ys])
    coeff = np.array([np.linalg.solve(basis(y[:4], y[4:]).T, -y[:4]**2) for y in ys])
    assert np.max(abs(coeff[:, 1:3])) < 2e-6, ("odd", np.max(abs(coeff[:, 1:3])))  # odd terms vanish
    if periodic:
        assert max(abs(coeff[-1]-coeff[0])) < 2e-6
        coeff = coeff[:-1]
    q = 3*coeff[:, 3]-1
    freq = np.fft.fftfreq(len(q), length/cells)*2*np.pi
    real = np.fft.fft(q.real)
    restored = np.fft.ifft(real/np.cosh(freq*shift)).real
    # On the finite line use only the interior, clear of the artificial seam.
    inner = slice(None) if periodic else slice(cells//10, -cells//10)
    # The tanh multiplier keeps the Nyquist jump from the artificial seam.
    # Smooth both sides of this diagnostic only. The inverse cosh used to
    # recover the potential is already exponentially decreasing.
    filt = 1 if periodic else np.exp(-(.04*freq)**2)
    residual = np.fft.ifft(filt*(-np.tanh(freq*shift)*real-1j*np.fft.fft(q.imag)))
    assert max(abs(residual[inner])) < 3e-6, ("strip", max(abs(residual[inner])))
    if periodic:
        assert abs(restored.mean()-(3*beta-1)) < 1e-7
        assert abs(restored[0]-restored.mean()) < 1e-7
    else:
        assert abs(restored[cells]-(3*beta-1)) < 1e-7
    return restored


def potential(q, length, periodic):
    if periodic:
        q = np.r_[q, q[0]]
    spline = make_interp_spline(np.linspace(0 if periodic else -length, length, len(q)), q,
                                k=5, bc_type='periodic' if periodic else None)
    return spline, spline.derivative(), lambda x: 0., lambda x: 0.


def momenta(params, z):
    # At the tested points the simple third sheet continues the upper r-root.
    a, b, c, d, alpha, beta = params
    roots = np.roots([z*z+a, b*z, z*z+c, z*(z*z+d)])
    r = roots[np.argsort(roots.imag)]
    return (z*z+alpha+beta*z*r)/((3*(z*z+a)*r+2*b*z)*r+z*z+c)


def contact_eleven():
    params = np.array(X0, float)
    k = periods(params)
    assert abs((k[2]-k[0])/(k[1]-k[0])-3.684598853673) < 2e-11
    length = 40.
    q = reconstruct(params, length, 2048, False)
    other = reconstruct(params, length, 2048, False, shift=.21)
    # Compare different paths away from both ends of the padded interval.
    assert max(abs((q-other)[210:-210])) < 2e-6, max(abs((q-other)[210:-210]))
    pot = potential(q, length, False)
    errors = []
    for z in (4j, 3+2j, 8+.1j, 14j):
        assert 45/(np.sqrt(3)/2*abs(z)**(1/3)) < length-4
        expected = -1j*momenta(params, z)[-1]
        errors.append(abs(green_dominant(z, 0, pot)/expected-1))
    assert max(errors) < 1e-7, errors
    perturbed = green_dominant(4j, 0, potential(q+.01, length, False))
    assert abs(perturbed/(-1j*momenta(params, 4j)[-1])-1) > 1e-4
    print('Green relative errors', [float(e) for e in errors])
    return max(errors)


def band_error(q, length, k, z, size):
    n = np.arange(-size, size+1)
    freq = 2*np.pi*n/length+k
    mult = np.fft.fft(q)[n[:, None]-n]/len(q)
    op = np.diag(freq**3)-.5*(freq[:, None]+freq)*mult
    values = eigvalsh(op, subset_by_value=[z-.002, z+.002])
    assert len(values) == 1
    return abs(values[0]-z)


def periodic_test():
    k = periods(PER)
    assert abs((k[2]-k[0])/(k[1]-k[0])-11/3) < 1e-11
    length = 6*np.pi/(k[0]-k[1]).real
    q = reconstruct(PER, length, 4096, True)
    pot = potential(q, length, True)
    nodes, wt = leggauss(50)
    growing, band = [], []
    for z in (0., .045, .082):
        inc = z*.5*(wt@np.array([momenta(PER, x) for x in z*.5*(1+nodes)]))
        expected = np.exp(1j*length*(inc[-1]+k[0]))
        vals = np.linalg.eigvals(monodromy(z, 0, pot, length, rtol=2e-10))
        growing.append(abs(vals[np.argmax(abs(vals))]/expected-1))
        if z:
            band.extend(band_error(q, length, inc[1].real, z, size) for size in (220, 280))
    print(f'period {length:.10f}, q1 range {min(q):.7g} to {max(q):.7g}')
    print('growing relative errors', [float(e) for e in growing], 'band errors', [float(e) for e in band])
    assert max(growing) < 2e-6 and max(band) < 1e-8
    return max(growing), max(band)


def main():
    assert abs(green_dominant(4j, 0., constant())/g0(4j)-1) < 1e-10
    green = contact_eleven()
    growing, band = periodic_test()
    print(f'ALL PASS Green {green:.2g}, growing {growing:.2g}, band {band:.2g}')


if __name__ == '__main__':
    main()

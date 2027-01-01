"""Cross-paper supplement. Exact algebra and floating-point diagnostics, not interval bounds."""

import numpy as np
import sympy as sp
from check_embedded import Prescribed
from check_scattering import A_SUPPORT, bump, jost, right_coefficients
from lax3 import zeta_plus
from scipy.linalg import eigvalsh
from scipy.optimize import brentq, root


def tails():
    # Distinct integer and allowed Puiseux exponents. Check the moment
    # obstruction on a signed atomic test, including cancellation at low orders.
    for n in (3, 5, 7, 9):
        exponents = {n-1+m for m in range(12*n) if m % n != 1}
        assert all(j*n not in exponents for j in range(1, 12))
    for r in range(2, 10):
        mat = sp.Matrix(r, r, lambda i, j: sp.Integer(j)**i)
        weights = sp.Matrix([(-1)**j*sp.binomial(r-1, j) for j in range(r)])
        assert mat*weights == (-1)**(r-1)*sp.factorial(r-1)*sp.eye(r)[:, -1]
    # Cubic monodromy with a reciprocal-conjugate pair.
    u, v, w = sp.symbols("u v w", nonzero=True)
    poly = sp.Poly((w-u)*(w-1/v)*(w-v/u), w)
    assert poly.TC() == -1
    assert sp.cancel(poly.nth(1)+poly.nth(2).subs({u: v, v: u}, simultaneous=True)) == 0


def width():
    for energy in (-1., 1.):
        model = Prescribed(energy, 0.04, 0.08)

        def data(e, pot):
            d, a, b = right_coefficients(e, pot)
            return zeta_plus(e)**2*d/b, a/b

        base = model.potential()
        h = 1e-6
        c = -(data(energy+h, base)[0]-data(energy-h, base)[0]).imag/(2*h)
        assert c > 0 and abs(data(energy, base)[0]) < 1e-9
        errors = []
        for strength in (0.04, 0.01, 0.0025):
            def potential(x, strength=strength, model=model):
                return model.p(x)+strength*bump(x/A_SUPPORT)

            pot = (base[0], base[1], potential, base[3])
            center = brentq(lambda e, pot=pot: data(e, pot)[0].imag, energy-0.05, energy+0.05)
            f, ratio = data(center, pot)
            predicted = np.cbrt(center)**2*abs(ratio)**2/(2*c)
            assert abs(f.real-c*predicted) < 1e-9

            def residual(v, pot=pot):
                d = jost(v[0]+1j*v[1], pot=pot)[0]
                return d.real, d.imag

            sol = root(residual, [center, -predicted], tol=1e-11)
            assert np.linalg.norm(sol.fun) < 1e-11 and sol.x[1] < 0
            errors.append(abs(-sol.x[1]/predicted-1))
        print("width", energy, errors)
        assert errors[-1] < 0.02 and errors[-1] < errors[0]


def probes():
    # Constant fifth-order symbol at zero, repeated velocities at +/-1 and +/-2.
    # Five translates of one short box. Integrate the exterior residue sums exactly.
    x = np.arange(5)*0.65
    for side, speeds in ((1, [6., 6.]), (-1, [4., 24., 24.])):
        def gram(eps, distance, side=side):
            roots = np.roots([-1, 0, 5, 0, -4, -1j*eps])
            k = roots[side*roots.imag > 0]
            coef = np.exp(-1j*k[:, None]*x)*np.sinc(k[:, None]*0.1/np.pi)
            coef /= (-5*k**4+15*k**2-4)[:, None]
            diff = 1j*side*(k[None, :]-k.conj()[:, None])/eps
            return coef.conj().T @ (-np.exp(distance*diff)/diff) @ coef

        errors = []
        for eps in (1e-3, 1e-4, 1e-5):
            a, b = gram(eps, 1.), gram(eps, 3.)
            vals, vec = np.linalg.eigh(a)
            keep = vals > 1e-9
            assert keep.sum() == len(speeds)
            q = vec[:, keep]/np.sqrt(vals[keep])
            ratios = eigvalsh(q.conj().T @ b @ q)
            errors.append(max(abs(-4/np.log(ratios)-speeds)))
        print("speed", side, errors)
        assert errors[-1] < 0.005 and errors[-1] < errors[0]


def jacobi():
    # Two disjoint period-two orbits with the same discriminant.
    e = sp.symbols("E")
    for a, b, d in ((1, 2, 0), (sp.sqrt(2), sp.sqrt(2), 1)):
        first = sp.Matrix([[(e-d)/a, -b/a], [1, 0]])
        second = sp.Matrix([[(e+d)/b, -a/b], [1, 0]])
        assert sp.simplify((second*first).trace()-(e**2-5)/2) == 0
        assert a*b == 2


def continuum_density():
    """Test the large-energy estimate and the need for common spectral support."""
    # Two reflected, translation-inequivalent period-one step potentials.
    # Their transfer traces agree. Use the larger modulus to avoid cancellation.
    steps = [(1., .2), (-2., .3), (.5, .5)]

    def exponent(z, blocks):
        transfer = np.eye(2, dtype=complex)
        for height, length in blocks:
            r = np.sqrt(complex(height-z))
            c, s = np.cosh(length*r), np.sinh(length*r)
            transfer = np.array([[c, s/r], [r*s, c]]) @ transfer
        return np.log(max(abs(np.linalg.eigvals(transfer))))

    worst = 0.
    for radius in (4., 16., 64., 256.):
        for angle in np.linspace(0., np.pi, 33):
            z = radius*np.exp(1j*angle)
            a = np.sqrt(-z).real
            g = exponent(z, steps)
            assert abs(g-exponent(z, reversed(steps))) < 1e-10
            assert abs(exponent(z, [(0., 1.)])-a) < 1e-10
            worst = max(worst, abs(g-a)*np.sqrt(radius))
    assert worst <= 2.+1e-10
    # Constants 1 and 2 have a common open a.c. interval but different densities.
    # On the extra band [1,2], integrate gamma_2 against dk_1, x=1+sin^2(theta).
    theta = sp.symbols("theta", real=True)
    assert sp.integrate(sp.cos(theta)**2/sp.pi, (theta, 0, sp.pi/2)) == sp.Rational(1, 4)
    print("line: maximum scaled exponent error", worst, "control integral 1/4")


def reflectionless_gaps():
    """One-gap trace sign and periodic gaps outside the finite-total-length class."""
    # Lamé potential 2 m sn(x|m)^2 with bands [m,1] and [1+m,infinity).
    # u = sn^2, u'^2 = F(u), u'' = F'(u)/2. The sign of g changes in the gap.
    m, u, z = sp.symbols("m u z")
    F = 4*u*(1-u)*(1-m*u)
    mu = 1+m-m*u
    numerator = mu-z
    denominator_sq = 4*(m-z)*(1-z)*(1+m-z)
    residual = (m*numerator*F.diff(u) + m**2*F
                + 4*(2*m*u-z)*numerator**2 - denominator_sq)
    assert sp.expand(residual) == 0
    assert sp.expand(m + 1 + (1+m) - 2*mu - 2*m*u) == 0
    assert mu.subs(u, 0) == 1+m and mu.subs(u, 1) == 1

    # Period-one square wave +/-1, half-period layers. Test in phase coordinates
    # to avoid cancellation of the tiny excess of the half trace beyond -1.
    for n in range(1, 50, 2):
        t = n*np.pi + np.linspace(-1., 1., 21)/(4*(n*np.pi)**2)
        a, b = t-1/(2*t), t+1/(2*t)
        assert np.allclose(b*b-a*a, 2, rtol=0, atol=2e-11)
        excess = np.sin(a/2)*np.sin(b/2)/(2*t*t*a*b) - 2*np.sin((t-n*np.pi)/2)**2
        assert np.all(excess > 0)
        energy = t*t + 1/(4*t*t)
        assert np.ptp(energy) > 1/(3*n*np.pi)
    print("Lamé trace identity and both endpoints exact, square wave: 25 odd gaps")


def hidden():
    # First-order observations before and after one insertion at a double zero.
    x = sp.symbols("x")
    f, tau, integral, g = [sp.Function(name)(x) for name in ("f", "t", "X", "g")]
    u = g-f*integral/tau
    vanish = {f.diff(x): 0, f: 0}
    for j in (0, 1):
        assert (u-g).diff(x, j).xreplace({**vanish, f.diff(x, 2): sp.Symbol("f2")}) == 0
    assert (u-g).diff(x, 2).xreplace({**vanish, f.diff(x, 2): sp.Symbol("f2")}) == -sp.Symbol("f2")*integral/tau


if __name__ == "__main__":
    tails()
    jacobi()
    continuum_density()
    reflectionless_gaps()
    hidden()
    width()
    probes()
    print("PASS")

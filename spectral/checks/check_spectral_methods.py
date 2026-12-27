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
    hidden()
    width()
    probes()
    print("PASS")

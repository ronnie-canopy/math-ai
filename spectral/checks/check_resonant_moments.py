"""Part IV.3.3(ii). Check the exceptional threshold with asymmetric tails.

The bounded zero solution is u^2 exp(i integral k), with u(-inf)=1, u(+inf)=2
and integral k=pi/3. The q tail has order |x|^(-5/2), so its second moment
diverges. Only the zero solution is known explicitly. Integrate both Jost
jets at nonzero energy independently. Also test the full free solution and
the one-soliton determinant (both closed form). Use two tail cutoffs in
units of 1/abs(zeta) and tighter absolute tolerance than abs(zeta)^2.
"""

import itertools

import numpy as np
import sympy as sp
from lax3 import lagrange_form
from scipy.integrate import solve_ivp


def model():
    x = sp.symbols('x', real=True)
    u = (3+x/sp.sqrt(1+x*x))/2 + (1+x*x)**(-sp.Rational(1, 4))/5
    k = 1/(3*(1+x*x))
    # Symbolic verification with arbitrary smooth amplitude and phase gradient.
    v, h = (sp.Function(s)(x) for s in ('v', 'h'))
    a = v**2
    q = -4*v.diff(x, 2)/v+3*h**2
    p = h**3-h.diff(x, 2)-3*(h.diff(x)*a.diff(x)+h*a.diff(x, 2))/a-q*h

    def dx(t):
        return t.diff(x)+sp.I*h*t

    assert sp.cancel(dx(dx(dx(a)))+q*dx(a)+q.diff(x)*a/2+sp.I*p*a) == 0
    return sp.lambdify(x, [s.subs({v: u, h: k}).doit() for s in (q, p)], 'numpy', cse=True)


def determinant(pair, z, length):
    def jet(theta, start):
        def rhs(x, w):
            q, p = pair(x)
            u, v, t = w
            return [v-theta*u, t-q*u/2-theta*v, (theta**3-1j*p)*u-q*v/2-theta*t]

        sol = solve_ivp(rhs, (start, 0.), [1.+0j, theta, theta**2],
                        method='DOP853', rtol=3e-13, atol=2e-15)
        assert sol.success
        return sol.y[:, -1]

    return lagrange_form(jet(z, -length), jet(-z.conjugate(), length), 0.)/(3*z*z)


def soliton(x):
    q = 3/np.cosh(x)**2
    return q, q/np.sqrt(3)


def phase_check(k):
    # For D=(K-bar k)/(K-k) the sole real zero is K=bar k.
    # Follow its argument on each side of this root, and across the positive ray.
    def phase(s):
        points = (s-k.conjugate())/(s-k)
        return np.angle(points[1:]/points[:-1]).sum()

    radius = np.geomspace(1e-9, 1e9, 801)
    below = radius[radius < abs(k)]*np.exp(-1j*np.pi/3)
    above = radius[radius > abs(k)]*np.exp(-1j*np.pi/3)
    zero = k.conjugate()
    change = phase(np.r_[above[::-1], (1+1e-6)*zero])
    change += phase(np.r_[(1-1e-6)*zero, below[::-1]])
    change += phase(radius*np.exp(-2j*np.pi/3))
    assert abs(change/np.pi-1) < 2e-6, change
    # Sharp bound at c=-1 and the nonresonant upper indentation.
    g = sp.diag(-1, 1, -1)
    form = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    assert g.det() == 1 and g.H*form*g == form
    z = sp.symbols('z')
    numerator = (sp.Matrix([[z**2, z, 1]])*g*sp.Matrix([1, z, z**2]))[0]
    assert sp.simplify(numerator/(3*z**2)) == -sp.Rational(1, 3)
    ray = np.exp(1j*np.linspace(np.pi/6, -np.pi/6, 101))
    assert abs(np.angle((ray[:-1]/ray[1:])**2).sum()-2*np.pi/3) < 1e-12


def main():
    k = 1/np.sqrt(3)+1j
    phase_check(k)
    for angle in (-np.pi/6, 0., np.pi/6):
        z = .06*np.exp(1j*angle)
        assert abs(determinant(lambda x: (0., 0.), z, 10.)-1) < 1e-11
        expected = (-1j*z-k.conjugate())/(-1j*z-k)
        assert abs(determinant(soliton, z, 28.)-expected) < 1e-9

    pair = model()
    c = 4*np.exp(1j*np.pi/3)
    target = (c+c.conjugate()/c+1/c.conjugate())/3
    worst, drift = [], 0.
    for radius in (.04, .01, .0025, .000625):
        errors = []
        for angle in (-np.pi/6, 0., np.pi/6):
            z = radius*np.exp(1j*angle)
            d1, d2 = [determinant(pair, z, length/radius) for length in (50., 100.)]
            errors.append(abs(d2-target))
            drift = max(drift, abs(d2-d1))
        worst.append(max(errors))
    print('max errors across the three rays', worst, 'cutoff change', drift)
    assert all(b < .8*a for a, b in itertools.pairwise(worst)), worst
    assert worst[-1] < .05 and drift < .002, (worst, drift)
    print('ALL PASS (errors '+', '.join(f'{e:.3g}' for e in worst)+f', cutoff {drift:.2g})')


if __name__ == '__main__':
    main()

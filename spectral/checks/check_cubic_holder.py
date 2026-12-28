"""I.5.3. Two-energy estimate on an interval, cube-root regularity and local mass.

Differentiate the mixed identities symbolically. Use ordinary jets for
a smooth periodic pair, exact free propagation at the triple root and
a constant-coefficient mass. Do not propagate a decaying eigenvector
over many periods in the unstable direction.
"""
import lax3
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def algebra():
    q, p, a, b, d, e, t, length = sp.symbols('q p a b d e t L', real=True)
    z, w = a+sp.I*b, d+sp.I*e

    def m(lam):
        return sp.Matrix([[0, 1, 0], [-q/2, 0, 1], [-sp.I*(lam+p), -q/2, 0]])

    h = sp.diag(1, 0, 0)
    flux = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])

    def derivative(f):
        return (m(w).H*f+f*m(z)).applyfunc(sp.expand)

    assert derivative(derivative(h)) == flux+sp.diag(-q, 3, 0)
    assert (derivative(flux)+sp.I*(z-sp.conjugate(w))*h).applyfunc(sp.expand).is_zero_matrix
    weight = t*(length-t)
    assert sp.integrate(weight, (t, 0, length)) == length**3/6
    assert sp.integrate(t*weight, (t, 0, length)) == length**4/12


def extremal():
    # Coefficients coincide on [-L,0]. A unit p on the far left
    # gives u=1+r t+r^2 t^2/2 in the common free interval at zero.
    r = lax3.zeta_plus(1.)
    for length in (4., 16., 128., 2.**22):
        u = 1+r*length+(r*length)**2/2
        s, a = (r+r*r*length)/u, r*r/u
        assert abs(s)**2 <= 60/length**2 and abs(a) <= 30/length**2
    assert abs(length*s-2) < 2e-6 and abs(length**2*a-2) < 2e-6
    for h in (1e-2, 1e-6, 1e-12):
        assert abs(abs(lax3.zeta_plus(h))/h**(1/3)-1) < 1e-12
        # Integrate the free density with t = v^3, avoiding t=0.
        v = h**(1/3)*(np.arange(32)+.5)/32
        mass = 2*h**(1/3)*np.mean([lax3.g0(x**3).imag*3*x*x/np.pi for x in v])
        assert abs(mass/h**(1/3)-1/np.pi) < 1e-12


def periodic():
    k = 2*np.pi
    pot = (lambda x: -1+np.cos(k*x), lambda x: -k*np.sin(k*x),
           lambda x: 2*np.sin(k*x), lambda x: -2*k*k*np.sin(k*x))

    def line(z, side):
        lam = z if side < 0 else z.conjugate()
        _, f = lax3.floquet(lam, 0., pot)
        jet = f[:, 0 if side < 0 else 2]
        return jet/jet[0]

    length = .85
    pts, weights = np.polynomial.legendre.leggauss(64)
    ts = length*(pts+1)/2
    worst = 0.
    for side in (-1, 1):
        jets = []
        for z in (.15+.12j, -.3):
            lam = z if side < 0 else z.conjugate()
            initial = line(z, side)
            sol = solve_ivp(lax3.rhs, (0., side*length), initial, args=(-1j*lam, pot),
                            method='DOP853', t_eval=side*np.r_[0., ts, length],
                            rtol=3e-14, atol=1e-15)
            assert sol.success and np.max(abs(sol.y[0])) <= 1+1e-12
            jets.append(sol.y)
        u, v = jets
        f = u[0]*v[0].conj()
        q = pot[0](side*ts)
        mixed = 3*u[1, 1:-1]*v[1, 1:-1].conj()-q*f[1:-1]
        pair = u[2, 1:-1]*v[0, 1:-1].conj()+u[0, 1:-1]*v[2, 1:-1].conj()
        pair += q*f[1:-1]-u[1, 1:-1]*v[1, 1:-1].conj()
        left = length/2*(weights@(ts*(length-ts)*(mixed+pair)))
        right = length*(f[0]+f[-1]-weights@f[1:-1])
        worst = max(worst, abs(left-right))
        for energy in (-.75, 0., .2):
            for h in (1e-6, .01, 1.):
                a = line(energy, side)
                for z in (energy+h, energy+1j*h):
                    b = line(z, side)
                    assert abs(a[1]-b[1]) <= 3*h**(1/3)
                    assert abs(lax3.lagrange_form(b, a, pot[0](0.))) <= 4*h**(2/3)
                g = lax3.green_monodromy(energy+1j*h, 0., pot)
                assert abs(g)*h**(2/3) <= .412
    assert worst < 2e-11
    return worst


def main():
    algebra()
    extremal()
    print(f'ALL PASS integrated mixed identity error {periodic():.3g}')


if __name__ == '__main__':
    main()

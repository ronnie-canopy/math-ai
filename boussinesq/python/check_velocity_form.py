"""I.5.4. Nonnegative velocity form on the whole line.

Check the Riccati identity and the half-line inequality symbolically.
A compact bump is integrated from exact constant tails at and above
the form threshold. At the free triple root use the limiting constant
jet. Check both signs of the flux and compare the mean slope difference
on a periodic example with twice the Floquet exponent. These finite
tests cannot exclude singular spectrum.
"""

import lax3
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def identities():
    q, m, h, p, a, b = sp.symbols('q m h p a b', real=True)
    n = sp.Matrix([[0, 1, 0], [-q/2, 0, 1], [b-sp.I*(a+p), -q/2, 0]])
    form = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    e = sp.diag(1, 0, 0)
    d = sp.Matrix([[-h, 1, 0]])
    yp = n.H*e+e*n
    flux = yp-3*h*e
    hp = -(q+m)/3-h**2
    assert (n.H*flux+flux*n-3*hp*e-form-3*d.H*d-m*e).applyfunc(sp.expand).is_zero_matrix
    t = sp.symbols('t', positive=True)
    left = yp/t-e/t**2+2*flux/t-9*d.H*d
    row = 3*d-sp.Matrix([[1/t, 0, 0]])
    assert (left+row.H*row).applyfunc(sp.expand).is_zero_matrix
    s = sp.symbols('s', positive=True)
    assert sp.integrate((1-sp.sqrt(3*s*t))**2, (t, 0, 1/(3*s))) == 1/(18*s)
    print('Riccati identity, half-line square and mass integral exact')


def free():
    for h in (1e-5, .05, 2.):
        for e in (-3., 0., 1.):
            z = e+1j*h
            r = lax3.zeta_plus(z)
            left = np.array([1, r, r*r])
            right = np.array([1, -r, r*r]).conj()
            pair = lax3.lagrange_form(left, right, 0.)
            assert abs((1j/pair)/lax3.g0(z)-1) < 1e-13
            assert pair.real >= h**(2/3)*3/8*(4/3)**(2/3)


def bump(m):
    # On [-1,1], w'/w=h, continued by zero outside. w is constant on each
    # tail. The form has infimum m by factorization and long tail cutoffs.
    h = np.polynomial.Polynomial([.26, .09])*np.polynomial.Polynomial([1., 0., -1.])**3
    q = -3*(h.deriv()+h*h)-m
    pot = (q, q.deriv(), lambda x: .7*(1-x*x)**2*(1+x), lambda x: 0.)
    assert q(.5) > 0 > q(-.5)
    worst = 0.
    for energy in (-1., 0., 1.7):
        for height in (0., .002, .6):
            z = energy+1j*height
            jets = []
            for side, lam in ((1, z), (-1, z.conjugate())):
                roots = np.roots([1., 0., -m, 1j*lam])
                r = roots[np.argmax(side*roots.real)]
                jet = np.array([1., r, r*r], complex)

                def flux(x, y):
                    return 2*(y[1]*y[0].conjugate()).real-3*h(x)*abs(y[0])**2

                def ode(x, y, lam=lam):
                    u, v = y[:2]
                    B = lax3.lagrange_form(y[:3], y[:3], q(x))
                    df = 3*abs(v-h(x)*u)**2+m*abs(u)**2+B.real
                    return np.r_[lax3.rhs(x, y[:3], -1j*lam, pot), df]

                sol = solve_ivp(ode, (-side, 0.), np.r_[jet, flux(-side, jet)],
                                rtol=2e-12, atol=1e-14, method='DOP853')
                assert sol.success
                end = sol.y[:, -1]
                err = abs(end[3]-flux(0., end))/abs(end[0])**2
                worst = max(worst, err)
                v = end[:3]/end[0]
                A = side*flux(0., v)
                B = lax3.lagrange_form(v, v, q(0.)).real
                assert A > 0 and B+1e-10 >= height/(9*A)
                if height == 0:
                    assert abs(B) < 1e-10
                jets.append(v)
            pair = lax3.lagrange_form(*jets, q(0.))
            assert pair.real > 0 and pair.real >= height**(2/3)/3
            assert (jets[0][1]-jets[1][1]).real > 0
    assert worst < 1e-9
    return worst


def periodic():
    k = 2*np.pi
    # w=exp(.12*cos(k*x)/k) periodic, so m=0 by long cutoffs.
    pot = (lambda x: 3*(.12*k*np.cos(k*x)-.12**2*np.sin(k*x)**2),
           lambda x: -3*k*(.12*k*np.sin(k*x)+.12**2*np.sin(2*k*x)),
           lambda x: .7*np.cos(k*x+.3), lambda x: 0.)
    worst = 0.
    for energy in (-2., 0., 3.):
        rho, jets = lax3.floquet(energy, 0., pot)
        target = 2*np.log(abs(rho[0]))
        assert target > 1e-4
        sol = solve_ivp(lax3.rhs, (0., 1.), jets[:, [0, 2]].ravel(),
                        args=(-1j*energy, pot), method='DOP853',
                        rtol=2e-12, atol=1e-14, t_eval=np.arange(128)/128)
        assert sol.success
        u, v, _ = sol.y.reshape(3, 2, -1)
        gap = np.subtract(*(v/u).real)
        assert min(gap) > 0
        worst = max(worst, abs(gap.mean()-target))
    assert worst < 1e-9
    return worst


def main():
    identities()
    free()
    flux = max(bump(0.), bump(.25))
    print(f'ALL PASS, normalized flux error {flux:.3g}, mean slope gap error {periodic():.3g}')


if __name__ == '__main__':
    main()

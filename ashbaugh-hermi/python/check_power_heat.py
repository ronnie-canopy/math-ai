"""Exploratory tests for power-heat.tex. No numerical input to the proofs.

Run with --part 0 and --part 1 to divide the grid between two machines.
The oscillator test compares a centered numerical derivative to Section 6.
Use --phase for shooting tests of the crossings and parity terms in Section 7.
Use --triangle for a restricted Rayleigh-Ritz check of Section 8.
"""
import argparse

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import beta, digamma


def levels(r, n, count=96):
    """Dirichlet central differences on a box beyond the last turning point."""
    c = beta(1/r, 1.5)/(np.pi*r)
    length = (110/c)**(1/(1+r/2))*1.6
    step = length/(n+1)
    x = np.arange(1, n+1)*step
    return eigh_tridiagonal(2/step**2+x**r, -np.ones(n-1)/step**2,
                            eigvals_only=True, select='i',
                            select_range=(0, count-1), lapack_driver='stebz')


def measure(r, mesh):
    """Use two meshes for an extrapolation, without a rigorous error bound."""
    energy = (4*levels(r, 2*mesh)-levels(r, mesh))/3
    gamma = .5+1/r
    action = beta(1/r, 1.5)/(np.pi*r)*energy**gamma
    rem = action-np.arange(1, len(energy)+1)
    assert np.all(np.diff(energy) > 0)
    assert rem.max() < (.05 if r < 1 else 0)
    assert rem.min() > (-1 if r < 1 else -.5)
    reference = np.arange(len(energy))+.75
    alpha = 1/gamma
    if r <= 1:
        assert np.all(action > reference)
        assert np.all(action <= reference+.30)
    else:
        bound = np.full(len(energy), .2*alpha*(1-alpha))
        bound[0] *= 4/3
        assert np.all(np.abs(action**alpha-reference**alpha) <= bound)
    gaps = energy-energy[0]
    # Order one at the levels, scaled by gamma-1. The two-level test is 1.
    n = np.arange(2, len(energy)+1)
    margins = (gamma*n-(gamma+1)*gaps.cumsum()[1:]/gaps[1:])/(gamma-1)
    assert abs(margins[0]-1) < 1e-10
    z = np.geomspace(gaps[1]*.5, gaps[-1], 1600)[:, None]
    x = np.maximum(0, 1-gaps/z)
    cubic = np.sum(((gamma+3)*x-3)*x**2, axis=1)/gamma
    return (r, action[0], rem.min(), rem.max(), margins[1:].min(),
            3+margins[1:].argmin(), cubic.min())


def oscillator_test():
    """Check the sign at fixed levels near power two with a shorter box."""
    j = np.arange(1, 9)
    a = j-.25
    exact = (digamma(j+.5)-np.log(a)-.25/a)/4
    assert exact[0] < 0 and np.all(exact[1:] > 0)

    def log_action(r):
        n = 16000
        step = 12/(n+1)
        x = np.arange(1, n+1)*step
        energy = eigh_tridiagonal(
            2/step**2+x**r, -np.ones(n-1)/step**2, eigvals_only=True,
            select='i', select_range=(0, len(j)-1), lapack_driver='stebz')
        return np.log(beta(1/r, 1.5)/(np.pi*r)) + (.5+1/r)*np.log(energy)

    h = .005
    observed = (log_action(2+h)-log_action(2-h))/(2*h)
    assert np.all(np.sign(observed) == np.sign(exact))
    print('j formula centered_derivative')
    for row in zip(j, exact, observed):
        print('%d %.10g %.10g' % row)
    assert np.max(np.abs(observed-exact)) < 1e-6


def crossings():
    """Locate one crossing per level. This does not test uniqueness."""
    def difference(r, j, mesh):
        def eigenvalue(n):
            step = 24/(n+1)
            x = np.arange(1, n+1)*step
            return eigh_tridiagonal(
                2/step**2+x**r, -np.ones(n-1)/step**2, eigvals_only=True,
                select='i', select_range=(j-1, j-1), lapack_driver='stebz')[0]

        energy = (4*eigenvalue(2*mesh)-eigenvalue(mesh))/3
        return energy**(.5+1/r)*beta(1/r, 1.5)/(np.pi*r)-j+.25

    print('j crossing_mesh_3200 crossing_mesh_6400')
    for j in range(2, 9):
        estimates = [brentq(difference, 1., 1.98, args=(j, n), xtol=5e-8)
                     for n in (3200, 6400)]
        print(j, *estimates)


def phase_test():
    """Shoot inward from the forbidden region. All error tests are exploratory."""
    from scipy.integrate import solve_ivp
    from scipy.special import gamma, rgamma

    def coefficients(r):
        action = beta(1/r, 1.5)/r
        b = action*r*gamma(2-1/r)*gamma(-.5)*rgamma(.5-1/r)/24
        d = (action/2)**r*gamma(1+r)*np.sin(r*np.pi/2)/2
        return b, d

    def log_ratio(r):
        b, d = coefficients(r)
        return np.log(d/b)

    h = 1e-5
    slope = (log_ratio(1+h)-log_ratio(1-h))/(2*h)
    assert abs(slope-(2-np.euler_gamma-np.log(12))) < 1e-8
    print("Derivative of log(D/B) at 1", slope)

    def residual(k, r, even=False):
        scale = k*r/beta(1/r, 1.5)
        end = 1+(34/scale)**(2/3)

        def rhs(x, pair):
            y, v = pair
            return scale*v, scale*(x**r-1)*y

        sol = solve_ivp(rhs, (end, 0.), (0., -1.), method='DOP853',
                        rtol=5e-13, atol=5e-15)
        if not sol.success:
            raise RuntimeError(sol.message)
        y, v = sol.y[:, -1]
        return v/y if even else y/v

    def crossing(j):
        k = np.pi*(j-.25)

        def balance(r):
            b, d = coefficients(r)
            return b-d*k**(1-r)

        guess = brentq(balance, 1., 1.99999)
        root = brentq(lambda r: residual(k, r), guess-.07, min(1.995, guess+.03),
                      xtol=1e-9)
        return guess, root

    print('j two_terms shooting scaled_excess scaled_gap (both limits log 6)')
    for j in [2, 3, 4, 5, 6, 7, 8, 16, 32, 64, 128, 256]:
        guess, root = crossing(j)
        _, following = crossing(j+1)
        k = np.pi*(j-.25)
        print(j, guess, root, (root-1)*np.log(k),
              (root-following)*k*np.log(k)**2/np.pi, flush=True)
        if not 1 < following < root < 2:
            raise ValueError('Check adjacent roots with higher precision')

    r = 1.5
    b, d = coefficients(r)
    print('j normalized fractional term at r=1.5 (limits +1 odd, -1 even)')
    for j in [4, 8, 16, 32, 64, 128]:
        row = []
        for even in (False, True):
            k0 = np.pi*(j-(.75 if even else .25))
            shift = brentq(lambda t: residual(k0+t, r, even), -.1, .1, xtol=2e-14)
            row.append((2*k0*shift+b)*k0**(r-1)/d)
        print(j, *row, flush=True)
        if not row[0] > 0 > row[1]:
            raise ValueError('Check parity signs with higher precision')


def triangle_test():
    """One transverse beam mode, clamped longitudinal polynomials, floating point."""
    from scipy.linalg import eigh
    from scipy.special import ai_zeros, eval_jacobi, roots_legendre

    # Normalized first beam function and its derivatives on (0,1).
    k = brentq(lambda t: np.cos(t)*np.cosh(t)-1, 4.7, 4.8)
    y, wy = roots_legendre(60)
    y, wy = (1+y)/2, wy/2
    z = k*(y-.5)
    th, tc = np.cosh(k/2), np.cos(k/2)
    phi = np.cosh(z)/th-np.cos(z)/tc
    dy = k*(np.sinh(z)/th+np.sin(z)/tc)
    dyy = k*k*(np.cosh(z)/th+np.cos(z)/tc)
    phi, dy, dyy = np.array([phi, dy, dyy])/np.sqrt(wy@phi**2)
    a, beta0 = 2*(wy@dy**2), k**4
    assert abs(wy@dyy**2-beta0) < 1e-9
    scale = (a*(4*beta0)**2)**(1/3)
    target = -ai_zeros(3)[0]

    # F(s) phi(y/h)/sqrt(h) with support on 0<s<4, h=1-eps*s.
    x, weight = roots_legendre(140)
    s, weight = 2*(x+1), 2*weight
    n = np.arange(64)[None, :]
    x = x[:, None]
    w, dw, ddw = (1-x*x)**2, -4*x*(1-x*x), 12*x*x-4
    jac = eval_jacobi(n, 4, 4, x)
    dj = (n+9)/2*eval_jacobi(np.maximum(n-1, 0), 5, 5, x)*(n >= 1)
    ddj = (n+9)*(n+10)/4*eval_jacobi(np.maximum(n-2, 0), 6, 6, x)*(n >= 2)
    f = w*jac
    df = (dw*jac+w*dj)/2
    ddf = (ddw*jac+2*dw*dj+w*ddj)/4
    mass = f.T@(weight[:, None]*f)
    print('Triangle Ritz test. Limit', target, 'gap', target[1]-target[0])
    errors = []
    for length in (1000, 8000, 64000):
        eps = length**(-2/3)
        h = 1-eps*s
        v = beta0*np.expm1(-4*np.log(h))/eps
        mat = f.T@((weight*v)[:, None]*f)
        # Integrate squares after mapping physical y to the unit beam.
        for i in range(len(y)):
            b = (eps/h)[:, None]
            mix = (df*dy[i]+b*f*(1.5*dy[i]+y[i]*dyy[i]))/h[:, None]
            ss = (ddf*phi[i]+2*b*df*(.5*phi[i]+y[i]*dy[i])
                  + b*b*f*(.75*phi[i]+3*y[i]*dy[i]+y[i]**2*dyy[i]))
            mat += wy[i]*(2*mix.T@(weight[:, None]*mix)
                          + eps*ss.T@(weight[:, None]*ss))
        for count in (40, 64):
            ev = eigh(mat[:count, :count], mass[:count, :count],
                      subset_by_index=(0, 2), eigvals_only=True)/scale
            print(length, count, *ev, 'gap', ev[1]-ev[0])
        errors.append(np.max(abs(ev-target)))
    assert errors[0] > errors[1] > errors[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--part', type=int, choices=(0, 1))
    parser.add_argument('--mesh', type=int, default=6000)
    parser.add_argument('--crossings', action='store_true')
    parser.add_argument('--triangle', action='store_true')
    parser.add_argument('--phase', action='store_true')
    parser.add_argument('--quick', action='store_true')
    args = parser.parse_args()
    if args.triangle:
        triangle_test()
        return
    if args.phase:
        phase_test()
        return
    if args.crossings:
        crossings()
        return
    if args.mesh < 100:
        parser.error('mesh must contain at least 100 interior points')
    oscillator_test()
    indices = [1, 12, 50, 63, 99] if args.quick else range(1, 100)
    if args.part is not None:
        indices = indices[args.part::2]
    print('r action1 min_error max_error min_order_one levels min_cubic')
    for index in indices:
        row = measure(index/50, args.mesh)
        print('%.6f %.10g %.10g %.10g %.10g %d %.10g' % row, flush=True)
        if min(row[4], row[6]) <= 0:
            raise ValueError(f'Check candidate violation at r={row[0]} on a finer mesh')


if __name__ == '__main__':
    main()

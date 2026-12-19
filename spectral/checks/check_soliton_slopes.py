"""VII.2.18. Complex soliton growth, slopes and the restricted Laplacian.

Compare the three normalized columns with a Gram solve and an independent
jet integration across a change of reference. Use short transfers because
direct propagation destroys the slow column. Test an irrational product,
the real wave even at a seed, the slope jump for two smooth densities,
and a contour enclosing one component of a truncated Cantor measure.
All tests are finite. They do not establish the infinite-volume limit.
"""

from itertools import product

import numpy as np
from check_soliton_density import ALPHA, gram, model
from check_soliton_measure import cantor
from lax3 import b_matrix, rhs
from scipy.integrate import quad, solve_ivp
from scipy.special import softmax

OMEGA = np.exp(2j*np.pi/3)


def roots(z):
    return complex(z)**(1/3)*OMEGA**np.arange(3)


def factor(a, k):
    return (a-k)/(a-k.conj())


def columns(ids, k, spacing, x, a):
    # Jet after dividing out the exponential and the reference product.
    pair = abs((k[:, None]-k)/(k[:, None]-k.conj()))**2
    np.fill_diagonal(pair, 1)
    s = np.array(list(product((0, 1), repeat=len(ids))))
    inversions = np.sum((s @ np.triu(-np.log(pair), 1))*(1-s), axis=1)
    ref = ids > np.floor(x/spacing)
    d = s-ref
    b = d @ (-2*k.imag)
    weights = softmax(inversions+d @ (2*k.imag*(spacing*ids-x)))
    db = b-weights@b
    jets = np.vstack([weights, weights*db, weights*(db**2-weights@db**2)])
    factors = factor(a[:, None], k)
    val, dx, dxx = jets @ np.prod(factors[None, :, :]**d[:, None, :], axis=2)
    return np.vstack([val, dx+1j*a*val, dxx+2j*a*dx-a*a*val]), factors[:, ref].prod(axis=1)


def finite():
    worst = np.zeros(4)
    for radius in (0, 1, 2):
        ids = np.arange(-radius, radius+1)
        spacing = 3.2
        k, c, _ = model(ids, 0.37, spacing)

        def coeffs(x, k=k, c=c):
            # Differentiate M h = e directly, independent of the subset sums.
            e = np.exp(1j*k*x)
            mat = np.diag(1/c)+1j*np.outer(e, e.conj())/(k[:, None]-k.conj())
            h = np.linalg.solve(mat, e)
            dh = np.linalg.solve(mat, 1j*k*e+e*np.vdot(e, h))
            mass = abs(h)**2/c
            return (6*k.imag@mass, 12*k.imag@(np.real(dh*h.conj())/c),
                    6*(k.real*k.imag)@mass, 0.)

        left, right = -0.63, 0.81
        for z in (1.41+0.17j, 1.41-0.17j, -1.2+0.12j):
            a = roots(z)
            x0, r0 = columns(ids, k, spacing, left, a)
            x1, r1 = columns(ids, k, spacing, right, a)
            det = np.linalg.det((1j*a)**np.arange(3)[:, None])
            worst[0] = max(worst[0], abs(np.linalg.det(x0)/det-1), abs(np.linalg.det(x1)/det-1))
            residue = gram(k, c, left)[3]
            exact = 1-1j*(1/(a[:, None]-k.conj()))@residue
            worst[1] = max(worst[1], np.max(abs(x0[0]-exact/r0)))
            change = np.exp(1j*a*(right-left))/factor(a, k[radius])
            assert np.max(abs(change-np.exp(1j*a*(right-left))*r1/r0)) < 1.e-11

            def ode(x, y, z=z, coeffs=coeffs):
                vals = coeffs(x)
                return rhs(x, y, -1j*z, tuple(lambda _, v=v: v for v in vals))

            sol = solve_ivp(ode, (left, right), x0.ravel(), rtol=2.e-12, atol=2.e-13,
                            method="DOP853")
            assert sol.success
            worst[2] = max(worst[2], np.max(abs(sol.y[:, -1].reshape(3, 3)-x1*change)))
        for energy in (1.37, -1., 0.):
            a = np.cbrt(energy)
            wave = columns(ids, k, spacing, left, np.array([a]))[0][:, 0]
            flux = np.vdot(wave, b_matrix(coeffs(left)[0])@wave)
            worst[3] = max(worst[3], abs(flux+3*a*a))
    print("Wronskian, Gram, transfer and flux errors:", worst)
    assert np.all(worst < [1.e-10, 5.e-8, 5.e-8, 1.e-10])


def real_wave():
    # Five sites, including k^3 equal to the seed at the central site.
    # Integrate the real wave deficit directly, one interval per site.
    ids = np.arange(-2, 3)
    spacing = 36.
    k, _, _ = model(ids, .37, spacing)
    a = np.cbrt([1.37, -1., 0.])
    nodes, weights = np.polynomial.legendre.leggauss(160)
    deficit = np.zeros(3)
    for j in ids:
        for u, wt in zip(nodes, weights, strict=True):
            y = columns(ids, k, spacing, (j+u/2)*spacing, a)[0][0]
            deficit += wt*(1-abs(y)**2)*spacing/2
    theory = np.sum(2*k.imag/abs(a[:, None]-k)**2, axis=1)
    print("Integrated real wave deficit error:", np.max(abs(deficit-theory)))
    assert np.max(abs(deficit-theory)) < 2.e-8


def growth():
    length = 36.
    n = 46368
    phase = (0.43+np.arange(1, n+1)*ALPHA) % 1
    err = 0.
    for z in (1.3+.2j, -1.3+.2j, 1.3-.2j):
        a = roots(z)
        k = OMEGA*np.cbrt(1+phase)
        rates = -a.imag-np.log(abs(factor(a[:, None], k))).mean(axis=1)/length
        theory = [-u.imag-quad(lambda t, u=u: np.log(abs(factor(u, OMEGA*np.cbrt(t)))),
                                1., 2.)[0]/length for u in a]
        err = max(err, np.max(abs(rates-theory)))
        assert abs(sum(rates)) < 2.e-13
    print("Irrational product vs integral:", err)
    assert err < 2.e-6


def jump():
    # For the top branch, integrate at both heights with the logarithmic
    # peak split at E. The central branch is smooth through E.
    length = 36.
    for energy in (1.27, 1.61):
        for law in (lambda t: 1., lambda t: 2*(t-1)):
            def avg(f, law=law, e=energy):
                return quad(lambda t: law(t)*f(OMEGA*np.cbrt(t)), 1., 2., points=[e],
                            epsabs=1.e-11, epsrel=1.e-11, limit=200)[0]/length

            def rates(h, avg=avg, e=energy):
                a = roots(e+1j*h)
                return np.sort([-u.imag-avg(lambda k, u=u: np.log(abs(factor(u, k)))) for u in a])

            a = np.cbrt(energy)
            inverse = (1-avg(lambda k, a=a: 2*k.imag/abs(a-k)**2))/(3*a*a)
            h = 1.e-4
            base, up, down = rates(0.), rates(h), rates(-h)
            slope = (up[1]-down[1])/(2*h)
            correction = (up[2]+down[2]-2*base[2])/h
            want = 2*np.pi*law(energy)/length
            print(f"E={energy}: central {slope:.9f}, jump {correction:.9f}, limit {want:.9f}")
            assert abs(slope+inverse) < 2.e-9 and abs(correction-want) < 4.e-5


def contour():
    # Integrate the normal derivative of the top branch on a circle in the
    # z-plane. The enclosed left Cantor cylinder has exactly half the mass.
    t = cantor((np.arange(1024)+.5)/1024)
    k = OMEGA*np.cbrt(t)
    radius = .25
    direction = np.exp(2j*np.pi*np.arange(256)/256)
    a = OMEGA**2*(7/6+radius*direction)**(1/3)
    deriv = (1/(a[:, None]-k.conj())-1/(a[:, None]-k)).mean(axis=1)
    radial = np.real((1j+deriv/64)*direction/(3*a*a))
    mass = 64*radius*radial.mean()
    print("Recovered Cantor cylinder mass:", mass)
    assert abs(mass-.5) < 1.e-10


def main():
    finite()
    real_wave()
    growth()
    jump()
    contour()
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""XII.4.1-2. Test the elliptic product criterion's examples.

Two point interactions give exact traces. Integrate the smooth bumps on
their own scale (a cell-wide adaptive step can skip both). Check the
negative-amplitude cone and the angular derivative for both directions.
For a constant negative tail compare with Fourier inversion. On [-1,0]
compare finite cubic samples at small height to independently propagated
second-order slopes. Neither finite samples nor trace tests prove the iff.
"""

import numpy as np
import sympy as sp
from check_cell_stress import bump, green_abs, taylor, weyl_lines
from check_zero_tail import second
from scipy.integrate import quad, solve_ivp


def kick(x):
    return sp.Matrix([[1, 0], [-x, 1]])


def exact(a):
    drift = sp.Matrix([[1, 1], [0, 1]])
    return kick(2*a)*drift*kick(a)*drift


def smooth(a, width):
    # Coordinates (y, y'/2), two bumps of masses 8,16 centred at 1/4,3/4.
    mass = quad(bump, 0, 1, epsabs=1.e-13, epsrel=1.e-13)[0]
    drift = np.array([[1, .5-width], [0, 1]])
    matrix = np.eye(2)
    for weight in (1, 2):
        def rhs(t, y, weight=weight):
            coef = np.array([[0, 2*width], [-weight*a*bump(t)/mass, 0]])
            return (coef @ y.reshape(2, 2)).ravel()

        sol = solve_ivp(rhs, (0, 1), np.eye(2).ravel(), method='DOP853',
                        max_step=.02, rtol=2.e-13, atol=1.e-15)
        assert sol.success
        matrix = drift @ sol.y[:, -1].reshape(2, 2) @ drift @ matrix
    assert abs(np.linalg.det(matrix)-1) < 2.e-11
    return matrix


def traces(a, b):
    return np.array([np.trace(a), np.trace(b), np.trace(b @ a)])


def negative_law():
    # q1 = -c, Fourier density at zero from the only real root k=0.
    for c in (sp.Integer(1), sp.Integer(7)):
        slope = sp.sqrt(c)/2
        assert 1/(2*(2*slope)**2) == 1/(2*c)

    # An actual interval of amplitudes, including the parabolic endpoint.
    rng = np.random.default_rng(148)
    amps = rng.uniform(-1., 0., (2, 512, 128))
    grid = np.linspace(-1, 0, 13)
    coef = np.polynomial.chebyshev.chebfit(
        2*grid+1, np.array([second(a).ravel() for a in grid]), 8)

    def transfer(a):
        return np.polynomial.chebyshev.chebval(2*a+1, coef)

    assert max(abs(transfer(-.387)-second(-.387).ravel())) < 2.e-11
    left, right = np.zeros((2, 512))
    for j in reversed(range(amps.shape[-1])):
        a, b, c, d = transfer(amps[0, :, j])
        left = (c+d*left)/(a+b*left)
        a, b, c, d = transfer(amps[1, :, j])
        right = (-c+a*right)/(d-b*right)
    assert np.all((left > 0) & (right < 0))
    limit = 1/(2*(left-right)**2)
    for h in (1.e-4, 1.e-8):
        value = green_abs(*weyl_lines(taylor(1j*h, 'Q'), *amps))
        err = np.max(abs(value/limit-1))
        print(f"[-1,0], height {h:g}, max relative error {err:.3g}, "
              f"means {value.mean():.7f}, {limit.mean():.7f}")
    assert err < 1.e-5


def main():
    negative_law()
    a, b = exact(sp.Rational(11, 10)), exact(sp.Rational(31, 10))
    values = [a.trace(), b.trace(), (b*a).trace()]
    assert values == [sp.Rational(-109, 50), sp.Rational(131, 50), sp.Rational(721, 2500)]
    target = np.array(values, dtype=float)
    last = np.inf
    for width in (.001, .0001, .00001):
        tr = traces(smooth(1.1, width), smooth(3.1, width))
        err = max(abs(tr-target))
        print(f"width {width:g}, traces {tr}, max error {err:.3g}")
        assert tr[0] < -2 and tr[1] > 2 and abs(tr[2]) < 1
        assert err < last/8
        last = err
    assert last < .002

    # Smooth single bump: negative amplitudes preserve the positive cone.
    for amp in (-8., -2., -.1):
        m = second(amp)
        assert m.min() > 0 and np.trace(m) > 2
    assert abs(np.trace(second(.5))) < 2
    # Strict transversality in every input direction via the extremal
    # eigenvalues of the symmetric part of M^T J dM/da.
    j = np.array([[0, 1], [-1, 0]])
    step = 1.e-5
    for amp in (-8., 0., 3., 100.):
        for sign, action in ((-1, lambda x: x), (1, np.linalg.inv)):
            m = action(second(amp))
            dm = (action(second(amp+step))-action(second(amp-step)))/(2*step)
            form = sign*m.T @ j @ dm
            assert np.linalg.eigvalsh((form+form.T)/2)[0] > 1.e-6
    print('ALL PASS')


if __name__ == '__main__':
    main()

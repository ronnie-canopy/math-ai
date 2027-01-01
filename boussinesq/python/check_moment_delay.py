"""Proposition IV.3.4 for coefficients with algebraic tails.

A. q_1 = 2 (1+x^2)^-2, p = x (1+x^2)^(-5/2) + (1+(x-1)^2)^-2 / 2 (nonresonant, no eigenvalue):
   the spatial integral of G_H - G_0 against -D'/D at real and complex energies, computed without the cancellation
   identity D = sum_j (theta_j/zeta)^2 w_j conj(h_j), which is tested on its own.
B. log D against the constants of motion through zeta^-5; the error must fall like |zeta|^-7.
C. The variation of arg D over dyadic pieces of |zeta| falls to zero at the origin, for A and for the resonant pair of
   check_resonant_moments.py, and the total change of arg D gives N - (2-m)/3 with N = 0, m = 0 and m = 2.
"""
import numpy as np
from check_resonant_moments import determinant, model
from parallel import pmap
from scipy.integrate import quad, solve_ivp

RES = model()


def slow(x):
    s = 1+x*x
    return 2/s**2, x/s**2.5+.5/(1+(x-1)**2)**2


def root(e):
    """zeta_+(e): cube root of -i e with |arg| <= pi/6 in the closed upper half-plane."""
    return (-1j*e)**(1/3)


def jets(pair, theta, start, stop):
    def rhs(x, w):
        q, p = pair(x)
        u, v, t = w
        return [v-theta*u, t-q*u/2-theta*v, (theta**3-1j*p)*u-q*v/2-theta*t]

    out = solve_ivp(rhs, (start, stop), [1.+0j, theta, theta**2], method='DOP853', rtol=1e-11, atol=1e-13,
                    dense_output=True)
    assert out.success
    return out.sol


def trace(e):
    """(identity defect, relative error of the trace formula), the tail beyond L extrapolated from L/2 and L."""
    z = root(e)
    length = 240.
    left, right = jets(slow, z, -length, length), jets(slow, -np.conj(z), length, -length)
    d = determinant(slow, z, length)
    w = np.exp(2j*np.pi/3)
    th = z*np.array([1, w, w*w])
    van, vax = np.vander(th, 3, increasing=True).T, np.vander(-np.conj(th), 3, increasing=True).T
    defect = 0.
    for x in (-7., -.4, 1.3, 9.):
        a, b = np.linalg.solve(van, left(x)), np.linalg.solve(vax, right(x))
        defect = max(defect, abs(((th/z)**2*a*np.conj(b)).sum()-d))
    y, wt = np.polynomial.legendre.leggauss(12)
    cells = np.arange(-length+.25, length, .5)
    nodes = cells[:, None]+y/4
    val = (left(nodes.ravel())[0]*np.conj(right(nodes.ravel())[0])).reshape(nodes.shape)
    part = ((val-d) @ wt)/4*1j/(3*z*z*d)
    full, half = part.sum(), part[abs(cells) < length/2].sum()
    total = full+(full-half)/7                     # tails of order x^-4
    h = 1e-4
    step = [determinant(slow, root(e+s*h), length) for s in (-1, 1)]
    target = -(step[1]-step[0])/(2*h)/d
    return np.array([defect, abs(total-target)/abs(target), abs(target)])


def phase(job):
    kind, sign, r = job
    pair = slow if kind == 0 else RES
    return determinant(pair, r*np.exp(-1j*sign*np.pi/6), max(60., (24 if kind else 14)/r))


def expansion(r):
    z = r*np.exp(-1j*np.pi/6)

    def integral(f):
        return quad(f, -np.inf, np.inf, epsabs=1e-13, epsrel=1e-12, limit=400)[0]

    def five(x):
        q, p = slow(x)
        return q**3/81+p*p/9-(8*x/(1+x*x)**3)**2/108

    series = (-integral(lambda x: slow(x)[0])/(3*z)-1j*integral(lambda x: slow(x)[1])/(3*z**2)
              - 1j*integral(lambda x: slow(x)[0]*slow(x)[1])/(9*z**4)+integral(five)/z**5)
    return abs(np.log(determinant(slow, z, 400.))-series)


if __name__ == '__main__':
    energies = [1., -2., 1.+1j]
    for e, (defect, err, size) in zip(energies, pmap(trace, energies), strict=True):
        print(f'A. lambda = {e}: identity {defect:.1e}, trace formula {err:.1e} relative, |D\'/D| = {size:.3f}')
        assert defect < 1e-7 and err < 1e-5
    err = pmap(expansion, [4., 8., 16.])
    print('B. errors of log D at |zeta| = 4, 8, 16:', *(f'{v:.1e}' for v in err), ' ratios', err[0]/err[1],
          err[1]/err[2])
    assert err[1] < err[0]/60
    radii = 2.**np.arange(-9, 6.25, .25)
    for kind, m in ((0, 0), (1, 2)):
        values = pmap(phase, [(kind, s, r) for s in (1, -1) for r in radii]).reshape(2, -1)
        total = 0.
        for s, row in zip((1, -1), values, strict=True):
            turn = np.angle(row[1:]/row[:-1])
            var = abs(turn).reshape(-1, 4).sum(axis=1)
            total += s*turn.sum()
            print(f'C. m = {m}, sign {s:+d}: variation of arg D per octave from 2^-9:', *(f'{v:.4f}' for v in var[:7]))
            assert var[0] < .75*var[1] and var[1] < .75*var[2]
            total += s*(-np.angle(row[-1]))          # D -> 1 at infinity
            last = turn.reshape(-1, 4).sum(axis=1)
            total += s*last[0]*(last[0]/last[1])/(1-last[0]/last[1])       # geometric tail at zero
        print(f'C. total change of arg D / pi = {total/np.pi:.4f}, predicted {-(2-m)/3:.4f}')
        assert abs(total/np.pi+(2-m)/3) < .01
    print('PASS')

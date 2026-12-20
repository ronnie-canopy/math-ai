"""III.2.14-15. Pointwise differentiation and polar sets of infinite density.

Check diagonal Green estimates by periodic ordinary jets, spatial averaging
and the free formula. Check the middle half of constant gaps between smooth
markers, including the crossover |E-a| L^3 near one. Use bounded scaled
distances for direct integration. Exact rational tests cover repeated
atoms and length-biased sampling, not the infinite potential theorem.
"""
from fractions import Fraction

import lax3
import numpy as np
from check_plateau_dos import marker
from scipy.integrate import solve_ivp


def spatial():
    # Z = G/i. Independent diagonal values from the period projector.
    tau = 2*np.pi
    worst = 0.
    least = np.inf
    for scale in (0., .4):
        pot = (lambda x, k=scale: k*(np.cos(tau*x)-1),
               lambda x, k=scale: -k*tau*np.sin(tau*x),
               lambda x: 7*np.sin(tau*x)+2*np.sin(2*tau*x),
               lambda x: -tau**2*(7*np.sin(tau*x)+8*np.sin(2*tau*x)))
        prev = None
        for e in (-1., -.01, 0., .01, .2, 1.):
            x = np.arange(512)/512
            _, jets = lax3.floquet(e, 0., pot)
            sol = solve_ivp(lax3.rhs, (0., 1.), jets[:, [0, 2]].ravel(), args=(-1j*e, pot),
                            method='DOP853', t_eval=x, rtol=4e-14, atol=2e-15)
            assert sol.success
            left, right = sol.y.reshape(3, 2, -1).transpose(1, 0, 2)
            left, right = left/left[0], right/right[0]
            b = left[2]+right[2].conj()-left[1]*right[1].conj()+pot[0](x)
            z = 1/b
            assert z.real.min() > 0
            assert np.mean(abs(z)) < 10*np.mean(z.real)
            for j in (0, 101, 310):
                test = lax3.green_monodromy(e, x[j], pot)/1j
                worst = max(worst, abs(z[j]-test)/abs(test))
            derivative = z*(left[1]+right[1].conj())
            assert np.max(abs(derivative)**2-2*z.real) < 1e-8
            # Periodic spectral differentiation is independent of the jet derivative.
            diff = np.fft.ifft(np.fft.fft(z)*(1j*tau*np.fft.fftfreq(len(x), 1/len(x))))
            assert np.max(abs(derivative-diff))/np.max(abs(z)) < 1e-7
            if prev is not None:
                old, energy = prev
                k = (e-energy)**(1/3)
                assert np.all(abs(b-old) <= 17*k*k+6*np.sqrt(2*abs(old))*k)
            prev = b, e
            for j in range(0, len(x), 32):
                ell = abs(z[j])**.5
                positions = (j+np.arange(int(16*ell*len(x))+1)) % len(x)
                values = z[positions]
                exit_idx = np.flatnonzero(abs(values-z[j]) >= .5*ell**2)
                count = exit_idx[0] if len(exit_idx) else len(values)
                ratio = sum(values[:count].real)/len(x)/ell**3
                least = min(least, ratio)
    assert least > 1/1024 and worst < 1e-7
    return worst, least


def first_exit():
    # Exactly periodic at zero, a single smooth marker followed by a
    # long gap. Use the polynomial transfer on the free part of the cell.
    pot = (lambda x: 0., lambda x: 0., marker, lambda x: 0.)
    width = 32.
    gap = np.array([[1., width, width**2/2], [0., 1., width], [0., 0., 1.]])
    bump = lax3.monodromy(0., 0., pot, rtol=5e-14)
    multipliers, vectors = np.linalg.eig(bump@gap)
    assert abs(multipliers).max() > 5 and abs(multipliers).min() < .2
    left = vectors[:, abs(multipliers).argmax()]
    # Recover the right line at the far endpoint by reflection. Evaluate
    # the two solutions from opposite ends to avoid unstable propagation.
    x = np.linspace(0., width, 4097)
    u = left[0]+left[1]*x+left[2]*x**2/2
    r = (left[1]+left[2]*x)/u
    a = left[2]/u
    z = 1/(a+a[::-1]+r*r[::-1])
    assert z.real.min() > 0
    events = []
    for j in range(64, 3900, 64):
        ell = abs(z[j])**.5
        exit_indices = np.flatnonzero(abs(z[j:]-z[j]) >= .5*ell**2)
        if len(exit_indices) and x[exit_indices[0]] < 16*ell:
            steps = exit_indices[0]
            events.append(sum(z.real[j:j+steps])*x[1]/ell**3)
    assert len(events) > 30 and min(events) > 1/128, (len(events), min(events, default=0))
    return min(events)


def concentration():
    # For the free sample the mass is a constant times the difference
    # of real cube roots. Check the relative exponent, including equality
    # on nested symmetric intervals. Also use unions of separated pieces.
    for center in (0., -3., .5, 1., 2.):
        ends = np.linspace(center-1, center+1, 1025)
        masses = np.diff(np.cbrt(ends))
        fractions = np.arange(1, len(masses)+1)/len(masses)
        best = np.cumsum(np.sort(masses)[::-1])/sum(masses)
        ratio = best/fractions**(1/3)
        assert max(ratio) < 2
        if center == 0:
            assert max(abs(ratio[1::2]-1)) < 1e-12


def constant():
    # q_1 = -1. The dispersion law E = v^3+v is strictly increasing.
    for v in (-4., -1., 0., .5, 2.):
        e = v**3+v
        ev = np.roots([1., 0., -1., 1j*e])
        left = ev[ev.real.argmax()]
        right = ev[ev.real.argmin()]
        b = left**2+right.conjugate()**2-left*right.conjugate()-1
        # The jump of the two boundary Green functions equals 2i Im G.
        assert abs(2*(1/b).real-1/(3*v*v+1)) < 1e-12, (v, b)
        for h in (1e-4, .1, 1., 16., 128.):
            def wave(t):
                return 2/np.sqrt(3)*np.sinh(np.arcsinh(1.5*np.sqrt(3)*t)/3)
            ratio = (wave(e+h)-wave(e-h))*(3*v*v+1)/(2*h)
            assert 0 < ratio < 5


def gaps():
    # Evaluate Z with an independent direct ODE over the gap in units
    # of its length. At zero the exterior jet is exactly (1,0,0).
    pot = (lambda x: 0., lambda x: 0., marker, lambda x: 0.)
    x = np.linspace(.25, .75, 33)
    ratios = []
    for length in (4., 32., 1024.):
        for freq in (-8., -2., -1., -.1, 0., .1, 1., 2., 8.):
            energy = (freq/length)**3
            root = lax3.zeta_plus(energy)
            jet = lax3.monodromy(energy, 0., pot, rtol=5e-14)@np.array([1., root, root**2])
            jet *= np.array([length**-2, length**-1, 1.])
            sol = solve_ivp(lax3.rhs, (0., .75), jet, args=(-1j*freq**3, lax3.constant()),
                            method='DOP853', t_eval=x, rtol=4e-14, atol=2e-15)
            assert sol.success
            u, v, w = sol.y
            r, a = v/u, w/u
            z = length**2/(a+a[::-1]+r*r[::-1])
            # Compare pi*D with min(length^2, |energy|^(-2/3)).
            ratios.extend(z.real*max(1., freq**2)/length**2)
            if freq:
                free = lax3.g0(energy)/1j
                assert abs(abs(free)-2*free.real) < 1e-12*abs(free)
                assert abs(6*free.real*abs(energy)**(2/3)-1) < 2e-13
            else:
                exact = jet[0]+x*jet[1]+.5*x**2*jet[2]
                assert np.max(abs(u-exact)) < 1e-13
    assert min(ratios) > .001 and max(ratios) < 5
    return min(ratios), max(ratios)


def repeated_atoms():
    # Infinite dyadic split after J terms, with one final exact remainder.
    level = 24
    weights = [Fraction(1, 2**j) for j in range(1, level+1)]+[Fraction(1, 2**level)]
    widths = [2**((j+1)//2) for j in range(1, level+1)]+[2**(level//2)]
    norm = sum(w/l for w, l in zip(weights, widths, strict=True))
    probs = [w/l/norm for w, l in zip(weights, widths, strict=True)]
    mean = sum(p*(l+3) for p, l in zip(probs, widths, strict=True))
    assert sum(probs) == sum(weights) == 1 and mean == 3+1/norm
    for p, w, l in zip(probs, weights, widths, strict=True):
        assert p*l/(2*mean) == w/(2*(1+3*norm))
        assert w*l*l >= 1
        for potential in (0, Fraction(1, 7), 4, 250, 2**40):
            assert w*min(l*l, potential) >= min(1, w*potential)
    # A distant pole gives finite potential, the repeated pole grows.
    assert sum(w*min(4, l*l) for w, l in zip(weights, widths, strict=True)) == 4
    assert sum(w*l*l for w, l in zip(weights, widths, strict=True)) >= level


def main():
    concentration()
    constant()
    repeated_atoms()
    err, stop = spatial()
    stop = min(stop, first_exit())
    lo, hi = gaps()
    print(f'ALL PASS projector {err:.2g}, stopped {stop:.4g}, normalized gaps {lo:.5g} to {hi:.5g}')


if __name__ == '__main__':
    main()

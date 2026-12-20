"""III.2.12 and III.2.13. Two-energy separation, plateau density and critical Cantor law.

Compare the tested Lagrange identity to independent periodic jets and
the free coefficient to lax3. For a finite test of length bias replace
the random exteriors by smooth markers with free leads. Integrate across
the gap, adding the free tail analytically. This is not a simulation of
the infinite environment. Keep logarithms of Cantor scales to avoid
underflow and do not replace a Cantor cylinder by an atom at the pole.
"""
import lax3
import numpy as np
from check_plateau_dos import marker
from scipy.integrate import solve_ivp


def separation():
    k = 2*np.pi
    pot = (lambda x: np.cos(k*x)-1, lambda x: -k*np.sin(k*x),
           lambda x: 2*np.sin(k*x), lambda x: -2*k**2*np.sin(k*x))
    nodes, weights = np.polynomial.legendre.leggauss(64)
    t = (nodes+1)/2
    w = weights/2
    phi = np.poly1d([-1., 1., 0.])**3
    assert abs(w@phi(t)-1/140) < 1e-14
    worst = 0.
    for e, f in [(-.8, .33), (1., 2.5), (-.15, .1)]:
        jets = []
        for energy in (e, f):
            left = lax3.floquet(energy, 0., pot)[1][:, 0]
            jets.append(left/left[0])
        s = max(y[1].real for y in jets)
        for length in (1/(16*s), .71):
            sol = []
            for energy, y in zip((e, f), jets, strict=True):
                out = solve_ivp(lax3.rhs, (0., -length), y, args=(-1j*energy, pot),
                                method='DOP853', t_eval=-length*t, rtol=4e-14, atol=1e-15)
                assert out.success
                sol.append(out.y)
            u, v = sol
            product = u[0]*v[0].conj()
            q = 3*u[1]*v[1].conj()-pot[0](-length*t)*product
            assert length*(w@abs(q)) <= 2*s+1e-11
            if length == 1/(16*s):
                assert product.real.min() > .5
            lhs = 1j*(e-f)*length**3*(w@(phi(t)*product))
            rhs = w@(length**2*phi.deriv()(t)*q-phi.deriv(3)(t)*product)
            worst = max(worst, abs(lhs-rhs))
    assert worst < 1e-11
    return worst


def gap_ratio(m, sign, order):
    # Sample points between reflected markers. Use frequency-scaled jets
    # and a Taylor expansion at small k*x to avoid modal cancellation.
    k = 2.**(-m)
    energy = sign*k**3
    root = lax3.zeta_plus(energy)
    assert abs(6*k*k*lax3.g0(energy).imag-1) < 1e-12
    pot = (lambda x: 0., lambda x: 0., marker, lambda x: 0.)
    initial = lax3.monodromy(energy, 0., pot, rtol=1e-13)@np.array([1, root, root**2])
    n = np.arange(1., m+26.)
    nodes, w = np.polynomial.legendre.leggauss(order)
    size = 2.**n
    x = size[:, None]*(nodes+1)/2
    roots = (root/k)*np.exp(2j*np.pi*np.arange(3)/3)
    y = initial*np.array([k*k, k, 1])
    c = (y[0]+y[1]/roots+y[2]/roots**2)/3
    modes = c*np.exp(k*x[..., None]*(roots-roots[0]))
    jet = np.stack([(modes*roots**j).sum(axis=-1) for j in range(3)])
    mask = k*x < .5
    term = y[:, None]*np.ones_like(x[mask])
    total = term.copy()
    for j in range(1, 24):
        term = np.stack([term[1], term[2], -1j*sign*term[0]])*(k*x[mask]/j)
        total += term
    jet[:, mask] = total
    r, a = jet[1:]/jet[0]
    # Right solution by reflection and conjugation. Density / free density.
    ratio = 6*(1/(a+a[:, ::-1]+r*r[:, ::-1])).real
    assert np.min(ratio) > 0 and np.max(ratio) < 100
    assert np.max(ratio/(k*size[:, None])**2) < 100
    assert abs(ratio[-1, order//2]-1) < 1e-11
    # Divide by the prediction 1/(6*pi*k^2*m*(1+3A)).
    return m*(np.sum((ratio@w/2)/(n*(n+1)))+1/(n[-1]+1))


def at_label():
    # At exactly k=0 propagate the polynomial, not a singular modal basis.
    pot = (lambda x: 0., lambda x: 0., marker, lambda x: 0.)
    u, v, w = lax3.monodromy(0., 0., pot, rtol=1e-13)[:, 0]
    for n in (6, 12, 24):
        size = 2.**n
        x = size*np.linspace(.25, .75, 65)
        value = u+v*x+w*x*x/2
        r, a = (v+w*x)/value, w/value
        b = a+a[::-1]+r*r[::-1]
        ratio = (1/b).real*32/size**2
        assert .2 < ratio.min() <= ratio.max() < 2.
    assert abs(ratio[32]-1) < 1e-5


def cantor():
    # Four separated cylinders of ratio 1/8. Integrate K at the endpoint
    # over the first nonzero digit shells using five extra digits.
    digits = np.array([0., 2., 4., 7.])
    centres = np.array([.5])
    for _ in range(5):
        centres = ((digits[:, None]+centres)/8).ravel()
    radii = ((digits[1:, None]+centres)/8).ravel()
    log_r = np.log(radii)
    def shell(j):
        # Shell mass 3/4^(j+1), kernel contributes 4^j times this integrand.
        return .75*np.mean(radii**(-2/3)/np.logaddexp(2., j*np.log(8.)-log_r))
    expected = .75*np.mean(radii**(-2/3))/np.log(8.)
    estimates = [sum(shell(j) for j in range(m, 2*m))/(expected*np.log(2)) for m in (16, 128, 1024)]
    assert abs(estimates[-1]-1) < .001
    return estimates[-1]


def weak_endpoint():
    # Alternative law for the endpoint obstruction. Sum from 2m+1 and
    # keep the exact infinite remainder. The power 3/2 leaves 1/(2m+1).
    for m in (4, 32, 128, 4096):
        j = np.arange(2*m+1., 8*m+1)
        weights = j**(-2/3)-(j+1)**(-2/3)
        assert min(weights) > 0
        tail = sum(weights)+(8*m+1)**(-2/3)
        assert abs((2*m+1)*tail**1.5-1) < 2e-13


def main():
    err = separation()
    at_label()
    weak_endpoint()
    ends = []
    for sign in (-1, 1):
        ratios = []
        for m in (8, 32, 128):
            ratio = gap_ratio(m, sign, 128)
            assert abs(ratio-gap_ratio(m, sign, 256)) < 2e-5
            ratios.append(ratio)
        print('sign, finite weighted ratios', sign, ratios)
        assert abs(ratios[-1]-1) < .04
        ends.append(ratios[-1])
    print(f'ALL PASS mixed {err:.3g}, gaps {ends[0]:.6f}, {ends[1]:.6f}, Cantor {cantor():.6f}')


if __name__ == '__main__':
    main()

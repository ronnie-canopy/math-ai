"""III.2.11. Long plateaux, local mass and length bias.

Use two smooth identical markers separated by a free interval and free
exteriors, and compare the central density with the free limit on the
cube-root scale. Use ordinary jets in lax3 for a separate direct transfer.
Rescale each free propagator to avoid overflow. The independent tests
of the stationary weights do not simulate the infinite suspension.
"""
import lax3
import numpy as np
from scipy.integrate import solve_ivp


def marker(x):
    return np.exp(4-1/(x*(1-x))) if 0 < x < 1 else 0.


def scaled_mass(radius, depth, order):
    # Energy = (radius*t)^3. The factor t^2 is the Jacobian.
    nodes, weights = np.polynomial.legendre.leggauss(order)
    freq = radius*nodes
    angles = np.array([0., 2*np.pi/3, -2*np.pi/3])
    roots = abs(freq[:, None])*np.exp(1j*(angles-np.sign(freq[:, None])*np.pi/6))
    jet = np.stack((np.ones(order), roots[:, 0], roots[:, 0]**2))

    def rhs(x, flat):
        u, v, w = flat.reshape(3, -1)
        return np.stack((v, w, -1j*(freq**3+marker(x))*u)).ravel()

    sol = solve_ivp(rhs, (0., 1.), jet.ravel(), method='DOP853', rtol=2e-13, atol=2e-15)
    assert sol.success
    initial = sol.y[:, -1].reshape(3, -1).T
    # Invert the Vandermonde at the three cube roots.
    coef = (initial[:, 0, None]+initial[:, 1, None]/roots+initial[:, 2, None]/roots**2)/3
    modes = coef*np.exp(depth*(roots-roots[:, :1]))
    u, v, w = [np.sum(modes*roots**j, axis=1) for j in range(3)]
    # For |k|*depth small the modal sum cancels to second order.
    # Use the Taylor series of the jet propagator on those nodes.
    small = abs(freq)*depth < .5
    if np.any(small):
        term = initial[small].T.copy()
        total = term.copy()
        for j in range(1, 25):
            term = np.array([term[1], term[2], -1j*freq[small]**3*term[0]])*(depth/j)
            total += term
        u[small], v[small], w[small] = total
    r, a = v/u, w/u
    assert np.all(r.real > 0)
    if depth <= 1:
        # Numerically independent comparison over a short distance.
        pot = (lambda x: 0., lambda x: 0., marker, lambda x: 0.)
        for i in (0, order//2, order-1):
            base = lax3.monodromy(freq[i]**3, 0., pot, rtol=8e-14)@jet[:, i]
            y = lax3.monodromy(freq[i]**3, 0., lax3.constant(), period=depth, rtol=8e-14)@base
            assert np.max(abs(y[1:]/y[0]-[r[i], a[i]])) < 2e-10
    # Right jet (1,-conj(r),conj(a)) by reflection. Return pi times
    # the interval mass divided by radius. The free answer is one.
    density = (1/(2*a+r*r)).real
    assert np.min(density) > 0
    return float(weights@(3*freq**2*density))


def weights_check():
    # Sum 2^(-n)/(n(n+1)) by the geometric series. Tail telescope
    # the length-biased part, never drop the part after a finite cutoff.
    n = np.arange(1., 81.)
    width = 2**n
    raw = 1/(width*n*(n+1))
    a = 1-np.log(2.)
    assert abs(sum(raw)-a) < 1e-15
    denom = 1+3*a
    assert abs(sum(raw*(width+3))+1/81-denom) < 2e-15
    for m in (20, 100, 1000, 10000):
        # h = 2^(-3m). Interior depth m*2^m. In units 2^n the
        # available length fraction is 1-2m*2^(m-n).
        start = m+int(np.floor(np.log2(2*m)))+1
        j = np.arange(start, start+70, dtype=float)
        middle = 1/start-sum(2*m*2.**(m-j)/(j*(j+1)))
        assert 0 < middle <= 1/m
        # Dimensionless bound for the contribution from n <= m.
        j = np.arange(1., m+1)
        short = sum(4.**(j-m)/(j*(j+1)))
        assert short*m*m < 2
        assert m*(1/m-middle) < (np.log2(2*m)+4)/m
    assert abs(m*middle-1) < .002
    return 3*np.log(2)/(np.pi*denom), m*middle


def main():
    c, ratio = weights_check()
    near = scaled_mass(.01, 1., 64)
    mid = scaled_mass(.01, 400., 128)
    far = scaled_mass(.01, 16000., 512)
    finer = scaled_mass(.01, 16000., 768)
    print('short, intermediate, deep, finer', near, mid, far, finer)
    assert near < .02 and abs(mid-1) < .4
    assert abs(finer-far) < .002 and abs(finer-1) < .02
    print(f'ALL PASS factor {c:.7f}, weight ratio {ratio:.6f}, deep mass ratio {finer:.6f}')


if __name__ == '__main__':
    main()

"""Codex. Floating-point comparisons on (0, pi), with energies n^2."""
from math import exp, fsum, pi

from scipy.integrate import quad


def position(i, j):
    # Position relative to the midpoint, in the normalized sine basis.
    return -8*i*j/(pi*(j*j-i*i)**2) if (i+j) % 2 else 0.


def check(t, k):
    nu = 2*pi*k/t
    states = range(1, 51)
    weights = [exp(-t*(i*i-1)) for i in states]
    z = fsum(weights)
    rho = [0.] + [w/z for w in weights] + [0.]

    def response(gap):
        return gap**2/(gap**2+nu**2)

    lower = fsum(i*(rho[i]-rho[i+1])*response(2*i+1) for i in states)
    # Integrate the paired static correlation on half a period of the loop.
    # The thermal sum is truncated at 50 and the intermediate states at 160.
    pairs = [(j*j-i*i, rho[i]*position(i, j)**2)
             for i in states for j in range(i+1, 161, 2) if rho[i] > 1e-17]

    def kernel(s):
        return fsum(w*(exp(-s*d)+exp(-(t-s)*d)) for d, w in pairs)

    integral, err = quad(kernel, 0, t/2, weight='cos', wvar=nu,
                         epsabs=1e-13, epsrel=1e-12, limit=200)
    assert err*nu**2 < 1e-7
    loop = 1-nu**2*integral
    # Direct edge sum with a substantially longer tail.
    edge = fsum((rho[i]-(rho[j] if j <= 50 else 0))*(j*j-i*i)
                * position(i, j)**2*response(j*j-i*i)
                for i in states if rho[i] > 1e-17
                for j in range(i+1, 5001, 2))
    assert abs(loop-edge) < 2e-9, (t, k, loop, edge)
    assert response(3) <= lower+1e-14 and lower < edge < 1
    return abs(loop-edge)


if __name__ == '__main__':
    for m in (1, 2, 5, 10, 25):
        cut = fsum((j*j-i*i)*position(i, j)**2
                   for i in range(1, m+1) for j in range(m+1, 5001))
        assert abs(cut/m-1) < 3e-9
    errors = [check(t, k) for t in (.08, .3, 1., 4.) for k in (1, 2, 4)]
    print("PASS: 5 cuts, 12 responses. Maximum discrepancy", max(errors))

"""Truncated ball spectra as a numerical diagnostic for the large-d limit."""
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import ai_zeros, gammaln, jv, logsumexp


def zeros(nu, count):
    # Airy approximations only initialize Newton's method for J_nu.
    c = -ai_zeros(count)[0][None, :] / 2**(1/3)
    z = nu+c*nu**(1/3)+0.3*c**2*nu**(-1/3)
    for _ in range(4):
        f = jv(nu, z)
        delta = f/(nu/z*f-jv(nu+1, z))
        z -= delta
    assert np.max(abs(delta)/nu) < 1e-11 and np.all(np.diff(z, axis=1) > 0)
    return z


def test(d, count=6, width=12):
    alpha = -ai_zeros(1)[0][0]
    x = (30*2**(1/3)*alpha)**.6
    v = np.pi*np.e
    radius2 = np.exp(2*gammaln(1+d/2)/d)/np.pi

    def rate(scaled):
        y = scaled*d**(-.4)
        t = y/v
        lo, hi = 0., y+2
        for _ in range(60):
            mid = (lo+hi)/2
            if mid*np.tanh(mid) < y:
                lo = mid
            else:
                hi = mid
        center = round(d/np.expm1(2*hi))
        radius = int(width*np.sqrt(d/(4*y)))
        ell = np.arange(max(0, center-radius), center+radius+1)
        logm = np.log(2*ell+d-2)+gammaln(ell+d-2)-gammaln(ell+1)-gammaln(d-1)
        levels = zeros(ell[:, None]+d/2-1, count)**2/radius2
        return -(logsumexp(logm[:, None]-t*levels)/d+.5*np.log(4*np.pi*t))/y

    result = minimize_scalar(rate, bounds=(x*.22, x*1.6), method='bounded')
    assert result.success and result.fun > 1/6 and x*.23 < result.x < x*1.59
    return result.x, (result.fun-1/6)*d**.4


if __name__ == '__main__':
    for d in (100, 400, 1600, 10000):
        print(d, test(d), test(d, 9, 16), flush=True)

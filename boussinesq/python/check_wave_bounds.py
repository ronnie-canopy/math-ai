"""IV.5.1–2. Free cubic domain obstruction and spectral cutoff limit
at zero separation for odd orders. Test both one-sided slopes and
cancellation on the full sampled kernel, not just its diagonal, for
a smooth perturbation by the matching solver of check_time_decay.
Extrapolate on each half-axis separately. Avoid ill-conditioned k=0.
"""
import numpy as np
from check_time_decay import standard, waves
from scipy.integrate import quad
from scipy.special import fresnel, sici


def cutoffs():
    # Indicator of [0,1], positive k. Ignore the fixed Fourier normalization.
    for j in (2, 5, 9):
        a = 2**j*np.pi
        mass = quad(lambda k: 2*(1-np.cos(k))/k, a, 2*a, limit=1000)[0]
        expected = 2*(np.log(2)-sici(2*a)[1]+sici(a)[1])
        assert abs(mass-expected) < 1e-9 and mass > 1
    # k^(n/2) substitution, symmetric interval [-R,R], x=y, both time signs.
    for n in (3, 5, 7):
        for t in (0.4, -1., 2.5):
            for radius in (3., 10., 30.):
                scale = np.sqrt(2*abs(t)/np.pi)
                z = scale*radius**(n/2)
                limit = 2/(n*scale)
                value = 4*fresnel(z)[1]/(n*scale)
                assert abs(value-limit) < 4/(n*scale*z)
                if radius == 3 and n == 3:
                    direct = quad(lambda k, t=t: 2*k**.5*np.cos(t*k**3), 0, radius, epsabs=1e-11)[0]
                    assert abs(direct-value) < 1e-9


def threshold():
    for cf, cg in ((2., 3.), (-6., 5.)):
        slopes = []
        for sign in (1, -1):
            k = sign*.002*np.arange(1, 6)
            phi, _, left, _ = waves(3, standard(cf, cg), k)
            slope = np.polynomial.polynomial.polyfit(k, phi/k[:, None], 4)[0]
            slopes.append(slope)
            assert abs(np.polynomial.polynomial.polyfit(k, left[:, 0], 4)[0]+1) < 1e-6
        a, b = slopes
        root = np.exp(2j*np.pi/3)
        assert np.max(abs(a/(1-root.conjugate())-b/(1-root))) < 1e-6
        kernel = np.outer(a, a.conj())
        error = np.max(abs(kernel-np.outer(b, b.conj())))
        assert np.max(abs(a-b)) > .1 and error < 1e-5, error


def main():
    cutoffs()
    threshold()
    print("ALL PASS")


if __name__ == "__main__":
    main()

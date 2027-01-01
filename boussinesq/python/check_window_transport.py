"""Controls for notes/window-transport.md, complementary Jacobi leads.

Test the split Cauchy transform, compensation, reflectionless condition,
edge budget and the two monic norm scales. The exterior quadrature uses
smooth bumps separated from the edges and a positive background on each
side. Rigorous scalar bounds use rational arithmetic. Cauchy quadrature
checks the identities at nonreal energies only.
"""

from fractions import Fraction as Q

import numpy as np
from scipy.special import roots_chebyu, roots_legendre


def root(z):
    return np.sqrt(z-1+0j)*np.sqrt(z+1+0j)


def constants():
    # For exterior arrays use m=e^12 and 1+log(m) <= 1+12 e.
    assert 4*32*(1+12*32)*Q(1, 2**32) < Q(1, 10000)
    assert Q(1+12*33, 1+12*32)/2 < Q(3, 4)
    assert 4*Q(3, 4)**15 < Q(9, 10)**16
    for m in [1, 10, 25, 101, 1000]:
        for i in range(1, m+1):
            # Distances to the endpoints at least i/(4m), (m+1-i)/(4m).
            left = Q(4*i-3, 4*m)
            right = Q(4*i-1, 4*m)
            assert left >= Q(i, 4*m)
            assert 1-right >= Q(m+1-i, 4*m)
            assert 1/(left*(1-right)) <= 16*m*(Q(1, i)+Q(1, m+1-i))
    print("Grid distances, outer-edge budget and low monic bound pass")


def sample():
    # On (1,2) test background and a narrow continuous component.
    u, w = roots_legendre(120)
    # Change variables t=1+r^2 at the inner endpoint.
    r = (u+1)/2
    a = 1+r*r
    reg = w*r*(a-1)*(2-a)/100
    pos = np.concatenate((a, 1.45+0.07*u))
    masses = np.concatenate((reg, 0.01*w))
    exterior = np.concatenate((pos, -pos))
    nu = np.tile(masses, 2)
    coeff = nu/root(exterior).real
    assert abs(coeff.sum()) < 1.e-14
    assert np.dot(nu, 1/((2-abs(exterior))*abs(root(exterior)))) < .25

    def bracket(z):
        return 1+(coeff/(exterior-z)).sum()

    # Two mirror-image measures. On the right use the negative background
    # and the positive bump. On the left reverse both signs.
    base, wt = roots_chebyu(900)
    density = np.array([bracket(x) for x in base])
    assert min(density) >= 1
    rho = wt*density/(2*np.pi)
    sites = np.concatenate((base, -a, pos[len(a):]))
    weights = np.concatenate((rho, masses))
    err = 0.0
    for z in [-2.3+0.42j, -0.1+0.25j, 0.83+0.21j, 1.5+0.15j]:
        raw = z + (weights/(sites-z)).sum() + (weights/(-sites-z)).sum()
        expected = root(z)*bracket(z)
        err = max(err, abs(raw-expected))
        assert (-1/raw).imag > 0
    # Use the real parts of the two exterior transforms independently.
    for x in np.linspace(-0.94, 0.94, 27):
        excess = (coeff/(2*(exterior-x))).sum()
        base_re = -x/2 + (coeff*(exterior-root(exterior).real-x)/(2*(exterior-x))).sum()
        base_im = np.sqrt(1-x*x)*(.5+excess)
        right = base_re+1j*base_im + (masses/(sites[len(base):]-x)).sum()
        left = base_re+1j*base_im + (masses/(-sites[len(base):]-x)).sum()
        assert min(left.imag, right.imag) > 0
        err = max(err, abs(x+left+np.conj(right)))
    print(f"Split transform and conjugate slopes residual {err:.3g}")
    assert err < 1.e-9


def main():
    constants()
    sample()
    print("ALL PASS")


if __name__ == "__main__":
    main()

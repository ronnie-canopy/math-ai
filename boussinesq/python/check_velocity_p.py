"""II.4.3: a sufficient condition for one channel that sees p.

Check rational bounds for the entire large-amplitude cosine ray, the
Badanin--Korotyaev small-coupling coefficient from both sides, and Bloch
currents against independent ODE multipliers. Resolve narrow bands by
minimizing in momentum, not gridding energy. Remove the mean of p only
in the criterion, retaining the energy shift in both spectral solvers.
"""

from fractions import Fraction as F

import numpy as np
from lax3 import floquet
from search_velocity_p import certificate, frequencies, inverse, modes, probe


def large_amplitudes():
    # q=1, a=0, p=M cos(2 pi x), M>=64. Use 6 < 2 pi < 6.3.
    k, r = F(58, 100), F(65, 100)
    assert k**2 > F(1, 3) and r**2 * (1 - 2*k/6) > k**2
    # L <= l0 + l1 M. Use sqrt(1+x) <= 1+x/2.
    l0, l1 = k + (F(1, 2) + k/6)*r, r/6
    e0 = k*(1 + (r/6)**2/2) + k*r/6 + k/36
    e0 += (3*k/6 + (3*k**2 + 1)/36 + (k + l0)/216)*r
    e1 = (1 + l1)*r/216
    assert e0 < F(9, 10) and e1 < F(34, 10000)
    assert 2 * (F(175, 10000) * F(63, 10)**2)**2 < 1
    assert F(9, 10) < 64 * F(175 - 34, 10000)
    print("(A) q=1, M>=64: rational affine bounds exact")


def small_coupling():
    P = modes(0, .5, .13j, -.08 + .02j)
    for Q in (modes(0, .4j), modes(0, 2.5 + 1j, .5)):
        h = np.linalg.norm(inverse(P, 1))**2 / 3 - np.linalg.norm(inverse(Q, 2))**2
        for sign in (-1, 1):
            errors = []
            for e in sign * np.array([1e-2, 1e-3, 1e-4, 1e-5]):
                margin = certificate(2*e*P, -e*Q)[0]
                assert h*margin < 0
                errors.append(abs(margin/e**2 + h))
            assert max(np.array(errors[1:])/errors[:-1]) < .11 and errors[-1] < 1e-7
        print(f"(B) h={h:.8g}, squared margin/eps^2 tends to -h for both signs")


def spectral():
    assert certificate(modes(-.5, 1), modes(0, 2))[-1] == 0
    assert certificate(modes(1), modes(0))[0] < 0
    assert abs(probe(modes(1), modes(3))[0] + 1) < 1e-12
    cases = [(modes(1), modes(0, 32), True),
             (modes(0, .3), modes(0, -.9), True),
             (modes(0, .3), modes(0, 0), False),
             (modes(0, .18+.04j, .02j), modes(7, .5-.6j, .3), True)]
    for q, p, simple in cases:
        margin, left, right, _, _ = certificate(q, p)
        centered = p.copy()
        centered[len(p)//2] = 0
        assert margin == certificate(q, centered)[0]
        v, e, k = probe(q, p, 14)
        assert abs(v - probe(q, p, 8)[0]) < 1e-10
        assert (margin > 0) == simple and (v > 0) == simple

        def trig(z):
            return lambda x: (z @ np.exp(1j * frequencies(z) * x)).real

        rho, _ = floquet(e, 0., (trig(q), trig(1j*frequencies(q)*q), trig(p), trig(-frequencies(p)**2*p)))
        err = min(abs(rho - np.exp(1j*k)))
        assert err < 1e-7
        assert sum(abs(abs(rho) - 1) < 1e-7) == (1 if simple else 3)
        assert min(abs(rho[i]-rho[j]) for i in range(3) for j in range(i)) > .01
        print(f"(C) left={left:.7g} right={right:.7g} current={v:.7g} multiplier error={err:.2g}")


def main():
    large_amplitudes()
    small_coupling()
    spectral()
    print("ALL PASS")


if __name__ == "__main__":
    main()

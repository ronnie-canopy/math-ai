"""IV.5.3. Compare both one-sided energy densities with a zero-energy
Wronskian computed directly, for a truncated algebraic tail. The
wave phases themselves differ. The products have the same limit.
"""
import numpy as np
from check_decaying_waves import XS, scaled, wave
from check_moment_delay import slow


def main():
    mid = slice(4, 9)
    end = 50000.
    a = scaled(slow, 0., -end, XS)
    b = scaled(slow, 0., end, XS[::-1])[:, ::-1]
    n = a[2]*b[0].conj()-a[1]*b[1].conj()+a[0]*b[2].conj()
    assert np.ptp(abs(n)) < 1e-6 and abs(n[6]) > .1
    base = ((a[1]*b[0]-a[0]*b[1]).conj()/n[6])[mid]
    target = np.outer(base, base.conj())
    errors = []
    for r in 2.**np.arange(-6, -12, -1):
        slopes = []
        for sign in (1, -1):
            k = sign*r
            alpha = wave((0, k))[1:]
            slopes.append((alpha*np.exp(1j*k*XS))[mid]/r)
        err = max(abs(np.outer(s, s.conj())/3-target).max() for s in slopes)
        phase_error = max(abs(s-np.sqrt(3)*np.exp(-1j*sign*np.pi/3)*base).max()
                          for s, sign in zip(slopes, (1, -1), strict=True))
        print("r, density error, phase error", r, err, phase_error)
        errors.append(max(err, phase_error))
    assert abs(slopes[0]-slopes[1]).max() > .1
    assert errors[-1] < .02 and errors[-1] < errors[0]/10
    print("ALL PASS")


if __name__ == "__main__":
    main()

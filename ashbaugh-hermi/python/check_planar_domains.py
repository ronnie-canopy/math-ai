"""Sample the planar bounds of the spectral powers draft on explicit domains of area pi.

For m in (2, 11/5) and a grid of times it finds the largest shift D with
4 Tr exp(-t H^m) = integral of exp(-t x^m) over x > D, and prints the minimum over the grid.
Theorem 4.5 predicts at least 10/3 for m = 2 and Theorem 4.7 at least 1 for m = 11/5.
Floating point only. This is a test and not part of any proof.
"""
import numpy as np
from scipy.special import gammaincc, gammainccinv, gamma, jn_zeros

CUT = 90.0                      # keep frequencies below CUT, so eigenvalues below CUT^2


def rectangle(ratio):
    a = np.sqrt(np.pi*ratio)
    b = np.pi/a
    i = np.arange(1, int(CUT*a/np.pi)+1)
    j = np.arange(1, int(CUT*b/np.pi)+1)
    lam = (np.pi*i[:, None]/a)**2+(np.pi*j[None, :]/b)**2
    return np.sort(lam[lam < CUT**2])


def disc():
    out = []
    for n in range(int(CUT)):
        z = jn_zeros(n, int(CUT/np.pi)+2)
        z = z[z < CUT]
        out += list(z**2)*(1 if n == 0 else 2)
    return np.sort(out)


def union(spec, n):             # n equal copies, rescaled to total area pi
    lam = n*np.repeat(spec, n)
    return lam[lam < CUT**2]


def smallest_shift(lam, m):
    best = (np.inf, 0)
    for s in np.geomspace(1.5, CUT**2/9, 500):     # x = s is the inflection scale
        t = (m-1)/m/s**m
        trace = 4*np.exp(-t*lam**m).sum()
        full = gamma(1+1/m)*t**(-1/m)              # integral from zero
        assert trace < full, "fails already without a shift"
        shift = (gammainccinv(1/m, trace/full)/t)**(1/m)
        best = min(best, (shift, s))
    return best


if __name__ == "__main__":
    d = disc()
    domains = {"disc": d, "square": rectangle(1), "rectangle 2": rectangle(2), "rectangle 9": rectangle(9),
               "rectangle 40": rectangle(40), "two discs": union(d, 2), "three discs": union(d, 3),
               "seven squares": union(rectangle(1), 7)}
    for m, target in ((2, 10/3), (2.2, 1)):
        for name, lam in domains.items():
            shift, s = smallest_shift(lam, m)
            print(f"m={m}  {name:14s} smallest shift {shift:8.4f} at s={s:9.2f}   theorem {target:.4f}")
            assert shift > target
    print("PASS")

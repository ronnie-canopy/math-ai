"""Colliding normalized solitons, interval mass and a dyadic energy sampling.

Use a high precision Gram solve as an independent check of both recentered
profiles. A double precision Gram inverse loses the collision when the
energy gap is below the square root of roundoff. Test the Lagrange jet
bound with the actual eigenfunctions. Exact integer tests of the binary
separation include both possible dyadic tails. Finite occupation sums
illustrate periodic approximation, not the infinite-volume limits.
"""

from itertools import product

import mpmath as mp
import numpy as np
from check_soliton_density import gram, model
from scipy.special import softmax


def two(gap):
    """Return the two masses and normalized jets using the original Gram system."""
    k = [mp.expj(2*mp.pi/3)*e**(mp.mpf(1)/3) for e in [1, 1+gap]]
    v = [z.imag for z in k]
    r = abs((k[0]-k[1])/(k[0]-k[1].conjugate()))**2
    c = [2*v[0]/r, 2*v[1]*mp.exp(6*v[1])]
    centers = [mp.log(1/r)/(2*v[0]), 3-mp.log(1/r)/(2*v[1])]

    def gram(x):
        e = mp.matrix([mp.expj(z*x) for z in k])
        de = mp.matrix([1j*z*y for z, y in zip(k, e, strict=True)])
        dde = mp.matrix([-z*z*y for z, y in zip(k, e, strict=True)])
        M = mp.matrix(2)
        for i, j in product(range(2), repeat=2):
            M[i, j] = (i == j)/c[i]+1j*e[i]*mp.conj(e[j])/(k[i]-mp.conj(k[j]))
        dM = -e*e.H
        ddM = -de*e.H-e*de.H
        h = mp.lu_solve(M, e)
        dh = mp.lu_solve(M, de-dM*h)
        ddh = mp.lu_solve(M, dde-ddM*h-2*dM*dh)
        masses = [abs(h[i])**2/c[i] for i in range(2)]
        q = 6*sum(v[i]*masses[i] for i in range(2))
        jets = mp.matrix([[y[i]/mp.sqrt(c[i]) for i in range(2)] for y in (h, dh, ddh+q*h/2)])
        return masses, jets

    err = mp.mpf(0)
    local = mp.mpf(0)
    for i, center in enumerate(centers):
        for t in [-2, 0, 2]:
            masses, jets = gram(center+t)
            err = max(err, abs(masses[i]-v[i]/(2*mp.cosh(v[i]*t)**2)))
            # Cancel the positive coordinate of the modified Lagrange form.
            a = [jets[0, j]+jets[2, j] for j in range(2)]
            y = mp.matrix([a[1], -a[0]])
            assert mp.norm(jets*y)**2 <= gap*mp.norm(y)**2*(1+mp.mpf("1e-30"))
    for x in (-1, 0, 1):
        local = max(local, sum(gram(x)[0]))
    print(f"gap {float(gap):.0e}: centres {float(centers[0]):.3f}, {float(centers[1]):.3f}, "
          f"profile error {float(err):.3g}, local mass density {float(local):.3g}")
    assert err < 1e5*r and local < 1e5*r


def codes(n):
    # Least significant input bit becomes first fractional digit.
    j = np.arange(2**n)
    return sum((((j >> i) & 1) ^ (i % 2)) << (n-i-1) for i in range(n))


def dyadic():
    n = 14
    N = 2**n
    word = codes(n)
    assert np.array_equal(np.sort(word), np.arange(N))
    # Each coded value belongs to the CLOSED interval [word,word+1]/N.
    for j in range(1, 257):
        diff = abs(word-np.roll(word, j))
        assert (diff.min()-1)*16*j >= N
    # The raw digit reversal has an actual collision at a dyadic endpoint.
    # Bits for -2 and 1 are 01111... and 10000... in order of reading.
    assert sum(((-2 >> i) & 1) << (n-1-i) for i in range(n))+1 == N//2
    gaps = [2, 11, 97, 521]
    for D in gaps:
        targets = (word[:2*D+1]+.5)/N
        dx = np.delete(abs(targets-targets[D]), D)
        assert sum(-np.log(dx)) <= 32*D*(1+np.log(2))
    print("all 16384 phase cylinders for shifts 1..256 pass")


def finite_cell(word, theta):
    # Relative partition sum at one cell, with the spacing in the theorem.
    ids = np.arange(-3, 4)
    E = 1+(word[(theta+ids) % len(word)]+.5)/len(word)
    k = np.exp(2j*np.pi/3)*np.cbrt(E)
    pair = abs((k[:, None]-k)/(k[:, None]-k.conj()))**2
    np.fill_diagonal(pair, 1)
    cost = np.triu(-np.log(pair), 1)
    states = np.array(list(product((0., 1.), repeat=len(k))))
    delta = states-(ids > 0)
    offsets = ((states @ cost)*(1-states)).sum(axis=1)+delta @ (2*k.imag*160*ids)
    slopes = delta @ (-2*k.imag)
    xs = np.array([-2., -.5, 0., .5, 2., 80., 158., 160.])
    prob = softmax(offsets[None, :]+xs[:, None]*slopes, axis=1)
    masses = (prob*((prob @ slopes)[:, None]-slopes)) @ delta
    assert abs(masses[5]).max() < 1e-30
    return 6*masses @ np.stack([k.imag, k.real*k.imag], axis=1)


def approximants():
    deep = codes(21)
    errors = []
    for n in [6, 10, 14]:
        word = codes(n)
        gap = 0.
        for theta in [7, -216, 830, 64320, 200114]:
            coarse = finite_cell(word, theta)
            assert np.allclose(coarse, finite_cell(word, theta+2**n), atol=1e-12, rtol=0)
            gap = max(gap, abs(coarse-finite_cell(deep, theta)).max())
        errors.append(gap)
    assert errors[0] > errors[1] > errors[2] and errors[-1] < .001
    print("finite-cell differences at depths 6, 10, 14:", [float(y) for y in errors])


def spectral_packets():
    """Compare the full Gram matrix of three packets to the transform in energy."""
    k, c, _ = model([-1, 0, 1], .23, 4.)
    x = np.arange(-12, 12, .025)
    a = np.arange(-30, 30, .05)
    packets = np.column_stack([np.exp(-.55*(x-b)**2+1j*v*x)
                               for b, v in [(-2., .6), (.1, -.25), (2.5, .8)]])
    states = [gram(k, c, y) for y in x]
    atoms = np.array([s[0] for s in states])
    residues = np.array([s[3] for s in states])
    wave = np.exp(1j*np.outer(x, a))*(1-1j*residues @ (1/(a[None, :]-k.conj()[:, None])))
    # Multiply each real wave by a k-dependent phase as in the limit proof.
    wave *= (a-k[-1].conjugate())/(a-k[-1])
    continuous = .025*wave.conj().T @ packets
    discrete = .025*atoms.conj().T @ packets
    check = .05/(2*np.pi)*continuous.conj().T @ continuous + discrete.conj().T @ discrete
    error = np.max(abs(check-.025*packets.conj().T @ packets))
    print(f"three-packet Parseval error {error:.3g}")
    assert error < 1.e-8


def main():
    with mp.workdps(100):
        for a in (3, 8, 16):
            two(mp.mpf(10)**(-a))
    dyadic()
    approximants()
    spectral_packets()
    print("ALL PASS")


if __name__ == "__main__":
    main()

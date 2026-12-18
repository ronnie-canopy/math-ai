"""Theorem III.4.12. Compare physical-time propagation with the flux velocity.

Use wave packets around the three roots of the free quintic at E=2.5,
including both directions, and repeat with a cosine potential. Build the
velocity from the jet form, independently of the band derivative. Compare
Q U(t) f / t with U(t) V f, also for a bounded function of Q/t. Work on a
large periodic box and check for wraparound and Fourier truncation. The
free Schroedinger case checks the normalization against 2k. An independent
free test compares the Laplace transform with the shifted Fourier overlap.
All bounds below are numerical checks in double precision, not rate claims.
"""

import numpy as np
from check_ergodic_odd import Bmat

LENGTH = 16384
ROOTS = np.roots([-1, 0, 5, 0, -4, -2.5])
CENTERS = np.sort(ROOTS[abs(ROOTS.imag) < 1e-10].real)


def packet(k):
    return sum((1+0.2j*j)*np.exp(-0.5*((k-c)/0.037)**2) for j, c in enumerate(CENTERS))


def symbol(k):
    return -k**5 + 5*k**3 - 4*k


def band(k, amplitude, modes):
    def coeffs(x):
        return [amplitude*np.cos(2*np.pi*x), 4j, 0j, 5j, 0j, 1j], {}

    momenta = k[:, None] + 2*np.pi*np.arange(-modes, modes+1)
    diag = symbol(momenta)
    matrices = diag[:, :, None]*np.eye(diag.shape[1])
    edge = np.diag(np.full(2*modes, amplitude/2), 1)
    energies, vectors = np.linalg.eigh(matrices + edge + edge.T)
    # Follow the band near the central Fourier mode on the packet support.
    vec = vectors[:, :, modes].copy()
    vec *= np.sign(vec[:, modes, None])
    assert np.min(vec[:, modes]) > 0.95
    jets = np.stack([np.sum(vec*(1j*momenta)**r, axis=1) for r in range(5)])
    flux = np.sum(jets.conj()*(Bmat(coeffs, 0) @ jets), axis=0)
    derivative = np.sum(vec**2*(-5*momenta**4+15*momenta**2-4), axis=1)
    assert np.max(abs(flux+derivative)) < 1e-7
    return energies[:, modes], vec, -flux.real


def propagate(amplitude):
    indices = np.arange(-LENGTH//2, LENGTH//2)
    grid = 2*np.pi*indices/LENGTH
    keep = abs(packet(grid)) > 1e-14
    k = grid[keep]
    modes = 3
    if amplitude is None:
        energy, vec, speed = k**2, np.ones((len(k), 1)), 2*k
        modes = 0
    else:
        energy, vec, speed = band(k, amplitude, modes)
        e2, _, v2 = band(k, amplitude, modes+1)
        assert np.max(abs(e2-energy)) < 2e-8 and np.max(abs(v2-speed)) < 2e-7
        assert set(np.sign(speed)) == {-1, 1}
    size = (2*modes+1)*LENGTH
    x = np.fft.fftfreq(size)*LENGTH
    bins = (indices[keep, None]+LENGTH*np.arange(-modes, modes+1)) % size
    initial = packet(k)/np.linalg.norm(packet(k))

    def evolve(time, weight):
        data = np.zeros(size, dtype=complex)
        data[bins] = (initial*weight*np.exp(-1j*time*energy))[:, None]*vec
        return np.fft.ifft(data, norm="ortho")

    pos = np.sqrt(np.sum(abs(x*evolve(0, 1))**2))
    for sign in [-1, 1]:
        errors, bounded = [], []
        for time in sign*np.array([16, 32, 64, 128]):
            u = evolve(time, 1)
            assert np.sum(abs(u[abs(x) > 0.48*LENGTH])**2) < 1e-11
            errors.append(float(np.sqrt(np.sum(abs(x/time*u-evolve(time, speed))**2))))
            delta = np.exp(0.1j*x/time)*u-evolve(time, np.exp(0.1j*speed))
            bounded.append(float(np.sqrt(np.sum(abs(delta)**2))))
        print(f"amplitude={amplitude}, sign={sign}, position errors", errors, "bounded", bounded)
        assert max(abs(np.array(errors)*[16, 32, 64, 128]-pos)) < 1e-4
        assert bounded[-1] < 0.016 and bounded[-1] < 0.14*bounded[0]


def laplace():
    # For phi(x)=exp(i*q*x), the momentum shift is q/T. Integrate in
    # scaled time analytically. Normalizing by 2a gives total weight one.
    k = np.linspace(-3, 3, 18001)
    f = packet(k)
    v = -5*k**4+15*k**2-4
    q = 0.17
    for a in [0.3, 1, 3]:
        target = np.sum(abs(f)**2*2*a/(2*a-1j*q*v))/np.sum(abs(f)**2)
        errors = []
        for T in [12, 24, 48, 96]:
            shift = q/T
            diff = T*(symbol(k)-symbol(k-shift))
            actual = np.sum(f.conj()*packet(k-shift)*2*a/(2*a-1j*diff))/np.sum(abs(f)**2)
            errors.append(float(abs(actual-target)))
        print(f"Laplace a={a}, errors", errors)
        assert errors[-1] < 0.001 and errors[-1] < 0.02*errors[0]


def main():
    laplace()
    for amplitude in [None, 0, 4]:
        propagate(amplitude)
    print("ALL PASS")


if __name__ == "__main__":
    main()

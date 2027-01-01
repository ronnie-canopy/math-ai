"""Controls for notes/discrete-transport.md. Unit hopping on the full line.

Check both signed barriers, periodic dispersion and Weyl algebra exactly.
Check the right-tail Riccati correction on a compact energy range. Compare
central wave packets in a box with two independent travel predictions.
The finite times are diagnostic only. No wrapping or periodic edges.
"""

import numpy as np
import sympy as sp
from scipy.linalg import eigh_tridiagonal


def algebra():
    s = sp.sqrt(5)
    for sign in [-1, 1]:
        ratio = (s - sign) / 2
        assert sp.simplify(sign + 2 * ratio - s) == 0
        assert sp.simplify(-sign + 2 / ratio - s) == 0
        assert sign / 2 + ratio + 1 < s
        assert sp.Rational(21, 10) < s
    z, m, k = sp.symbols("z m k")
    fixed = m + 1/(z + 1 - 1/(z - 1 + m))
    poly = sp.together(fixed).as_numer_denom()[0]
    assert sp.simplify(sp.discriminant(poly, m) - (z**2-1)*(z**2-5)) == 0
    band = sp.sqrt(3 + 2*sp.cos(k))
    assert sp.trigsimp(4 * band.diff(k)**2 - (4-(band**2-3)**2)/band**2) == 0
    print("Both barriers, period-two discriminant and group speed exact")


def potential(n):
    return 0.1 * np.cos(6.5 * (np.log(np.log(n + np.e)) - np.log(np.log(76 + np.e))))


def riccati():
    energy = np.linspace(-1.8, 1.8, 113)
    for n in [64, 256, 1024, 4096, 16384]:
        disc = energy[None, :] - potential(n + np.arange(3)[:, None])
        p = (-disc + 1j*np.sqrt(4-disc*disc))/2
        r = p[:-1] + p[:-1]**2 * np.diff(p, axis=0)/(1-p[:-1]**2)
        actual = -1/(disc[0]+r[1])
        residual = np.max(abs(actual-r[0]) / np.sqrt(actual.imag*r[0].imag))
        assert r.imag.min() > 0.25
        assert residual*n*n < 12
        print(f"n={n:5d}  normalized Riccati residual={residual:.2e}")


def diagonal(n, constant=None):
    b = np.empty(len(n))
    b[n < 0] = np.where(n[n < 0] % 2 == 0, 1, -1)
    b[n == 0] = 0.5
    right = potential(n[n > 0])
    if constant is not None:
        right.fill(constant)
    b[n > 0] = right
    return b


def edges():
    for radius in [1000, 2000]:
        n = np.arange(-radius, radius+1)
        b = diagonal(n)
        assert b[radius-1] == -1 and b[radius] == 0.5
        edge = np.sqrt(5)
        for sign in [-1, 1]:
            h = np.where((n < 0) & (n % 2 == 1), (edge-sign)/2, 1.0)
            image = sign*b*h
            image[1:] += h[:-1]
            image[:-1] += h[1:]
            assert np.max(image-edge*h) < 1.e-14
            assert abs(image[radius] - 1 - edge/2) < 1.e-14
            assert np.max(abs((image-edge*h)[1:radius])) < 1.e-14

        def largest(arr):
            k = len(arr)-1
            return eigh_tridiagonal(arr, np.ones(k), eigvals_only=True, select="i", select_range=(k, k))[0]
        lower, upper = -largest(-b), largest(b)
        assert -edge < lower < upper < edge
        wrong = b.copy()
        wrong[n < 0] *= -1
        old = largest(wrong)
        assert old > edge+0.01
        print(f"size={len(n)}  endpoints=[{lower:.9f}, {upper:.9f}]  wrong join={old:.8f}")


def sample(extra, constant=None):
    # The energy filter lies in the gap of the alternating lead.
    n = np.arange(-128-extra, 2881+extra)
    b = diagonal(n, constant)
    right = b[n > 0]
    energy, basis = eigh_tridiagonal(b, np.ones(len(b)-1), select="v", select_range=(0.4, 0.99))
    state = np.exp(-((energy-0.79)/0.045)**2) * basis[n == 0][0]
    state /= np.linalg.norm(state)
    # Phase-dependent travel time, integrated over sites at each energy.
    times = np.cumsum(1/np.sqrt(4-(energy[None, :]-right[:, None])**2), axis=0)
    obs = []
    for t in ([96, 264, 640, 1280] if constant is None else [1280]):
        amps = np.exp(-1j*t*energy)*state
        psi = basis @ amps
        assert abs(np.vdot(psi, psi)-1) < 2.e-12
        assert np.linalg.norm(psi[(n > 2800) | (n < -100)]) < 1.e-7
        x = n * psi / t
        obs.append(np.vdot(psi, x).real)
        vel = np.array([np.interp(t, col, n[n > 0]) for col in times.T]) / t
        guess = np.sqrt(4-(energy-potential(t))**2)
        residual = np.linalg.norm(x - basis @ (vel * amps))
        assert abs(obs[-1] - np.dot(vel, state**2)) < 5/t
        if constant is not None:
            exact = np.dot(np.sqrt(4-(energy-constant)**2), state**2)
            assert abs(exact - np.dot(vel, state**2)) < 1.e-12
            print(f'Constant right tail {constant:g}  speed={obs[-1]:.7f}  prediction={exact:.7f}')
        elif extra == 0:
            print(f"T={t:4d}  <X>/T={obs[-1]:.8f}  integrated={np.dot(vel, state**2):.8f}  "
                  f"instantaneous={np.dot(guess, state**2):.8f}  vector residual={residual:.5g}")
        assert residual*t < 50
    if constant is None:
        assert obs[0] > obs[-1]
    return np.array(obs)


def main():
    algebra()
    riccati()
    edges()
    slow = sample(0)
    assert sample(0, -0.1)[0] < slow[-1] < slow[0] < sample(0, 0.1)[0]
    change = max(abs(slow-sample(256)))
    print(f"Change on enlarging both ends by 256 sites = {change:.2e}")
    assert change < 1.e-8
    print("ALL PASS")


if __name__ == "__main__":
    main()

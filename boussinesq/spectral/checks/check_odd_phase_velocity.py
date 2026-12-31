"""VII.5.10. Test sign selection and the moving-phase amplitude equation.

At E=1 for free odd powers compare decaying roots with group velocities.
For the weighted cubic of VII.5.8 integrate the complex-energy jet equation
directly. At E=0 adjacent modes resonate with one Fourier harmonic, so
discarding off-diagonal spatial means gives a wrong propagator. Finite
scale tolerances test averaging, not reducibility or convergence in time.
"""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm


def free():
    for n in (3, 5, 7):
        sign = (-1) ** ((n + 1) // 2)
        for sigma in (-1, 1):
            eps = 1e-5
            roots = sign * (1 + 1j * sigma * eps) ** (1 / n) * np.exp(
                2j * np.pi * np.arange(n) / n
            )
            assert abs(roots[0].imag / eps - sigma * sign / n) < 1e-10
            for h in (-1, 1):
                assert sum(h * roots.imag > 0) == n // 2 + int(h * sigma * sign > 0)


def cubic(eps, phase, h):
    # (D^3-D)y = i eps w y, D=-i d/dx. Compare in the real-energy frame.
    k = np.arange(-1, 2)
    frame = (1j * k[None, :]) ** np.arange(3)[:, None]
    flux = np.diag(1 - 3 * k**2)
    mean = np.eye(3) + np.diag([0.1, 0.1], 1) + np.diag([0.1, 0.1], -1)
    target = expm(h * np.linalg.solve(flux, mean))
    assert np.linalg.norm(target - expm(h * np.linalg.inv(flux))) > 0.06

    def ode(x, u):
        jet = u.reshape(3, 3)
        w = 1 + 0.2 * np.cos(x) + 0.15 * np.cos(np.sqrt(2) * x + phase)
        return np.vstack((jet[1:], eps * w * jet[0] - jet[1])).ravel()

    end = h / eps
    result = solve_ivp(ode, (0, end), frame.ravel(), method="DOP853",
                       rtol=2e-11, atol=1e-12)
    assert result.success
    actual = np.linalg.solve(frame * np.exp(1j * k * end), result.y[:, -1].reshape(3, 3))
    return np.linalg.norm(actual - target)


def main():
    free()
    for length in (32, 128, 512):
        worst = max(cubic(1 / length, p + length**-0.5, h)
                    for p in (0, 2) for h in (-1, 1))
        print(length, worst)
        assert worst < 6 / length
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""Section 8. Check the two Poisson bounds for the diagonal Herglotz function.

Use the free continuum operator, then a reflectionless scalar model
G(z) = i sqrt(z)/(z+c) with a pole off the positive axis. Integrate in
r = sqrt(lambda) to remove the endpoint singularity. Omitting the pole
from Im G would turn the strict upper bound into a spurious equality.
The independent periodic ODE comparison is in check_continuum_velocity.py.
"""

from cmath import sqrt
from math import atan, pi

from scipy.integrate import quad


def integrand(r: float, c: float, z: complex) -> float:
    return 2 * r**2 / (r**2 + c) * z.imag / (pi * abs(r**2 - z) ** 2)


def main() -> None:
    error = 0.0
    for c in (0, 0.25, 2):
        for e in (-0.6, 0, 0.1, 1, 3):
            for delta in (0.05, 0.3, 1):
                z = complex(e, delta)
                mass = 0.5 + atan(e / delta) / pi
                total = (1j * sqrt(z) / (z + c)).imag
                atom = c**0.5 * delta / abs(z + c) ** 2

                ac, _ = quad(integrand, 0, float("inf"), args=(c, z), epsabs=1e-12, epsrel=1e-12)
                error = max(error, abs(ac + atom - total))
                assert mass**2 * total <= ac + 1e-11 and ac <= total + 1e-11
                if c:
                    assert ac < total
                else:
                    # Our model at c=0 has twice the free Green function.
                    assert abs(ac / 2 - (0.5j / sqrt(z)).imag) < 1e-11
    assert error < 1e-11
    print(f"45 cases, max error including atom {error:.2g}")
    print("ALL PASS")


if __name__ == "__main__":
    main()

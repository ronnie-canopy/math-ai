"""Numbers for notes/fermion-entropy.md: kinetic energy of fermions against the entropy of their density."""
import numpy as np
from scipy.special import gammaln

if not __debug__:
    raise SystemExit("Assertions required")


def constants():
    out = ["  d   entropy bound   Lieb-Thirring 1.456   semiclassical   one particle   semiclassical + pi e d/6"]
    for d in (1, 2, 3, 4, 5, 6, 7, 10, 30):
        entropic = 2 * np.pi * d / np.e
        cl = d / (d + 2) * 4 * np.pi * np.exp(2 / d * gammaln(1 + d / 2))
        one = np.pi * np.e * d / 2
        shifted = cl + np.pi * np.e * d / 6
        assert (shifted > one) == (d <= 6)
        assert (entropic > cl * 1.456**(-2 / d)) == (d <= 2)
        assert entropic < cl < one
        out.append(f"{d:3} {entropic:14.4f} {cl * 1.456**(-2 / d):18.4f} {cl:18.4f} {one:14.4f} {shifted:20.4f}")
    return "\n".join(out)


def line():
    """Lowest N modes on the line, oscillator and Dirichlet interval.
    Value of (K/N) exp(2 (H - log N)) with H the entropy of rho/N."""
    out = []
    for N in (1, 2, 5, 20, 80):
        top = np.sqrt(2 * N + 1) + 8
        x, h = np.linspace(-top, top, 40001, retstep=True)
        psi = [np.exp(-x**2 / 2) / np.pi**0.25]
        psi.append(np.sqrt(2) * x * psi[0])
        for n in range(1, N):
            psi.append(np.sqrt(2 / (n + 1)) * x * psi[n] - np.sqrt(n / (n + 1)) * psi[n - 1])
        rho = sum(f**2 for f in psi[:N]) / N
        ent = -np.where(rho > 1e-290, rho * np.log(np.maximum(rho, 1e-300)), 0).sum() * h
        trap = N / 2 * np.exp(2 * ent) / N**2
        y = (np.arange(100000) + 0.5) / 100000
        rho = 2 * sum(np.sin(k * np.pi * y)**2 for k in range(1, N + 1)) / N
        ent = -(rho * np.log(rho)).mean()
        box = np.pi**2 * (N + 1) * (2 * N + 1) / 6 * np.exp(2 * ent) / N**2
        floor = 2 * np.pi / np.e + np.pi * np.e / 6 / N**2
        assert min(trap, box) > max(floor, np.pi**2 / 3)
        out.append(f"  N {N:3}: oscillator {trap:.4f}, interval {box:.4f}, proved {floor:.4f}, semiclassical {np.pi**2 / 3:.4f}")
    return "\n".join(out)


if __name__ == "__main__":
    print("coefficients of (N exp(-H))^(2/d) in K/N, the last two for N = 1")
    print(constants())
    print("dimension one")
    print(line())
    print("PASS")

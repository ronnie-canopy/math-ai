"""The spectral resolution of H = i L_3 at all energies for periodic coefficients with no commuting operator.

Paper 2, Proposition 5.11 (first stated as a remark after Proposition 5.6): for coefficients of period one the proof
of Proposition 5.6 works with the monodromy matrix in place of the matrix of the commuting operator.
At a real lam that is not a zero of the discriminant of the monodromy matrix,
let psi_k be the Floquet solutions whose multipliers have modulus one (one of them on the
spectrum of multiplicity one, three on the spectrum of multiplicity three). Then

    (G_H(x, x', lam + i0) - conj(G_H(x', x, lam + i0))) / (2 pi i) = sum_k psi_k(x) conj(psi_k(x')) / (2 pi |B(psi_k,
    psi_k)|),

and <f, E(Delta) f> = (1 / 2 pi) int_Delta sum_k |f_hat_k(lam)|^2 / |B(psi_k, psi_k)| dlam,
f_hat_k = int conj(psi_k) f dx.

The potential is that of check_xi_mult3.py: q_1 = 40 cos 2 pi x + 10 sin 4 pi x, p = 10 sin 2 pi x + 1/2. It has no
curve, and its spectrum of multiplicity three is an interval around 0. All tests are at |lam| <= 40, far below the
range of Theorem 4.5 (there M^3 is about 390, and C >= 0.385).

 A. The set where three multipliers have modulus one; everywhere else exactly one has.
 B. The matrix of B in the basis of Floquet solutions: diagonal on the spectrum of multiplicity three, with one
    positive and two negative entries; B(phi, phi) < 0 for the one bounded solution elsewhere.
 C. The left side above at lam + i eps, from Lemma 2.3 alone, against the right side.
 D. Independent of the formulas of the paper: H on a circle of many periods is a Hermitian matrix; the sum of
    w(E_j) |<v_j, f>|^2 over its eigenvalues against the integral of w times the density, for Gaussian windows w
    inside the spectrum of multiplicity three and on both sides of it.

Run from inside python: python check_periodic_resolution.py
"""

import time

import numpy as np
from check_boundary_xi import TWO_PI, Potential, lagrange_form, rhs
from check_center import box_matrix, kernel, monodromy, propagate, test_function
from parallel import pmap
from scipy.integrate import solve_ivp

UNIT_TOL: float = 1e-7


def potential() -> Potential:
    return (lambda x: 40 * np.cos(TWO_PI * x) + 10 * np.sin(2 * TWO_PI * x),
            lambda x: -40 * TWO_PI * np.sin(TWO_PI * x) + 20 * TWO_PI * np.cos(2 * TWO_PI * x),
            lambda x: 10 * np.sin(TWO_PI * x) + 0.5,
            lambda x: -10 * TWO_PI**2 * np.sin(TWO_PI * x))


def bounded_floquet(lam: float, x0: float, pot: Potential) -> list[tuple[complex, np.ndarray, float]]:
    """(multiplier, jet at x0, B(psi, psi)) for every Floquet solution whose multiplier has modulus one."""
    ev, er = monodromy(lam=lam, x0=x0, pot=pot)
    found = []
    for j in range(3):
        if abs(abs(ev[j]) - 1) < UNIT_TOL:
            b = lagrange_form(u=er[:, j], v=er[:, j], x0=x0, pot=pot)
            assert abs(b.imag) < 1e-8 * abs(b), b
            found.append((complex(ev[j]), er[:, j], float(b.real)))
    return found


def _count(lam: float) -> int:
    return len(bounded_floquet(lam=lam, x0=0.0, pot=potential()))


def _density(lam: float) -> float:
    return density(lam=lam, pot=potential())


def part_a(pot: Potential) -> tuple[float, float]:
    print("== A: the number of multipliers of modulus one, for lam from -40 to 40")
    lams = np.round(np.arange(-40.0, 40.01, 0.05), 10)
    count = pmap(_count, [float(v) for v in lams])
    assert set(count.tolist()) <= {1, 3}, set(count.tolist())
    three = lams[count == 3]
    low, high = float(three.min()), float(three.max())
    # one interval: no point of multiplicity one between its ends
    assert np.all(count[(lams >= low) & (lams <= high)] == 3)
    print(f"   three on [{low:.2f}, {high:.2f}] ({three.size} grid points, step 0.05), one at the other {np.sum(count == 1)} points")
    return low, high


def part_b(pot: Potential, low: float, high: float) -> None:
    print("\n== B: the matrix of the Lagrange form in the basis of Floquet solutions")
    x0 = 0.3
    for lam in np.linspace(low + 0.3, high - 0.3, 7):
        er = monodromy(lam=float(lam), x0=x0, pot=pot)[1]
        gram = np.array([[lagrange_form(u=er[:, j], v=er[:, i], x0=x0, pot=pot) for j in range(3)] for i in range(3)])
        diag = np.real(np.diag(gram))
        off = float(np.max(np.abs(gram - np.diag(np.diag(gram))))) / float(np.min(np.abs(diag)))
        signs = sorted(np.sign(diag).astype(int).tolist())
        print(f"   lam = {lam:+7.3f} (three):  off-diagonal / smallest diagonal entry = {off:.1e},  signs of B(psi_k, psi_k): {signs}")
        assert off < 1e-6 and signs == [-1, -1, 1]
    for lam in (low - 12.0, low - 3.0, high + 3.0, high + 12.0, 38.0, -38.0):
        sols = bounded_floquet(lam=float(lam), x0=x0, pot=pot)
        assert len(sols) == 1
        print(f"   lam = {lam:+7.3f} (one):    B(phi, phi) / |phi(x0)|^2 = {sols[0][2] / abs(sols[0][1][0]) ** 2:+.4f}")
        assert sols[0][2] < 0


def part_c(pot: Potential, low: float, high: float) -> None:
    print("\n== C: (G(x, x') - conj(G(x', x))) / i at lam + i eps, from Lemma 2.3, against sum_k psi_k(x) conj(psi_k(x')) / |B_k|")
    eps = 1e-6
    middle = (low + high) / 2
    worst = 0.0
    for lam, x, xp in ((middle, 0.1, 0.8), (middle + 1.1, 0.8, 0.1), (middle - 1.3, -0.2, 0.35), (low + 0.4, 0.5, 0.5),
                       (high - 0.4, 0.9, 0.25), (low - 5.0, 0.1, 0.8), (high + 5.0, 0.6, 0.2), (30.0, 0.5, 0.5)):
        k_eps = (kernel(lam=lam + 1j * eps, x=x, xp=xp, pot=pot)
                 - np.conj(kernel(lam=lam + 1j * eps, x=xp, xp=x, pot=pot))) / 1j
        total = 0j
        sols = bounded_floquet(lam=lam, x0=xp, pot=pot)
        for _, jet, b in sols:
            total += propagate(w=jet, lam=lam, start=xp, end=x, pot=pot)[0] * np.conj(jet[0]) / abs(b)
        err = abs(k_eps - total) / abs(total)
        worst = max(worst, err)
        print(f"   lam = {lam:+7.3f} ({len(sols)}), x = {x:5.2f}, x' = {xp:5.2f}:  {k_eps:.8f}  against  {total:.8f}   relative difference {err:.1e}")
    assert worst < 1e-4, worst


def density(lam: float, pot: Potential) -> float:
    """sum_k |int conj(psi_k) f dx|^2 / |B(psi_k, psi_k)| over the Floquet solutions with multiplier of modulus one."""
    x0 = 0.0
    grid = np.linspace(x0, x0 + 1.0, 1025)
    weights = np.full(grid.size, 2.0)
    weights[1::2] = 4.0
    weights[0] = weights[-1] = 1.0
    weights *= (grid[1] - grid[0]) / 3  # Simpson
    total = 0.0
    for rho, jet, b in bounded_floquet(lam=lam, x0=x0, pot=pot):
        s = solve_ivp(rhs, (x0, x0 + 1.0), jet, args=(-1j * lam, pot), rtol=1e-12, atol=1e-14, method="DOP853",
                      t_eval=grid)
        f_hat = 0j
        for n in range(-4, 4):  # the test function is below 1e-30 outside [-4, 4]
            f_hat += np.conj(rho**n) * np.sum(weights * np.conj(s.y[0]) * test_function(grid + n))
        total += abs(f_hat) ** 2 / abs(b)
    return total


def part_d(pot: Potential, low: float, high: float, length: int, n_max: int) -> None:
    print(f"\n== D: eigenfunction expansion against H on a circle of {length} periods, {2 * n_max + 1} Fourier modes")
    t0 = time.time()
    k, h = box_matrix(pot=pot, length=length, n_max=n_max)
    energies, vectors = np.linalg.eigh(h)
    grid = np.linspace(-length / 2, length / 2, 16 * n_max, endpoint=False)
    f_coeff = np.exp(-1j * np.outer(k, grid)) @ test_function(grid) * (grid[1] - grid[0]) / np.sqrt(length)
    weight = np.abs(vectors.conj().T @ f_coeff) ** 2
    print(f"   |f|^2 = {float(np.sum(np.abs(f_coeff) ** 2)):.9f}; the modes at the cutoff carry"
          f" {abs(f_coeff[0]) ** 2 + abs(f_coeff[-1]) ** 2:.1e} of it   ({time.time() - t0:.0f} s)")
    middle = (low + high) / 2
    reach = 6.5  # widths: the window is exp(-21) at the ends of the integral
    inside = (min(middle - low, high - middle) - 0.05) / reach
    windows = (("three", middle, inside), ("one", high + 14.0, 2.0), ("one", low - 14.0, 2.0))
    worst = 0.0
    for name, center, width in windows:
        box = float(np.sum(np.exp(-((energies - center) ** 2) / (2 * width**2)) * weight))
        lams = np.linspace(center - reach * width, center + reach * width, 521)
        if name == "three":
            assert lams[0] > low and lams[-1] < high
        else:
            assert lams[0] > high + 0.5 or lams[-1] < low - 0.5
        dens = pmap(_density, [float(v) for v in lams]) / (2 * np.pi)
        integrand = np.exp(-((lams - center) ** 2) / (2 * width**2)) * dens
        step = lams[1] - lams[0]
        line = float(step / 3 * (integrand[0] + integrand[-1] + 4 * np.sum(integrand[1:-1:2])
                                 + 2 * np.sum(integrand[2:-1:2])))
        err = abs(box - line) / line
        worst = max(worst, err)
        print(f"   multiplicity {name:5s}: window at {center:+7.3f}, width {width:.3f}:  matrix {box:.10f}   formula {line:.10f}"
              f"   relative difference {err:.1e}   ({time.time() - t0:.0f} s)")
    assert worst < 1e-5, worst


def main() -> None:
    pot = potential()
    low, high = part_a(pot=pot)
    part_b(pot=pot, low=low, high=high)
    part_c(pot=pot, low=low, high=high)
    part_d(pot=pot, low=low, high=high, length=240, n_max=1375)
    print("\nALL PASS")


if __name__ == "__main__":
    main()

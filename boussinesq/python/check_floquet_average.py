"""The average over a period of the diagonal Green's function, and the Floquet exponent.

Paper 2, Proposition 5.7. q_1, p real, smooth, of period 1. For Im lam > 0 let rho_-(lam) be the multiplier of the
Weyl solution psi_- (the one outside the unit circle) and w = log rho_-. Then
 (i)   int_0^1 G_H(x, x, lam) dx = -w'(lam);
 (ii)  the average nu of the spectral measures of G_H(x, x, .) satisfies nu((l1, l2)) = -(1/pi) Im [w(l2 + i0) - w(l1 +
 i0)];
 (iii) gamma = Re w(lam + i0) is 0 where the three multipliers have modulus one, and > 0 where only one has;
 (iv)  w = zeta - sum_{k >= 4} <a_k> zeta^(3 - k) / (k - 3), zeta = zeta_+ = cube root of -i lam:
       w = zeta - <q_1>/(3 zeta) - i <p>/(3 zeta^2) - (i/9) <q_1 p> zeta^-4
           + (<q_1^3>/81 + <p^2>/9 - <q_1'^2>/108) zeta^-5 + O(zeta^-6)   (a_6 = 0; a_8 from d_6 of Lemma 6.1).

Tests, for two potentials with no curve (that of check_mult3.py, which has spectrum of multiplicity three, and one
with <q_1 p> != 0 and <q_1> small):
 A. (i) at complex lam, with the derivative from a central difference;
 B. (ii) against H on a circle of 400 periods (Fourier basis): sum_j win(E_j) / 400 against
    int win dnu = (1/pi) int win'(lam) Im w(lam + i eps) dlam, the branch of Im w followed continuously;
 C. (iii) at real lam + 1e-9 i;
 D. (iv) on the rays arg lam = 0, pi/2, pi, |lam| up to 3e4: the remainder through zeta^-5, times |zeta|^5,
    tends to zero and times |zeta|^6 stays bounded.
"""

import numpy as np
from check_boundary_xi import TWO_PI, Potential, green_monodromy, zeta_plus
from check_center import box_matrix, monodromy
from parallel import pmap


def potential_a() -> Potential:  # check_mult3.py
    return (lambda x: 12 + 2 * np.cos(TWO_PI * x) + np.sin(2 * TWO_PI * x),
            lambda x: -2 * TWO_PI * np.sin(TWO_PI * x) + 2 * TWO_PI * np.cos(2 * TWO_PI * x),
            lambda x: 1.5 * np.sin(TWO_PI * x) + 0.5 * np.cos(2 * TWO_PI * x) + 0.3,
            lambda x: -1.5 * TWO_PI**2 * np.sin(TWO_PI * x) - 2 * TWO_PI**2 * np.cos(2 * TWO_PI * x))


def potential_b() -> Potential:
    return (lambda x: 0.5 + 3 * np.cos(TWO_PI * x) + np.sin(2 * TWO_PI * x),
            lambda x: -3 * TWO_PI * np.sin(TWO_PI * x) + 2 * TWO_PI * np.cos(2 * TWO_PI * x),
            lambda x: 0.5 + 2 * np.cos(TWO_PI * x) + 0.7 * np.sin(2 * TWO_PI * x),
            lambda x: -2 * TWO_PI**2 * np.cos(TWO_PI * x) - 2.8 * TWO_PI**2 * np.sin(2 * TWO_PI * x))


def average(f, n: int = 256) -> float:
    xs = np.arange(n) / n
    return float(np.mean([f(x) for x in xs]))


def log_rho(lam: complex, pot: Potential) -> complex:
    ev, _ = monodromy(lam=lam, x0=0.0, pot=pot)  # sorted by decreasing modulus
    return complex(np.log(ev[0]))


def part_a(pot: Potential) -> None:
    worst = 0.0
    for lam in (0.5 + 0.3j, -3 + 1j, 12 + 0.5j, 2 + 1e-3j, -40 + 2j):
        avg = np.mean([green_monodromy(lam=lam, x0=x, pot=pot) for x in np.arange(48) / 48])
        h = 1e-4
        der = (log_rho(lam + h, pot) - log_rho(lam - h, pot)) / (2 * h)
        worst = max(worst, abs(avg + der) / abs(avg))
    print(f"   A. int_0^1 G_H(x, x, lam) dx = -w'(lam) at 5 complex lam: relative difference {worst:.1e}")
    assert worst < 1e-7


def window(lam: np.ndarray, center: float, half: float) -> np.ndarray:
    t = (lam - center) / half
    out = np.zeros_like(t)
    inside = np.abs(t) < 1
    out[inside] = np.exp(1 - 1 / (1 - t[inside] ** 2))
    return out


def window_prime(lam: np.ndarray, center: float, half: float) -> np.ndarray:
    t = (lam - center) / half
    out = np.zeros_like(t)
    inside = np.abs(t) < 1
    ti = t[inside]
    out[inside] = np.exp(1 - 1 / (1 - ti**2)) * (-2 * ti / (1 - ti**2) ** 2) / half
    return out


def _im_log_rho(args: tuple) -> float:
    lam, maker = args  # maker: potential_a or potential_b (module-level functions pickle by name)
    return log_rho(complex(lam, 1e-7), maker()).imag


def part_b(pot: Potential, windows: list[tuple[float, float]], maker) -> None:
    copies = 400
    _, h = box_matrix(pot=pot, length=copies, n_max=int(18 * copies / (2 * np.pi)))
    energies = np.linalg.eigvalsh(h)
    worst = 0.0
    for center, half in windows:
        box = float(np.sum(window(lam=energies, center=center, half=half))) / copies
        lams = np.linspace(center - half, center + half, 4001)
        args = np.unwrap(pmap(_im_log_rho, [(float(x), maker) for x in lams]))
        integrand = window_prime(lam=lams, center=center, half=half) * args
        line = float(np.trapezoid(integrand, lams)) / np.pi
        err = abs(box - line) / abs(line)
        worst = max(worst, err)
        print(f"      window {center:6.2f} +- {half:4.2f}: circle {box:.10f}   -(1/pi) d Im w {line:.10f}   relative {err:.1e}")
    print(f"   B. density of states from Im w against the eigenvalues on a circle of {copies} periods: {worst:.1e}")
    assert worst < 1e-5


def part_c(pot: Potential) -> None:
    n3 = n1 = 0
    for lam in np.linspace(-30, 30, 61):
        ev, _ = monodromy(lam=complex(lam, 0.0), x0=0.0, pot=pot)
        on = int(np.sum(np.abs(np.abs(ev) - 1) < 1e-6))
        gamma = log_rho(complex(lam, 1e-9), pot).real
        if on == 3:
            n3 += 1
            assert abs(gamma) < 1e-6, (lam, gamma)
        else:
            n1 += 1
            assert on == 1 and gamma > 1e-4 and abs(gamma - np.log(abs(ev[0]))) < 1e-6, (lam, gamma, ev)
    print(f"   C. gamma = Re w(lam + i0): zero at the {n3} points with three multipliers of modulus one, positive at the other {n1}")


def part_d(pot: Potential) -> None:
    q1m = average(pot[0])
    pm = average(pot[2])
    q1pm = average(lambda x: pot[0](x) * pot[2](x))
    # -<a_8>/5 with a_8 = -d_6 + b_2 b_4 + b_3^2/2 + b_2^3/6 (b_k = i^k d_k, d_6 of Lemma 6.1), averaged:
    c5 = average(lambda x: pot[0](x) ** 3 / 81 + pot[2](x) ** 2 / 9 - pot[1](x) ** 2 / 108)
    print(f"   D. <q_1> = {q1m:.4f}, <p> = {pm:.4f}, <q_1 p> = {q1pm:.4f}; -<a_8>/5 = {c5:.4f};"
          " remainder through zeta^-5, times |zeta|^5 and |zeta|^6:")
    for arg in (0.0, np.pi / 2, np.pi):
        row = []
        for r in (1e2, 1e3, 1e4, 3e4):
            lam = r * np.exp(1j * arg) + (1e-12j if arg in (0.0, np.pi) else 0)
            z = zeta_plus(lam)
            series = z - q1m / (3 * z) - 1j * pm / (3 * z**2) - 1j / 9 * q1pm * z**-4 + c5 * z**-5
            rem = log_rho(lam, pot) - series
            rem -= 2j * np.pi * round(rem.imag / (2 * np.pi))
            row.append((abs(rem) * abs(z) ** 5, abs(rem) * abs(z) ** 6))
        print(f"      arg lam = {arg:4.2f}: " + "  ".join(f"({a:.1e}, {b:.2f})" for a, b in row))
        # the remainder is O(zeta^-6): |rem| zeta^5 tends to zero like 1/zeta, |rem| zeta^6 stays bounded
        assert row[-1][0] < 0.25 * row[0][0] and row[-1][1] < 1.5 * row[0][1], row


def main() -> None:
    for name, maker, windows in (
        ("q_1 = 12 + 2 cos 2 pi x + sin 4 pi x,  p = 1.5 sin 2 pi x + 0.5 cos 4 pi x + 0.3", potential_a,
         [(0.0, 3.0), (-15.0, 6.0), (25.0, 10.0)]),
        ("q_1 = 0.5 + 3 cos 2 pi x + sin 4 pi x,  p = 0.5 + 2 cos 2 pi x + 0.7 sin 4 pi x", potential_b,
         [(0.0, 3.0), (-15.0, 6.0), (25.0, 10.0)]),
    ):
        pot = maker()
        print(f"\n== {name}")
        part_a(pot=pot)
        part_b(pot=pot, windows=windows, maker=maker)
        part_c(pot=pot)
        part_d(pot=pot)
    print("\nALL PASS")


if __name__ == "__main__":
    main()

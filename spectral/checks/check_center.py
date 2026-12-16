"""The spectrum of H = i L_3 at high energy: one bounded eigenfunction, and a spectral density of rank one.

Setting (paper 2, Theorem 4.5): q_1 real, q_0 = i p with p real; q_1, q_1' and p bounded. For real lam with
|lam| >= R the solutions of H u = lam u are the sum of three lines
    K^u  (psi: decays at -infinity faster than exp(mu x)),
    K^c  (phi: grows more slowly than exp(mu |x|) at both ends),
    K^ss (chi: decays at +infinity faster than exp(-mu x)),            mu = (sqrt(3)/4) |lam|^(1/3).
With the Lagrange form B of Lemma 2.2, which is constant on pairs of solutions for real lam:
    B(psi, psi) = B(chi, chi) = B(phi, psi) = B(phi, chi) = 0,   B(psi, chi) != 0,   B(phi, phi) < 0,
the boundary values of the Green's function from the upper half plane are
    G(x, x') = i psi(x) conj(chi(x')) / B(psi, chi)                                            (x <= x'),
    G(x, x') = -i chi(x) conj(psi(x')) / B(chi, psi) - i phi(x) conj(phi(x')) / B(phi, phi)    (x >= x'),
and so
    (G(x, x') - conj(G(x', x))) / (2 pi i) = phi(x) conj(phi(x')) / (2 pi |B(phi, phi)|).
With B(phi, phi) = -1 and f_hat(lam) = int conj(phi(x, lam)) f(x) dx, the spectral measure of f on |lam| > R is
|f_hat(lam)|^2 dlam / (2 pi), and |phi(x)|^2 = (1/3) |lam|^(-2/3) (1 + O(|lam|^(-2/3))) uniformly in x.

Tested for the periodic potential of check_boundary_xi.py, where the three lines are spanned by the Floquet
solutions with multiplier of modulus > 1, = 1, < 1:
 A. the multipliers, the Gram matrix of B, the sign of B(phi, phi), the size of |phi|^2, and
    Im G(x, x, lam + i0) = |phi(x)|^2 / (2 |B(phi, phi)|), where the left side is computed from psi and chi alone;
 B. the kernel at lam + i eps, computed from the two Weyl solutions and the jump of the second derivative
    (Lemma 2.3 only), against the rank-one formula;
 C. the eigenfunction expansion against a matrix: H on a circle of length LEN in a Fourier basis, diagonalized.
    sum_j w(E_j) |<v_j, f>|^2  should equal  int w(lam) |f_hat(lam)|^2 dlam / (2 pi)  for a window w at high energy.
"""

import sys
import time

import numpy as np
from check_boundary_xi import (
    Fn,
    Potential,
    green_dominant,
    lagrange_form,
    periodic,
    rhs,
)
from scipy.integrate import solve_ivp

ROOT3: float = float(np.sqrt(3))


def monodromy(lam: complex, x0: float, pot: Potential) -> tuple[np.ndarray, np.ndarray]:
    """Multipliers and Floquet jets at x0 (columns), sorted by decreasing modulus of the multiplier."""
    s = solve_ivp(rhs, (x0, x0 + 1.0), np.eye(3, dtype=complex).ravel(), args=(-1j * lam, pot), rtol=1e-12, atol=1e-13,
                  method="DOP853")
    ev, er = np.linalg.eig(s.y[:, -1].reshape(3, 3))
    order = np.argsort(-np.abs(ev))
    return ev[order], er[:, order]


def propagate(w: np.ndarray, lam: complex, start: float, end: float, pot: Potential) -> np.ndarray:
    if start == end:
        return w
    s = solve_ivp(rhs, (start, end), w.astype(complex), args=(-1j * lam, pot), rtol=1e-12, atol=1e-14, method="DOP853")
    return s.y[:, -1]


def center_jet(lam: float, x0: float, pot: Potential) -> tuple[complex, np.ndarray]:
    """Multiplier and jet at x0 of the bounded Floquet solution phi, normalized by B(phi, phi) = -1."""
    ev, er = monodromy(lam=lam, x0=x0, pot=pot)
    phi = er[:, 1]
    b = lagrange_form(u=phi, v=phi, x0=x0, pot=pot).real
    assert b < 0, b
    return complex(ev[1]), phi / np.sqrt(-b)


def kernel(lam: complex, x: float, xp: float, pot: Potential) -> complex:
    """G_H(x, xp, lam) for Im lam > 0 and |x - xp| <= 1, from Lemma 2.3: the Weyl solutions and the jump."""
    _, jets = monodromy(lam=lam, x0=xp, pot=pot)
    _, jets_conj = monodromy(lam=np.conj(lam), x0=xp, pot=pot)
    psi, chi = jets[:, 0], jets_conj[:, 2]  # growing at lam: in N_-(lam); decaying at conj(lam): in N_+(conj(lam))
    w_left = 1j * np.conj(chi[0]) / lagrange_form(u=psi, v=chi, x0=xp, pot=pot) * psi
    w_right = w_left + np.array([0, 0, -1j])
    w = w_left if x <= xp else w_right
    return complex(propagate(w=w, lam=lam, start=xp, end=x, pot=pot)[0])


def part_a(pot: Potential, x0: float) -> None:
    print("== A: three Floquet solutions at real lam; Gram matrix of B in the basis (psi, phi, chi)")
    print("   lam      | |rho_c| - 1 | max of the five zero entries | B(phi,phi)/(3 k^2) | Im G / (|phi|^2 / 2|B|) - 1 | spread of |phi|^2")
    for lam in (40.0, -40.0, 150.0, -150.0, 600.0, -600.0, 2500.0, -2500.0):
        ev, er = monodromy(lam=lam, x0=x0, pot=pot)
        assert abs(ev[0]) > 1.5 and abs(ev[2]) < 1 / 1.5, ev
        gram = np.array([[lagrange_form(u=er[:, j], v=er[:, i], x0=x0, pot=pot) for j in range(3)] for i in range(3)])
        scale = abs(gram[0, 2])
        zeros = max(abs(gram[0, 0]), abs(gram[2, 2]), abs(gram[0, 1]), abs(gram[1, 2]), abs(gram[1, 1].imag)) / scale
        k2 = abs(lam) ** (2 / 3)
        b_phi = gram[1, 1].real / abs(er[0, 1]) ** 2  # B(phi, phi) for phi(x0) = 1
        im_g = green_dominant(lam=lam, x0=x0, pot=pot).imag  # uses psi and chi only
        ratio = im_g / (abs(er[0, 1]) ** 2 / (2 * abs(gram[1, 1].real)))
        # |phi(x)|^2 over one period, for B(phi, phi) = -1, times 3 |lam|^(2/3): should be 1 + O(|lam|^(-2/3))
        _, phi = center_jet(lam=lam, x0=x0, pot=pot)
        s = solve_ivp(rhs, (x0, x0 + 1.0), phi, args=(-1j * lam, pot), rtol=1e-12, atol=1e-14, method="DOP853",
                      t_eval=np.linspace(x0, x0 + 1.0, 201))
        size = 3 * k2 * np.abs(s.y[0]) ** 2
        spread = float(np.max(np.abs(size - 1)))
        # for smooth coefficients the next term is -q_1(x) / (3 |lam|^(2/3)), by Corollary 4.3 and a_4 = q_1 / 3
        q1 = np.array([pot[0](t) for t in s.t])
        rest = float(np.max(np.abs(size - 1 + q1 / (3 * k2))))
        print(f"   {lam:7.0f}  | {abs(ev[1]) - 1:+.1e}   | {zeros:.1e}                      | {b_phi / (3 * k2):+.5f}"
              f"           | {ratio - 1:+.1e}                    | {spread:.4f} (times |lam|^(2/3): {spread * k2:.2f};"
              f" without -q_1/(3 |lam|^(2/3)), times |lam|: {rest * abs(lam):.1f})")
        assert abs(abs(ev[1]) - 1) < 1e-8 and zeros < 1e-7
        assert gram[1, 1].real < 0 and abs(gram[0, 2]) > 0
        assert abs(ratio - 1) < 1e-6
        assert s.y[0].size == 201 and np.min(np.abs(s.y[0])) > 0
        assert spread * k2 < 4.0  # bounded by a constant of the size of sup |q_1| = 6, divided by 3, with room
        assert rest * abs(lam) < 40.0  # the term after that is of the size of sup |p'' + q_1 p| times a constant


def part_b(pot: Potential) -> None:
    print("\n== B: (G(x, x') - conj(G(x', x))) / i at lam + i eps, from Lemma 2.3, against phi(x) conj(phi(x')) / |B(phi, phi)|")
    eps = 1e-7
    worst = 0.0
    for lam, x, xp in ((60.0, 0.1, 0.8), (60.0, 0.8, 0.1), (-150.0, -0.2, 0.35), (300.0, 0.5, 0.5), (-300.0, 0.9, 0.25)):
        k_eps = (kernel(lam=lam + 1j * eps, x=x, xp=xp, pot=pot) - np.conj(kernel(lam=lam + 1j * eps, x=xp, xp=x, pot=pot))) / 1j
        _, phi_xp = center_jet(lam=lam, x0=xp, pot=pot)
        phi_x = propagate(w=phi_xp, lam=lam, start=xp, end=x, pot=pot)
        rank_one = phi_x[0] * np.conj(phi_xp[0])
        err = abs(k_eps - rank_one) / abs(rank_one)
        worst = max(worst, err)
        print(f"   lam = {lam:6.0f}, x = {x:5.2f}, x' = {xp:5.2f}:  {k_eps:.9f}  against  {rank_one:.9f}   relative difference {err:.1e}")
    assert worst < 1e-5, worst


def fourier_coefficients(fn: Fn, count: int) -> np.ndarray:
    """Coefficients c_j, |j| <= count, of a 1-periodic function sum_j c_j exp(2 pi i j x)."""
    n = 64
    samples = np.array([fn(j / n) for j in range(n)], dtype=complex)
    c = np.fft.fft(samples) / n
    return np.array([c[j % n] for j in range(-count, count + 1)])


def box_matrix(pot: Potential, length: int, n_max: int) -> tuple[np.ndarray, np.ndarray]:
    """H on the circle of length `length` in the basis exp(i k x) / sqrt(length), k = 2 pi n / length, |n| <= n_max."""
    k = 2 * np.pi * np.arange(-n_max, n_max + 1) / length
    h = np.diag(k**3).astype(complex)  # i d^3
    harmonics = 4
    q_hat = fourier_coefficients(fn=pot[0], count=harmonics)
    p_hat = fourier_coefficients(fn=pot[2], count=harmonics)
    size = k.size
    for j in range(-harmonics, harmonics + 1):
        shift = j * length  # exp(2 pi i j x) moves the index n by j * length
        rows = np.arange(max(0, shift), min(size, size + shift))
        cols = rows - shift
        # (i/2)(q_1 d + d q_1) has the matrix elements -(1/2)(k + k') q_hat(k - k'); then -p
        h[rows, cols] += -0.5 * (k[rows] + k[cols]) * q_hat[j + harmonics] - p_hat[j + harmonics]
    assert np.max(np.abs(h - h.conj().T)) < 1e-9
    return k, h


def test_function(x: np.ndarray) -> np.ndarray:
    def bump(t: np.ndarray) -> np.ndarray:
        return np.exp(-(t**2) / (2 * 0.22**2))
    return bump(x - 0.3) + (0.5 - 0.8j) * bump(x + 0.45)


def f_hat(lam: float, pot: Potential) -> complex:
    """int conj(phi(x, lam)) f(x) dx for the bounded solution with B(phi, phi) = -1 (the phase does not matter)."""
    x0 = 0.0
    rho, phi = center_jet(lam=lam, x0=x0, pot=pot)
    grid = np.linspace(x0, x0 + 1.0, 513)
    s = solve_ivp(rhs, (x0, x0 + 1.0), phi, args=(-1j * lam, pot), rtol=1e-12, atol=1e-14, method="DOP853", t_eval=grid)
    weights = np.full(grid.size, 2.0)
    weights[1::2] = 4.0
    weights[0] = weights[-1] = 1.0
    weights *= (grid[1] - grid[0]) / 3  # Simpson
    total = 0j
    for n in range(-4, 4):  # the test function is below 1e-30 outside [-4, 4]
        total += np.conj(rho**n) * np.sum(weights * np.conj(s.y[0]) * test_function(grid + n))
    return complex(total)


def part_c(pot: Potential, length: int, n_max: int) -> None:
    print(f"\n== C: eigenfunction expansion against H on a circle of length {length}, {2 * n_max + 1} Fourier modes")
    t0 = time.time()
    k, h = box_matrix(pot=pot, length=length, n_max=n_max)
    energies, vectors = np.linalg.eigh(h)
    # Fourier coefficients of the test function on the circle (it is below 1e-30 at the ends)
    grid = np.linspace(-length / 2, length / 2, 16 * n_max, endpoint=False)
    f_coeff = np.exp(-1j * np.outer(k, grid)) @ test_function(grid) * (grid[1] - grid[0]) / np.sqrt(length)
    norm2 = float(np.sum(np.abs(f_coeff) ** 2))
    weight = np.abs(vectors.conj().T @ f_coeff) ** 2
    print(f"   |f|^2 = {norm2:.9f}; the modes at the cutoff carry {abs(f_coeff[0]) ** 2 + abs(f_coeff[-1]) ** 2:.1e} of it   ({time.time() - t0:.0f} s)")
    worst = 0.0
    for center, width in ((120.0, 10.0), (-120.0, 10.0), (400.0, 25.0), (-400.0, 25.0)):
        box = float(np.sum(np.exp(-((energies - center) ** 2) / (2 * width**2)) * weight))
        lams = np.linspace(center - 7 * width, center + 7 * width, 281)
        dens = np.array([abs(f_hat(lam=float(lam), pot=pot)) ** 2 for lam in lams]) / (2 * np.pi)
        integrand = np.exp(-((lams - center) ** 2) / (2 * width**2)) * dens
        step = lams[1] - lams[0]
        line = float(step / 3 * (integrand[0] + integrand[-1] + 4 * np.sum(integrand[1:-1:2]) + 2 * np.sum(integrand[2:-1:2])))
        err = abs(box - line) / line
        worst = max(worst, err)
        print(f"   window at {center:6.0f} (width {width:.0f}):  matrix {box:.10f}   formula {line:.10f}   relative difference {err:.1e}")
    assert worst < 1e-6, worst


def main() -> None:
    x0: float = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3
    pot = periodic()
    part_a(pot=pot, x0=x0)
    part_b(pot=pot)
    part_c(pot=pot, length=60, n_max=900)
    print("\nALL PASS")


if __name__ == "__main__":
    main()

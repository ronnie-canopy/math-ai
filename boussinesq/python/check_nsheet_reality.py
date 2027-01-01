"""Checks for Section 4 of notes/bernatska-skrypnyk-comment.tex (curves with n sheets).

A. (n = 2, a published special case) The genus-two curve y^2 = (z+2)(z+1) z (z-1.5)(z-3) has all branch points real, so
   g + 1 = 3 real components. With a-cycles around the ovals over [e1, e2] and [e3,
   e4] and b-cycles whose double arcs cross the gaps, the periods of dz/y, z dz/y are real on a and imaginary on b,
   and tau = omega^-1 omega' is purely imaginary, symmetric,
   with positive definite imaginary part (Bernatska, J. Geom. Phys. 206 (2024), Proposition 1).
   Of the four translates v + tau m/2, v in R^2, m in {0,1}^2, exactly one (m = 0) is free of zeros of theta: m = 0 by
   Poisson positivity (min over a grid), m != 0 by a sign change of the real function F_m (Lemma below). This is the
   count of Bernatska's Proposition 2 and the statement of Theorem 2 of the comment for n = 2.
B. (any g, the lemma) For tau = iY and m != 0 in {0,1}^g,
   theta(v + tau m/2) = exp(-pi i m.v) exp(c) F_m(v) with F_m real and F_m(v + e_k) = (-1)^(m_k) F_m(v),
   so F_m has zeros on R^g. Tested for random Y in g = 2, 3, 4: the phase-removed
   values are real to 1e-12, the antiperiodicity holds, and F_m(0) and F_m(e_k) have opposite signs for m_k odd.
C. Check Proposition 5 on imaginary arguments. Compare the elliptic sum with mpmath's Jacobi theta and the
   genus-two sum with its Poisson dual at small imaginary arguments (relative tolerance 1e-10). These finite
   tests verify conventions, while positivity everywhere follows from the series in the proof.
Run from inside python/. About 30 s.
"""

import itertools

import mpmath as mp
import numpy as np

mp.mp.dps = 30


def periods_genus2(e: list[float]) -> tuple[np.ndarray, np.ndarray]:
    """a-periods (real) and b-periods (imaginary) of (dz/y, z dz/y) for y^2 = prod (z - e_i), e increasing, degree 5."""

    def p(z: mp.mpf) -> mp.mpf:
        return mp.fprod(z - ei for ei in e)

    def integral(lo: float, hi: float, k: int) -> mp.mpf:
        # integrable inverse square-root singularities at both ends: tanh-sinh handles them
        return mp.quad(lambda z: z**k / mp.sqrt(abs(p(z))), [lo, hi])

    e1, e2, e3, e4, e5 = e
    omega = np.array([[float(2 * integral(e1, e2, k)), float(2 * integral(e3, e4, k))] for k in (0, 1)])
    # On the gaps p < 0, so dz/y is imaginary there. The b-cycles are doubled arcs across the gaps (e2, e3) and (e4,
    # e5); orientations are fixed by requiring a symmetric tau with positive imaginary part, which singles out
    # b_1 = gap(e2, e3) - gap(e4, e5), b_2 = gap(e4, e5) among integer combinations with coefficients in [-2, 2].
    g45 = [float(2 * integral(e4, e5, k)) for k in (0, 1)]
    g23 = [float(2 * integral(e2, e3, k)) for k in (0, 1)]
    omega_p = 1j * np.array([[g23[k] - g45[k], g45[k]] for k in (0, 1)])
    return omega, omega_p


def theta(v: np.ndarray, tau: np.ndarray, nmax: int = 7) -> complex:
    g = len(v)
    total = 0j
    for n in itertools.product(range(-nmax, nmax + 1), repeat=g):
        n = np.array(n)
        total += np.exp(1j * np.pi * n @ tau @ n + 2j * np.pi * n @ v)
    return total


def part_a() -> None:
    e = [-2.0, -1.0, 0.0, 1.5, 3.0]
    omega, omega_p = periods_genus2(e)
    tau = np.linalg.solve(omega, omega_p)
    assert np.max(np.abs(tau.real)) < 1e-10, tau
    assert abs(tau[0, 1] - tau[1, 0]) < 1e-10 and np.all(np.linalg.eigvalsh(tau.imag) > 0)
    grid = np.linspace(0, 1, 41)
    free = []
    for m in itertools.product((0, 1), repeat=2):
        shift = tau @ np.array(m) / 2
        vals = np.array([[theta(np.array([a, b]) + shift, tau) for b in grid] for a in grid])
        if m == (0, 0):
            assert np.min(np.abs(vals)) > 1e-3 and np.max(np.abs(vals.imag)) < 1e-10
            free.append(m)
            continue
        phase = np.exp(1j * np.pi * (np.array(m)[0] * grid[:, None] + np.array(m)[1] * grid[None, :]))
        f = vals * phase
        f = f * np.exp(-1j * np.angle(f[0, 0])) if abs(f[0, 0]) > 1e-12 else f
        assert np.max(np.abs(f.imag)) < 1e-8 * np.max(np.abs(f))
        assert f.real.min() < 0 < f.real.max(), m
    assert free == [(0, 0)]
    print(f"A. n = 2, y^2 = prod(z - e_i), e = {e}: tau purely imaginary (|Re| < 1e-10), symmetric, Im tau > 0;")
    print("   exactly one of the four translates v + tau m/2 is free of zeros of theta (m = 0), as in Bernatska's Proposition 2")


def part_b() -> None:
    rng = np.random.default_rng(3)
    for g in (2, 3, 4):
        a = rng.normal(size=(g, g))
        y = a @ a.T + g * np.eye(g)
        tau = 1j * y
        nmax = 6 if g <= 3 else 4
        for m in itertools.product((0, 1), repeat=g):
            if not any(m):
                continue
            m = np.array(m)
            shift = tau @ m / 2

            def f_real(v: np.ndarray, m=m, shift=shift, tau=tau, nmax=nmax) -> complex:
                return np.exp(1j * np.pi * m @ v) * theta(v + shift, tau, nmax)

            base = f_real(np.zeros(g))
            phase = np.exp(-1j * np.angle(base)) if abs(base) > 1e-12 else 1
            for _ in range(3):
                v = rng.uniform(size=g)
                val = f_real(v) * phase
                assert abs(val.imag) < 1e-10 * max(1, abs(val))
                for k in range(g):
                    ek = np.eye(g)[k]
                    assert abs(f_real(v + ek) * phase - (-1) ** m[k] * val) < 1e-9 * max(1, abs(val))
            k = int(np.argmax(m))
            assert (f_real(np.zeros(g)) * phase).real * (f_real(np.eye(g)[k]) * phase).real < 0
    print("B. tau = iY, random Y, g = 2, 3, 4: theta(v + tau m/2) = phase x real F_m, F_m(v + e_k) = (-1)^(m_k) F_m(v),")
    print("   so F_m changes sign and vanishes on R^g for every m != 0")


def part_c() -> None:
    for t in (0.0, 0.125, -0.25):
        value = theta(np.array([1j*t]), np.array([[1j]]))
        exact = mp.jtheta(3, mp.pi * 1j * t, mp.exp(-mp.pi))
        assert value.real > 0 and abs(value - complex(exact)) < 1e-10 * abs(value)
    omega, omega_p = periods_genus2([-2.0, -1.0, 0.0, 1.5, 3.0])
    y = np.linalg.solve(omega, omega_p).imag
    inv = np.linalg.inv(y)
    for t in (np.zeros(2), np.array([0.1, -0.2]), np.array([-0.25, 0.125])):
        value = theta(1j*t, 1j*y, nmax=12)
        dual = np.exp(np.pi * t @ inv @ t) * theta(inv @ t, 1j*inv, nmax=12) / np.sqrt(np.linalg.det(y))
        assert value.real > 0 and abs(value - dual) < 1e-10 * abs(value)
    print("C. Imaginary arguments agree with Jacobi theta and the genus-two Poisson sum")


def main() -> None:
    part_a()
    part_b()
    part_c()
    print("ALL PASS")


if __name__ == "__main__":
    main()

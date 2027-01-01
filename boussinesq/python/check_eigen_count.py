"""Proposition IV.4.1(i): at most 2 + 4.3 a M eigenvalues for coefficients supported in [-a, a].

M = max(|q_1|^(1/2), |p|^(1/3)) (sup norms), with no derivative of q_1. The proof uses the modified jet
(u, u', u'' + q_1 u/2) and Jensen's formula for n(zeta) = 3 zeta^2 D on the discs of radii K M and R M about K M,
K = 5/4, R = 3.

 A. The constants, enclosed by ball arithmetic; the cone condition; the formulas for the entries of the perturbation
    in the Fourier basis against random matrices; the circular means against quadrature.
 B. n against D of Proposition IV.2.1 at real lam, and n entire: Cauchy's formula on a circle.
 C. Examples: random coefficients of several sizes, a rapidly oscillating q_1 (for which the derivative is large),
    and the pairs of `check_control.py` with two and three eigenvalues. For each: the lower bound at K M,
    the upper bound at every point of the circle, and the number of zeros in the disc by the argument principle against
    the bound.
"""

import numpy as np
from bump_family import bump_family
from check_boundary_xi import zeta_plus
from check_control import family
from check_scattering import A_SUPPORT, right_coefficients
from flint import arb, ctx
from scipy.integrate import solve_ivp

OMEGA = np.exp(2j * np.pi * np.arange(3) / 3)
# solutions of `check_control.solve` for its two lists of eigenvalues (90 s each); part C tests them
PAIRS = {
    (-8.0, 3.0): np.array([
        1.6786266824435345, 7.5701168474606435, 5.6508766484248465, 3.8794531731359214, 5.837747273132115,
        6.288180331596945, 1.8297768039839435, -0.14067538614948769, 12.336778497367314, -0.7571753278749747,
        -7.479485907865289, -0.2007271181184064, 2.1408853679438273, -2.296881687568472, -2.6471435734655606,
        0.9212618476176943, 3.310664519641994, -5.169264633344576]),
    (-8.0, 3.0, 20.0): np.array([
        -0.3582070462601579, 8.25422483574778, 4.827904902452535, 0.5854345907848045, 5.225222251444313,
        10.109858478724147, 5.190156186857353, -0.0074956200912609594, 15.158363791362152, 3.387305518226432,
        -3.695543329384578, 0.3135583755307642, 1.7282809429150643, -1.7099174111532796, -3.0218669739964312,
        -4.1692962225324495, -3.615215390179776, -8.641219125764547]),
}
K, R_BIG, RHO, SLOPE = 5 / 4, 3.0, 0.35, 4.3
C0 = np.sqrt(2) / 3 * np.sqrt(1 / (4 * K**2) + K**-4)  # norm of the off-diagonal first row and column
NU = 1 / (3 * K) + RHO * C0


def hermitian(s):
    """Bound for the Hermitian part of the perturbation at |zeta| = s (M = 1)."""
    return np.sqrt(s**-4 + s**-2 / 2) / 2


def excess(z):
    return np.max((OMEGA[:, None] * z[None, :]).real, axis=0) - z.real


def perturbation(q, p, zeta):
    e = np.zeros((3, 3), complex)
    e[1, 0] = e[2, 1] = -q / (2 * zeta)
    e[2, 0] = -1j * p / zeta**2
    return e


def part_a() -> None:
    print("== A: the constants")
    with ctx.workprec(128):
        k, r, rho = arb(5) / 4, arb(3), arb(7) / 20
        norm = (k**-4 + k**-2 / 2).sqrt() / 2
        c0 = arb(2).sqrt() / 3 * (1 / (4 * k * k) + k**-4).sqrt()
        nu = 1 / (3 * k) + rho * c0
        left = c0 + rho * norm + rho / (3 * k) + rho**2 * c0
        assert left < 3 * k * rho / 2 and arb(2).sqrt() < arb(3).sqrt() * k
        alpha = (arb(3).sqrt() * k / (2 * r)).acos()
        mean = (arb(3).sqrt() * r * (arb(1) / 2 + alpha.sin()) - 3 * k * (arb.pi() / 6 + alpha) / 2) / arb.pi()
        x = 1 / (r * r - k * k)
        herm = (x * x + x / 2).sqrt() / 2
        slope = 2 * (mean + herm + nu) / (r / k).log()
        assert slope < arb(43) / 10
        assert mean < arb("1.34") and herm < arb("0.1461") and nu < arb("0.3913") and c0 < arb("0.3558") and norm < arb(
            "0.4272")
        assert c0 * (1 + rho**2) < arb("0.3995") and rho * (3 * k / 2 - 1 / (3 * k) - norm) > arb("0.4133")
        assert (r / k).log() > arb("0.8754") and 2 * (arb("1.34") + arb("0.1461")
                                                      + arb("0.3913")) / arb("0.8754") < arb(43) / 10
        print(f"   Hermitian part at K {norm}, cone {left} < {3 * k * rho / 2}, slope {slope}")
    z = K + R_BIG * np.exp(2j * np.pi * np.arange(131072) / 131072)
    assert abs(excess(z).mean() - float(mean)) < 1e-8 and hermitian(abs(z)).mean() < float(herm)
    rng = np.random.default_rng(1)
    v = OMEGA[1] ** np.outer(np.arange(3), np.arange(3))
    for _ in range(2000):
        q, p = rng.uniform(-1, 1, 2)
        f = np.linalg.solve(v, perturbation(q, p, K) @ v)
        assert abs(f[0, 0].real + q / (3 * K)) < 1e-14
        exact = np.sqrt(2) / 3 * np.sqrt(q * q / (4 * K**2) + p * p / K**4)
        assert max(abs(np.linalg.norm(f[0, 1:]) - exact), abs(np.linalg.norm(f[1:, 0]) - exact)) < 1e-14
        zeta = K + R_BIG * np.exp(2j * np.pi * rng.uniform())
        e = perturbation(q, p, zeta)
        herm = np.linalg.eigvalsh((e + e.conj().T) / 2)
        assert abs(herm[1]) < 1e-14 and herm[2] <= hermitian(abs(zeta)) + 1e-14  # zero is an eigenvalue


# ---------------------------------------------------------------- n(zeta) for complex zeta
def n_of_zeta(zeta, pot) -> np.ndarray:
    """n(zeta) = e^(-zeta a)(zeta^2 psi + zeta psi_x + psi_xx)(a), psi = e^(zeta x) for x <= -a, for all zeta at once.

    The jets are integrated after division by e^(zeta (x + a)) and by powers of zeta,
    so that they are bounded for zeta > 0."""
    zeta = np.atleast_1d(np.asarray(zeta, dtype=complex))

    def f(x, y):
        u = y.reshape(3, -1)
        q1, q1x, p = pot[0](x), pot[1](x), pot[2](x)
        third = zeta**3 * u[0] - q1 * u[1] - (q1x / 2 + 1j * p) * u[0]
        return np.array([u[1] - zeta * u[0], u[2] - zeta * u[1], third - zeta * u[2]]).ravel()

    start = np.array([np.ones_like(zeta), zeta, zeta**2]).ravel()
    s = solve_ivp(f, (-A_SUPPORT, A_SUPPORT), start, rtol=1e-12, atol=1e-13, method="DOP853")
    assert s.success
    u = s.y[:, -1].reshape(3, -1)
    return zeta**2 * u[0] + zeta * u[1] + u[2]


def make_pot(which: str, c: np.ndarray):
    if which == "family":
        return family(c=c)
    if which == "wave":  # q_1 = c[0] beta(x/a) cos(c[1] x), p = c[2] beta(x/a)
        base = bump_family(np.array([1.0, 0, 0, 1.0, 0, 0]), (0.0, 0.0, 0.0), (A_SUPPORT,) * 3)
        return (lambda x: c[0] * base[0](x) * np.cos(c[1] * x),
                lambda x: c[0] * (base[1](x) * np.cos(c[1] * x) - c[1] * base[0](x) * np.sin(c[1] * x)),
                lambda x: c[2] * base[2](x), *base[3:])
    # random: three bumps each, amplitudes c[0:3] (q_1) and c[3:6] (p), centers and widths fixed
    centers, widths = (-0.7, 0.1, 0.8), (0.6, 0.5, 0.55)
    return bump_family(c, centers, widths)


def size_m(pot) -> float:
    grid = np.linspace(-A_SUPPORT, A_SUPPORT, 6001)
    return max(max(abs(pot[0](x)) for x in grid) ** 0.5, max(abs(pot[2](x)) for x in grid) ** (1 / 3))


def part_b() -> None:
    print("\n== B: n(zeta) against D, and n entire")
    c = np.array([3.0, -2.0, 1.5, 1.0, -2.5, 0.7])
    pot = make_pot("random", c)
    worst = 0.0
    for lam in (5.0, -3.0, 40.0, -0.4):
        zeta = zeta_plus(lam)
        d = right_coefficients(lam=lam, pot=pot)[0] * np.exp(-2 * A_SUPPORT * zeta)  # D of the paper
        n = n_of_zeta(zeta, pot)[0]
        worst = max(worst, abs(n - 3 * zeta**2 * d) / abs(n))
    print(f"   n = 3 zeta^2 D at lam = 5, -3, 40, -0.4: relative difference {worst:.1e}")
    assert worst < 1e-8
    th = np.linspace(0, 2 * np.pi, 257)[:-1]
    circle = 2.0 * np.exp(1j * th)
    vals = n_of_zeta(circle, pot)
    worst = 0.0
    for z0 in (0.3 - 0.4j, -1.1 + 0.2j, 0.0):
        cauchy = np.mean(vals * circle / (circle - z0))
        worst = max(worst, abs(cauchy - n_of_zeta(z0, pot)[0]) / abs(cauchy))
    print(f"   Cauchy's formula on |zeta| = 2 at three inner points (one of them 0, outside the sector): {worst:.1e}")
    assert worst < 1e-7  # the ODE tolerance 1e-11, amplified by the growth of n across [-a, a]


def examine(name: str, which: str, c: np.ndarray, n_eig: int | None) -> None:
    pot = make_pot(which, c)
    m = size_m(pot)
    a = A_SUPPORT
    # lower bound at the center
    center = K * m
    n_center = n_of_zeta(center, pot)[0]
    lower = 3 * center**2 * np.exp(-2 * a * m * NU)
    assert abs(n_center) >= lower, (abs(n_center), lower)
    # upper bound on the outer circle, and the zeros in the disc of radius K M by the argument principle
    th = np.linspace(0, 2 * np.pi, 513)[:-1]
    outer = center + R_BIG * m * np.exp(1j * th)
    vals = n_of_zeta(outer, pot)
    upper = 3 * np.abs(outer) ** 2 * np.exp(2 * a * (excess(outer) + m * hermitian(np.abs(outer) / m)))
    assert np.all(np.abs(vals) <= upper * (1 + 1e-7))
    radius = 1.01 * K * m  # slightly larger, so that a zero at zeta = 0 is counted inside
    inner = center + radius * np.exp(1j * np.linspace(0, 2 * np.pi, 1025)[:-1])
    ivals = n_of_zeta(inner, pot)
    steps = np.angle(np.roll(ivals, -1) / ivals)
    assert np.max(np.abs(steps)) < 2, np.max(np.abs(steps))  # fine enough to follow the argument
    winding = np.sum(steps) / (2 * np.pi)
    zeros = round(winding)
    assert abs(winding - zeros) < 1e-6, winding
    bound = 2 + SLOPE * a * m
    # Jensen with the actual values
    jensen = (np.mean(np.log(np.abs(vals))) - np.log(abs(n_center))) / np.log(R_BIG / K)
    print(f"   {name:34s} M = {m:6.3f}, a M = {a * m:6.2f}: |n(KM)| / lower bound = {abs(n_center) / lower:9.2e},"
          f" max |n| / upper bound on the circle = {np.max(np.abs(vals) / upper):8.1e};"
          f" zeros of n in the disc {zeros:3d}, eigenvalues {n_eig if n_eig is not None else '-'};"
          f" Jensen with the actual values {jensen:6.1f}; bound 2 + 4.3 a M = {bound:6.1f}")
    assert zeros <= bound and (n_eig is None or n_eig <= zeros)


def part_c() -> None:
    print("\n== C: examples (support in [-3/2, 3/2])")
    rng = np.random.default_rng(7)
    for scale in (0.3, 3.0, 15.0, 60.0):
        c = rng.normal(size=6) * scale
        examine(f"random, amplitudes ~ {scale}", "random", c, None)
    for freq in (20.0, 60.0):
        examine(f"q_1 = 20 beta cos({freq:.0f} x)", "wave", np.array([20.0, freq, 10.0]), None)
    for lams, c in PAIRS.items():
        for lam in lams:  # n vanishes at the eigenvalues; compare with its size nearby
            zeta = zeta_plus(lam)
            small, near = np.abs(n_of_zeta([zeta, zeta + 0.05], family(c=c)))
            assert small < 1e-5 * near, (lam, small, near)
        examine(f"eigenvalues {lams} (check_control)", "family", c, len(lams))


def main() -> None:
    part_a()
    part_b()
    part_c()
    print("\nALL PASS")


if __name__ == "__main__":
    main()

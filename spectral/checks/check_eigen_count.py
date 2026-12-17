"""A bound on the number of eigenvalues for coefficients of compact support (paper 2, Proposition 2.9).

For real smooth q_1, p with support in [-a, a] and M = max(|q_1|^(1/2), (|q_1,x| + |p|)^(1/3)) (sup norms), the number N
of eigenvalues of H satisfies N <= c_1 + c_2 a M. The proof: the eigenvalues have |lam| <= C M^3 (Theorem I.4.5, C = 4.45),
so their zeta_+ lie in the disc |zeta - K M| <= K M; they are zeros of the entire function
    n(zeta) = e^(-zeta a) (zeta^2 psi + zeta psi_x + psi_xx)(a),   psi = e^(zeta x) for x <= -a,
which is 3 zeta^2 D on the sector |arg zeta| <= pi/6; and Jensen's formula on the discs of radii K M and R M about K M, with
    |n(K M)| >= 3 K^2 M^2 exp(-2 a M delta(K) (1 + rho))   (cones, if delta(K)(1 + rho)^2 < (3/2) K rho),
    |n(zeta)| <= 3 |zeta|^2 exp(2 a M (sqrt3 R - (3/2) K + delta(R - K)))   on |zeta - K M| = R M,
with delta(s) = (s^-2 + s^-4)^(1/2), the bound on the perturbation in the coordinates v = (DV)^-1 w at |zeta| = s M.

 A. The constants: K, R, rho chosen to make c_2 small; the cone condition; the bound on the circle against a dense
    sampling of max_b Re((omega^b - 1) zeta).
 B. The formula for n against D of Proposition 2.1 (Part II) at real lam, and n entire: Cauchy's formula on a circle.
 C. Examples: random coefficients of several sizes, and the pairs of `check_control.py` with two and three eigenvalues.
    For each: M, a M, the lower bound at K M and the upper bound on the circle (checked), the number of zeros of n in the
    disc by the argument principle, the number N of eigenvalues, and the bound c_1 + c_2 a M.
"""

import numpy as np
from check_boundary_xi import rhs, zeta_plus
from check_control import FOUND, family, solve
from check_scattering import A_SUPPORT, bump, dbump, right_coefficients, unused
from parallel import pmap
from scipy.integrate import solve_ivp

C_HIGH = 4.45  # Theorem I.4.5: no eigenvalues for |lam| > C M^3
OMEGA = np.exp(2j * np.pi * np.arange(3) / 3)


def delta(s: float) -> float:
    return float(np.sqrt(s**-2 + s**-4))


def constants(k: float, r_big: float, rho: float) -> tuple[float, float]:
    """(c_1, c_2) for the discs |zeta - K| <= K and |zeta - K| = R (M = 1)."""
    lin = 2 * (np.sqrt(3) * r_big - 1.5 * k) + 2 * delta(r_big - k) + 2 * delta(k) * (1 + rho)
    log_part = 2 * np.log((k + r_big) / k)
    scale = np.log(r_big / k)
    return float(log_part / scale), float(lin / scale)


K, R_BIG, RHO = 1.85, 4.44, 0.5
C1, C2 = constants(K, R_BIG, RHO)


def part_a() -> None:
    print("== A: the constants")
    assert K >= C_HIGH ** (1 / 3), "the disc must contain the eigenvalue region"
    # the region of the eigenvalues: zeta = s e^(+-i pi/6), 0 < s <= C^(1/3); its distance from K is at most K
    s = np.linspace(0, C_HIGH ** (1 / 3), 1001)
    assert np.max(np.abs(K - s * np.exp(1j * np.pi / 6))) <= K + 1e-12
    cone = delta(K) * (1 + RHO) ** 2, 1.5 * K * RHO
    assert cone[0] < cone[1], cone
    th = np.linspace(0, 2 * np.pi, 200001)
    z = K + R_BIG * np.exp(1j * th)
    mu = np.max((OMEGA[:, None] * z[None, :]).real, axis=0) - z.real
    assert np.max(mu) <= np.sqrt(3) * R_BIG - 1.5 * K + 1e-12
    print(f"   K = {K}, R = {R_BIG}, rho = {RHO}: cone condition {cone[0]:.4f} < {cone[1]:.4f};"
          f" max Re((omega^b - 1) zeta) on the circle {np.max(mu):.6f} <= sqrt3 R - 3K/2 = {np.sqrt(3) * R_BIG - 1.5 * K:.6f}")
    print(f"   c_1 = {C1:.4f}, c_2 = {C2:.4f}")
    # a coarse search shows these choices are near the best for c_2
    best = min((constants(k, rr, rho)[1], k, rr, rho) for k in np.arange(C_HIGH ** (1 / 3), 4, 0.05)
               for rr in np.arange(1.2, 8, 0.02) * k for rho in (0.3, 0.4, 0.5, 0.6, 0.8, 1.0)
               if delta(k) * (1 + rho) ** 2 < 1.5 * k * rho)
    print(f"   smallest c_2 on a grid of (K, R, rho): {best[0]:.4f} at K = {best[1]:.2f}, R = {best[2]:.2f}, rho = {best[3]}")
    assert C2 < best[0] + 0.2


# ---------------------------------------------------------------- n(zeta) for complex zeta
def n_of_zeta(args: tuple) -> complex:
    """n(zeta) = e^(-zeta a)(zeta^2 psi + zeta psi_x + psi_xx)(a), psi = e^(zeta x) for x <= -a."""
    zeta, which, c = args
    pot = make_pot(which, c)
    start = np.array([1.0, zeta, zeta**2], dtype=complex)  # e^(zeta (x + a)): psi times e^(zeta a)
    s = solve_ivp(rhs, (-A_SUPPORT, A_SUPPORT), start, args=(zeta**3, pot), rtol=1e-11, atol=1e-13, method="DOP853")
    u = s.y[:, -1]
    return complex(np.exp(-2 * zeta * A_SUPPORT) * (zeta**2 * u[0] + zeta * u[1] + u[2]))


def make_pot(which: str, c: np.ndarray):
    if which == "family":
        return family(c=c)
    # random: three bumps each, amplitudes c[0:3] (q_1) and c[3:6] (p), centers and widths fixed
    centers, widths = (-0.7, 0.1, 0.8), (0.6, 0.5, 0.55)
    cq, cp = c[:3], c[3:]
    return (lambda x: sum(w * bump((x - m) / h) for w, m, h in zip(cq, centers, widths, strict=True)),
            lambda x: sum(w / h * dbump((x - m) / h) for w, m, h in zip(cq, centers, widths, strict=True)),
            lambda x: sum(w * bump((x - m) / h) for w, m, h in zip(cp, centers, widths, strict=True)), unused)


def size_m(pot) -> float:
    grid = np.linspace(-A_SUPPORT, A_SUPPORT, 6001)
    q1 = max(abs(pot[0](x)) for x in grid)
    q1x = max(abs(pot[1](x)) for x in grid)
    p = max(abs(pot[2](x)) for x in grid)
    return max(q1**0.5, (q1x + p) ** (1 / 3))


def part_b() -> None:
    print("\n== B: n(zeta) against D, and n entire")
    c = np.array([3.0, -2.0, 1.5, 1.0, -2.5, 0.7])
    pot = make_pot("random", c)
    worst = 0.0
    for lam in (5.0, -3.0, 40.0, -0.4):
        zeta = zeta_plus(lam)
        d = right_coefficients(lam=lam, pot=pot)[0] * np.exp(-2 * A_SUPPORT * zeta)  # D of the paper
        n = n_of_zeta((zeta, "random", c))
        worst = max(worst, abs(n - 3 * zeta**2 * d) / abs(n))
    print(f"   n = 3 zeta^2 D at lam = 5, -3, 40, -0.4: relative difference {worst:.1e}")
    assert worst < 1e-8
    th = np.linspace(0, 2 * np.pi, 257)[:-1]
    circle = 2.0 * np.exp(1j * th)
    vals = pmap(n_of_zeta, [(z, "random", c) for z in circle])
    worst = 0.0
    for z0 in (0.3 - 0.4j, -1.1 + 0.2j, 0.0):
        cauchy = np.mean(vals * circle / (circle - z0))
        worst = max(worst, abs(cauchy - n_of_zeta((z0, "random", c))) / abs(cauchy))
    print(f"   Cauchy's formula on |zeta| = 2 at three inner points (one of them 0, outside the sector): {worst:.1e}")
    assert worst < 1e-7  # the ODE tolerance 1e-11, amplified by the growth of n across [-a, a]


def examine(name: str, which: str, c: np.ndarray, n_eig: int | None) -> None:
    pot = make_pot(which, c)
    m = size_m(pot)
    a = A_SUPPORT
    # lower bound at the center
    center = K * m
    n_center = n_of_zeta((center, which, c))
    lower = 3 * center**2 * np.exp(-2 * a * m * delta(K) * (1 + RHO))
    assert abs(n_center) >= lower, (abs(n_center), lower)
    # upper bound on the outer circle, and the zeros in the disc of radius K M by the argument principle
    th = np.linspace(0, 2 * np.pi, 1025)[:-1]
    outer = center + R_BIG * m * np.exp(1j * th)
    vals = pmap(n_of_zeta, [(z, which, c) for z in outer])
    upper = 3 * np.abs(outer) ** 2 * np.exp(2 * a * m * (np.sqrt(3) * R_BIG - 1.5 * K + delta(R_BIG - K)))
    assert np.all(np.abs(vals) <= upper)
    radius = 1.01 * K * m  # slightly larger, so that a zero at zeta = 0 is counted inside
    inner = center + radius * np.exp(1j * np.linspace(0, 2 * np.pi, 4097)[:-1])
    ivals = pmap(n_of_zeta, [(z, which, c) for z in inner])
    winding = np.sum(np.angle(np.roll(ivals, -1) / ivals)) / (2 * np.pi)
    zeros = round(winding)
    assert abs(winding - zeros) < 1e-6, winding
    bound = C1 + C2 * a * m
    jensen = (np.log(np.max(np.abs(vals))) - np.log(abs(n_center))) / np.log(R_BIG / K)  # Jensen with the actual values
    print(f"   {name:34s} M = {m:6.3f}, a M = {a * m:6.2f}: |n(KM)| / lower bound = {abs(n_center) / lower:9.2e},"
          f" max |n| / upper bound on the circle = {np.max(np.abs(vals) / upper):8.1e};"
          f" zeros of n in the disc {zeros:3d}, eigenvalues {n_eig if n_eig is not None else '-'};"
          f" Jensen with the actual values {jensen:6.1f}; bound c_1 + c_2 a M = {bound:6.1f}")
    if n_eig is not None:
        assert n_eig <= zeros <= bound


def part_c() -> None:
    print("\n== C: examples (support in [-3/2, 3/2])")
    rng = np.random.default_rng(7)
    for scale in (0.3, 3.0, 15.0, 60.0):
        c = rng.normal(size=6) * scale
        examine(f"random, amplitudes ~ {scale}", "random", c, None)
    for lams, start in FOUND.items():
        c = solve(lams=lams, targets=(None,) * len(lams), start=np.array(start))
        examine(f"eigenvalues {lams} (check_control)", "family", c, len(lams))


def main() -> None:
    part_a()
    part_b()
    part_c()
    print("\nALL PASS")


if __name__ == "__main__":
    main()

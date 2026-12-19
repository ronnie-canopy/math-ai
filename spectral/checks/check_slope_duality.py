"""Independent test (Claude, 2026-12-19, review #30) of Theorem VII.2.8 (thm:strip), slope part, for a periodic
third-order H of period 1 (q_1 = 0.7 + 0.5 cos 2 pi x, p = 0.4 sin 2 pi x - 0.3; no closed form).

Tests: the conjugate duality T_j(conj lam) = T_{3-j}(lam) of the partial sums of exponents at lam = E + 0.03i; and
(5), 2 pi nu_ac'(E) = sum of abs(d_i) over the zero exponents (sigma_r = 0 for periodic coefficients), with nu' from
the x-averaged diagonal Green function (lax3.green_monodromy) and d_i from Floquet multipliers at E + i eps, at
energies with one channel (r = 1) and three channels (r = 0); the signs d_i > 0 for i <= p_+ = 1 < i.
Written independently of check_normal_slopes.py (Codex), which tests order five.
Trap: near a band edge the Poisson tail makes nu'(E + i eps) converge slowly (E = 0.6, edge near 0.53: 0.5% at
eps = 1e-4); eps = 1e-7 is used. Not tested: nonzero sigma_r. Runs in about 1 s."""
import lax3
import numpy as np

pot = (lambda x: 0.7 + 0.5 * np.cos(2 * np.pi * x), lambda x: -np.pi * np.sin(2 * np.pi * x),
       lambda x: 0.4 * np.sin(2 * np.pi * x) - 0.3, lambda x: -0.4 * 4 * np.pi**2 * np.sin(2 * np.pi * x))


def exps(lam):
    return np.sort(np.log(np.abs(np.linalg.eigvals(lax3.monodromy(lam, 0.0, pot)))))[::-1]



def main() -> None:
    for E in     (3.0, -5.0, 20.0, 0.6, 0.5, 0.4):
        lam = E + 0.03j
        a, b = exps(lam), exps(np.conj(lam))
        T = np.concatenate([[0], np.cumsum(a)])
        Tb = np.concatenate([[0], np.cumsum(b)])
        dual = max(abs(Tb[j] - T[3 - j]) for j in range(4))
        g0 = exps(E)
        r = int(np.sum(g0 > 1e-6))
        eps = 1e-7
        d = (exps(E + 1j * eps) - g0) / eps
        xs = np.linspace(0, 1, 41)[:-1]
        nu = np.mean([lax3.green_monodromy(E + 1j * eps, x, pot).imag for x in xs]) / np.pi
        lhs = 2 * np.pi * abs(nu)
        rhs = np.sum(np.abs(d[r:3 - r]))
        print(f"E={E:6.2f} r={r} exps={np.round(g0, 5)} duality {dual:.1e}  2 pi nu'={lhs:.6f}  sum abs d={rhs:.6f}  d={np.round(d, 4)}")
        assert dual < 1e-8
        if r < 2:
            assert abs(lhs - rhs) < 5e-5 * max(1, rhs), (lhs, rhs)
    print("ALL PASS")


if __name__ == "__main__":
    main()

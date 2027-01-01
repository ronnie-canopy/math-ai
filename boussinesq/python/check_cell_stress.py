"""Part III, Theorem 2.7: stress tests of the proof (2026-12-18).

Model: one random amplitude per unit cell, (q1, p)(s) = alpha * (beta(s), 0) or alpha * (0, beta(s)),
with beta a smooth bump on (0.1, 0.9). Jets (u, u', u'' + q1 u / 2);
the cell transfer F(z, alpha) is computed once per energy as a Taylor polynomial in alpha (the Dyson series F = sum_k
  alpha^k F_k, F_k' = K0 F_k + G F_{k-1}), checked against a direct solve.
  1. The Lie-algebra step. At alpha = 0 the derivative directions of all products are the conjugates T^-k X T^k of one
     matrix X, whose real span has dimension at most 7 (six off-diagonal eigencomponents of Ad T and one diagonal one).
     So for one amplitude per cell the span "at the chosen values" never reaches 8,
     and the proof must take the span over all parameter values. At random nonzero amplitudes,
     products of 8 cells have rank 8.
  2. The sublevel estimate of the proof: for a block of N = 8 cells, w and u on the null sphere, zeta = M(a)(1, w),
     P(|1 - u^* zeta| <= t) <= C t^(2 theta). Tested with the uniform law (theta = 1) and the middle-thirds Cantor law
     (theta = log 2 / log 3), with u placed at a point of the range (the worst case), 4 * 10^6 samples, by the log-log
     slope for t between 0.1% and 1% of the median distance. Near the zero set 1 - u^* zeta is linear in one tangent
     direction of the sphere and quadratic in the other two (the Koranyi geometry of the proof), so the t^(2 theta)
     regime starts only near t = (spread of zeta)^2. Above it the slope is near 1: a first run with t = 0.2 .. 0.025
     gave slopes near 1, a second with t/median = 0.08 .. 0.01 gave 1.64 to 2.20. At E = 0.18 the local slopes rise
     to 2 between t/median = 0.01 and 0.001. At E = 1.0 and 2.5 the product of eight cells contracts projectively
     (positive Lyapunov exponent), the spread is about 10^-3 and the regime starts near t = 10^-6: out of reach here,
     also for a conditional estimator that integrates exactly along one amplitude (tried 2026-12-18, slope 2 at
     E = 0.18 again, inconclusive at E = 2.5). This is allowed by the theorem, whose constant C depends on the lower
     bound of the minor D on the box, but it means the test sees the exponent only at the one energy.
  3. The whole random model at real energy, amplitudes up to 6 (at amplitude 1 the distribution of |G| has no tail
     at all away from E = 0: the 0.999 quantile is 0.26 at E = 1.6). The left and right Weyl lines are pullback limits
     (positive Lyapunov exponent), and |G(0, 0, E + i0)| = |psi(0)| |chi(0)| / |chi^* B0 psi|. The proof bounds
     E|G|^l for l < 2 theta only on a regular parameter box, with a constant depending on the minor D; the tail
     P(|G| > s) of the whole model is measured anyway, at E = -0.7, 0.4, 0.7, 1.0. For the uniform law it approaches
     s^-2 from the heavy side: with 2 * 10^5 samples at E = -0.7 and 0.7 the fitted slope over the quantiles
     0.99 .. 0.9999 is -1.87 at both, with local slopes from -1.73 to about -2, as an empirical comparison only.
     The test tracks the mean slope over the four energies, with a tolerance of 0.3.
     At E = 0 the free cell transfer is unipotent and the free Green function infinite; there the tail is about
     s^-1/2 at amplitudes 1, 3 and 6 (s^-2 or lighter at E = 0.05). Test 1b checks rank loss: for p = 0 and z = 0 the
     products of solutions of y'' + q1 y / 4 = 0 solve L_3 u = 0, the transfers lie in the symmetric square of
     SL(2, R), and 12 cells have rank 3 (rank 8 for a bump in p). So 0 lies in the exceptional set S of the
     theorem for the q1 model, where only Proposition 2.2(ii) is used. The values at E + i delta
     approach the real-energy value.
None of this can see singular spectrum, which lives on a Lebesgue-null set of energies; it tests the mechanism of the
proof and possible tail behavior. Run time 243 s on the Mac (2026-12-18).
"""

import time

import julia_transfer as jt
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

DEG = 26
CHUNK = 1_000_000
B0 = np.array([[0, 0, 1], [0, -1, 0], [1, 0, 0]], dtype=complex)
# columns e+, e-, e0: QB^T B0 QB = diag(1, -1, -1)
QB = np.array([[1, 1, 0], [0, 0, np.sqrt(2)], [1, -1, 0]]) / np.sqrt(2)
RNG = np.random.default_rng(20261218)


def bump(s: float) -> float:
    x = (s - 0.5) / 0.4
    return float(np.exp(1 - 1 / (1 - x * x))) if abs(x) < 1 else 0.0


def taylor(z: complex, kind: str) -> np.ndarray:
    """F_k, k = 0..DEG, with F(z, alpha) = sum alpha^k F_k over one cell."""
    k0 = np.array([[0, 1, 0], [0, 0, 1], [-1j * z, 0, 0]], dtype=complex)  # A - z Y, Y = i e31

    def gen(s: float) -> np.ndarray:
        b = bump(s)
        q, p = (b, 0.0) if kind == "Q" else (0.0, b)
        return np.array([[0, 0, 0], [-q / 2, 0, 0], [-1j * p, -q / 2, 0]], dtype=complex)

    def rhs(s: float, y: np.ndarray) -> np.ndarray:
        f = y.reshape(DEG + 1, 3, 3)
        g = gen(s)
        out = k0 @ f
        out[1:] += g @ f[:-1]
        return out.ravel()

    start = np.zeros((DEG + 1, 3, 3), complex)
    start[0] = np.eye(3)
    sol = solve_ivp(rhs, (0, 1), start.ravel(), method="DOP853", rtol=1e-12, atol=1e-14, max_step=0.02)
    assert sol.success
    return sol.y[:, -1].reshape(DEG + 1, 3, 3)


def cells(coef: np.ndarray, alpha: np.ndarray) -> np.ndarray:
    """Transfers for an array of amplitudes (shape (...,)), by Horner."""
    out = np.broadcast_to(coef[-1], alpha.shape + (3, 3)).copy()
    for c in coef[-2::-1]:
        out = out * alpha[..., None, None] + c
    return out


def direct(z: complex, alpha: float, kind: str) -> np.ndarray:
    def rhs(s: float, y: np.ndarray) -> np.ndarray:
        b = alpha * bump(s)
        q, p = (b, 0.0) if kind == "Q" else (0.0, b)
        m = np.array([[0, 1, 0], [-q / 2, 0, 1], [-1j * z - 1j * p, -q / 2, 0]], dtype=complex)
        return (m @ y.reshape(3, 3)).ravel()

    sol = solve_ivp(rhs, (0, 1), np.eye(3, dtype=complex).ravel(), method="DOP853", rtol=1e-12, atol=1e-14,
                    max_step=0.02)
    return sol.y[:, -1].reshape(3, 3)


def realify(m: np.ndarray) -> np.ndarray:
    return np.r_[m.real.ravel(), m.imag.ravel()]


def test_lie(energy: float) -> None:
    for kind in ("Q", "P"):
        coef = taylor(energy, kind)
        err = max(np.abs(cells(coef, np.array(a)) - direct(energy, a, kind)).max() for a in (-1.7, 0.6, 1.9))
        assert err < 1e-10, err
        t, x = coef[0], np.linalg.solve(coef[0], coef[1])
        assert np.abs(x.conj().T @ B0 + B0 @ x).max() < 1e-10  # X lies in su(1, 2)
        conj, cols = np.eye(3, dtype=complex), []
        # The first eight powers resolve the seven-dimensional span. By power 39
        # cond(T^k) exceeds 1e16 and a relative SVD cutoff loses directions.
        for _ in range(8):
            cols.append(realify(np.linalg.solve(conj, x @ conj)))
            conj = t @ conj
        sv = np.linalg.svd(np.array(cols), compute_uv=False)
        dim0 = int(np.sum(sv > 1e-9 * sv[0]))
        # Random nonzero amplitudes: columns W^-1 d_j W for a product of 8 cells.
        amps = RNG.uniform(-1.5, 1.5, 8)
        mats = cells(coef, amps)
        ders = sum(k * amps[:, None, None] ** (k - 1) * coef[k] for k in range(1, DEG + 1))
        prefix, cols = np.eye(3, dtype=complex), []
        for m, d in zip(mats, ders, strict=True):
            cols.append(realify(np.linalg.solve(m @ prefix, d @ prefix)))
            prefix = m @ prefix
        sv8 = np.linalg.svd(np.array(cols), compute_uv=False)
        print(f"   {kind}: Taylor vs direct {err:.1e}; real span at alpha = 0 (8 conjugates): dimension {dim0}"
              f" (singular values {sv[6]:.2e}, {sv[7]:.2e}); 8 random cells: rank {np.sum(sv8 > 1e-9 * sv8[0])},"
              f" least singular value {sv8[-1]:.2e}")
        assert dim0 == 7 and sv8[-1] > 1e-8 * sv8[0]


def test_zero_energy() -> None:
    """For p = 0 and z = 0 the transfers lie in the symmetric square of SL(2, R): dimension 3, so 0 is in S."""
    xs = sp.symbols("x")
    q, y1, y2 = (sp.Function(name)(xs) for name in ("q", "y1", "y2"))
    rule = {y1.diff(xs, 2): -q * y1 / 4, y2.diff(xs, 2): -q * y2 / 4}

    def d(f: sp.Expr) -> sp.Expr:
        return sp.expand(f.diff(xs)).subs(rule)

    u = y1 * y2
    assert sp.simplify(d(d(d(u))) + q * d(u) + q.diff(xs) * u / 2) == 0  # products solve L_3 u = 0
    for kind, expected in (("Q", 3), ("P", 8)):
        coef = taylor(0.0, kind)
        amps = np.random.default_rng(0).uniform(-1, 1, 12)  # own generator: keeps the later tests unchanged
        pre, cols = np.eye(3, dtype=complex), []
        for m, dm in zip(cells(coef, amps),
                         sum(k * amps[:, None, None] ** (k - 1) * coef[k] for k in range(1, DEG + 1))):
            cols.append(realify(np.linalg.solve(m @ pre, dm @ pre)))
            pre = m @ pre
        sv = np.linalg.svd(np.array(cols), compute_uv=False)
        rank = int((sv > 1e-9 * sv[0]).sum())
        print(f"   {kind}: E = 0, 12 cells at random amplitudes: rank {rank}, singular values "
              + " ".join(f"{x:.1e}" for x in sv[:9]))
        assert rank == expected


def cantor(n: tuple[int, ...]) -> np.ndarray:
    """4 sum_j d_j 3^-j - 1 with 30 random binary digits d_j, from tables for the first and the last 15 digits."""
    bits = np.arange(2 ** 15)[:, None] >> np.arange(15) & 1
    table = bits @ 3.0 ** -np.arange(1, 16)
    draw = RNG.integers(0, 2 ** 30, n)
    return 4 * (table[draw >> 15] + table[draw & 2 ** 15 - 1] * 3.0 ** -15) - 1


def to_ball(x: np.ndarray) -> np.ndarray:
    y = x @ QB  # rows: coordinates in the basis e+, e-, e0 (QB is real orthogonal)
    return y[..., 1:] / y[..., :1]


def from_ball(w: np.ndarray) -> np.ndarray:
    return np.concatenate([np.ones(w.shape[:-1] + (1,)), w], -1) @ QB.T


def push(coef: np.ndarray, amps: np.ndarray, w: np.ndarray) -> np.ndarray:
    """Image in the ball of the null line (1, w) under the cells with the given amplitudes (rows = samples)."""
    if jt.ENABLED:
        return to_ball(jt.cell_lines(coef, amps, from_ball(w), unit=False))
    vec = np.broadcast_to(from_ball(w), (amps.shape[0], 3)).astype(complex)
    for j in range(amps.shape[1]):
        vec = np.einsum("sij,sj->si", cells(coef, amps[:, j]), vec)
    return to_ball(vec)


def test_sublevel(energy: float, samples: int) -> None:
    coef = taylor(energy, "Q")
    for law in ("uniform", "Cantor"):
        theta = 1.0 if law == "uniform" else np.log(2) / np.log(3)
        slopes = []
        for trial in range(3):
            w = RNG.normal(size=2) + 1j * RNG.normal(size=2)
            w /= np.linalg.norm(w)  # a null line
            zeta = np.concatenate([push(coef, RNG.uniform(-1, 1, (CHUNK, 8)) if law == "uniform"
                                        else cantor((CHUNK, 8)), w)
                                   for _ in range(samples // CHUNK)])
            assert np.abs(np.linalg.norm(zeta, axis=1) - 1).max() < 1e-8  # null lines stay null at real energy
            u = zeta[trial]  # a point of the range: the worst case for the estimate
            dist = np.abs(1 - zeta @ u.conj())
            scale = np.median(dist)  # the spread of zeta; the t^(2 theta) regime starts near t = spread^2
            ts = scale * np.array([0.1, 0.03, 0.01, 0.003, 0.001])
            prob = np.array([(dist <= t).mean() for t in ts])
            local = np.diff(np.log(prob)) / np.diff(np.log(ts))
            slope = np.polyfit(np.log(ts[2:]), np.log(prob[2:]), 1)[0]
            slopes.append(slope)
            print(f"   {law}, w #{trial}: median distance {scale:.3f}; P(|1-u*zeta| <= t), t/median = 0.1 .. 0.001: "
                  + ", ".join(f"{p:.1e}" for p in prob) + f" ({(dist <= ts[-1]).sum()} hits); local slopes "
                  + ", ".join(f"{x:.2f}" for x in local)
                  + f"; fitted on the last three {slope:.2f} (2 theta = {2 * theta:.2f})")
        assert min(slopes) > 2 * theta - 0.3


def weyl_lines(coef: np.ndarray, left: np.ndarray, right: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Left Weyl jet at 0 (forward through the cells left of 0) and right one (backward through the cells right of
    0)."""
    # F(conj z)^-1 = B0 F(z)^* B0 by the mixed Lagrange identity.
    inverse = B0 @ coef.conj().transpose(0, 2, 1) @ B0
    if jt.ENABLED:  # the far cells first
        return tuple(jt.cell_lines(c, a[:, ::-1], QB[:, 0], unit=True) for c, a in ((coef, left), (inverse, right)))
    psi = np.broadcast_to(QB[:, 0], (left.shape[0], 3)).astype(complex)
    for j in range(left.shape[1] - 1, -1, -1):  # cell -j-1 .. -1: the far ones first
        psi = np.einsum("sij,sj->si", cells(coef, left[:, j]), psi)
        psi /= np.linalg.norm(psi, axis=1, keepdims=True)
    chi = np.broadcast_to(QB[:, 0], (right.shape[0], 3)).astype(complex)
    for j in range(right.shape[1] - 1, -1, -1):
        chi = np.einsum("sij,sj->si", cells(inverse, right[:, j]), chi)
        chi /= np.linalg.norm(chi, axis=1, keepdims=True)
    return psi, chi


def green_abs(psi: np.ndarray, chi: np.ndarray) -> np.ndarray:
    return np.abs(psi[:, 0]) * np.abs(chi[:, 0]) / np.abs(np.einsum("si,ij,sj->s", chi.conj(), B0, psi))


def test_mixed_energy() -> None:
    z = .7+.25j
    left = np.array([[-.3, .2, -.9]])
    right = np.array([[1.1, -.7, .5]])
    psi, chi = weyl_lines(taylor(z, "Q"), left, right)
    v = u = QB[:, 0].astype(complex)
    for a, b in zip(left[0, ::-1], right[0, ::-1], strict=True):
        v = direct(z, a, "Q") @ v
        u = np.linalg.solve(direct(z.conjugate(), b, "Q"), u)
    err = max(np.linalg.norm(psi[0]-v/np.linalg.norm(v)), np.linalg.norm(chi[0]-u/np.linalg.norm(u)))
    print(f"   Mixed energy, direct left and right solves {err:.2e}")
    assert err < 1e-10


def test_tail(samples: int, length: int, amp: float) -> None:
    for law in ("uniform", "Cantor"):
        theta = 1.0 if law == "uniform" else np.log(2) / np.log(3)
        slopes, conv = [], 0.0
        for e in (-0.7, 0.4, 0.7, 1.0):
            coef = taylor(e, "Q")

            def draw(n, law=law):
                return (amp * (RNG.uniform(-1, 1, n) if law == "uniform" else cantor(n)))
            left, right = draw((samples, 2 * length)), draw((samples, 2 * length))
            short = green_abs(*weyl_lines(coef, left[:, :length], right[:, :length]))
            g = green_abs(*weyl_lines(coef, left, right))
            conv = max(conv, np.median(np.abs(short / g - 1)))
            q = np.array([0.9, 0.97, 0.99, 0.997, 0.999])
            s = np.quantile(g, q)
            slope = np.polyfit(np.log(s[2:]), np.log(1 - q[2:]), 1)[0]
            slopes.append(slope)
            print(f"   {law}, E = {e}: quantiles 0.9 .. 0.999 of |G(0,0,E+i0)|: " + ", ".join(f"{x:.3g}" for x in s)
                  + f"; tail slope over the last three {slope:.2f} (regular-box reference {-2 * theta:.2f})")
        print(f"   {law}: median convergence L vs 2L {conv:.1e}")
        assert conv < 1e-6 and np.mean(slopes) < -2 * theta + 0.3  # single slopes rest on about 20 values
    # E = 0, where the free cell transfer is unipotent and the free Green function is infinite: not covered pointwise.
    left, right = RNG.uniform(-1, 1, (samples // 4, length)), RNG.uniform(-1, 1, (samples // 4, length))
    g = green_abs(*weyl_lines(taylor(0.0, "Q"), left, right))
    s = np.quantile(g, [0.9, 0.99, 0.999])
    print("   E = 0, amplitude 1: quantiles 0.9, 0.99, 0.999: " + ", ".join(f"{x:.3g}" for x in s)
          + f" (tail exponent about {np.log(10) / np.log(s[2] / s[1]):.2f}: an exceptional energy)")
    # The boundary value: |G(E + i delta)| -> |G(E + i0)| on the same cells.
    e = 0.7
    left, right = amp * RNG.uniform(-1, 1, (64, 800)), amp * RNG.uniform(-1, 1, (64, 800))
    g0 = green_abs(*weyl_lines(taylor(e, "Q"), left, right))
    errs = []
    for delta in (1e-2, 1e-3, 1e-4):
        gd = green_abs(*weyl_lines(taylor(e + 1j * delta, "Q"), left, right))
        errs.append(np.median(np.abs(gd / g0 - 1)))
    print("   E = 0.7: median |G(E+i delta)|/|G(E+i0)| - 1 for delta = 1e-2, 1e-3, 1e-4: "
          + ", ".join(f"{x:.1e}" for x in errs))
    assert errs[2] < errs[0] and errs[2] < 1e-3


def main() -> None:
    start = time.time()
    print("1. Lie algebra at alpha = 0 and at random amplitudes (E = 0.18)")
    test_lie(0.18)
    test_mixed_energy()
    print("1b. Energy zero for a bump in q1 alone: the symmetric square of SL(2, R)")
    test_zero_energy()
    print("2. Sublevel volume of the proof, block of 8 cells, E = 0.18")
    test_sublevel(0.18, 4_000_000)
    print("3. Tail of |G(0,0,E+i0)| for the random model, amplitudes up to 6")
    test_tail(samples=20000, length=300, amp=6.0)
    print(f"ALL PASS ({time.time() - start:.0f} s)")


if __name__ == "__main__":
    main()

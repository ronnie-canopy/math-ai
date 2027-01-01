"""Ergodic coefficients: the exponent w, the density of states and the Thouless formula (Proposition III.2.1).

For coefficients q_1, p of an ergodic family and Im z > 0 let psi_- be the Weyl solution (decaying at -infinity),
m = psi_-' / psi_- and w(z) = E[m(0, z)]. The proposition: w' = -E[G_H(0, 0, z)]; the Thouless formula
    w(z) = zeta_+(z) + int log(t - z) d(k - k_0)(t),
with k the density of states (the measure of E[G_H(0, 0, .)]) and k_0 that of i d^3;
on the real axis the integrated density of states relative to the free one is -(1/pi)(Im w - Im zeta_+).

Test with quasi-periodic coefficients q_1 = 2 cos 2 pi x + 1.5 cos 2 pi beta x,
p = sin 2 pi x + 0.7 cos(2 pi beta x + 0.3), beta = sqrt 2 (not periodic). E[.] is the average along one orbit, x in [0,
 L].
 A. w'(z) by finite differences of the orbit average against -<G_H(x, x, z)>, G_H = i psi conj(chi) / B(psi, chi) with
    chi in N_+(conj z); the difference is (S(L) - S(0)) / L with S bounded (the proof). For these coefficients the orbit
    averages converge fast. A separate short interval checks the endpoint term with normalized jets.
 B. The Thouless formula at complex z: w(z) - zeta_+(z) against (1/L_c) sum_j log((E_j - z) / (E_j^0 - z)),
    the eigenvalues of H and of i d^3 on a circle of length L_c = 408, paired in order,
    with beta replaced by 577/408 (an exact Fourier matrix of size 7201; the truncation leaves about 1e-6),
    against the orbit average for the same beta (five periods).
    With beta = sqrt 2 on the orbit the values differ by about 1e-5: |sqrt2 - 577/408| = 2e-6 moves w that much.
    Minus the imaginary part divided by pi is the relative integrated density of states smoothed by the Poisson kernel
    of width Im z. The limit Im z -> 0 (part (v)) is not tested separately: on this circle the eigenvalues are 0.2 apart
    near |lam| = 10, so a smaller width resolves single eigenvalues, not the density.
"""

import itertools

import julia_transfer as jt
import numpy as np
from check_boundary_xi import rhs
from lax3 import zeta_plus
from parallel import pmap
from scipy.integrate import simpson, solve_ivp

BETA = float(np.sqrt(2))
BETA_C, L_C = 577 / 408, 408  # the periodic approximant on the circle
TWO_PI = 2 * np.pi


def make_pot(beta: float, amp: float = 1.0, shift: float = 0.0):
    """q_1 = shift + amp (2 cos 2 pi x + 1.5 cos 2 pi beta x), p = amp (sin 2 pi x + 0.7 cos(2 pi beta x + 0.3))."""
    def q1(x):
        return shift + amp * (2 * np.cos(TWO_PI * x) + 1.5 * np.cos(TWO_PI * beta * x))

    def dq1(x):
        return amp * (-2 * TWO_PI * np.sin(TWO_PI * x) - 1.5 * TWO_PI * beta * np.sin(TWO_PI * beta * x))

    def p(x):
        return amp * (np.sin(TWO_PI * x) + 0.7 * np.cos(TWO_PI * beta * x + 0.3))
    return jt.attach((q1, dq1, p, None), (TWO_PI, TWO_PI * beta))


def b_form(u: np.ndarray, v: np.ndarray, q1: float) -> complex:
    """B(u, v) of Lemma 2.2 on jets: u'' conj v - u' conj v' + u conj v'' + q_1 u conj v. Arrays of jets have the
    derivatives in the first axis."""
    return u[2] * np.conj(v[0]) - u[1] * np.conj(v[1]) + u[0] * np.conj(v[2]) + q1 * u[0] * np.conj(v[0])


def run(z: complex, x_from: float, x_to: float, grid: np.ndarray, pot) -> tuple[np.ndarray, np.ndarray]:
    """The dominant solution of L_3 u = -i z u integrated from x_from to x_to (either direction): its normalized jets on
    `grid` and the increments of log u between consecutive grid points (continuous branch)."""
    zz = -1j * z
    rng = np.random.default_rng(1)
    y = rng.normal(size=3) + 1j * rng.normal(size=3)
    y /= np.linalg.norm(y)
    forward = x_to > x_from
    pts = np.sort(grid) if forward else np.sort(grid)[::-1]
    # warm up from x_from to the first grid point, in segments
    edges = np.arange(x_from, pts[0], 1.0 if forward else -1.0).tolist() + [pts[0]]
    if (eq := jt.equation(pot)) is not None:
        y = jt.line(eq, z, y, edges, rtol=1e-11)[0][-1]
        jets, dlog = jt.line(eq, z, y, pts, rtol=1e-11)
        assert np.max(np.abs(dlog.imag)) < 2.0, "steps too long for the argument"
        return (jets, dlog) if forward else (jets[::-1], -dlog[::-1])
    for lo, hi in itertools.pairwise(edges):
        s = solve_ivp(rhs, (lo, hi), y, args=(zz, pot), rtol=1e-11, atol=1e-13, method="DOP853")
        y = s.y[:, -1] / np.linalg.norm(s.y[:, -1])
    jets = np.empty((pts.size, 3), dtype=complex)
    dlog = np.empty(pts.size - 1, dtype=complex)
    jets[0] = y
    chunk = 20
    for i0 in range(0, pts.size - 1, chunk):
        sel = pts[i0: i0 + chunk + 1]
        s = solve_ivp(rhs, (sel[0], sel[-1]), jets[i0], args=(zz, pot), rtol=1e-11, atol=1e-13, method="DOP853",
                      t_eval=sel)
        u = s.y[0]
        steps = np.log(u[1:] / u[:-1])
        assert np.max(np.abs(steps.imag)) < 2.0, "steps too long for the argument"
        dlog[i0: i0 + sel.size - 1] = steps
        for k in range(1, sel.size):
            jets[i0 + k] = s.y[:, k] / np.linalg.norm(s.y[:, k])
    if not forward:
        jets, dlog = jets[::-1], -dlog[::-1]
    return jets, dlog


def orbit(args: tuple) -> tuple[complex, complex]:
    """(w_L(z), <G_H(x, x, z)>_L) on [0, L], or only w_L if `with_green` is False."""
    z, length, with_green, beta = args
    pot = make_pot(beta)
    grid = np.arange(0.0, length + 1e-9, 0.02)
    warm = 40.0
    psi, dlog = run(z, -warm, length, grid, pot)
    w = complex(np.sum(dlog)) / length
    if not with_green:
        return w, 0j
    chi, _ = run(np.conj(z), length + warm, 0.0, grid, pot)  # dominant backwards at conj z: spans N_+(conj z)
    q1 = pot[0](grid)
    g = 1j * psi[:, 0] * np.conj(chi[:, 0]) / b_form(psi.T, chi.T, q1)
    mean_g = complex(np.trapezoid(g, grid)) / length
    return w, mean_g


def endpoint_check() -> None:
    """Test the boundary correction in III.2.1(iii) before any averaging limit."""
    pot = make_pot(BETA)
    length, h = .73, 2.e-4
    grid = np.linspace(0, length, 401)
    for z in (2+1j, -6+.6j):
        psi, _ = run(z, -40., length, grid, pot)
        chi, _ = run(z.conjugate(), length+40., 0., grid, pot)
        q = pot[0](grid)
        g = 1j * psi[:, 0] * np.conj(chi[:, 0]) / b_form(psi.T, chi.T, q)
        derivatives = []
        for delta in (h, -h, 1j*h, -1j*h):
            u, logs = run(z+delta, -40., length, grid, pot)
            jets = u[[0, -1]]
            derivatives.append(np.r_[logs.sum(), (jets/jets[:, :1]).ravel()])
        dz = np.array([1, -1, -1j, 1j]) @ np.array(derivatives)/(4*h)
        dot = dz[1:].reshape(2, 3)
        # The first jet coordinate is identically one after normalization.
        s = 1j*g[[0, -1]]*(dot[:, 2]-dot[:, 1]*np.conj(chi[[0, -1], 1]/chi[[0, -1], 0]))
        residual = dz[0]+simpson(g, x=grid)
        err = abs(residual-(s[1]-s[0]))
        print(f"   z={z}, endpoint size {abs(residual):.3g}, corrected error {err:.3g}")
        assert abs(residual) > 1.e-4 and err < 2.e-8


def part_a() -> None:
    print("== A: w' = -E[G_H] along one orbit")
    h = 1e-3
    for z in (2.0 + 1.0j, -6.0 + 0.6j):
        out = {}
        for length in (500.0, 1000.0):
            jobs = [(z + d, length, False, BETA) for d in (h, -h, 1j * h, -1j * h)] + [(z, length, True, BETA)]
            res = pmap(orbit, jobs)
            dw = (res[0][0] - res[1][0] - 1j * (res[2][0] - res[3][0])) / (4 * h)
            g = res[4][1]
            out[length] = abs(dw + g)
            print(f"   z = {z}, L = {length:.0f}: w = {res[4][0]:.6f}, w' = {dw:.6f}, -<G> = {-g:.6f}, |w' + <G>| = {abs(dw + g):.1e}")
        assert out[500.0] < 1e-5 and out[1000.0] < 1e-5, out


# ---------------------------------------------------------------- the circle
def circle_eigenvalues(n_max: int, free: bool = False) -> np.ndarray:
    n = np.arange(-n_max, n_max + 1)
    k = TWO_PI * n / L_C
    if free:
        return k**3  # increasing in n
    h = np.diag(k**3).astype(complex)
    m1, m2 = L_C, round(BETA_C * L_C)  # 408 and 577: the Fourier indices of cos 2 pi x and cos 2 pi beta_c x
    q_hat = {m1: 1.0, -m1: 1.0, m2: 0.75, -m2: 0.75}
    p_hat = {m1: -0.5j, -m1: 0.5j, m2: 0.35 * np.exp(0.3j), -m2: 0.35 * np.exp(-0.3j)}
    idx = {v: i for i, v in enumerate(n)}
    for i, ni in enumerate(n):
        for m in set(q_hat) | set(p_hat):
            j = idx.get(ni - m)
            if j is None:
                continue
            h[i, j] += -q_hat.get(m, 0) * (k[j] + TWO_PI * m / L_C / 2) - p_hat.get(m, 0)
    assert np.allclose(h, h.conj().T)
    return np.linalg.eigvalsh(h)


def part_b(eig: np.ndarray, eig0: np.ndarray) -> None:
    print("\n== B: the Thouless formula at complex z")
    zs = [3.0 + 1.0j, -8.0 + 0.5j, 15.0 + 2.0j, 0.5 + 0.3j]
    # the same operator on both sides: beta = 577/408, period 408, orbit of five periods;
    # and beta = sqrt 2 for comparison
    res = pmap(orbit, [(z, 5 * L_C, False, BETA_C) for z in zs] + [(z, 2000.0, False, BETA) for z in zs])
    worst = 0.0
    for i, z in enumerate(zs):
        circle = complex(np.sum(np.log(eig - z) - np.log(eig0 - z))) / L_C
        left = res[i][0] - zeta_plus(z)
        irrational = res[len(zs) + i][0] - zeta_plus(z)
        worst = max(worst, abs(left - circle))
        print(f"   z = {z}: w - zeta_+ = {left:.7f}   circle {circle:.7f}   difference {abs(left - circle):.1e}"
              f"   (with sqrt 2 on the orbit: {irrational:.7f})")
    assert worst < 3e-6


def exponents(args: tuple) -> np.ndarray:
    """Lyapunov exponents at real lam over [0, length], by QR steps of length one (lam, length, beta, amp, shift)."""
    lam, length, beta, amp, shift = args
    pot = make_pot(beta, amp, shift)
    y = np.eye(3, dtype=complex)
    if (eq := jt.equation(pot)) is not None:
        return np.sort(jt.flow(eq, lam, y, np.arange(length + 1), rtol=1e-11)[1])[::-1]
    acc = np.zeros(3)
    for x0 in np.arange(0.0, length, 1.0):
        s = solve_ivp(rhs, (x0, x0 + 1.0), y.ravel(), args=(-1j * lam, pot), rtol=1e-11, atol=1e-13, method="DOP853")
        y, r = np.linalg.qr(s.y[:, -1].reshape(3, 3))  # rows: u, u', u''; columns: solutions
        acc += np.log(np.abs(np.diag(r)))
    return np.sort(acc / length)[::-1]


def part_c() -> None:
    print("\n== C: the Lyapunov exponents at real lam are gamma, 0, -gamma (Proposition III.2.2(i))")
    lams = np.arange(-30.0, 30.01, 5.0)
    e1, e2 = (pmap(exponents, [(float(v), length, BETA, 1.0, 0.0) for v in lams]) for length in (1000.0, 2000.0))
    g1, g2 = (np.max(np.abs(e[:, 1])) for e in (e1, e2))
    sums = max(np.max(np.abs(e.sum(axis=1))) for e in (e1, e2))
    print(f"   {lams.size} energies in [-30, 30]; gamma_1 + gamma_2 + gamma_3 = 0 to {sums:.0e} (det = 1);"
          f" gamma_1 in [{e2[:, 0].min():.3f}, {e2[:, 0].max():.3f}]")
    print(f"   max |gamma_2| = {g1:.1e} on [0, 1000] and {g2:.1e} on [0, 2000]: L |gamma_2| = {1000 * g1:.2f}, {2000 * g2:.2f},"
          " on the two sampled lengths")
    assert sums < 1e-9 and 1000 * g1 < 1 and 2000 * g2 < 1
    print("   q_1 shifted by 12, oscillation times 0.3: the free operator with q_1 = 12 has multiplicity three on |lam| < 16")
    lams = np.arange(-24.0, 24.01, 2.0)
    e = pmap(exponents, [(float(v), 2000.0, BETA, 0.3, 12.0) for v in lams])
    inner, outer = np.abs(lams) <= 14, np.abs(lams) >= 16
    print(f"   gamma_1 on [0, 2000]: at most {e[inner, 0].max():.1e} for |lam| <= 14, at least {e[outer, 0].min():.3f} for |lam| >= 16")
    assert e[inner, 0].max() < 2e-3 and e[outer, 0].min() > 0.03


def main() -> None:
    endpoint_check()
    part_a()
    eig, eig0 = circle_eigenvalues(n_max=3600), circle_eigenvalues(n_max=3600, free=True)
    part_b(eig, eig0)
    part_c()
    print("\nALL PASS")


if __name__ == "__main__":
    main()

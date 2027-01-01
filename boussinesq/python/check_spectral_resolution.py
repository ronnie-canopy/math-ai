"""The spectral resolution of H = i L_3 at all energies, when a symmetric operator Q commutes with H.

Paper 2, Proposition 5.6. Setting of Proposition 5.4: Q is formally symmetric, [Q, H] = 0, and on ker(H - lam) it
acts on jets by the matrix J(x, lam). Off the finite set of real lam where two eigenvalues eta of J coincide:

 S_1 (one real eta, with eigenfunction phi; a complex pair, with eigenfunctions psi and chi):
     B(psi, psi) = B(chi, chi) = B(phi, psi) = B(phi, chi) = 0,  B(psi, chi) != 0,  B(phi, phi) < 0.
     The Weyl solution psi_-(lam + i eps) tends to the eigenfunction psi of the pair, chi_+(lam - i eps) to chi, and
         (G(x, x', lam + i0) - conj(G(x', x, lam + i0))) / (2 pi i) = phi(x) conj(phi(x')) / (2 pi |B(phi, phi)|).
 S_3 (three real eta, eigenfunctions psi_1, psi_2, psi_3, orthogonal for B):
         (G(x, x', lam + i0) - conj(G(x', x, lam + i0))) / (2 pi i) = sum_k psi_k(x) conj(psi_k(x')) / (2 pi |B(psi_k,
         psi_k)|).

The two examples of check_commuting.py (genus 4 and genus 1, with W = wp(x + omega_3)). Tests:
 A. at real lam in S_1 and in S_3, with the eigenvectors of J (algebra only): the Gram matrix of B; which eigenvector
    the Weyl solutions at lam +- i eps tend to (Floquet solutions of the monodromy matrix);
 B. the left side above at lam + i eps, computed from the Weyl solutions and the jump of g'' (Lemma 2.3 only), against
    the right side computed from the eigenvectors of J, at several (x, x'), x != x' and x = x';
 C. independent of all formulas: H on a circle of length N * period in a Fourier basis, diagonalized;
    sum_j w(E_j) |<v_j, f>|^2  against  (1/2pi) int w(lam) sum_k |int conj(psi_k) f|^2 / |B(psi_k, psi_k)| dlam
    for smooth windows w with compact support inside S_1 or inside S_3, on circles of 40 and 320 periods.
"""

import itertools
import time

import julia_transfer as jt
import numpy as np
import sympy as sp
from check_commuting import (
    E3,
    EX1,
    EX2,
    G2,
    G3,
    PERIOD,
    Example,
    d,
    eta,
    exact_part,
    g2,
    g3,
    lam,
    w,
    wp,
)
from scipy.integrate import solve_ivp

EPS = 1e-7


class Numerics:
    def __init__(self, ex: Example) -> None:
        jm, char = exact_part(ex=ex)
        subs = {g2: G2, g3: G3, **ex.params}
        self.jet_fn = sp.lambdify((w, wp, lam), jm.subs(subs), "numpy")
        self.cubic = sp.lambdify(lam, sp.Poly(char.subs(subs), eta).all_coeffs(), "numpy")
        disc = sp.Poly(sp.discriminant(char, eta).subs(subs), lam)
        self.edges = sorted(float(r) for r in disc.nroots(n=30, maxsteps=200) if abs(sp.im(r)) < 1e-12)
        self.q1, self.dq1, self.p = (sp.lambdify((w, wp), f.subs(subs), "numpy") for f in (ex.q1, d(ex.q1), ex.p))

        if jt.ENABLED:  # the coefficients of the equation as a table on the interval used below
            def row(x):
                w0, w1 = path(x)
                return -1j * self.p(w0, w1) - 0.5 * self.dq1(w0, w1), -self.q1(w0, w1), 0.0
            path = solve_ivp(lambda x, v: [v[1], 6 * v[0] ** 2 - G2 / 2], (0, PERIOD), [E3, 0.0], rtol=1e-13,
                             atol=1e-14, method="DOP853", dense_output=True).sol
            cell = jt.table(row, 0.0, PERIOD, 16, tol=1e-10)
            self.eq = jt.Table(-2 * PERIOD, 3 * PERIOD, np.tile(cell.series, (5, 1, 1)))

    def state(self, x0: float) -> tuple[float, float]:
        """W(x0), W'(x0), with W(0) = e_3, W'(0) = 0."""
        if x0 == 0:
            return E3, 0.0
        s = solve_ivp(lambda x, v: [v[1], 6 * v[0] ** 2 - G2 / 2], (0, x0), [E3, 0.0], rtol=1e-13, atol=1e-14,
                      method="DOP853")
        return float(s.y[0, -1]), float(s.y[1, -1])

    def rhs(self, x: float, v: np.ndarray, z: complex) -> np.ndarray:
        w0, w1 = v[0].real, v[1].real
        a = np.array([[0, 1, 0], [0, 0, 1],
                      [z - 1j * self.p(w0, w1) - 0.5 * self.dq1(w0, w1), -self.q1(w0, w1), 0]], dtype=complex)
        return np.concatenate([[w1, 6 * w0**2 - G2 / 2], (a @ v[2:].reshape(3, -1)).ravel()])

    def transport(self, jets: np.ndarray, lam0: complex, a: float, b: float, t_eval: np.ndarray | None = None):
        """Solutions with the given jets (3 x k) at a, at b (or on the grid t_eval)."""
        w0, w1 = self.state(x0=a)
        if a == b:
            return jets
        if jt.ENABLED:
            grid = (a, b) if t_eval is None else t_eval
            out = jt.samples(self.eq, lam0, jets, grid, rtol=1e-12).transpose(1, 2, 0)
            return out[:, :, -1] if t_eval is None else out
        v0 = np.concatenate([[w0, w1], jets.astype(complex).ravel()])
        s = solve_ivp(self.rhs, (a, b), v0, args=(-1j * lam0,), rtol=1e-12, atol=1e-14, method="DOP853", t_eval=t_eval)
        k = jets.shape[1]
        return s.y[2:, -1].reshape(3, k) if t_eval is None else s.y[2:].reshape(3, k, -1)

    def bmat(self, x0: float) -> np.ndarray:
        return np.array([[self.q1(*self.state(x0=x0)), 0, 1], [0, -1, 0], [1, 0, 0]], dtype=complex)

    def floquet(self, lam0: complex, x0: float) -> tuple[np.ndarray, np.ndarray]:
        mono = self.transport(jets=np.eye(3), lam0=lam0, a=x0, b=x0 + PERIOD)
        return np.linalg.eig(mono)

    def eigen(self, lam0: float, x0: float) -> tuple[np.ndarray, np.ndarray]:
        """Eigenvalues eta and eigenvectors (jets at x0) of J(x0, lam0); real ones first."""
        etas, vecs = np.linalg.eig(self.jet_fn(*self.state(x0=x0), lam0))
        order = np.argsort(np.abs(etas.imag))
        return etas[order], vecs[:, order]

    def kernel(self, lam0: complex, x: float, xp: float) -> complex:
        """G_H(x, xp, lam0) for Im lam0 > 0, from the Weyl solutions (Floquet) and the jump of g''."""
        ev, er = self.floquet(lam0=lam0, x0=xp)
        evc, erc = self.floquet(lam0=np.conj(lam0), x0=xp)
        psi, chi = er[:, int(np.argmax(np.abs(ev)))], erc[:, int(np.argmin(np.abs(evc)))]
        b = complex(np.conj(chi) @ self.bmat(x0=xp) @ psi)
        w_left = 1j * np.conj(chi[0]) / b * psi
        jet = w_left if x <= xp else w_left + np.array([0, 0, -1j])
        return complex(self.transport(jets=jet[:, None], lam0=lam0, a=xp, b=x)[0, 0])

    def density(self, lam0: float, x: float, xp: float) -> complex:
        """Right side of the formula, from the eigenvectors of J at xp."""
        etas, vecs = self.eigen(lam0=lam0, x0=xp)
        bm = self.bmat(x0=xp)
        keep = range(3) if np.all(np.abs(etas.imag) < 1e-9) else [0]
        at_x = self.transport(jets=vecs, lam0=lam0, a=xp, b=x)
        total = 0j
        for k in keep:
            bkk = (np.conj(vecs[:, k]) @ bm @ vecs[:, k]).real
            total += at_x[0, k] * np.conj(vecs[0, k]) / abs(bkk)
        return total / (2 * np.pi)


def part_ab(num: Numerics) -> None:
    edges = num.edges
    inner = [a + t * (b - a) for a, b in itertools.pairwise(edges) for t in (0.3, 0.7)]
    outer = [edges[0] - 3.0, edges[-1] + 3.0, 3 * edges[0] - 10, 3 * edges[-1] + 10]
    worst_gram, worst_dens, worst_weyl, n1, n3 = 0.0, 0.0, 0.0, 0, 0
    for lam0 in sorted(inner + outer):
        x0 = 0.37
        etas, vecs = num.eigen(lam0=lam0, x0=x0)
        bm = num.bmat(x0=x0)
        gram = vecs.conj().T @ bm @ vecs  # gram[j, k] = B(v_k, v_j)
        scale = np.sqrt(np.outer(np.abs(np.diag(gram)), np.abs(np.diag(gram))))
        three = bool(np.all(np.abs(etas.imag) < 1e-9))
        ev, er = num.floquet(lam0=complex(lam0, EPS), x0=x0)
        evc, erc = num.floquet(lam0=complex(lam0, -EPS), x0=x0)
        psi_m, chi_p = er[:, int(np.argmax(np.abs(ev)))], erc[:, int(np.argmin(np.abs(evc)))]

        def which(v: np.ndarray, vecs: np.ndarray = vecs) -> tuple[int, float]:
            angles = [1 - abs(np.vdot(v, vecs[:, k])) / (np.linalg.norm(v) * np.linalg.norm(vecs[:, k]))
                      for k in range(3)]
            return int(np.argmin(angles)), float(min(angles))

        jm, am = which(psi_m)
        jc, ac = which(chi_p)
        worst_weyl = max(worst_weyl, am, ac)
        if three:
            n3 += 1
            off = max(abs(gram[j, k]) / scale[j, k] for j, k in itertools.combinations(range(3), 2))
            diag = np.diag(gram).real
            assert sum(diag > 0) == 1 and jm == jc == int(np.argmax(diag)), (lam0, diag, jm, jc)
            worst_gram = max(worst_gram, off)
            label = "S_3"
        else:
            n1 += 1
            # basis: 0 = phi (real eta), 1 and 2 = the pair; psi = the one the Weyl solution psi_- tends to
            assert jm in (1, 2) and jc == 3 - jm, (lam0, jm, jc)
            zero = [abs(gram[0, 0].imag), abs(gram[jm, jm]), abs(gram[jc, jc]), abs(gram[0, jm]), abs(gram[0, jc])]
            ref = abs(gram[jm, jc])
            worst_gram = max(worst_gram, max(zero) / max(ref, abs(gram[0, 0])))
            assert gram[0, 0].real < 0 and ref > 1e-6 * abs(gram[0, 0]), (lam0, gram)
            label = "S_1"
        for x, xp in ((0.37, 0.37), (0.1, 0.9), (1.4, 0.2), (-0.5, 0.6)):
            lhs = (num.kernel(lam0=complex(lam0, EPS), x=x, xp=xp)
                   - np.conj(num.kernel(lam0=complex(lam0, EPS), x=xp, xp=x))) / (2j * np.pi)
            rhs = num.density(lam0=lam0, x=x, xp=xp)
            worst_dens = max(worst_dens, abs(lhs - rhs) / abs(num.density(lam0=lam0, x=x, xp=x)))
        print(f"      lam = {lam0:9.4f} in {label}: Weyl solutions -> eigenvectors {jm}, {jc} (1 - cos {max(am, ac):.0e})")
    print(f"   A. {n1} points of S_1, {n3} of S_3: B-pattern to {worst_gram:.1e}; psi_- and chi_+ tend to the predicted"
          f" eigenvectors to {worst_weyl:.0e}")
    print(f"   B. the density formula at 4 pairs (x, x') each: relative difference {worst_dens:.1e}")
    assert n1 >= 4 and n3 >= 2 and worst_gram < 1e-6 and worst_dens < 1e-5 and worst_weyl < 1e-8


def fourier(values: np.ndarray, count: int) -> np.ndarray:
    c = np.fft.fft(values) / values.size
    return np.array([c[j % values.size] for j in range(-count, count + 1)])


def test_function(x: np.ndarray) -> np.ndarray:
    def bump(t: np.ndarray) -> np.ndarray:
        return np.exp(-(t**2) / (2 * 0.6**2))
    return bump(x - 0.5) + (0.5 - 0.8j) * bump(x + 1.3)


def window(lam0: np.ndarray, center: float, half: float) -> np.ndarray:
    t = (lam0 - center) / half
    out = np.zeros_like(t)
    inside = np.abs(t) < 1
    out[inside] = np.exp(1 - 1 / (1 - t[inside] ** 2))
    return out


def spectral_density(num: Numerics, lam0: float) -> float:
    """sum_k |int conj(psi_k) f|^2 / (2 pi |B(psi_k, psi_k)|), over the Floquet eigenfunctions of modulus one."""
    etas, vecs = num.eigen(lam0=lam0, x0=0.0)
    keep = range(3) if np.all(np.abs(etas.imag) < 1e-9) else [0]
    grid = np.linspace(0.0, PERIOD, 401)
    sol = num.transport(jets=vecs, lam0=lam0, a=0.0, b=PERIOD, t_eval=grid)[0]  # (3, 401)
    mono_diag = sol[:, -1] / vecs[0, :]  # multipliers
    simpson = np.full(grid.size, 2.0)
    simpson[1::2] = 4.0
    simpson[0] = simpson[-1] = 1.0
    simpson *= (grid[1] - grid[0]) / 3
    bm = num.bmat(x0=0.0)
    total = 0.0
    for k in keep:
        rho = mono_diag[k]
        fh = sum(np.conj(rho**n) * np.sum(simpson * np.conj(sol[k]) * test_function(grid + n * PERIOD))
                 for n in range(-5, 5))
        total += abs(fh) ** 2 / abs((np.conj(vecs[:, k]) @ bm @ vecs[:, k]).real)
    return total / (2 * np.pi)


def part_c(num: Numerics, windows: list[tuple[float, float]], copies: int, kmax: float) -> list[float]:
    length = copies * PERIOD
    n_max = int(kmax * length / (2 * np.pi))
    t0 = time.time()
    grid = np.linspace(0.0, PERIOD, 256, endpoint=False)
    s = solve_ivp(lambda x, v: [v[1], 6 * v[0] ** 2 - G2 / 2], (0, PERIOD), [E3, 0.0], rtol=1e-13, atol=1e-14,
                  method="DOP853", t_eval=grid)
    harmonics = 14
    q_hat = fourier(values=num.q1(s.y[0], s.y[1]), count=harmonics)
    p_hat = fourier(values=np.asarray(num.p(s.y[0], s.y[1]) + 0 * s.y[0], dtype=float), count=harmonics)
    assert max(abs(q_hat[0]), abs(q_hat[-1])) < 1e-12 * np.max(np.abs(q_hat)), q_hat[-1]
    k = 2 * np.pi * np.arange(-n_max, n_max + 1) / length
    h = np.diag(k**3).astype(complex)
    size = k.size
    for j in range(-harmonics, harmonics + 1):
        shift = j * copies
        rows = np.arange(max(0, shift), min(size, size + shift))
        cols = rows - shift
        h[rows, cols] += -0.5 * (k[rows] + k[cols]) * q_hat[j + harmonics] - p_hat[j + harmonics]
    assert np.max(np.abs(h - h.conj().T)) < 1e-9
    xs = np.linspace(-length / 2, length / 2, 16 * n_max, endpoint=False)
    f_coeff = np.exp(-1j * np.outer(k, xs)) @ test_function(xs) * (xs[1] - xs[0]) / np.sqrt(length)
    # The coefficients have period one, so modes couple only within a class modulo `copies` (a Bloch momentum).
    blocks = [np.arange(r, size, copies) for r in range(copies)]
    assert sum(np.count_nonzero(h[np.ix_(r, r)]) for r in blocks) == np.count_nonzero(h)
    solved = [(r, *np.linalg.eigh(h[np.ix_(r, r)])) for r in blocks]
    energies = np.concatenate([e for _, e, _ in solved])
    weight = np.concatenate([np.abs(vec.conj().T @ f_coeff[r]) ** 2 for r, _, vec in solved])
    print(f"   C. circle of length {copies} periods, {size} modes (|k| <= {kmax}); |f|^2 = {np.sum(np.abs(f_coeff) ** 2):.9f}"
          f"   ({time.time() - t0:.0f} s)")
    errors = []
    for center, half in windows:
        box = float(np.sum(window(lam0=energies, center=center, half=half) * weight))
        lams = np.linspace(center - half, center + half, 401)
        dens = np.array([spectral_density(num=num, lam0=float(x)) for x in lams[1:-1]])
        integrand = np.concatenate([[0.0], window(lam0=lams[1:-1], center=center, half=half) * dens, [0.0]])
        step = lams[1] - lams[0]
        line = float(step / 3 * (integrand[0] + integrand[-1] + 4 * np.sum(integrand[1:-1:2])
                                 + 2 * np.sum(integrand[2:-1:2])))
        etas, _ = num.eigen(lam0=center, x0=0.0)
        label = "S_3" if np.all(np.abs(etas.imag) < 1e-9) else "S_1"
        err = abs(box - line) / line
        errors.append(err)
        print(f"      window {center:7.3f} +- {half:.3f} in {label}: matrix {box:.10f}   formula {line:.10f}   relative {err:.1e}")
    return errors


def main() -> None:
    for ex, windows in (
        (EX1, [(0.0, 1.6), (22.64, 1.7), (10.0, 6.0), (-40.0, 10.0)]),
        (EX2, [(0.72, 1.0), (4.0, 1.5), (-3.0, 2.0)]),
    ):
        print(f"\n== {ex.name}")
        num = Numerics(ex=ex)
        print(f"   real roots of the discriminant: {np.round(num.edges, 4)}")
        part_ab(num=num)
        # the error of the matrix side decreases faster than any power of the length (smooth windows)
        coarse = part_c(num=num, windows=windows, copies=40, kmax=20.0)
        fine = part_c(num=num, windows=windows, copies=320, kmax=20.0)
        assert all(b < a / 20 for a, b in zip(coarse, fine, strict=True)) and max(fine) < 1e-4, (coarse, fine)
    print("\nALL PASS")


if __name__ == "__main__":
    main()

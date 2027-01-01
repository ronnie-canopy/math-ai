"""The spectrum at high energy for odd order n = 2k + 1 (Lemma VII.2.1 and Theorem VII.2.2), tested for n = 5 and
n = 7 and, as a check of the code, for n = 3 against the matrix of Lemma 2.2.

The example for n = 7 (added on 2026-12-16) is built by symmetric_operator from six periodic coefficients; its
signature is (3, 4) and sign B(phi, phi) = -1, the other case of the lemma than n = 5. Its tests are at
|lam| = 3e4 ... 3e7, and on a circle of 200 periods with windows at +/- 2e6.

H = i d^n + S, S formally symmetric of order <= n - 2. For n = 5 the example is
    H = i d^5 + (i/2)(a d^3 + d^3 a) + d b d + (i/2)(c d + d c) + e,
with real periodic a, b, c, e (period 1). Expanded, H = sum_j h_j d^j. The Lagrange form is B = -i [f, g], with the
bilinear concomitant [f, g] = sum_j sum_{m < j} (-1)^m f^(j-1-m) (h_j conj(g))^(m), so that
(H f) conj(g) - f conj(H g) = i B(f, g)'. Its matrix is the antidiagonal B_0, (B_0)_{ab} = (-1)^b for a + b = n - 1,
plus entries with a + b < n - 1; the signature is (k + 1, k) for even k and (k, k + 1) for odd k.

Theorem 8.2 at real lam with |lam| large: k multipliers outside the unit circle, one on it, k inside; B vanishes on
K^u (outside) and on K^ss (inside), the bounded Floquet solution phi is B-orthogonal to both, sign B(phi, phi) = (-1)^k;
    (G(x, x', lam + i0) - conj(G(x', x, lam + i0))) / (2 pi i) = phi(x) conj(phi(x')) / (2 pi |B(phi, phi)|),
and |phi(x)|^2 = (1/n) |lam|^(-(n-1)/n) (1 + o(1)) when |B(phi, phi)| = 1.

 A. the matrix of B: Hermitian, constant along solutions (M(conj lam)^* B M(lam) = B at complex lam), its signature;
    for n = 3 it equals the matrix of Lemma 2.2;
 B. at |lam| = 300 ... 3e5 for n = 5 (3000 for n = 3): the multiplier counts, the Gram matrix of B, the sign, |phi|^2;
 C. the Green's function at lam + 1e-8 i from Lemma 8.1(iii) (projectors onto N_- and N_+, no formula of Theorem 8.2)
    against the rank-one density, at several (x, x');
 D. independent of all formulas: H on a circle of 120 periods in a Fourier basis (|k| <= 24); sum_j w(E_j) |<v_j,
    f>|^2 against
    (1/2pi) int w |f_hat|^2 dlam with f_hat = int conj(phi) f, |B(phi, phi)| = 1, for windows at high energy.
"""

import math
from collections.abc import Callable
from functools import cached_property

import julia_transfer as jt
import numpy as np
from scipy.integrate import solve_ivp

TWO_PI = 2 * np.pi


def trig(c0: float, terms: list[tuple[float, int, str]]):
    """f(x) = c0 + sum A cos/sin(2 pi m x), with all derivatives: returns deriv(order) -> callable."""

    def deriv(order: int):
        def f(x):
            out = c0 * (order == 0) + 0 * np.asarray(x, dtype=float)
            for amp, m, kind in terms:
                w = TWO_PI * m
                phase = 0.0 if kind == "cos" else -np.pi / 2  # sin(t) = cos(t - pi/2)
                out = out + amp * w**order * np.cos(w * x + phase + order * np.pi / 2)
            return out

        return f

    return deriv


Trig = Callable[[int], Callable[[np.ndarray | float], np.ndarray]]  # order of the derivative -> that derivative


class Operator:
    """H = sum_j h_j(x) d^j with h_n = i; h_j given as functions with derivatives h_j^(r)."""

    def __init__(self, n: int, coeff, parts: dict[str, Trig] | None = None) -> None:
        self.n = n
        self.coeff = coeff  # coeff(j, r) -> callable, the r-th derivative of h_j
        self.parts: dict[str, Trig] = parts or {}  # the real coefficient functions the operator was built from

    @cached_property
    def equation(self) -> jt.Trig | None:
        """The equation for the Julia backend, or None without it or for coefficients of another form."""
        if not jt.ENABLED:
            return None
        try:
            return jt.periodic_fit(lambda x: self.companion(x, 0.0)[-1], sizes=(4, 16))
        except ValueError:
            return None

    def companion(self, x: float, lam: complex) -> np.ndarray:
        n = self.n
        a = np.zeros((n, n), dtype=complex)
        a[np.arange(n - 1), np.arange(1, n)] = 1
        # i u^(n) + sum_{j<n} h_j u^(j) = lam u
        for j in range(n - 1):
            a[n - 1, j] = -self.coeff(j, 0)(x) / 1j
        a[n - 1, 0] += lam / 1j
        return a

    def bmatrix(self, x: float) -> np.ndarray:
        """Matrix Bm with B(u, v) = conj(v_jet) @ Bm @ u_jet."""
        n = self.n
        bm = np.zeros((n, n), dtype=complex)
        for j in range(1, n + 1):
            for m in range(j):
                a = j - 1 - m
                for b in range(m + 1):  # (h_j conj g)^(m) = sum_b C(m, b) h_j^(m - b) conj(g)^(b)
                    hj = 1j if (j == n and m - b == 0) else (0 if j == n else self.coeff(j, m - b)(x))
                    bm[b, a] += (-1) ** m * math.comb(m, b) * hj
        return -1j * bm

    def transfer(self, lam: complex, a: float, b: float, jets: np.ndarray, t_eval=None):
        n = self.n
        k = jets.shape[1]
        if self.equation is not None and (t_eval is None or t_eval[0] == a):
            if a == b:
                return jets.astype(complex)
            if t_eval is None:
                return jt.step(self.equation, lam, jets, a, b, rtol=1e-12)
            return jt.samples(self.equation, lam, jets, t_eval, rtol=1e-12).transpose(1, 2, 0)

        def rhs(x, v):
            return (self.companion(x, lam) @ v.reshape(n, k)).ravel()

        s = solve_ivp(rhs, (a, b), jets.astype(complex).ravel(), rtol=1e-12, atol=1e-14, method="DOP853", t_eval=t_eval)
        return s.y[:, -1].reshape(n, k) if t_eval is None else s.y.reshape(n, k, -1)

    def floquet(self, lam: complex, x0: float):
        mono = self.transfer(lam, x0, x0 + 1.0, np.eye(self.n))
        ev, er = np.linalg.eig(mono)
        order = np.argsort(-np.abs(ev))
        return ev[order], er[:, order], mono


def example5() -> Operator:
    a = trig(1.0, [(2.0, 1, "cos"), (0.5, 2, "sin")])
    b = trig(0.5, [(1.5, 1, "sin")])
    c = trig(-1.0, [(2.0, 1, "cos"), (1.0, 2, "cos")])
    e = trig(0.3, [(3.0, 1, "sin")])

    def coeff(j: int, r: int):
        # h_3 = i a, h_2 = (3i/2) a' + b, h_1 = (3i/2) a'' + b' + i c, h_0 = (i/2) a''' + (i/2) c' + e
        if j == 3:
            return lambda x: 1j * a(r)(x)
        if j == 2:
            return lambda x: 1.5j * a(r + 1)(x) + b(r)(x)
        if j == 1:
            return lambda x: 1.5j * a(r + 2)(x) + b(r + 1)(x) + 1j * c(r)(x)
        if j == 0:
            return lambda x: 0.5j * a(r + 3)(x) + 0.5j * c(r + 1)(x) + e(r)(x)
        return lambda x: 0j

    return Operator(5, coeff, parts={"a": a, "b": b, "c": c, "e": e})


def example3() -> Operator:
    q = trig(0.4, [(2.0, 1, "cos"), (1.0, 2, "sin")])
    p = trig(1.0, [(1.5, 1, "sin")])

    def coeff(j: int, r: int):  # H = i d^3 + i q d + (i/2) q' - p
        if j == 1:
            return lambda x: 1j * q(r)(x)
        if j == 0:
            return lambda x: 0.5j * q(r + 1)(x) - p(r)(x)
        return lambda x: 0j

    return Operator(3, coeff, parts={"q": q})


def symmetric_operator(n: int, odd: dict[int, Trig], even: dict[int, Trig]) -> Operator:
    """H = i d^n + sum_r (i/2)(a_r d^r + d^r a_r) + sum_s d^s b_s d^s, with a_r = odd[r] (r odd) and b_s = even[s].

    By the Leibniz rule (i/2)(a d^r + d^r a) = i a d^r + (i/2) sum_{j<r} C(r, j) a^(r-j) d^j and
    d^s b d^s = sum_t C(s, t) b^(s-t) d^(s+t). Every term is formally symmetric for real a_r, b_s.
    """
    assert all(r % 2 == 1 and r <= n - 2 for r in odd) and all(2 * s <= n - 2 for s in even)
    terms: dict[int, list[tuple[complex, Trig, int]]] = {j: [] for j in range(n)}
    for r, a in odd.items():
        terms[r].append((1j, a, 0))
        for j in range(r):
            terms[j].append((0.5j * math.comb(r, j), a, r - j))
    for s, b in even.items():
        for t in range(s + 1):
            terms[s + t].append((complex(math.comb(s, t)), b, s - t))

    def coeff(j: int, r: int) -> Callable[[np.ndarray | float], np.ndarray]:
        return lambda x: sum((c * fn(shift + r)(x) for c, fn, shift in terms[j]), 0j * np.asarray(x, dtype=float))

    return Operator(n, coeff)


def example7() -> Operator:
    """H = i d^7 + (i/2)(a d^5 + d^5 a) + d^2 b d^2 + (i/2)(c d^3 + d^3 c) + d g d + (i/2)(h d + d h) + e."""
    return symmetric_operator(
        n=7,
        odd={5: trig(0.5, [(1.5, 1, "cos"), (0.5, 2, "sin")]),
             3: trig(-1.0, [(2.0, 1, "sin")]),
             1: trig(0.7, [(1.0, 1, "cos"), (1.0, 2, "cos")])},
        even={2: trig(0.5, [(1.0, 1, "sin")]),
              1: trig(-0.4, [(1.5, 2, "cos")]),
              0: trig(0.3, [(2.0, 1, "sin")])},
    )


def part_a() -> None:
    print("== A. the Lagrange form")
    op3 = example3()
    for x in (0.0, 0.3):
        lemma = np.array([[op3.parts["q"](0)(x), 0, 1], [0, -1, 0], [1, 0, 0]], dtype=complex)
        assert np.max(np.abs(op3.bmatrix(x) - lemma)) < 1e-13
    print("   n = 3: the matrix equals that of Lemma 2.2")
    # the general construction of symmetric_operator against the coefficients of example5, written out by hand
    op5 = example5()
    built = symmetric_operator(n=5, odd={3: op5.parts["a"], 1: op5.parts["c"]},
                               even={1: op5.parts["b"], 0: op5.parts["e"]})
    gap = max(abs(built.coeff(j, r)(x) - op5.coeff(j, r)(x)) for j in range(5) for r in range(3)
              for x in (0.0, 0.3, 0.71))
    print(f"   n = 5: symmetric_operator reproduces the coefficients of example5 and their derivatives to {gap:.0e}")
    assert gap < 1e-9
    for op in (op3, op5, example7()):
        n = op.n
        bm = op.bmatrix(0.2)
        # relative to the largest entry: for n = 7 the entries contain fifth derivatives of the coefficients
        size = max(1.0, float(np.max(np.abs(bm))))
        asym = float(np.max(np.abs(bm - bm.conj().T)))
        assert asym < 1e-13 * size, (asym, size)
        anti = np.array([[(-1) ** b if a + b == n - 1 else 0 for a in range(n)] for b in range(n)])
        above = max(abs(bm[b, a] - anti[b, a]) for a in range(n) for b in range(n) if a + b >= n - 1)
        eig = np.linalg.eigvalsh(bm)
        k = (n - 1) // 2
        expected = (k + 1, k) if k % 2 == 0 else (k, k + 1)
        assert above < 1e-13 and (int(np.sum(eig > 0)), int(np.sum(eig < 0))) == expected
        worst = 0.0
        for lam in (2 + 1j, -5 + 0.5j):
            m1 = op.transfer(lam, 0.2, 1.2, np.eye(n))
            m2 = op.transfer(np.conj(lam), 0.2, 1.2, np.eye(n))
            worst = max(worst, float(np.max(np.abs(m2.conj().T @ bm @ m1 - bm))) / size)
        print(f"   n = {n}: Hermitian, B - B_0 vanishes on and below the antidiagonal, signature {expected},"
              f" conserved to {worst:.0e} of the largest entry ({size:.3g})")
        assert worst < 1e-8


def part_bc(op: Operator) -> None:
    n = op.n
    k = (n - 1) // 2
    print(f"== B, C. n = {n}: multipliers, the form B, the density")
    worst_gram, worst_dens = 0.0, 0.0
    # the monodromy matrix grows like exp(Re zeta): |lam| is limited so that the smallest multiplier stays accurate
    sizes = {3: (300.0, 3000.0), 5: (300.0, 3000.0, 30000.0, 300000.0), 7: (3e4, 3e5, 3e6, 3e7)}
    lams = [s * m for m in sizes[n] for s in (1, -1)]
    for lam in lams:
        ev, er, _ = op.floquet(lam + 0j, 0.0)
        mods = np.abs(ev)
        assert np.all(mods[:k] > 1 + 1e-6) and abs(mods[k] - 1) < 1e-8 and np.all(mods[k + 1:] < 1 - 1e-6), mods
        bm = op.bmatrix(0.0)
        gram = er.conj().T @ bm @ er  # gram[i, j] = B(e_j, e_i)
        scale = float(np.max(np.abs(gram)))
        uu = np.max(np.abs(gram[:k, :k])) / scale
        ss = np.max(np.abs(gram[k + 1:, k + 1:])) / scale
        cu = max(np.max(np.abs(gram[k, :k])), np.max(np.abs(gram[k, k + 1:]))) / scale
        bphi = gram[k, k].real
        assert np.sign(bphi) == (-1) ** k, bphi
        worst_gram = max(worst_gram, uu, ss, cu)
        phi = er[:, k] / np.sqrt(abs(bphi))
        size = abs(phi[0]) ** 2 * n * abs(lam) ** ((n - 1) / n) - 1
        # Green's function at lam + i eps from Lemma 8.1(iii): projector onto N_+ along N_- at x'
        eps = 1e-8 * abs(lam)
        for x, xp in ((0.3, 0.3), (0.1, 0.6), (0.7, 0.25)):
            dens = density_from_projectors(op, lam + 1j * eps, x, xp)
            _, erx, _ = op.floquet(lam + 0j, xp)
            phix = erx[:, k] / np.sqrt(abs((erx[:, k].conj() @ op.bmatrix(xp) @ erx[:, k]).real))
            at_x = op.transfer(lam + 0j, xp, x, phix[:, None])[0, 0] if x != xp else phix[0]
            rhs = at_x * np.conj(phix[0]) / (2 * np.pi)
            worst_dens = max(worst_dens, abs(dens - rhs) / abs(phix[0]) ** 2 * 2 * np.pi)
        print(f"   lam = {lam:8.0f}: |rho| = {np.round(mods, 4)}; sign B(phi, phi) = {int(np.sign(bphi)):+d};"
              f" n |lam|^((n-1)/n) |phi|^2 - 1 = {size:+.2e}")
    print(f"   entries of B that should vanish, relative: {worst_gram:.1e}; density formula, relative: {worst_dens:.1e}")
    assert worst_gram < 1e-9 and worst_dens < 1e-5


def density_from_projectors(op: Operator, lam: complex, x: float, xp: float) -> complex:
    """(G(x, x') - conj(G(x', x))) / (2 pi i) at lam (Im lam > 0 small), G from Lemma 8.1(iii)."""

    def green(x1: float, x2: float) -> complex:
        ev, er, _ = op.floquet(lam, x2)
        out = np.abs(ev) > 1  # N_- at lam: multipliers outside the unit circle (decay at -infinity)
        inv = np.linalg.inv(er)
        e_n = np.zeros(op.n, dtype=complex)
        e_n[-1] = 1
        coeffs = inv @ e_n
        left = er[:, out] @ coeffs[out]  # (1 - P) e_n
        right = er[:, ~out] @ coeffs[~out]  # P e_n
        jet = 1j * left if x1 <= x2 else -1j * right
        return complex(op.transfer(lam, x2, x1, jet[:, None])[0, 0]) if x1 != x2 else complex(jet[0])

    return (green(x, xp) - np.conj(green(xp, x))) / (2j * np.pi)


def test_function(x: np.ndarray) -> np.ndarray:
    def bump(t: np.ndarray) -> np.ndarray:
        return np.exp(-(t**2) / (2 * 0.3**2))
    return bump(x - 0.2) + (0.5 - 0.8j) * bump(x + 0.7)


def f_hat(op: Operator, lam: float) -> complex:
    """int conj(phi) f for the bounded Floquet solution with |B(phi, phi)| = 1."""
    ev, er, _ = op.floquet(lam + 0j, 0.0)
    k = (op.n - 1) // 2
    rho, phi = ev[k], er[:, k] / np.sqrt(abs((er[:, k].conj() @ op.bmatrix(0.0) @ er[:, k]).real))
    grid = np.linspace(0.0, 1.0, 513)
    vals = op.transfer(lam + 0j, 0.0, 1.0, phi[:, None], t_eval=grid)[0, 0]
    weights = np.full(grid.size, 2.0)
    weights[1::2] = 4.0
    weights[0] = weights[-1] = 1.0
    weights *= (grid[1] - grid[0]) / 3
    return complex(sum(np.conj(rho**m) * np.sum(weights * np.conj(vals) * test_function(grid + m))
                       for m in range(-3, 3)))


WINDOWS = {3: ((400.0, 40.0), (-400.0, 40.0), (3000.0, 300.0), (-3000.0, 300.0)),
           5: ((3000.0, 300.0), (-3000.0, 300.0), (20000.0, 2000.0), (-20000.0, 2000.0)),
           7: ((2e6, 2e5), (-2e6, 2e5))}


def part_d(op: Operator, length: int, kmax: float) -> None:
    n = op.n
    n_max = int(kmax * length / TWO_PI)
    k = TWO_PI * np.arange(-n_max, n_max + 1) / length
    h = np.diag(1j * (1j * k) ** n).astype(complex)
    samples = np.arange(64) / 64
    harmonics = 8
    size = k.size
    for j in range(n - 1):
        c = np.fft.fft(op.coeff(j, 0)(samples)) / 64
        for m in range(-harmonics, harmonics + 1):
            shift = m * length
            rows = np.arange(max(0, shift), min(size, size + shift))
            cols = rows - shift
            h[rows, cols] += c[m % 64] * (1j * k[cols]) ** j
    assert np.max(np.abs(h - h.conj().T)) < 1e-8 * np.max(np.abs(h))
    energies, vectors = np.linalg.eigh(h)
    xs = np.linspace(-length / 2, length / 2, 16 * n_max, endpoint=False)
    f_coeff = np.exp(-1j * np.outer(k, xs)) @ test_function(xs) * (xs[1] - xs[0]) / np.sqrt(length)
    weight = np.abs(vectors.conj().T @ f_coeff) ** 2
    print(f"== D. n = {n}: H on a circle of {length} periods, {size} modes (|k| <= {kmax})")
    worst = 0.0
    for center, width in WINDOWS[n]:
        box = float(np.sum(np.exp(-((energies - center) ** 2) / (2 * width**2)) * weight))
        lams = np.linspace(center - 7 * width, center + 7 * width, 281)
        dens = np.array([abs(f_hat(op, float(x))) ** 2 for x in lams]) / (2 * np.pi)
        integrand = np.exp(-((lams - center) ** 2) / (2 * width**2)) * dens
        step = lams[1] - lams[0]
        line = float(step / 3 * (integrand[0] + integrand[-1] + 4 * np.sum(integrand[1:-1:2])
                                 + 2 * np.sum(integrand[2:-1:2])))
        err = abs(box - line) / line
        worst = max(worst, err)
        print(f"   window at {center:6.0f} (width {width:.0f}): matrix {box:.10f}   formula {line:.10f}   relative {err:.1e}")
    assert worst < 1e-7, worst


def main() -> None:
    part_a()
    part_bc(example3())
    part_bc(example5())
    part_d(example5(), length=120, kmax=24.0)
    part_bc(example7())
    part_d(example7(), length=200, kmax=24.0)
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""Part VII, Proposition 3.11(i): the matrix 2KB = P + P^dagger - 1 and local spectral masses at every energy.

(A) Random planes V (dimension p, B >= 0) and U (dimension p, B >= 0), nearly degenerate ones included:
    the eigenvalues of 2KB lie in [-1, 1], one is an eigenvalue of multiplicity at least p - q (minus one if q > p),
    and 4 k_j k_(n+1-j) <= 1.
(B) Exact symbolic identity behind the proof: (1-l) B(a,a) = l B(b,a) and -(1+l) B(b,b) = l B(a,b).
(C) H = i L_3 with constant q_1 and random piecewise constant p, q_0 = i p:
    K at complex energies from the transfer matrices, and the spectral matrix of a window [E-r,
    E+r] by integration of K/pi. In coordinates where B = diag(1,-1,-1) the eigenvalues
    m_1 >= m_2 >= m_3 of the window satisfy m_j m_(4-j) <= r^2 and m_1 >= r/pi.
"""
import numpy as np
import sympy as sp
from scipy.linalg import expm

rng = np.random.default_rng(7)


def contraction(a, b):
    g = rng.normal(size=(a, b)) + 1j * rng.normal(size=(a, b))
    u, s, v = np.linalg.svd(g, full_matrices=False)
    return u @ np.diag(1 - 10.0 ** (-rng.uniform(0, 4, len(s)))) @ v


def part_a():
    top = far = prod = big = 0.0
    for _ in range(3000):
        p, q = [(2, 1), (3, 2), (2, 2), (4, 1), (4, 3)][rng.integers(5)]
        n = p + q
        j = np.diag([1.0] * p + [-1.0] * q)
        k = contraction(q, p)
        m = contraction(p, q)
        if rng.random() < 0.7:                                 # the two planes nearly share isotropic vectors
            m = k.conj().T + 10.0 ** (-rng.uniform(0, 4)) * m
            m /= max(1.0, np.linalg.norm(m, 2) / (1 - 1e-4))
        t = np.block([[np.eye(p), m], [k, np.eye(q)]])          # V and the decaying space U^perp
        proj = t @ np.diag([1.0] * p + [0.0] * q) @ np.linalg.inv(t)
        s = proj + j @ proj.conj().T @ j - np.eye(n)
        ev = np.linalg.eigvals(s)
        top = max(top, abs(ev).max())
        if p > q:
            far = max(far, np.sort(abs(ev - 1))[p - q - 1])
        kap = s @ j / 2
        w = np.linalg.eigvalsh((kap + kap.conj().T) / 2)
        prod, big = max(prod, (4 * w * w[::-1]).max()), max(big, w[-1])
    print(f"(A) largest |eigenvalue| {top:.9f}, distance of 1 from the spectrum {far:.1e}, max 4 k_j k_(n+1-j) {prod:.9f}, largest k_1 {big:.0f}")
    return top < 1 + 1e-6 and far < 1e-6 and prod < 1 + 1e-6


def part_b():
    n, p = 3, 2
    j = sp.diag(1, 1, -1)
    v = sp.Matrix([[1, 0], [0, 1], [sp.Rational(1, 3), sp.I / 5]])
    u = sp.Matrix([sp.Rational(1, 7), sp.Rational(2, 5) - sp.I / 3, 1])
    t = v.row_join(u)
    proj = t * sp.diag(1, 1, 0) * t.inv()
    w = 2 * j * ((proj + j * proj.H * j - sp.eye(n)) * j / 2) * j                       # 2BKB
    x = sp.Matrix(sp.symbols("x1:4", real=True))
    a, b = proj * x, x - proj * x
    ok = sp.simplify((a.H * w * x - a.H * j * a)[0]) == 0 and sp.simplify((b.H * w * x + b.H * j * b)[0]) == 0
    print("(B) 2BKB pairs x with Px as B(a,a) and with x - Px as -B(b,b):", ok, "for signature", (p, n - p))
    return ok


def flux(q1):
    return np.array([[q1, 0, 1], [0, -1, 0], [1, 0, 0]], complex)


def generator(z, q1, p):
    return np.array([[0, 1, 0], [0, 0, 1], [-1j * z - 1j * p, -q1, 0]], complex)        # i(u''' + q1 u' + i p u) = z u


def kappa(z, left, right, end_l, end_r):
    tl = tr = np.eye(3, dtype=complex)
    for q1, p, d in left:
        tl = expm(-d * generator(z, q1, p)) @ tl
    for q1, p, d in right:
        tr = expm(d * generator(z, q1, p)) @ tr
    w, v = np.linalg.eig(generator(z, *end_l))
    gl = np.linalg.solve(tl, v[:, w.real > 0])
    w, v = np.linalg.eig(generator(z, *end_r))
    gr = np.linalg.solve(tr, v[:, w.real < 0])
    assert gl.shape[1] == 1 and gr.shape[1] == 2
    t = np.hstack([gl, gr])
    return t @ np.diag([1, 0, 0]) @ np.linalg.inv(t)


def part_c():
    j = np.diag([1.0, -1.0, -1.0])                              # signature (1, 2) in order three
    top = prod = far = 0.0
    low = np.inf
    nodes, weights = np.polynomial.legendre.leggauss(300)
    for _ in range(10):
        q1 = rng.uniform(-2, 2)                                 # q_1 constant, p piecewise constant
        b = flux(q1)
        w, v = np.linalg.eigh(b)
        order = np.argsort(-w)
        c = (np.sqrt(abs(w[order]))[:, None]) * v[:, order].conj().T                      # B = C* J C
        assert np.allclose(c.conj().T @ j @ c, b)
        cells = [[(q1, rng.uniform(-3, 3), rng.uniform(0.3, 1.5)) for _ in range(3)] for _ in range(2)]
        ends = [(q1, rng.uniform(-3, 3)) for _ in range(2)]
        energy = rng.uniform(-3, 3)

        def full(z, cells=cells, ends=ends, b=b):
            proj = kappa(z, *cells, *ends)
            return proj + np.linalg.solve(b, proj.conj().T @ b) - np.eye(3)

        for r in (0.3, 0.03):
            ev = np.linalg.eigvals(full(energy + 1j * r))
            top, far = max(top, abs(ev).max()), max(far, abs(ev + 1).min())
            window = sum(wt * r * full(energy + r * x + 1e-9j)
                         for x, wt in zip(nodes, weights)) @ np.linalg.inv(b) / (2 * np.pi)
            window = c @ window @ c.conj().T
            m = np.linalg.eigvalsh((window + window.conj().T) / 2)
            prod, low = max(prod, abs(m * m[::-1]).max() / r ** 2), min(low, m[-1] / r)
    print(f"(C) order three: largest |eigenvalue| at complex energies {top:.9f}, distance of -1 {far:.1e}")
    print(f"    windows: max m_j m_(4-j)/r^2 {prod:.4f} (bound 1), min m_1/r {low:.4f} (bound {1 / np.pi:.4f})")
    return top < 1 + 1e-8 and far < 1e-8 and prod <= 1 and low >= 1 / np.pi - 1e-6


if __name__ == "__main__":
    ok = [part_a(), part_b(), part_c()]
    print("ALL PASS" if all(ok) else f"FAIL {ok}")
    raise SystemExit(0 if all(ok) else 1)

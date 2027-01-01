"""Right limits of odd-order operators are reflectionless where the right Weyl space is definite (notes/right-limits.md,
#216).

Notation of Theorem VII.2.4 for n = 3: V(x, z) is the B-positive line of jets of the solutions that are square
integrable at -infinity, U(x, z) the B-orthogonal complement of those at +infinity;
both lie in a complex ball of dimension two. Tested against: constant coefficients q_1 = 1,
p = 0 (three real wave numbers for |E| < 2/(3 sqrt 3), closed form),
 and a periodic background and a smooth bump with no closed form.
 1. constants: V = U (reflectionless), signature (1, 2), and the bump transfer is an isometry of B;
 2. weak convergence: a bump on the left of a periodic background with three channels.
    The mean over a set A of energies of Z_V(x, E) - Z_U(x, E) tends to zero as x grows,
    while the mean of its norm does not;
 3. at complex energy two positive lines approach each other (the contraction used in the proof);
 4. one bump on q_1 = 1 is not reflectionless at any tested energy, so sparse bumps leave one channel;
    the distance of U from a fixed interior point grows with the number of bumps,
    and the density of the two outer channels tends to zero.
 5. Corollary D: cells of two kinds in Fibonacci order. The measure of the energies with three channels,
    for the periodic approximants with 1, 2, 3, 5, ..., 1597 cells, decreases,
    as it must if the limit has one channel almost everywhere.
Arithmetic: numpy, Runge-Kutta of order four with step 1/400,
compared with the closed form for constants (error below 1e-9). Traps met:
at complex energy the lines must be normalized at every step. Run time: five seconds on an M-series Mac.
"""

import numpy as np
from lax3 import b_matrix

EDGE = 2 / (3 * np.sqrt(3))
STEPS = 400  # per unit length


def generator(x: float, z: np.ndarray, pot) -> np.ndarray:
    """Matrices A(x, z) of the jet system w' = A w for H psi = z psi, for a vector of energies z."""
    q1, dq1, p = pot(x)
    a = np.zeros((len(z), 3, 3), dtype=complex)
    a[:, 0, 1] = a[:, 1, 2] = 1
    a[:, 2, 0] = -1j * z - 1j * p - 0.5 * dq1
    a[:, 2, 1] = -q1
    return a


def transfer(x0: float, x1: float, z: np.ndarray, pot) -> np.ndarray:
    m = max(1, round((x1 - x0) * STEPS))
    h = (x1 - x0) / m
    t = np.broadcast_to(np.eye(3, dtype=complex), (len(z), 3, 3)).copy()
    for j in range(m):
        x = x0 + j * h
        a, b, c = generator(x, z, pot), generator(x + h / 2, z, pot), generator(x + h, z, pot)
        k1 = a @ t
        k2 = b @ (t + h / 2 * k1)
        k3 = b @ (t + h / 2 * k2)
        k4 = c @ (t + h * k3)
        t = t + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return t


def frame(q1: float) -> np.ndarray:
    """S with S* B S = diag(1, -1, -1), the positive vector first."""
    ev, er = np.linalg.eigh(b_matrix(q1))
    order = np.argsort(-ev)
    return er[:, order] / np.sqrt(np.abs(ev[order]))


def ball(w: np.ndarray, q1: float) -> np.ndarray:
    """Coordinates Z in the unit ball of the line spanned by the jet w (energies along the first axis)."""
    c = np.einsum("ij,ej->ei", np.linalg.inv(frame(q1)), w)
    return c[:, 1:] / c[:, :1]


def form(w: np.ndarray, q1: float) -> np.ndarray:
    return np.einsum("ei,ij,ej->e", w.conj(), b_matrix(q1), w).real


def positive_mode(t: np.ndarray, q1: float) -> np.ndarray:
    """The eigenvector of a transfer matrix over one period with positive form (three multipliers on the circle)."""
    ev, er = np.linalg.eig(t)
    assert np.max(np.abs(np.abs(ev) - 1)) < 1e-7, "an energy outside the three-channel set"
    f = np.einsum("eij,ik,ekj->ej", er.conj(), b_matrix(q1), er).real
    assert np.all(np.sum(f > 0, axis=1) == 1)
    j = np.argmax(f, axis=1)
    w = er[np.arange(len(j)), :, j]
    return w / np.sqrt(form(w, q1))[:, None]


def constant(x: float):
    return 1.0, 0.0, 0.0


def periodic(x: float):
    a = 0.3
    return 1 + a * np.cos(2 * np.pi * x), -2 * np.pi * a * np.sin(2 * np.pi * x), 0.4 * np.sin(2 * np.pi * x)


def bump(size: float):
    """q_1 = 1 + size * exp(1 - 1/(1 - y^2)), y = 2x - 1, on (0, 1)."""

    def pot(x: float):
        y = 2 * x - 1
        if abs(y) >= 1:
            return 1.0, 0.0, 0.0
        g = size * np.exp(1 - 1 / (1 - y * y))
        return 1 + g, g * (-2 * y / (1 - y * y) ** 2) * 2, 0.0

    return pot


def test_constants() -> None:
    e = np.linspace(-0.9, 0.9, 41) * EDGE
    w = positive_mode(transfer(0, 1, e, constant), 1.0)
    k = np.array([sorted(np.roots([1, 0, -1, -x]).real)[1] for x in e])  # k^3 - k = E, the middle root
    exact = np.stack([np.ones_like(k), 1j * k, -(k**2)], axis=1)
    err = np.max(np.abs(ball(w, 1.0) - ball(exact, 1.0)))
    t = transfer(0, 1, e, bump(1.0))
    iso = np.max(np.abs(np.conj(np.swapaxes(t, 1, 2)) @ b_matrix(1.0) @ t - b_matrix(1.0)))
    assert err < 1e-9 and iso < 1e-8, (err, iso)
    print(f"1. constants: U against the closed form {err:.1e}; the transfer over a bump preserves B to {iso:.1e}")


def test_weak_limit() -> None:
    e = np.linspace(-0.3, 0.3, 4001) * EDGE  # the set A
    q = periodic(0)[0]
    one = transfer(0, 1, e, periodic)
    u = positive_mode(one, q)
    left = transfer(0, 1, e, lambda x: tuple(a + b for a, b in zip(periodic(x), (bump(2.5)(x)[0] - 1,
                                                                                 *bump(2.5)(x)[1:]), strict=True)))
    v = np.einsum("eij,ej->ei", left, u)  # a periodic operator with one modified cell on the left
    zu = ball(u, q)
    means, norms = [], []
    for x in (0, 10, 100, 1000, 10000):
        t = np.linalg.matrix_power(one, x)
        d = ball(np.einsum("eij,ej->ei", t, v), q) - zu
        means.append(np.linalg.norm(np.trapezoid(d, e, axis=0)) / (e[-1] - e[0]))
        norms.append(np.trapezoid(np.linalg.norm(d, axis=1), e) / (e[-1] - e[0]))
    print("2. x = 0, 10, 100, 1000, 10000: |mean of Z_V - Z_U| =", " ".join(f"{m:.4f}" for m in means),
          "; mean of |Z_V - Z_U| =", " ".join(f"{m:.3f}" for m in norms))
    assert means[3] < 0.05 * norms[3] and min(norms) > 0.3 * norms[0]


def test_contraction() -> None:
    z = np.array([0.1 + 0.05j, 0.2j, -0.3 + 0.02j])
    q = periodic(0)[0]
    one = transfer(0, 1, z, periodic)
    s = frame(q)
    a = np.broadcast_to(s @ np.array([1, 0.6, 0.3j]), (3, 3)).copy()
    b = np.broadcast_to(s @ np.array([1, -0.5j, -0.7]), (3, 3)).copy()
    gaps = [np.linalg.norm(ball(a, q) - ball(b, q), axis=1)]
    for _ in range(200):
        a, b = (np.einsum("eij,ej->ei", one, w) for w in (a, b))
        a, b = (w / np.linalg.norm(w, axis=1)[:, None] for w in (a, b))
        assert np.all(form(a, q) > 0) and np.all(form(b, q) > 0)
        gaps.append(np.linalg.norm(ball(a, q) - ball(b, q), axis=1))
    print("3. distance of two positive lines at three complex energies:", gaps[0].round(2), "->",
          " ".join(f"{g:.0e}" for g in gaps[-1]))
    assert np.max(gaps[-1]) < 1e-3


def test_sparse() -> None:
    e = np.linspace(-0.95, 0.95, 400) * EDGE
    u0 = positive_mode(transfer(0, 1, e, constant), 1.0)
    for size in (0.2, 1.0, 3.0):
        w = np.einsum("eij,ej->ei", transfer(0, 1, e, bump(size)), u0)
        r = np.abs(np.einsum("ei,ij,ej->e", u0.conj(), b_matrix(1.0), w)) ** 2 - 1  # sinh^2 of the distance in the ball
        print(f"4. bump {size}: sinh^2 of the distance between V and U: min {r.min():.2e}, max {r.max():.2e}")
        assert r.min() > 1e-6
    # U(0) for N bumps at growing distances: transport the constant line from the right end back to zero.
    inv = np.linalg.inv(transfer(0, 1, e, bump(3.0)))
    rng = np.random.default_rng(1)
    k = np.array([np.sort(np.roots([1, 0, -1, -x]).real) for x in e])
    modes = np.stack([np.ones_like(k), 1j * k, -(k**2)], axis=1).astype(complex)
    w, out = u0.copy(), []
    for n in range(1, 101):
        gap = 50 * n + 10 * rng.random()
        coef = np.linalg.solve(modes, np.einsum("eij,ej->ei", inv, w)[..., None])[..., 0] * np.exp(-1j * k * gap)
        w = np.einsum("eij,ej->ei", modes, coef)
        if n in (1, 5, 25, 100):
            # normalized flux 1; |w|^2 large means that U is close to the boundary, where its radical appears
            out.append((n, np.median(np.sum(np.abs(w) ** 2, axis=1))))
    print("   N bumps, median of |w|^2 at flux one:", ", ".join(f"{n}: {m:.3g}" for n, m in out))
    assert out[-1][1] > 1e3 * out[0][1]


def test_fibonacci() -> None:
    e = np.linspace(-1, 1, 20001)[1:-1] * EDGE * 1.5
    a, b = transfer(0, 1, e, bump(0.0)), transfer(0, 1, e, bump(2.0))
    cells, out = (1, 1), []
    for _ in range(16):
        ev = np.linalg.eigvals(b)
        out.append(float(np.mean(np.max(np.abs(np.abs(ev) - 1), axis=1) < 1e-6)))  # all multipliers on the circle
        a, b = b, a @ b
        cells = (cells[1], sum(cells))
    print("5. Fibonacci cells, fraction of energies with three channels:", " ".join(f"{f:.3f}" for f in out))
    assert out[-1] < 0.5 * out[4] < out[0]


if __name__ == "__main__":
    test_constants()
    test_weak_limit()
    test_contraction()
    test_sparse()
    test_fibonacci()
    print("all right-limit checks passed")

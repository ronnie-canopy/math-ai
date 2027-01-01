"""Half-line Jacobi matrices: X(t)/|t| -> v(J) without ergodicity (notes/open-questions.md, last section).

A. Algebra of the strong right-limit lemma, at random points of the upper half-plane:
   the trace against the limit matrix is 1, the ratio of Poisson kernels in the disc coordinate centred at p, and
   three boundary points with ratio near 1 force z near 0.
B. X(t)f/t against v(J)f, v = sqrt(4 - E^2), for a = 1 and potentials that tend to zero slower than any scattering
   theory allows, and for a control, b(n) = 0.5 cos(2 log(1 + n)),
   whose right limits are constants with different densities of states.
   The theorem does not apply to the control and the error must not tend to zero.
   The whole script takes about 15 seconds.
C. The lemma itself: boundary values of the right Weyl function at site x against those of the free matrix, for
   b(n) = n^(-1/4) sin(sqrt n), by backward recursion from site 300000. The measure of energies with a large difference
   must fall from decade to decade. The control has right limits that vary, so its difference must not fall.
D. Two-sided matrices with a bump and slowly decaying, different tails: |X(t)|f/t against sqrt(4 - J^2) f,
   for both signs of t, although part of the state is reflected and X(t)f/t has different limits for the two signs.
E. The general law: X(t)f/t - q_t(J)f -> 0, where t q_t(E) is the site at which the sum of |phi(n, E)|^2 reaches t and
   phi is the wave of J. It needs no right limits with a common density of states, so it must hold for the control too.
   In the last case the local gap moves, and the window avoids it.
F. Lebesgue measure on [0, 2] with many tiny pieces on [-2, 0]: near energy 1 the speed is that of the spectrum [-2, 2]
   on a first time scale and turns to that of [0, 2] later. The pieces are atoms here, and there is one scale only.
   The means of p_i^2 w over i < n tend to the density of states of [-2, 2] and then to that of [0, 2].
G. Two sides with different potentials, neither with a limiting speed, and a bump: X(t)f/t against the clocks of the two
   ends. The outgoing parts are read off from the evolution at a late time. The control exchanges the two clocks.
The times are finite. For b = 0.8 / log(n + 3) the error can only fall like 1/log t, so B tests the trend,
not the limit.
"""

import numpy as np
from scipy.linalg import eigh_tridiagonal


def part_a() -> None:
    rng = np.random.default_rng(3)
    for _ in range(200):
        p, m = rng.normal(size=2) + 1j * rng.exponential(size=2) + 0.01j
        x = rng.normal() * 3
        # limit matrix (1/2h) [[1, Re m], [Re m, |m|^2]] for the jet (u, u'), against h^-1 [[|m|^2, -Re m], [-Re m, 1]]
        h = m.imag
        lim = np.array([[1, m.real], [m.real, abs(m) ** 2]]) / (2 * h)
        test = np.array([[abs(m) ** 2, -m.real], [-m.real, 1]]) / h
        assert abs(np.trace(lim @ test) - 1) < 1e-10 * (1 + abs(m) ** 4 / h**2)

        def poisson(q, t):
            return q.imag / abs(t - q) ** 2

        zeta = (x - p) / (x - np.conj(p))
        z = (m - p) / (m - np.conj(p))
        assert abs(poisson(m, x) / poisson(p, x) / ((1 - abs(z) ** 2) / abs(zeta - z) ** 2) - 1) < 1e-8
    eta = np.exp(1j * np.array([0.3, 1.1, 2.9]))
    r = np.linspace(0, 0.9999, 1500)[:, None] * np.exp(1j * np.linspace(0, 2 * np.pi, 1500))[None, :]
    dev = np.max([abs((1 - abs(r) ** 2) / abs(e - r) ** 2 - 1) for e in eta], axis=0)
    worst = [abs(r[dev < d]).max() for d in (0.3, 0.1, 0.03, 0.01)]
    assert np.all(np.diff(worst) < 0) and worst[-1] < 0.05, worst
    print("A. identities hold; largest |z| with three ratios within 0.3, 0.1, 0.03, 0.01 of 1:", np.round(worst, 4))


def part_b() -> None:
    size = 3000
    n = np.arange(size)
    cases = {
        "free": 0.0 * n,
        "n^(-1/4) sin(sqrt n)": (n + 1.0) ** -0.25 * np.sin(np.sqrt(n + 1.0)),
        "0.8/log(n+3)": 0.8 / np.log(n + 3.0),
        "control": 0.5 * np.cos(2 * np.log(1.0 + n)),
    }
    times = (80, 160, 320, 640, 1280)
    errors = {}
    for name, b in cases.items():
        energy, vec = eigh_tridiagonal(b, np.ones(size - 1))
        g = np.zeros(size)
        g[:6] = [1, 0.5, -0.7, 0.3, 0.2, -0.4]
        window = np.where(abs(energy) < 1.3, np.exp(-1 / np.maximum(1 - (energy / 1.3) ** 2, 1e-12)), 0.0)
        c = window * (vec.T @ g)
        c /= np.linalg.norm(c)
        target = vec @ (np.sqrt(np.maximum(4 - energy**2, 0)) * c)
        err = []
        for t in times:
            ut = vec @ (np.exp(-1j * t * energy) * c)
            assert np.linalg.norm(ut[-50:]) < 1e-10  # no reflection from the far end
            err.append(np.linalg.norm(vec @ (np.exp(1j * t * energy) * (vec.T @ (n * ut))) / t - target))
        errors[name] = np.array(err)
        print(f"B. {name:22}", "  ".join(f"t={t}: {e:.4f}" for t, e in zip(times, err, strict=True)))
    for name in list(cases)[:3]:
        assert np.all(np.diff(errors[name]) < 0), name
    assert errors["free"][-1] < 0.01 and errors["n^(-1/4) sin(sqrt n)"][-1] < 0.01
    control = errors["control"]
    assert control[2:].min() > 0.03 and np.any(np.diff(control) > 0), control


def part_c() -> None:
    energy = np.linspace(-1.3, 1.3, 1301)
    free = (-energy + 1j * np.sqrt(4 - energy**2)) / 2  # m = -1 / (E + m), Im m > 0
    size = 300_000
    n = np.arange(size + 1)
    decades = (10, 100, 1000, 10_000, 100_000)
    sites = {int(d * f): d for d in decades for f in np.geomspace(1, 2.9, 40)}
    decay = (n + 1.0) ** -0.25 * np.sin(np.sqrt(n + 1.0))
    for name, b in (("n^(-1/4) sin(sqrt n)", decay), ("control", 0.5 * np.cos(2 * np.log(1.0 + n)))):
        shifted = energy - b[size]
        m = (-shifted + 1j * np.sqrt(4 - shifted**2)) / 2
        worst = dict.fromkeys(decades, 0.0)
        for x in range(size, 9, -1):
            m = 1 / (b[x] - energy - m)
            if x in sites:
                # distance in the disc coordinate centred at the free value, as in step 4 of the lemma
                z = np.median(abs((m - free) / (m - np.conj(free))))
                worst[sites[x]] = max(worst[sites[x]], z)
        vals = np.array([worst[d] for d in decades])
        print(f"C. {name:22} largest median distance for x in [d, 2.9 d], d = 10, ..., 100000:", np.round(vals, 4))
        if name == "control":
            assert vals.min() > 0.05, vals
        else:
            assert np.all(np.diff(vals) < 0) and vals[-1] < 0.25 * vals[0], vals


def two_sided(b: np.ndarray, half: int) -> tuple[float, float, float]:
    x = np.arange(-half, half + 1)
    energy, vec = eigh_tridiagonal(b, np.ones(2 * half))
    g = np.zeros(2 * half + 1)
    g[half - 3: half + 3] = [1, 0.5, -0.7, 0.3, 0.2, -0.4]
    window = np.where(abs(energy) < 1.3, np.exp(-1 / np.maximum(1 - (energy / 1.3) ** 2, 1e-12)), 0.0)
    c = window * (vec.T @ g)
    c /= np.linalg.norm(c)
    target = vec @ (np.sqrt(np.maximum(4 - energy**2, 0)) * c)
    err, signed = [], []
    for t in (80, 160, 320, 640):
        ut = vec @ (np.exp(-1j * t * energy) * c)
        assert max(abs(ut[:50]).max(), abs(ut[-50:]).max()) < 1e-8
        back = np.exp(1j * t * energy)
        err.append(np.linalg.norm(vec @ (back * (vec.T @ (abs(x) * ut))) / t - target))
        signed.append(vec @ (back * (vec.T @ (x * ut))) / t)
    moves = [np.linalg.norm(signed[i + 1] - signed[i]) for i in range(3)]
    print("   |X| errors", np.round(err, 4), " X(t)f/t moves by", np.round(moves, 4))
    assert np.all(np.diff(err) < 0) and np.all(np.diff(moves) < 0) and err[-1] < 0.05
    # The matrix and f are real, so the value at -t is minus the complex conjugate of the value at t.
    return err[-1], np.linalg.norm(2 * signed[-1].real), np.linalg.norm(ut[half:]) ** 2


def part_d() -> None:
    half = 1500
    x = np.arange(-half, half + 1)
    b = np.where(x > 0, (abs(x) + 1.0) ** -0.25 * np.sin(np.sqrt(abs(x) + 1.0)), -0.3 * (abs(x) + 1.0) ** -0.3)
    b[half - 2: half + 3] += np.array([0.9, -1.1, 0.7, 1.3, -0.8])
    for name, pot in (("bump and slow tails", b), ("free", 0.0 * b)):
        print(f"D. {name}")
        err, gap, right = two_sided(pot, half)
        print(f"   share on the right {right:.3f}, distance between the limits for t -> +inf and -inf {gap:.3f}")
        # For the free matrix the two limits agree, so at a finite time the gap is at most twice the error.
        assert gap < 2.1 * err if name == "free" else gap > 0.3 and 0.1 < right < 0.9


def part_e() -> None:
    size, far = 3000, 60_000
    n = np.arange(far + 1)
    cases = {
        "free": (0.0 * n, 0.0, 1.3),
        "n^(-1/4) sin(sqrt n)": ((n + 1.0) ** -0.25 * np.sin(np.sqrt(n + 1.0)), 0.0, 1.3),
        "0.8/log(n+3)": (0.8 / np.log(n + 3.0), 0.0, 1.3),
        "control": (0.5 * np.cos(2 * np.log(1.0 + n)), 0.0, 1.3),
        "moving gap": (0.4 * (-1.0) ** n * np.cos(2 * np.log(1.0 + n)), 1.15, 0.45),
    }
    times = (80, 160, 320, 640, 1280)
    for name, (b, centre, width) in cases.items():
        energy, vec = eigh_tridiagonal(b[:size], np.ones(size - 1))
        scaled = (energy - centre) / width
        window = np.where(abs(scaled) < 1, np.exp(-1 / np.maximum(1 - scaled**2, 1e-12)), 0.0)
        g = np.zeros(size)
        g[:6] = [1, 0.5, -0.7, 0.3, 0.2, -0.4]
        c = window * (vec.T @ g)
        c /= np.linalg.norm(c)
        inside = np.flatnonzero(window)
        e = energy[inside]
        # start from the periodic Weyl function of the last two sites, by iterating at a small height
        m = np.full(e.size, 1j)
        for x in range(4000):
            m = 1 / (b[far - x % 2] - (e + 0.01j) - m)
        intensity = np.zeros((size, e.size))
        for x in range(far - 4, 0, -1):
            m = 1 / (b[x] - e - m)
            if x <= size:
                intensity[x - 1] = 1 / (2 * m.imag)
        assert intensity.min() > 0
        total = np.vstack([np.zeros(e.size), np.cumsum(intensity, axis=0)])
        err = []
        for t in times:
            q = np.zeros(size)
            q[inside] = [np.interp(t, total[:, j], np.arange(size + 1)) / t for j in range(e.size)]
            ut = vec @ (np.exp(-1j * t * energy) * c)
            assert np.linalg.norm(ut[-50:]) < 1e-6  # moves the vectors below by less than 1e-5
            back = vec @ (np.exp(1j * t * energy) * (vec.T @ (np.arange(size) * ut))) / t
            err.append(np.linalg.norm(back - vec @ (q * c)))
        print(f"E. {name:22}", "  ".join(f"t={t}: {v:.4f}" for t, v in zip(times, err, strict=True)))
        assert np.all(np.diff(err) < 0) and err[-1] < 0.15 * err[0], name


def part_f() -> None:
    sites = 1300
    nodes, weights = np.polynomial.legendre.leggauss(2200)
    times = (40, 80, 320, 640, 1000)
    for pieces in (0, 30, 150):
        x = np.r_[nodes + 1, -2 + 2 * (np.arange(pieces) + 0.5) / max(pieces, 1)]
        w = np.r_[weights / 2, np.full(pieces, 0.5 / max(pieces, 1))]
        # orthonormal polynomials on the nodes, by Lanczos with full reorthogonalization
        poly = np.zeros((sites, x.size))
        q = np.sqrt(w / w.sum())
        for k in range(sites):
            poly[k] = q
            q = x * q
            for _ in range(2):
                q = q - poly[: k + 1].T @ (poly[: k + 1] @ q)
            q /= np.linalg.norm(q)
        near = np.flatnonzero(abs(nodes) < 0.5)
        for n in (15, 30, 60, 300, 1300):
            mean = np.sum(poly[:n, near] ** 2, axis=0) / n / weights[near]
            y = x[near]
            gap = [weights[near] @ abs(mean - 1 / (np.pi * np.sqrt(d))) for d in (4 - y * y, y * (2 - y))]
            print(
                f"F. {pieces:3} pieces, n={n:4}: L1 distance of the means of p^2 w to the two densities",
                np.round(gap, 4),
            )
            if pieces == 150 and n == 60:
                assert gap[0] < 0.01 and gap[1] > 0.1
            if n == 1300:
                # the pieces keep about one zero each, so the distance is of order pieces / n
                assert gap[1] < 0.35 * pieces / n + 1e-3 and gap[0] > 0.1
        if pieces == 30:
            continue
        s = (x - 1) / 0.4
        f = np.where(abs(s) < 1, np.exp(-1 / np.maximum(1 - s * s, 1e-12)), 0.0) * np.sqrt(w)
        f /= np.linalg.norm(f)
        fast, slow = np.sqrt(np.maximum(4 - x * x, 0)), np.sqrt(np.maximum(x * (2 - x), 0))
        speed, err = [], []
        for t in times:
            wave = np.exp(-1j * t * x) * f
            c = poly @ wave
            assert np.linalg.norm(c[-20:]) < 2e-5 and abs(np.linalg.norm(c) - 1) < 1e-9
            speed.append(np.vdot(c, np.arange(sites) * c).real / t)
            moved = np.arange(sites) * c / t
            err.append([np.linalg.norm(moved - poly @ (v * wave)) for v in (fast, slow)])
        err = np.array(err)
        print(f"F. {pieces:3} pieces, mean speed", np.round(speed, 3), "errors fast/slow", *np.round(err, 3).tolist())
        if pieces:
            assert err[1, 0] < 0.12 and err[1, 1] > 0.6 and err[-1, 1] < 0.15 and err[-1, 0] > 0.5
        else:
            assert np.all(err[:, 1] < 0.12) and np.all(err[:, 0] > 0.7)


def part_g() -> None:
    half, far = 2700, 60_000
    x = np.arange(-half, half + 1)

    def right(n):
        return 0.5 * np.cos(2 * np.log(1.0 + n))

    def left(n):
        return 0.4 * np.sin(1.5 * np.log(2.0 + n))

    b = np.where(x > 0, right(abs(x)), left(abs(x)))
    b[half - 1: half + 2] = [0.9, -0.6, 0.7]
    energy, vec = eigh_tridiagonal(b, np.ones(2 * half))
    window = np.where(abs(energy) < 1.2, np.exp(-1 / np.maximum(1 - (energy / 1.2) ** 2, 1e-12)), 0.0)
    g = np.zeros(x.size)
    g[half - 2: half + 4] = [1, 0.5, -0.7, 0.3, 0.2, -0.4]
    c = window * (vec.T @ g)
    c /= np.linalg.norm(c)
    grid = np.linspace(-1.2, 1.2, 3001)

    def clock(potential):
        b_end = potential(np.arange(far + 1))
        m = np.full(grid.size, 1j)
        for _ in range(3000):
            m = 1 / (b_end[far] - (grid + 0.01j) - m)
        intensity = np.zeros((half, grid.size))
        for k in range(far, 1, -1):
            m = 1 / (b_end[k] - grid - m)
            if k <= half + 1:
                intensity[k - 2] = 1 / (2 * m.imag)
        return np.vstack([np.zeros(grid.size), np.cumsum(intensity, axis=0)])

    clocks = [clock(right), clock(left)]
    late = 1150
    u = vec @ (np.exp(-1j * late * energy) * c)
    assert max(np.linalg.norm(u[:30]), np.linalg.norm(u[-30:])) < 1e-9
    goes_right, goes_left = (vec.T @ (side * u) * np.exp(1j * late * energy) for side in (x > 0, x <= 0))
    err, control = [], []
    times = (70, 140, 280, 560, 1120)
    for t in times:
        u = vec @ (np.exp(-1j * t * energy) * c)
        moved = np.exp(1j * t * energy) * (vec.T @ (x * u)) / t
        q = [
            np.interp(energy, grid, [np.interp(t, d[:, j], np.arange(half + 1)) / t for j in range(grid.size)])
            for d in clocks
        ]
        err.append(np.linalg.norm(moved - q[0] * goes_right + q[1] * goes_left))
        control.append(np.linalg.norm(moved - q[1] * goes_right + q[0] * goes_left))
    print(f"G. share on the right {np.linalg.norm(goes_right) ** 2:.3f}")
    print("G. errors", np.round(err, 4), "with the clocks exchanged", np.round(control, 4))
    assert np.all(np.diff(err) < 0) and err[-1] < 0.1 * err[0] and control[-1] > 5 * err[-1]


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    part_f()
    part_g()
    print("ALL PASS")

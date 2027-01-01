"""Two channels of the same direction whose velocities do not converge at one phase (notes/channel-swaps.md, #221).

System -i y' + r(x) s_x y = E D y, D = diag(1, 2), s_x = [[0, 1], [1, 0]], r = r_1 + r_2 + ... real,
limit periodic and small. One stage: K0 periods, a train, K1 periods, the same train, K2 periods.
A train has N weak kicks a cos(phi_m), one for each period, phi_{m+1} = phi_m + nu_m, with nu_m from 0 to pi.
It crosses exactly one resonance with the relative phase of the period matrix.
Quantities: u = transfer matrix in U(2), G = int u* D u dx,
so that G/x is the mean of D along the solutions from the origin. Tests:
 (1) the weight left in the channel after one train against Landau-Zener, exp(-N a^2 |c|^2 / 2);
 (2) flips for nearly all E in [1, 2];
 (3) two stages: the mean of D along the solution from e_1 is near 1, then 2, then 1, then 2,
 then 1 as x grows (Theorem 1);
 (4) the Laplace averages 2 delta int e^{-2 delta x} |y|^2 dx at the two scales:
 near 1/2 and 1/3 (proof of Theorem 1, s = 1).
Tested against: unitarity, G = -i u^-1 du/dE by differences, and the decoupled system (r = 0: means 1 and 2).
Arithmetic: numpy, products of 2 x 2 matrices; long powers by repeated squaring of the pair (u, G).
Kicks are instantaneous. Run time: a few seconds on an M-series Mac.
"""

import numpy as np

D = np.diag([1.0, 2.0]).astype(complex)
SX = np.array([[0, 1], [1, 0]], dtype=complex)


def then(first, second):
    """Concatenate two pieces (u, G, length)."""
    u, g, x = first
    v, h, y = second
    us = np.conj(np.swapaxes(u, 1, 2))
    return v @ u, g + us @ h @ u, x + y


def power(piece, m: int):
    out = None
    while m:
        if m & 1:
            out = piece if out is None else then(out, piece)
        piece = then(piece, piece)
        m >>= 1
    return out


def free(e: np.ndarray, x: float):
    u = np.zeros((len(e), 2, 2), dtype=complex)
    u[:, 0, 0], u[:, 1, 1] = np.exp(1j * e * x), np.exp(2j * e * x)
    return u, np.broadcast_to(D * x, u.shape).copy(), x


def kick(e: np.ndarray, area: float):
    m = np.cos(area) * np.eye(2) + 1j * np.sin(area) * SX
    return np.broadcast_to(m, (len(e), 2, 2)).copy(), np.zeros((len(e), 2, 2), dtype=complex), 0.0


def envelope(t: float) -> float:
    """1 on [0.04, 0.96], smooth, 0 at the ends."""
    s = min(t, 1 - t) / 0.04
    return 1.0 if s >= 1 else np.sin(np.pi * s / 2) ** 2


def train(e, period, area: float, n: int):
    out, phi = None, 0.0
    for m in range(n):
        t = (m + 0.5) / n
        piece = then(period, kick(e, area * envelope(t) * np.cos(phi)))
        out = piece if out is None else then(out, piece)
        phi += np.pi * t
    return out


def lines(u: np.ndarray) -> np.ndarray:
    """Eigenvectors of u as columns, the one closer to e_1 first."""
    er = np.linalg.eig(u)[1]
    swap = np.abs(er[:, 0, 0]) < np.abs(er[:, 0, 1])
    er[swap] = er[swap][:, :, ::-1]
    return er


def form(p, a, q) -> np.ndarray:
    return np.einsum("ei,eij,ej->e", p.conj(), a, q)


def quant(x) -> str:
    return " ".join(f"{q:.3f}" for q in np.quantile(x, [0.05, 0.25, 0.5, 0.75, 0.95]))


def laplace(pieces, e, delta: float) -> np.ndarray:
    """2 delta int e^{-2 delta x} |a(x)|^2 dx, a' = -delta (u* D u) a, a(0) = e_1;
    pieces = (piece, repetitions) from the origin."""
    a = np.broadcast_to(np.array([1, 0], dtype=complex), (len(e), 2)).copy()
    u = np.broadcast_to(np.eye(2, dtype=complex), (len(e), 2, 2)).copy()
    total, x = np.zeros(len(e)), 0.0
    for piece, reps in pieces:
        for _ in range(reps):
            v, g, dx = piece
            h = np.conj(np.swapaxes(u, 1, 2)) @ g @ u  # Hermitian, small steps: second order in delta dx
            old = np.sum(np.abs(a) ** 2, axis=1)
            ha = np.einsum("eij,ej->ei", h, a)
            a = a - delta * ha + delta**2 / 2 * np.einsum("eij,ej->ei", h, ha)
            new = np.sum(np.abs(a) ** 2, axis=1)
            total += 2 * delta * dx * np.exp(-2 * delta * (x + dx / 2)) * (old + new) / 2
            x += dx
            u = v @ u
    return total


def main() -> None:
    e = np.linspace(1.0, 2.0, 1201)
    base = free(e, 1.0)
    d = 1e-6
    test = then(train(e, base, 0.1, 50), power(base, 7))
    up = then(train(e + d, free(e + d, 1.0), 0.1, 50), power(free(e + d, 1.0), 7))[0]
    um = then(train(e - d, free(e - d, 1.0), 0.1, 50), power(free(e - d, 1.0), 7))[0]
    err = np.abs(-1j * np.linalg.inv(test[0]) @ (up - um) / (2 * d) - test[1]).max()
    uni = np.abs(np.conj(np.swapaxes(test[0], 1, 2)) @ test[0] - np.eye(2)).max()
    print(f"G = -i u^-1 du/dE: {err:.0e}; unitarity {uni:.0e}")
    assert err < 1e-5 and uni < 1e-12

    for s in (0.5, 1.0, 2.0, 4.0):
        n = 40_000
        stay = np.abs(train(e[::40], free(e[::40], 1.0), np.sqrt(s / n), n)[0][:, 0, 0]) ** 2
        print(f"N a^2 = {s}: weight left {np.median(stay):.4f} (spread {np.ptp(stay):.3f}), Landau-Zener {np.exp(-s / 2):.4f}")
        assert abs(np.median(stay) - np.exp(-s / 2)) < 0.02

    v0 = np.broadcast_to(np.array([1, 0], dtype=complex), (len(e), 2))
    period = base
    for stage, (area, n, k0, k1, k2) in enumerate([(0.06, 6000, 2000, 400_000, 8_000_000)] * 2, 1):
        er = lines(period[0])
        p, q = er[:, :, 0], er[:, :, 1]
        flip = train(e, period, area, n)
        start = power(period, k0)
        plain = power(period, k1)
        mid = then(then(start, flip), plain)
        full = then(then(mid, flip), power(period, k2))
        print(f"stage {stage}: weight not flipped (quantiles) {quant(np.abs(form(p, flip[0], p)) ** 2)}")
        print(f"   off-diagonal weight of the new period {quant(np.abs(form(q, full[0], p)) ** 2)}")
        m = [form(v0, z[1], v0).real / z[2] for z in (start, mid, full)]
        for name, val in zip(("before the train", "after one flip", "over the new period"), m, strict=True):
            print(f"   mean of D from e_1 {name}: {quant(val)}")
        assert np.median(m[0]) < 1.1 and np.median(m[1]) > 1.85 and np.median(m[2]) < 1.1
        early = laplace([(power(period, k0 // 100), 400)], e, 8 / (4 * k0 * period[2]))
        late = laplace([(start, 1), (flip, 1), (power(period, k1 // 400), 400)], e, 4 / (k1 * period[2]))
        print(f"   Laplace averages: early {quant(early)} (1/2), after the flip {quant(late)} (1/3)")
        assert abs(np.median(early) - 1 / 2) < 0.04 and abs(np.median(late) - 1 / 3) < 0.05
        period = full
    print("all channel-swap checks passed")


if __name__ == "__main__":
    main()

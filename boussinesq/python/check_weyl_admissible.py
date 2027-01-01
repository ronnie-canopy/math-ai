"""Free seeds on [1,2]. Test the bounded block reduction and the Weyl shift.

Use high precision for the growing Gram entries. Compare the forced row
equation and the bounded correction with independent spatial differences.
Check the transformed solution against a direct IVP on a short interval.
"""

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre


def finite(n):
    e, w = roots_legendre(n)
    E = [mp.mpf(float(1.5 + y / 2)) for y in e]
    roots = [
        [u ** (mp.mpf(1) / 3) * mp.expjpi(mp.mpf(2 * j) / 3) for u in E]
        for j in [1, 0, 2]
    ]
    amp = [
        [-mp.sqrt(float(w[i]) / 2) / (3 * k**2) for i, k in enumerate(row)]
        for row in roots
    ]
    lam = mp.diag(E)
    eye = mp.eye(n)

    def row(x, modes, d=0):
        return mp.matrix(
            [
                [
                    sum(
                        amp[j][i] * (1j * roots[j][i]) ** d * mp.expj(roots[j][i] * x)
                        for j in modes
                    )
                    for i in range(n)
                ]
            ]
        )

    def gram(x, left, right, tail=False):
        out = mp.zeros(n)
        for i in range(n):
            for l in range(n):
                for j in left:
                    for k in right:
                        r = 1j * (roots[k][l] - mp.conj(roots[j][i]))
                        val = -1 / r if tail else (-mp.expm1(r * x) / r if r else -x)
                        out[i, l] += mp.conj(amp[j][i]) * amp[k][l] * val
        return out

    grow = [0]
    rest = [1, 2]
    tail = gram(0, grow, grow, True)
    boundary = sum(
        ((-1) ** j * row(0, grow, j).H * row(0, rest, 2 - j) for j in range(3)),
        mp.zeros(n),
    )

    def state(x):
        g = row(x, grow)
        h = row(x, rest)
        T = eye + tail + gram(x, grow, grow)
        K = T**-1
        C = gram(x, grow, rest)
        D = gram(x, rest, rest) - tail
        a = g * K
        b = h - a * C
        R = mp.zeros(2 * n)
        R[:n, :n] = eye + C.H * K
        R[n:, :n] = -K
        R[:n, n:] = D - C.H * K * C
        R[n:, n:] = eye + K * C
        t = (g + h) * (T + C + C.H + D) ** -1
        v = h - t * (C + D)
        A = (a * g.H)[0]
        dA = (t * (g + h).H)[0] - A
        ap = row(x, grow, 1) * K + A * a
        bp = row(x, rest, 1) - row(x, grow, 1) * K * C + A * b
        dB = (row(x, grow, 1) * (t - a).H + row(x, rest, 1) * t.H)[0]
        assert mp.norm(t * R[:n, :n] + v * R[n:, :n] - a) < mp.mpf("1e-35")
        assert mp.norm(t * R[:n, n:] + v * R[n:, n:] - b) < mp.mpf("1e-35")
        assert abs(dA - (v * a.H + t * b.H)[0]) < mp.mpf("1e-35")
        assert abs(dB - (ap * v.H + bp * t.H)[0] + A * dA) < mp.mpf("1e-35")
        q = 6 * sum(k.imag * abs(a[i]) ** 2 for i, k in enumerate(roots[0]))
        p = 6 * sum(k.real * k.imag * abs(a[i]) ** 2 for i, k in enumerate(roots[0]))
        dq = 12 * sum(
            k.imag * mp.re(ap[i] * mp.conj(a[i])) for i, k in enumerate(roots[0])
        )
        return a, b, R, q, p, dq, mp.norm(g)

    for x in [-1, -12, -30]:
        d = mp.mpf("1e-7")
        (a, b, R, q, p, dq, scale) = state(x)
        bm, b1, b2, bp = [state(x + i * d)[1] for i in [-2, -1, 1, 2]]
        residual = (
            1j
            * (
                (bp - 2 * b2 + 2 * b1 - bm) / (2 * d**3)
                + q * (b2 - b1) / (2 * d)
                + dq * b / 2
            )
            - p * b
            - b * lam
            - 1j * a * boundary
        )
        print(x, *map(float, [scale, mp.norm(b), mp.norm(R**-1), mp.norm(residual)]))
        assert mp.norm(residual) < mp.mpf("1e-10")


def ivp(n, symmetric=False):
    nodes, weights = roots_legendre(n)
    E = 1.5 + nodes / 2
    k = E[:, None] ** (1 / 3) * np.exp(2j * np.pi * np.arange(3) / 3)
    if symmetric:
        # rho(E)=|E|^(2/3) on [-1,1]. Integrate in the signed cube root.
        E = nodes**3
        k = nodes[:, None] * np.exp(2j * np.pi * np.arange(3) / 3)
        weights = 6 * weights * nodes**4
    amp = -np.sqrt(weights[:, None] / 2) / (3 * k**2)
    y, wt = roots_legendre(24)
    z = 1.4 + 0.7j
    r = (-1j * z) ** (1 / 3)
    shift = 1j * np.sum(weights / 2 / (z - E))
    if symmetric:
        expected = complex(mp.quad(lambda t: 3j * t**4 / (z - t**3), [-1, 0, 1]))
    else:
        expected = 1j * np.log((z - 1) / (z - 2))
    assert abs(shift - expected) < 1e-10

    def values(x):
        rows = (amp * np.exp(1j * x * (1 + y[:, None, None]) / 2 * k)).sum(axis=2)
        T = np.eye(n) - x / 2 * (rows.conj().T * wt) @ rows
        f, d, h = [
            (amp * (1j * k) ** j * np.exp(1j * x * k)).sum(axis=1) for j in range(3)
        ]
        a, b = np.linalg.solve(T, np.array([f, d]).conj().T).T
        A = (f @ a).real
        B = d @ a
        Bp = h @ a + d @ b + B * A
        Ap = 2 * B.real + A * A
        u = np.exp(r * x) * (
            1
            + 1j * (a.conj() @ ((r * r * f.conj() - r * d.conj() + h.conj()) / (z - E)))
        )
        return -3 * Ap, -6 * (Bp.real + A * Ap), -3 * Bp.imag, u

    def rhs(x, s):
        q, dq, p, _ = values(x)
        return [s[1], s[2], -q * s[1] - (dq / 2 + 1j * (z + p)) * s[0]]

    sol = solve_ivp(
        rhs, (0, -5), [1, r, r * r + shift], method="DOP853", rtol=1e-11, atol=1e-13
    )
    assert sol.success
    error = max(abs(val - values(x)[3]) for x, val in zip(sol.t, sol.y[0]))
    print("IVP", n, error)
    assert error < 1e-8
    return np.array([values(x) for x in np.linspace(-5, 0, 20)])


def main():
    with mp.workdps(105):
        finite(4)
    drift = np.max(abs(ivp(16) - ivp(24)))
    print("drift", drift)
    assert drift < 1e-8
    symmetric = ivp(32, True)
    print("even density, max abs p", np.max(abs(symmetric[:, 2])))
    assert np.max(abs(symmetric[:, 2])) < 1e-10
    assert np.max(abs(symmetric[:, 0])) > 0.01
    print("ALL PASS")


if __name__ == "__main__":
    main()

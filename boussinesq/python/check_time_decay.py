"""Part IV, Section 5: distorted waves, L^p wave operators and time decay for H = D^n + (f D + D f)/2 + g.

D = -i d/dx, n = 3 and 5, f and g supported in [-1, 1]. The bounded solution at energy k^n is matched to exponentials
outside [-1, 1]; all jets on a grid are solved for at once, which is stable at large k. Tested: |S| = 1, Plancherel
(with one eigenfunction missing when there is an embedded eigenvalue), bounded variation of the amplitudes down to
k near 0 and up to large k, and the decay rates of the kernel for generic and for free coefficients.
"""
from itertools import pairwise

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline

M = 40
XS = np.linspace(-1.0, 1.0, M + 1)
RESONANCE = 1.6440


def bump(x):
    if abs(x) > 0.9999:
        return 0.0, 0.0
    y = 1 - x * x
    b = np.exp(1 - 1 / y)
    return b, -2 * x / y ** 2 * b


def standard(cf, cg):
    def coefs(x):
        b, db = bump(x)
        return cf * b * (1 + x / 2), cf * (db * (1 + x / 2) + b / 2), cg * b
    return coefs


def with_eigenvalue(energy):
    """Proposition IV.2.3(i) with t = nu and s an odd smooth step. H = i L_3 = D^3 - (q_1 D + D q_1)/2 - p."""
    nu = -0.5 * np.cbrt(energy)
    kap = np.sqrt(3) * abs(nu)
    grid = np.linspace(-1, 1, 20001)
    b = np.array([bump(x)[0] for x in grid])
    mass = np.concatenate([[0], np.cumsum((b[1:] + b[:-1]) / 2)]) * (grid[1] - grid[0])
    total = mass[-1]

    def coefs(x):
        b, db = bump(x)
        s = kap * (1 - 2 * np.interp(x, grid, mass) / total)
        s1, s2 = -2 * kap * b / total, -2 * kap * db / total
        q, dq = 3 * nu ** 2 - s * s - 2 * s1, -2 * s * s1 - 2 * s2
        p = -energy - 2 * s * s * nu - 2 * nu ** 3 - s1 * nu
        return -q, -dq, -p
    mode = np.exp(np.concatenate([[0], np.cumsum(np.diff(XS) * kap * (1 - (
        np.interp(XS[1:], grid, mass) + np.interp(XS[:-1], grid, mass)) / total))]) + 1j * nu * XS)
    return coefs, mode, kap


def waves(n, coefs, k):
    """phi on XS, S, and the evanescent amplitudes at -1 and 1, without the phases exp(-+ ik)."""
    k = np.asarray(k, float)
    size, half = len(k), (n - 1) // 2
    lam = k ** n
    scale = np.maximum(1.0, abs(k))[:, None] ** np.arange(n)  # jets D^j u / scale

    def rhs(x, y):
        jets = y.reshape(size, n, n)
        f, df, g = coefs(x)
        out = np.empty_like(jets)
        out[:, :-1] = 1j * jets[:, 1:]
        out[:, -1] = 1j * ((lam - g + 0.5j * df)[:, None] * jets[:, 0] - f * jets[:, 1])
        return out.ravel()

    total = n * (M + 1) + n
    mat = np.zeros((size, total, total), complex)
    vec = np.zeros((size, total), complex)
    eye = np.eye(n, dtype=complex)
    for i in range(M):
        sol = solve_ivp(rhs, XS[i:i + 2], np.tile(eye, (size, 1, 1)).ravel(), method="DOP853", rtol=1e-11, atol=1e-13)
        flow = sol.y[:, -1].reshape(size, n, n) * scale[:, None, :] / scale[:, :, None]
        mat[:, n * i:n * (i + 1), n * i:n * (i + 1)] = flow
        mat[:, n * i:n * (i + 1), n * (i + 1):n * (i + 2)] = -eye
    roots = np.exp(2j * np.pi * np.arange(n) / n)
    pos, neg = roots[1:half + 1], roots[half + 1:]
    up = np.where(k[:, None] > 0, pos, neg)
    down = np.where(k[:, None] > 0, neg, pos)

    def jet(w):
        return (w * k)[:, None] ** np.arange(n) / scale
    first, last, col = slice(0, n), slice(n * M, n * (M + 1)), n * (M + 1)
    r1, r2 = slice(n * M, n * (M + 1)), slice(n * (M + 1), n * (M + 2))
    mat[:, r1, first] = eye
    mat[:, r2, last] = eye
    vec[:, r1] = jet(1)
    for j in range(half):
        mat[:, r1, col + j] = -jet(down[:, j])
        mat[:, r2, col + half + 1 + j] = -jet(up[:, j])
    mat[:, r2, col + half] = -jet(1)
    sol = np.linalg.solve(mat, vec[:, :, None])[:, :, 0]
    edge = np.exp(-1j * k)
    phi = sol[:, 0:col:n] * edge[:, None]
    # solution normalized to exp(ik(x+1)) at -1; the amplitude on the right is S exp(2ik)
    amp_s = sol[:, col + half] * edge ** 2
    return phi, amp_s, sol[:, col:col + half], sol[:, col + half + 1:] * edge[:, None] ** 2


def variation(parts):
    return np.array([np.abs(np.diff(p.reshape(len(p), -1), axis=0)).sum(axis=0).max() for p in parts])


def main():
    eig, mode, kap = with_eigenvalue(8.0)
    cases = [("n=3 a", 3, standard(2.0, 3.0)), ("n=3 b", 3, standard(-6.0, 5.0)), ("n=3 eigenvalue 8", 3, eig),
             ("n=5", 5, standard(3.0, 4.0))]
    fx = np.array([np.cos(np.pi * x / 2) ** 4 * np.exp(1j * x) for x in XS])
    dx = XS[1] - XS[0]
    for name, n, coefs in cases:
        lo, top = (3e-3, 40) if n == 3 else (1e-2, 12)
        for sign in (1, -1):
            k = sign * np.geomspace(lo, top, 300) * 1.0001
            phi, s, left, right = waves(n, coefs, k)
            assert abs(abs(s) - 1).max() < 1e-6, abs(abs(s) - 1).max()
            parts = [phi * np.exp(-1j * np.outer(k, XS)), s, left, right]
            whole = variation(parts)
            inner = (abs(k) > 2 * lo) & (abs(k) < top / 2)
            short = variation([p[inner] for p in parts])
            tail = abs(k[-1]) * max(abs(parts[0][-1] - 1).max(), abs(s[-1] - 1), abs(left[-1]).max(),
                                    abs(right[-1]).max())
            print(f"{name} k{'+' if sign > 0 else '-'}: variation {np.round(whole, 3)}, without the end octaves {np.round(short, 3)},",
                  f"k * deviation at the top: {tail:.3f}, sup |phi(., k)| at small k: {abs(phi[0]).max():.4f}")
            assert (whole < short + 0.5).all()
        # composite Gauss rule, dense where resonances can be narrow
        outer = np.geomspace(6, 40 if n == 3 else 12, 9 if n == 3 else 4)
        ends = np.concatenate([-outer[::-1], np.linspace(-6, 6, 33)[1:-1], outer])
        if name == "n=3 b":  # a narrow resonance near k = 1.644, found from the phase of S
            near = np.geomspace(1e-4, 0.1, 14)
            ends = np.unique(np.concatenate([ends, RESONANCE + near, RESONANCE - near]))
        nodes, wt = np.polynomial.legendre.leggauss(14)
        got = 0.0
        for e1, e2 in pairwise(ends):
            phi = waves(n, coefs, (e1 + e2) / 2 + (e2 - e1) / 2 * nodes)[0]
            coeff = (np.conj(phi) * fx).sum(axis=1) * dx
            got += ((e2 - e1) / 2 * wt * abs(coeff) ** 2).sum() / (2 * np.pi)
        if "eigen" in name:
            norm = (abs(mode) ** 2).sum() * dx - (abs(mode[0]) ** 2 + abs(mode[-1]) ** 2) * dx / 2
            norm += (abs(mode[0]) ** 2 + abs(mode[-1]) ** 2) / (2 * kap)
            got += abs((np.conj(mode) * fx).sum() * dx) ** 2 / norm
        ratio = got / ((abs(fx) ** 2).sum() * dx)
        print("   Plancherel ratio", ratio)
        assert abs(ratio - 1) < 2e-3
    # decay of the kernel at fixed points inside: rate 3/n if zero energy has no bounded solution, 1/n if free
    for name, n, coefs in cases[:2] + cases[3:] + [("free n=3", 3, standard(0.0, 0.0))]:
        k = np.concatenate([-np.linspace(1e-2, 4, 700)[::-1], np.linspace(1e-2, 4, 700)])
        phi = waves(n, coefs, k)[0]
        i, j = 14, 25
        prod = phi[:, i] * np.conj(phi[:, j]) * np.exp(-(k / 2) ** 8)
        fine = np.linspace(-4, 4, 800001)
        fine = fine[abs(fine) > 1e-12]
        vals = np.empty(len(fine), complex)
        for side in (k < 0, k > 0):
            sel = fine < 0 if side[0] else fine > 0
            vals[sel] = CubicSpline(k[side], prod[side])(fine[sel])
        ts = (30.0, 120.0, 480.0)
        ker = [abs((vals * np.exp(-1j * t * fine ** n)).sum() * 1e-5 / (2 * np.pi)) for t in ts]
        rates = [np.log(ker[a] / ker[a + 1]) / np.log(4) for a in range(2)]
        print(name, "kernel", ker, "rates", np.round(rates, 3), "3/n =", round(3 / n, 3))
        if "free" in name:
            assert abs(rates[1] - 1 / 3) < 0.03
        else:
            assert rates[1] > 3 / n - 0.1
    print("PASS")


if __name__ == "__main__":
    main()

"""Numerical context for notes/qp-coexistence.md: embedded eigenvalues of H = i L_3 are not generic.

At a real energy E != 0 the solutions decaying at -infinity and at +infinity each span one complex line (L_-, L_+) in
the jets at x = 0 (Lyapunov exponents gamma, 0, -gamma). E is an eigenvalue exactly when L_- = L_+. Both lines are
null for the Lagrange form B of Lemma I.2.2 (signature (1, 2)), and the null set in CP^2 has real dimension 3, so
coincidence is a condition of real codimension 3 (for Schroedinger: two real lines in RP^1, codimension 1).

 A. The computed lines are B-null: abs(B(u, u)) / abs(u)^2 small, at several (E, theta) for H.
 B. Schroedinger control, -psi'' + V psi = E psi, V = 3 (cos 2 pi x + cos(2 pi sqrt2 x + theta)), theta = 0.7: at
    several energies in [-2, 4] the two decaying lines coincide to < 1e-7 (eigenvalues; one real condition in one
    real parameter). Trap: the signed Wronskian of normalized jets is useless for bisection, since the representative
    flips sign where the start vector has no dominant component; minimize the distance instead.
 C. H with q_1 = 20 (cos 2 pi x + cos(2 pi sqrt2 x + theta)), p = 8 (sin 2 pi x + cos(2 pi sqrt2 x + theta + 0.3)):
    the best point found by a search over E in [-40, 40] and theta (scratch run, 20 December 2026) is
    E = -0.506833, theta = 5.964548, with distance 1.606e-3. Here: the distance agrees for windows X = 40, 80 and
    steps h = 0.01, 0.005 to 2e-5, and every neighbour on a stencil of radius 0.003 in E and theta is larger (a
    positive local minimum, not a coincidence).
The distance is sqrt(1 - abs(<u, v>)^2) for unit jets u, v. Near E = 0 the exponent gamma is small and windows of
length 40 are too short (a three-frequency search found spurious minima there that moved with X); the test points
here are away from 0.

Run from python. About 5 minutes.
"""

from __future__ import annotations

import julia_transfer as jt
import numpy as np
from lax3 import lagrange_form

R2 = np.sqrt(2)


def lines_H(E, th, K, Kp, X=40.0, h=0.01, seed=0):
    E = np.asarray(E, float)
    th = np.asarray(th, float)
    z = -1j * E
    rng = np.random.default_rng(seed)

    def f(x, v):
        q1 = K * (np.cos(2 * np.pi * x) + np.cos(2 * np.pi * R2 * x + th))
        q1x = -K * 2 * np.pi * (np.sin(2 * np.pi * x) + R2 * np.sin(2 * np.pi * R2 * x + th))
        p = Kp * (np.sin(2 * np.pi * x) + np.cos(2 * np.pi * R2 * x + th + 0.3))
        return np.stack([v[1], v[2], (z - 1j * p - q1x / 2) * v[0] - q1 * v[1]])

    if jt.ENABLED:
        return _julia(f, 3, z, E.shape, X, h, rng)
    return _integrate(f, 3, E.shape, X, h, rng)


def lines_S(E, th, K, X=40.0, h=0.01, seed=0):
    E = np.asarray(E, float)
    th = np.asarray(th, float)
    rng = np.random.default_rng(seed)

    def f(x, v):
        V = K * (np.cos(2 * np.pi * x) + np.cos(2 * np.pi * R2 * x + th))
        return np.stack([v[1], (V - E) * v[0]])

    if jt.ENABLED:
        return _julia(f, 2, -E, E.shape, X, h, rng, real=True)
    return _integrate(f, 2, E.shape, X, h, rng, real=True)


def _julia(f, n, free, shape, X, h, rng, real=False):
    """The same lines from the adaptive solver in Julia, where the step h only sets the tolerance. The last component
    of f is the highest derivative, with the constant `free` on the undifferentiated solution."""
    def coefficients(x):  # solutions x coefficients, without `free`
        unit = [f(x, np.repeat(np.eye(n)[j][:, None], free.size, 1))[-1] for j in range(n)]
        return np.array([unit[0] - free, *unit[1:]]).T

    waves = (2 * np.pi, 2 * np.pi * R2)
    eqs = [jt.trig_fit(lambda x, i=i: coefficients(x)[i], waves) for i in range(free.size)]
    grid = np.linspace(-X, 0, round(5 * X) + 1)
    out = []
    for sign in (1, -1):
        v = rng.normal(size=(n, *shape)) + (0 if real else 1j * rng.normal(size=(n, *shape)))
        # the bridge adds -i lam, so lam = i free
        out.append(np.array([jt.line(eq, 1j * c, v[:, i], sign * grid, rtol=1e-7 * h**2)[0][-1]
                             for i, (eq, c) in enumerate(zip(eqs, free, strict=True))]).T)
    return out


def _integrate(f, n, shape, X, h, rng, real=False):
    """A random jet carried forward from -X aligns with the solution growing fastest to the right, which is the one
    decaying at -infinity (L_-); carried backward from +X it gives L_+."""
    out = []
    for direction in (+1, -1):
        v = rng.normal(size=(n, *shape)) + (0 if real else 1j * rng.normal(size=(n, *shape)))
        x, hh = -direction * X, direction * h
        for k in range(round(X / h)):
            k1 = f(x, v)
            k2 = f(x + hh / 2, v + hh / 2 * k1)
            k3 = f(x + hh / 2, v + hh / 2 * k2)
            k4 = f(x + hh, v + hh * k3)
            v = v + hh / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            x += hh
            if k % 20 == 19:
                v = v / np.sqrt((np.abs(v) ** 2).sum(0))
        out.append(v / np.sqrt((np.abs(v) ** 2).sum(0)))
    return out


def dist(u, v):
    return np.sqrt(np.maximum(0, 1 - np.abs((np.conj(u) * v).sum(0)) ** 2))


def part_A() -> None:
    Es = np.array([-0.506833, 3.0, -7.5, 12.0])
    th = np.array([5.964548, 1.0, 2.0, 4.0])
    Lm, Lp = lines_H(Es, th, 20.0, 8.0)
    worst = 0.0
    for i in range(len(Es)):
        q1_0 = 20.0 * (1 + np.cos(th[i]))
        for u in (Lm[:, i], Lp[:, i]):
            worst = max(worst, abs(lagrange_form(u, u, q1_0)))
    assert worst < 1e-6, worst  # RK4 with h = 0.01 and a finite window
    print(f"A  computed Weyl lines are B-null: max abs(B(u, u)) = {worst:.1e} (unit jets)")


def part_B() -> None:
    from scipy.optimize import minimize_scalar
    th = 0.7
    Es = np.linspace(-2.0, 4.0, 241)

    def d_of(E):
        E = np.atleast_1d(E)
        a, b = lines_S(E, np.full(E.shape, th), 3.0)
        return dist(a, b)

    d = d_of(Es)
    # local minima of the grid distance; refine each and count those that reach zero
    mins = [i for i in range(1, len(Es) - 1) if d[i] <= d[i - 1] and d[i] <= d[i + 1]]
    zeros = []
    for i in mins:
        r = minimize_scalar(lambda E: float(d_of(E)[0]), bounds=(Es[i - 1], Es[i + 1]), method="bounded",
                            options={"xatol": 1e-12})
        if r.fun < 1e-7:
            zeros.append((r.x, r.fun))
    assert len(zeros) >= 3, zeros
    print(f"B  Schroedinger control: {len(zeros)} energies in [-2, 4] where the two decaying lines coincide to "
          f"< 1e-7 (eigenvalues), e.g. E = {zeros[0][0]:.8f} ({zeros[0][1]:.1e})")


def part_C() -> None:
    E0, t0 = -0.506833, 5.964548
    vals = {}
    for X, h in ((40.0, 0.01), (80.0, 0.01), (40.0, 0.005)):
        a, b = lines_H(np.array([E0]), np.array([t0]), 20.0, 8.0, X=X, h=h)
        vals[(X, h)] = float(dist(a, b)[0])
    spread = max(vals.values()) - min(vals.values())
    d0 = vals[(40.0, 0.01)]
    assert 1.5e-3 < d0 < 1.7e-3 and spread < 2e-5, vals
    r = 0.003
    dE, dt = np.meshgrid([-r, 0, r], [-r, 0, r], indexing="ij")
    a, b = lines_H(E0 + dE.ravel(), t0 + dt.ravel(), 20.0, 8.0)
    d = dist(a, b)
    centre = d[4]
    assert all(d[i] > centre for i in range(9) if i != 4), d
    print(f"C  H, two frequencies: distance {d0:.4e} at (E, theta) = ({E0}, {t0}); spread over windows and steps "
          f"{spread:.1e}; all 8 stencil neighbours larger (min {np.delete(d, 4).min():.4e}): a positive local minimum")


def main() -> None:
    part_A()
    part_B()
    part_C()
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""A real, bounded genus-3 solution of the Boussinesq equation, computed from its curve.

Curve: y^3 + S(z) y - T(z) = 0 with S = s2 z^2 + s1 z + s0 and T = z^4 + t2 z^2 + t1 z + t0 (real coefficients).
The divisor D = {(z_i, y_i)}, i = 1, 2, 3, has one point on each finite oval and moves by

    sum_i phi_k(P_i) dz_i / F_y(P_i) = -delta_{k1} dx - delta_{k2} dt,   phi = (y, z, 1).

wp_{11}, wp_{12}, wp_{15} solve wp_{11} y_i + wp_{12} z_i + wp_{15} = z_i^2, and q1 = -3 wp_{11} + s2, q0 = -(3/2) wp_{12}.
With t = t_2 these satisfy q1_t = 2 q0' and q0_t = -(1/6) q1''' - (2/3) q1 q1'.
"""

import numpy as np
from scipy.integrate import solve_ivp

Array = np.ndarray

S_COEF: tuple[float, float, float] = (-6.0, 0.0, -3.0)
T_COEF: tuple[float, float, float, float, float] = (1.0, 0.0, 9.0, 0.0, 1.0)


def curve(z: Array, y: Array) -> Array:
    return y**3 + np.polyval(S_COEF, z) * y - np.polyval(T_COEF, z)


def curve_z(z: Array, y: Array) -> Array:
    return np.polyval(np.polyder(S_COEF), z) * y - np.polyval(np.polyder(T_COEF), z)


def curve_y(z: Array, y: Array) -> Array:
    return 3 * y**2 + np.polyval(S_COEF, z)


def sheets(z: complex) -> Array:
    """The three values of y over z."""
    return np.roots([1.0, 0.0, np.polyval(S_COEF, z), -np.polyval(T_COEF, z)])


def ovals() -> list[tuple[float, float, int]]:
    """Finite ovals as (z_min, z_max, pair), pair = 0 (two lower sheets) or 1 (two upper sheets)."""
    zz = np.linspace(-12, 12, 240001)
    disc = -4 * np.polyval(S_COEF, zz) ** 3 - 27 * np.polyval(T_COEF, zz) ** 2
    edge = np.flatnonzero(np.diff((disc > 0).astype(int)))
    out = []
    for i in range(0, len(edge) - 1, 2):
        lo, hi = edge[i] + 1, edge[i + 1]
        pair = []
        for e in (lo, hi):
            r = np.sort(sheets(zz[e]).real)
            pair.append(int(r[1] - r[0] > r[2] - r[1]))
        if pair[0] == pair[1]:
            out.append((float(zz[lo]), float(zz[hi]), pair[0]))
    return out


def velocity(state: Array, k: int) -> Array:
    """d(z, y)/ds for the k-th flow (k = 1: x, k = 2: t). Regular at branch points because F_y is multiplied through."""
    z, y = state[:3], state[3:]
    m = np.stack([y, z, np.ones(3, dtype=state.dtype)])
    rhs = np.zeros(3)
    rhs[k - 1] = -1.0
    v = np.linalg.solve(m, rhs)
    return np.concatenate([curve_y(z, y) * v, -curve_z(z, y) * v])


def move(state: Array, k: int, s: Array, tol: float = 1e-12) -> Array:
    """States at the parameter values s (s[0] is the start), with a Newton step back onto the curve."""
    sol = solve_ivp(lambda _, u: velocity(u, k), (s[0], s[-1]), state, t_eval=s, method="DOP853", rtol=tol, atol=tol)
    return project(sol.y.T)


def project(st: Array) -> Array:
    z, y = st[..., :3].copy(), st[..., 3:].copy()
    for _ in range(3):
        f, fz, fy = curve(z, y), curve_z(z, y), curve_y(z, y)
        n = fz**2 + fy**2
        z, y = z - f * fz / n, y - f * fy / n
    return np.concatenate([z, y], axis=-1)


def wp(st: Array) -> Array:
    """(wp11, wp12, wp15) by linear solve on the divisor."""
    z, y = st[..., :3], st[..., 3:]
    m = np.stack([y, z, np.ones_like(z)], axis=-1)
    return np.linalg.solve(m, (z**2)[..., None])[..., 0]


def potentials(st: Array) -> tuple[Array, Array]:
    p = wp(st)
    return -3 * p[..., 0] + S_COEF[0], -1.5 * p[..., 1]


def start() -> Array:
    """One point on each oval: the upper of the two merging sheets, at fixed fractions of each oval's z-range."""
    z, y = [], []
    for (lo, hi, pair), c in zip(ovals(), (0.35, 0.5, 0.6), strict=True):
        zz = lo + c * (hi - lo)
        z.append(zz)
        y.append(np.sort(sheets(zz).real)[1 + pair])
    return np.array(z + y)


def green(st: Array, z: complex, y: complex) -> Array:
    """G(z,x,x) on one sheet: (z^2 - wp11 y - wp12 z - wp15) / F_y."""
    p = wp(st)
    return (z**2 - p[..., 0] * y - p[..., 1] * z - p[..., 2]) / curve_y(z, y)


if __name__ == "__main__":
    print("ovals:", ovals())
    s0 = start()
    xs = np.linspace(0, 40, 8001)
    st = move(state=s0, k=1, s=xs)
    q1, q0 = potentials(st)
    print("curve residual", np.abs(curve(st[:, :3], st[:, 3:])).max())
    print("q1 range", q1.min(), q1.max(), " q0 range", q0.min(), q0.max())
    d = [np.linalg.det(np.stack([r[3:], r[:3], np.ones(3)])) for r in st]
    print("collinearity determinant range", min(d), max(d))

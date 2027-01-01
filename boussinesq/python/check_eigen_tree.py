"""IV.4.1(ii). Check the binary gluing.

Retune small trees by a global Newton solve, independently of the proof's nested
contractions. Verify by DOP853 from both ends. On circles use analytic roots,
never conjugate zeta at complex energy. Count zeros of each block via its 11
entry, normalizing by free propagation to prevent overflow. These numerical
tests do not certify absence of other real zeros or the uniform induction.
"""
from math import pi

import numpy as np
from check_eigen_gluing import B_HALF, LAM0, S0, bump, dbump, roots
from lax3 import rhs, zeta_plus
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares


def layout(ids: list[int], height: int) -> tuple[list[int], list[int]]:
    if len(ids) == 1:
        return ids, []
    left, lg = layout(ids[::2], height-1)
    right, rg = layout(ids[1::2], height-1)
    return left + right, lg + [height] + rg


def matrices(lams: np.ndarray, params: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Batch RK4 in jets. Return the transfer in exponential coordinates at each end."""
    z = np.array([zeta_plus(lam) for lam in lams])
    theta = z[:, None] * np.exp(2j*pi*np.array([0, 2, 1])/3)  # negative energies
    base = theta[:, None, :]**np.arange(3)[None, :, None]
    a = np.broadcast_to(base[:, None], (len(lams), len(params), 3, 3)).copy()
    s, t, u = params.T
    steps = 1200
    h = 2*B_HALF/steps

    def ode(x, y):
        b, db = bump(x), dbump(x)/B_HALF
        g = -1j*(lams[:, None] + (t+u*x)*b) - .5*s*db
        v = np.empty_like(y)
        v[:, :, :2] = y[:, :, 1:]
        v[:, :, 2] = g[:, :, None]*y[:, :, 0] - (s*b)[:, None]*y[:, :, 1]
        return v

    for i in range(steps):
        x = 2*i/steps - 1
        f = ode(x, a)
        g = ode(x+1/steps, a + h*f/2)
        v = ode(x+1/steps, a + h*g/2)
        w = ode(x+2/steps, a + h*v)
        a += h/6*(f + 2*g + 2*v + w)
    return theta, np.linalg.solve(base[:, None], a)


def tune(lams: np.ndarray, gaps: np.ndarray) -> np.ndarray:
    n = len(lams)
    initial = np.tile([S0, 2., 0.], n)
    memo = {}

    def residual(x):
        key = x.tobytes()
        if key in memo:
            return memo[key]
        # All simultaneous differences are batched. Each copy affects only its own matrices.
        dx = 1e-6
        shifts = np.vstack((np.zeros(3), dx*np.eye(3), -dx*np.eye(3)))
        points = x.reshape(1, n, 3) + shifts[:, None]
        theta, mats = matrices(lams, points.reshape(-1, 3))
        mats = mats.reshape(n, 7, n, 3, 3)
        assert np.max(abs(theta-np.array([roots(l) for l in lams]))) < 5e-15
        free = np.exp(gaps[:, None]*theta[:, None, :])

        def mismatch(a):
            errors = []
            for j in range(n):
                left = np.array([1., 0., 0.], dtype=complex)
                right = left[::-1].copy()
                for i in range(j):
                    left = free[j, i]*(a[j, i] @ left)
                    left /= np.linalg.norm(left)
                for i in range(n-1, j, -1):
                    right = np.linalg.solve(a[j, i], right) / free[j, i-1]
                    right /= np.linalg.norm(right)
                left = a[j, j] @ left
                w = np.cross(left / np.linalg.norm(left), right)
                errors.extend([w.real, w.imag])
            return np.concatenate(errors)

        ans = mismatch(mats[:, 0])
        jac = []
        for i in range(n):
            for k in range(3):
                a = mats[:, 0].copy()
                a[:, i] = mats[:, k+1, i]
                b = mats[:, 0].copy()
                b[:, i] = mats[:, k+4, i]
                jac.append((mismatch(a) - mismatch(b))/(2*dx))
        memo[key] = ans, np.array(jac).T
        return memo[key]

    sol = least_squares(lambda x: residual(x)[0], initial, jac=lambda x: residual(x)[1], gtol=1e-13, max_nfev=20)
    assert np.max(abs(sol.fun)) < 1e-9, sol.message
    return sol.x.reshape(-1, 3)


def verify(lams, params, gaps):
    centers = np.cumsum(np.r_[0, 2*B_HALF+gaps])

    def pot(x):
        j = np.argmin(abs(centers - x))
        y = (x-centers[j])/B_HALF
        s, t, u = params[j]
        return s*bump(y), s*dbump(y)/B_HALF, (t+u*y)*bump(y)

    coeffs = tuple(lambda x, i=i: pot(x)[i] for i in range(3)) + (lambda x: 0.,)
    worst = 0.
    for y, lam in zip(centers, lams, strict=True):
        vectors = []
        for x, z in zip([-B_HALF, centers[-1]+B_HALF], roots(lam)[::2], strict=True):
            sol = solve_ivp(rhs, (x, y), np.array([1, z, z*z]), args=(-1j*lam, coeffs),
                            method="DOP853", rtol=2e-12, atol=2e-14, max_step=.18)
            assert sol.success
            v = sol.y[:, -1]
            vectors.append(v/np.linalg.norm(v))
        worst = max(worst, np.linalg.norm(np.cross(*vectors)))
    return worst


def circles(lams, params, gaps):
    # Check a fixed outer circle and a small circle at each target, for the final tuned transfer.
    unit = np.exp(2j*pi*np.arange(64)/64)
    samples = np.r_[LAM0 + 1.8*unit, (lams[:, None] + .05*unit).ravel()]
    theta, mats = matrices(samples, params)
    scaled = mats * np.exp(-2*B_HALF*theta[:, :1])[:, None, :, None]

    def combine(first, end):
        if end == first+1:
            return scaled[:, first]
        cut = first + 1 + np.argmax(gaps[first:end-1])
        left = combine(first, cut)
        right = combine(cut, end)
        free = np.exp(gaps[cut-1]*(theta - theta[:, :1]))
        joined = right @ (free[:, :, None]*left)
        # The ratio must stay near one on the circles, never at a target itself.
        error = abs(joined[:, 0, 0]/(left[:, 0, 0]*right[:, 0, 0])-1).max()
        print("join", first, end, "max relative error", error)
        assert error < 1, (first, end, error)
        return joined

    block = combine(0, len(lams))
    d = block[:, 0, 0].reshape(-1, len(unit))
    angles = np.angle(np.roll(d, -1, axis=1)/d)
    assert abs(angles).max() < pi/2
    windings = angles.sum(axis=1)/(2*pi)
    assert max(abs(windings - np.r_[len(lams), np.ones(len(lams))])) < 1e-10
    return np.rint(windings).astype(int)


def main():
    for n in range(2, 1025):
        h = (n-1).bit_length()
        order, levels = layout(list(range(n)), h)
        assert sum(levels) < 2*2**h
        assert min(abs(i-j)*2**level for i, j, level in zip(order, order[1:], levels, strict=False)) >= n
    worst = 0.
    for n in [3, 4, 8]:
        order, levels = layout(list(range(n)), (n-1).bit_length())
        lams = LAM0 + np.linspace(-.6, .6, n)[order]
        gaps = np.array(levels)*1.25
        params = tune(lams, gaps)
        error = verify(lams, params, gaps)
        assert error < 2e-7, error
        worst = max(worst, error)
        print(f"N={n}, gaps {gaps}, DOP853 {error:.2e}", flush=True)
        if n <= 4:
            print("winding numbers", circles(lams, params, gaps), flush=True)
    print(f"ALL PASS: N=3,4,8 max error {worst:.3g}")


if __name__ == "__main__":
    main()

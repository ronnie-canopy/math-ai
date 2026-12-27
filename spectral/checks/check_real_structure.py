"""#280. A zero mode of i(real) survives every M_3(f); after a real part S with S u = 0 it does not.

H_V = i d^5 + M_3(2V) + i d with the zero mode u = y1' y2 - y1 y2' of X.5.1(iv). Add S = d s d + b, b = -(s u')'/u, with s a bump where u has
no zero, so that u stays a zero mode of H = H_V + S, now without real structure. Shooting: the spaces of decaying solutions meet
for f = 0 in both cases. For f != 0 they still meet if S = 0, and do not if S != 0: the smallest singular value is then of the size of s f.
(c) S = d s d keeps the constants as solutions. The zero mode is lost for all tested f, although a constant solution remains. Also (exact) the identities of steps 1 and 3 for m = 0, ..., 4.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def exact():
    x = sp.symbols('x')
    f, v = sp.Function('f')(x), sp.Function('v')(x)
    for m in range(5):
        y = sp.diff(v, x, m) if m else v
        inner = sp.diff(f * y**2, x) / y
        lhs = (sp.diff(f * sp.diff(y, x), x, m) if m else f * sp.diff(y, x)) + sp.diff(f * y, x, m + 1)
        assert sp.simplify(lhs - (sp.diff(inner, x, m) if m else inner)) == 0
    print('(a) N(f)v = +- d^m((f y^2)\'/y), y = v^(m), m = 0..4 (exact)')


def step(x):
    x = np.clip(x, 1e-9, 1 - 1e-9)
    return 1 / (1 + np.exp(np.clip(1 / x - 1 / (1 - x), -700, 700)))


def V(x):
    return step(x / 2) * (-0.5 - 0.3 * np.cos(2 * x))


def bump(x, c, w):
    """Value and first derivative."""
    t = (x - c) / w
    if abs(t) >= 1:
        return 0.0, 0.0
    e = np.exp(1 - 1 / (1 - t * t))
    return e, e * (-2 * t / (1 - t * t)**2) / w


START, END, MID = -4.0, 4 * np.pi, 3.0


def zero_mode():
    """u, u', u'' on [START, END] from the two Schroedinger solutions."""
    def schr(lam):
        return lambda x, z: np.array([z[1], (V(x) - lam) * z[0]])
    opts = {'method': 'DOP853', 'rtol': 1e-12, 'atol': 1e-14, 'dense_output': True, 'max_step': 0.1}
    k = np.sqrt(0.5)
    y1 = solve_ivp(schr(-0.5), (START, END), [1, k], **opts).sol
    M = np.column_stack([solve_ivp(schr(0.5), (END, END + np.pi), e, **opts).y[:, -1] for e in np.eye(2)])
    w, E = np.linalg.eig(M)
    y2 = solve_ivp(schr(0.5), (END, START), E[:, np.argmin(abs(w))].real, **opts).sol

    def u(x):
        a, b = y1(x), y2(x)
        return a[1] * b[0] - a[0] * b[1], a[0] * b[0], a[1] * b[0] + a[0] * b[1]
    return u


class Problem:
    def __init__(self, u, center, s, f, keep_u=True):
        self.u, self.c, self.s, self.f, self.keep_u = u, center, s, f, keep_u

    def rhs(self, x, z):
        # H u = i (K u)' + S u = 0, so (K u)' = i S u
        U = z.reshape(5, -1)
        F = V(x) + self.f * bump(x, self.c, 0.4)[0]
        s, ds = (self.s * t for t in bump(x, self.c, 0.5))
        extra = 0
        if s or ds:
            extra = 1j * (s * U[2] + ds * U[1])
            if self.keep_u:
                u, u1, u2 = self.u(x)
                extra = extra - 1j * (ds * u1 + s * u2) / u * U[0]
        return np.concatenate([U[1], U[2], U[3] + 2 * F * U[1], U[4] + 2 * F * U[2] - U[0], extra + 0 * U[0]])

    def flow(self, a, b, Z):
        return solve_ivp(self.rhs, (a, b), Z.astype(complex).ravel(), method='DOP853', rtol=1e-11, atol=1e-13,
                         max_step=0.1).y[:, -1].reshape(5, -1)

    def smallest(self):
        frames = []
        for a, b, inside in ((START - np.pi, START, False), (END, END + np.pi, True)):
            w, E = np.linalg.eig(self.flow(a, b, np.eye(5)))
            keep = [i for i in range(5) if (abs(w[i]) < 0.99 if inside else abs(w[i]) > 1.01)]
            assert len(keep) == 2
            frames.append(np.linalg.qr(self.flow(END if inside else START, MID, E[:, keep]))[0])
        return np.linalg.svd(np.hstack(frames))[1][-1]


def main():
    exact()
    u = zero_mode()
    grid = np.linspace(-3, 3, 601)
    vals = np.array([u(x)[0] for x in grid])
    # a center where |u| is large on the whole support of s
    score = [min(abs(vals[abs(grid - c) <= 0.5])) for c in grid]
    c = grid[int(np.argmax(score))]
    print(f'(b) bump at {c:.2f}, min |u| there / max |u| = {max(score) / max(abs(vals)):.2f}')
    for s in (0.0, 2.0):
        r = [Problem(u, c, s, f).smallest() for f in (0.0, 0.1, 0.2, -0.2)]
        print(f'    s = {s}: smallest singular values for f = 0, 0.1, 0.2, -0.2:', ', '.join(f'{t:.1e}' for t in r))
        assert r[0] < 1e-7
        assert max(r[1:]) < 1e-7 if s == 0 else min(r[1:]) > 1e-5
    r = [Problem(u, c, 2.0, f, keep_u=False).smallest() for f in (0.0, 0.1, 0.2, -0.2, 0.5)]
    print('(c) S = d s d, f = 0, 0.1, 0.2, -0.2, 0.5:', ', '.join(f'{t:.1e}' for t in r))
    assert min(r) > 1e-5
    print('ALL PASS')


if __name__ == '__main__':
    main()

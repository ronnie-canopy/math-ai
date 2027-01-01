"""#277. Which eigenvalues survive every local change of one coefficient.

(a) Exact: for y1'' = (Q+1/2) y1, y2'' = (Q-1/2) y2 the Wronskian u = y1' y2 - y1 y2' has u' = y1 y2 and
    K u = u'''' - 4 Q u'' - 2 Q' u' + u = 0, and i d K = i d^5 + M_3(2Q) + i d.
(b) Exact: Green's identity behind the criterion, for M_j(f) with j = 1,...,6:
conj(v) M_j(f) u - f D_j(v,u) is a derivative.
(c) Numerical, without using (a): Q = 0 on the left, Q = -1/2 - 0.3 cos 2x on the right, random bumps between. The two
    planes of decaying solutions of K u = 0 always meet in a line. With equal ends they do not meet. A change of the
    first-order coefficient removes the intersection (in the five-dimensional solution space of i d K).
(d) Numerical, order seven: -d^7 - d^5 + (d c d^2 + d^2 c d)/2 + d with c = 0 on the left and c = 1.1 + 0.8 cos 2x on
    the right. The spaces of decaying solutions have dimension three.
    They meet in a line after bumps in the coefficients of order three and five,
    and in zero after a bump in the coefficient of order one.
"""
from itertools import pairwise

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def exact_product():
    x = sp.symbols('x')
    Q = sp.Function('Q')(x)
    a, b, c, d = sp.symbols('a b c d')     # y1, y1', y2, y2'
    h = sp.Rational(1, 2)

    def D(w):
        return sp.expand(sp.diff(w, x) + sp.diff(w, a) * b + sp.diff(w, b) * (Q + h) * a
                         + sp.diff(w, c) * d + sp.diff(w, d) * (Q - h) * c)
    u = [b * c - a * d]
    for _ in range(4):
        u.append(D(u[-1]))
    assert sp.expand(u[1] - a * c) == 0
    assert sp.expand(u[4] - 4 * Q * u[2] - 2 * sp.diff(Q, x) * u[1] + u[0]) == 0
    f = sp.Function('f')(x)
    K = sp.diff(f, x, 4) - 4 * Q * sp.diff(f, x, 2) - 2 * sp.diff(Q, x) * sp.diff(f, x) + f
    m3 = -sp.I * (sp.diff(2 * Q * sp.diff(f, x, 2), x) + sp.diff(2 * Q * sp.diff(f, x), x, 2))
    assert sp.expand((sp.I * sp.diff(K, x) - sp.I * sp.diff(f, x, 5) - m3 - sp.I * sp.diff(f, x)).doit()) == 0
    print('(a) u = W(y1, y2), u\' = y1 y2, K u = 0, i d K = i d^5 + M_3(2Q) + i d (exact)')


def exact_green():
    x = sp.symbols('x')
    f, u, w = (sp.Function(s)(x) for s in 'fuw')      # w is conj(v)

    def d(e, k):
        return sp.diff(e, x, k) if k else e
    for j in range(1, 7):
        m = j // 2
        if j % 2:
            op = sp.I * (-1)**m * (d(f * d(u, m + 1), m) + d(f * d(u, m), m + 1))
            density = sp.I * (d(w, m) * d(u, m + 1) - d(w, m + 1) * d(u, m))
        else:
            op = (-1)**m * d(f * d(u, m), m)
            density = d(w, m) * d(u, m)
        e = sp.expand((w * op - f * density).doit())
        for g in (f, u, w):         # a differential polynomial is a derivative iff its variational derivatives vanish
            var = sum((-1)**k * d(sp.diff(e, d(g, k)), k) for k in range(2 * j + 2))
            assert sp.expand(var.doit()) == 0
    print('(b) integral of conj(v) M_j(f) u = integral of f D_j(v, u), j = 1..6 (exact)')


def step(x):
    x = np.clip(x, 1e-9, 1 - 1e-9)
    return 1 / (1 + np.exp(np.clip(1 / x - 1 / (1 - x), -700, 700)))


def bump(x, c, w):
    t = (x - c) / w
    return np.exp(-1 / (1 - t * t)) if abs(t) < 1 else 0.0


class Example:
    """u1 = u', u2 = u'', u3 = u''' - 2Q u', u4 = K-type flux; the first-order coefficient 1 + 2 f is not constant."""

    def __init__(self, right, bumps, first=0.0):
        self.right, self.bumps, self.first = right, bumps, first

    def Q(self, x):
        val = step(x / 2) * (-0.5 - 0.3 * np.cos(2 * x)) if self.right else 0.0
        return val + sum(h * bump(x, c, w) for h, c, w in self.bumps)

    def rhs(self, x, y):
        # i d K + M_1(f) = i (d K + f d + d f). With z4 = u'''' - 2Q u'' - (2Q u')' + (1+f) u: z4' = -f u'
        U = y.reshape(5, -1)
        Q, f = self.Q(x), self.first * bump(x, 1.0, 1.0)
        return np.vstack([U[1], U[2], U[3] + 2 * Q * U[1], U[4] + 2 * Q * U[2] - (1 + f) * U[0], -f * U[1]]).ravel()

    def flow(self, x0, x1, U):
        return solve_ivp(self.rhs, (x0, x1), U.ravel(), method='DOP853', rtol=1e-10, atol=1e-12,
                         max_step=0.25).y[:, -1].reshape(5, -1)


def decaying(M, small):
    w, V = np.linalg.eig(M)
    keep = [k for k in range(5) if (abs(w[k]) < 0.99 if small else abs(w[k]) > 1.01)]
    S = np.hstack([V[:, keep].real, V[:, keep].imag])
    U, s, _ = np.linalg.svd(S)
    assert len(keep) == 2 and s[1] > 1e-3 and s[2] < 1e-8
    return U[:, :2]


def smallest_angle(ex):
    start, end = -2.0, 4 * np.pi
    Id = np.eye(5)
    L = decaying(ex.flow(start - np.pi, start, Id), False)
    R = decaying(ex.flow(end, end + np.pi, Id), True)
    middle = np.pi
    # unstable directions grow: transport towards the middle, where both frames are orthonormalized
    L = np.linalg.qr(ex.flow(start, middle, L))[0]
    R = np.linalg.qr(ex.flow(end, middle, R))[0]
    return np.linalg.svd(np.hstack([L, R]))[1][2:]


def numerical():
    rng = np.random.default_rng(277)
    worst, second = 0.0, 1.0
    for _ in range(6):
        bumps = [(rng.uniform(-3, 3), rng.uniform(0, 4), rng.uniform(0.5, 1.5)) for _ in range(3)]
        s = smallest_angle(Example(True, bumps))
        worst, second = max(worst, s[1]), min(second, s[0])
    print(f'(c) different phases, six random changes of Q: smallest singular value <= {worst:.1e}, next >= {second:.2e}')
    assert worst < 1e-6 and second > 1e-3
    equal = min(smallest_angle(Example(False, [(rng.uniform(-3, 3), rng.uniform(0, 4), 1.0)]))[1] for _ in range(4))
    print(f'    equal ends: smallest singular value >= {equal:.2e}')
    assert equal > 1e-4
    removed = [smallest_angle(Example(True, [], first))[1] for first in (0.1, 0.2)]
    print('    after a change of the first-order coefficient by 0.1, 0.2:', ', '.join(f'{r:.2e}' for r in removed))
    assert min(removed) > 1e-5 > 10 * worst


def order_seven(b3, b5, b1):
    x = sp.symbols('x')
    c = (1 + sp.tanh(2 * x)) / 2 * (sp.Rational(11, 10)
                                    + sp.Rational(4, 5) * sp.cos(2 * x)) + b3 * sp.exp(-2 * (x - 1)**2)
    f, g = b5 * sp.exp(-2 * (x - sp.Rational(1, 2))**2), b1 * sp.exp(-2 * x**2)
    coeffs = sp.lambdify(x, [c, c.diff(x), c.diff(x, 2), f, f.diff(x), f.diff(x, 2), f.diff(x, 3), g, g.diff(x)])

    def rhs(t, y):
        U = y.reshape(7, -1)
        c0, c1, c2, f0, f1, f2, f3, g0, g1 = coeffs(t)
        u7 = (-U[5] + c0 * U[3] + 1.5 * c1 * U[2] + 0.5 * c2 * U[1] + U[1]
              + 2 * f0 * U[5] + 5 * f1 * U[4] + 4 * f2 * U[3] + f3 * U[2] + 2 * g0 * U[1] + g1 * U[0])
        return np.vstack([U[1:], u7]).ravel()

    def flow(a, b, U):
        return solve_ivp(rhs, (a, b), U.ravel(), method='DOP853', rtol=1e-10, atol=1e-12).y[:, -1].reshape(7, -1)

    def plane(M, small):
        w, V = np.linalg.eig(M)
        keep = [k for k in range(7) if (abs(w[k]) < 0.98 if small else abs(w[k]) > 1.02)]
        assert len(keep) == 3
        return np.linalg.svd(np.hstack([V[:, keep].real, V[:, keep].imag]))[0][:, :3]

    start, end = -3 * np.pi, 4 * np.pi
    frames = []
    for P, a in ((plane(flow(start - np.pi, start, np.eye(7)), False), start),
                 (plane(flow(end, end + np.pi, np.eye(7)), True), end)):
        grid = np.linspace(a, 1.0, 7)
        for s, t in pairwise(grid):
            P = np.linalg.qr(flow(s, t, P))[0]
        frames.append(P)
    return np.linalg.svd(np.hstack(frames))[1][-2:]


def seven():
    kept = [order_seven(*p) for p in ((0, 0, 0), (0.7, 0, 0), (0, 0.1, 0), (-1, -0.1, 0))]
    gone = order_seven(0, 0, 0.1)
    print(f'(d) order seven: smallest singular value <= {max(k[1] for k in kept):.1e}, next >= {min(k[0] for k in kept):.2f};',
          f'after a change of order one {gone[1]:.1e}')
    assert max(k[1] for k in kept) < 1e-7 and min(k[0] for k in kept) > 0.1 and gone[1] > 1e-3


if __name__ == '__main__':
    exact_product()
    exact_green()
    numerical()
    seven()
    print('ALL PASS')

"""Pointwise bounds for q_1 and p when one interval is a zigzag,
and monotone averages (#268, notes/pointwise-bounds.md).

J_k = (a, b) is the only zigzag, r = ((b - a)/4)^(1/3), m = (a + b)/2.  Claims:
  q_1(x) >= 3 r^2,   p(x) + m = -s (q_1(x) - 3 r^2),  s between the extremes of eta/2 over the other intervals,
  eta(l) the real root of eta^3 - 3 r^2 eta = l - m;  the average of q_1 increases with J and is at most 3 (L/4)^(2/3).
A. Slit half plane: linear programs over all admissible differentials (extreme values of q_1 and of p + m + s (q_1 - 3
r^2)).
B. The operator of genus two of check_glued_operator.py: q_1, p along the flow, all four splittings,
inside the ranges of A.
C. Averages for increasing sets and against the interval that spans J.
D. Several zigzags, bands shrunk to points: y^3 = prod (l - t_i)^(1, 2, 1, 2, ...).  The average of q_1 is positive,
   and S has one zero in every (t_{2j}, t_{2j+2}) up to the position of the sign change (the step of the proof),
   negative at +infinity.
Numerical (double precision).
"""
import itertools
import sys

import numpy as np
from check_glued_operator import Curve
from check_infinite_intervals import Slits
from check_interval_curves import START
from scipy.optimize import linprog
from scipy.special import roots_jacobi

FAIL = []


def jacobi_nodes(n, alpha, beta):
    # For alpha+beta=-1 SciPy evaluates an unused 0/0 at k=1 in np.where.
    with np.errstate(invalid='ignore', divide='ignore'):
        x, w = roots_jacobi(n, alpha, beta)
    assert np.all(np.isfinite(x)) and np.all(abs(x) < 1)
    assert np.all(np.isfinite(w)) and np.all(w > 0)
    return x, w


def report(name, ok, note=''):
    print(('PASS ' if ok else 'FAIL ') + name + (': ' + note if note else ''))
    if not ok:
        FAIL.append(name)


def constant(length):
    """q_1 of the constant pair with an interval of this length."""
    return 3 * (length / 4) ** (2 / 3)


def eta(lam, a, b):
    r = np.roots([1, 0, -constant(b - a), (a + b) / 2 - lam])
    return r[np.argmin(abs(r.imag))].real


class Cone:
    """v = -Im w - sum of Green potentials of charges on the slits, constant on each slit (constants c_j).
     The densities on
    both sides of the slits and on the real axis are affine in c, and so are q_1 and p."""

    def __init__(self, a, b, others, n=40):
        self.a, self.b, self.others = a, b, others
        s = Slits(a, b, others, n=n)
        z, m = s.z, len(others)
        x = np.cos((np.arange(n) + 0.5) * np.pi / n)
        half = np.array([(q - p) / 2 for p, q in others])
        lp = 3 * z ** 2 - s.c
        z1 = half[:, None] / lp
        z2 = -6 * z * z1 ** 2 / lp
        f, normal = z.ravel(), 1j * (z1 / abs(z1)).ravel()
        d = f[:, None] - f[None, :]
        np.fill_diagonal(d, 1)
        k = np.real(normal[:, None] / d)
        np.fill_diagonal(k, np.real(1j * z2 / (2 * z1 * abs(z1))).ravel())
        k = k - np.real(normal[:, None] / (f[:, None] - f.conj()[None, :]))
        q = [np.linalg.solve(s.A, -f.imag)] + [np.linalg.solve(s.A, -np.repeat(np.eye(m)[j], n)) for j in range(m)]
        w, jac = np.tile(1 / np.sqrt(1 - x ** 2), m), abs(z1).ravel()
        e = [(-normal.imag if i == 0 else 0) + k @ v / n for i, v in enumerate(q)]
        sides = [np.r_[v * w + u * jac, v * w - u * jac] / np.tile(w, 2) for v, u in zip(q, e)]
        t = np.sinh(np.linspace(-9, 9, 1201)) * 0.02
        axis = [-(s.field(t, v) + (1 if i else 0)).real for i, v in enumerate(q)]
        self.G = np.vstack([np.array(sides).T, np.array(axis).T])       # rows @ (1, c) >= 0
        self.q1 = np.array([6 * np.sum(-f.imag * v) / n for v in q])       # q_1 - 3 r^2
        self.p = np.array([6 * np.sum(-f.imag * f.real * v) / n for v in q])   # p + m

    def low(self, obj):
        free = [(None, None)] * len(self.others)
        r = linprog(obj[1:], A_ub=-self.G[:, 1:], b_ub=self.G[:, 0], bounds=free)
        assert r.status == 0
        return obj[0] + r.fun

    def slopes(self):
        v = [eta(t, self.a, self.b) / 2 for iv in self.others for t in iv]
        return min(v), max(v)


def part_a():
    cases = [(-1, 1.2, [(-6, -2), (2, 5)]), (0, 1, [(-1, -0.3)]), (0, 1, [(-1, -0.001)]), (0, 1, [(-9, -8)]),
             (0, 1, [(2, 2.01)]),
             (0, 1, [(-0.5, -0.2), (1.3, 1.6), (2, 4)]), (0, 0.05, [(-2, -1), (1, 2)]), (0, 0.05, [(1, 2)])]
    ok, worst, over = True, np.inf, 0
    for a, b, others in cases:
        c = Cone(a, b, others)
        lo, hi = c.low(c.q1), -c.low(-c.q1)
        s0, s1 = c.slopes()
        up, down = c.low(c.p + s1 * c.q1), c.low(-c.p - s0 * c.q1)
        ends = [a, b] + [t for iv in others for t in iv]
        hull = constant(max(ends) - min(ends)) - constant(b - a)
        ok &= lo > 0 and min(up, down) > -1e-7 and c.q1[0] < hull and c.G[:, 0].min() > 0
        worst, over = min(worst, lo), over + (hi > hull)
        print(f'   {(a, b)} {others}: q_1 - 3r^2 in [{lo:.4f}, {hi:.4f}], average {c.q1[0]:.4f}, spanning interval {hull:.4f}, '
              f'cone margins {up:.4f}, {down:.4f}')
    report('A pointwise bound and cone for q_1, p', ok and over > 0,
           f'least q_1 - 3 r^2 = {worst:.4f}; in {over} of {len(cases)} cases the maximum exceeds the value for the spanning interval')


def part_b():
    ends = (-6, -2, -1, 1.2, 2, 5)
    curve = Curve(ends, next(v for v in START if abs(v[7] + 0.0096404) < 1e-5))
    c = Cone(-1, 1.2, [(-6, -2), (2, 5)])
    base, mid = constant(2.2), 0.1
    lo, hi = c.low(c.q1), -c.low(-c.q1)
    s0, s1 = c.slopes()
    mean = (3 * curve.a - curve.A[2] - base, -1.5 * curve.b + curve.B[3] + mid)
    ok = max(abs(mean[0] - c.q1[0]), abs(mean[1] - c.p[0])) < 1e-6
    up = [t for t in curve.zeros()[0] if t[0].imag > 0]
    seen, errors = [], []
    for sg in itertools.product((0, 1), repeat=2):
        d = [t if g == 0 else (np.conj(t[0]), np.conj(t[1])) for t, g in zip(up, sg)]
        q1, p, _ = curve.flow(d, 30.0, 12000)
        ok &= max(np.max(abs(q1.imag)), np.max(abs(p.imag))) < 1e-7
        dq, dp = q1.real - base, p.real + mid
        # The range of a primitive bounds every subinterval discrepancy.
        for samples, average in zip((dq, dp), mean, strict=True):
            increments = (samples[1:]+samples[:-1]-2*average)*(15/12000)
            errors.append(np.ptp(np.r_[0., np.cumsum(increments)]))
        ok &= dq.min() > lo - 1e-7 and dq.max() < hi + 1e-7 and np.min(dp + s1 * dq) > 0 and np.max(dp + s0 * dq) < 0
        seen += [dq.min(), dq.max()]
    report('B integrated errors on all grid intervals', max(errors) < 3,
           f'largest q and p errors {max(errors[::2]):.6g}, {max(errors[1::2]):.6g}')
    report('B operator of genus two',
           ok, f'averages agree; q_1 - 3r^2 in [{min(seen):.4f}, {max(seen):.4f}] along the flow, '
           f'possible range [{lo:.4f}, {hi:.4f}]')


def part_c():
    chains = [[(0, 1, [(1.5, 2)]), (0, 1, [(1.5, 3)]), (0, 1, [(1.2, 3), (4, 5)]), (-0.2, 1, [(1.1, 3), (3.5, 5)]),
               (-0.2, 1, [(1.1, 5)])],
              [(0, 0.2, [(-1, -0.9)]), (0, 0.2, [(-1, -0.5), (0.6, 0.7)]), (0, 0.3, [(-1, -0.2), (0.4, 0.8)]),
               (-0.1, 0.35, [(-1, -0.2), (0.4, 0.8)])]]
    ok, out = True, []
    for chain in chains:
        v = [constant(b - a) + Cone(a, b, o).q1[0] for a, b, o in chain]
        ends = [t for iv in chain[-1][2] + [chain[-1][:2]] for t in iv]
        v = [constant(chain[0][1] - chain[0][0])] + v + [constant(max(ends) - min(ends))]
        ok &= np.all(np.diff(v) > 0)
        out.append(' < '.join(f'{t:.4f}' for t in v))
    report('C averages increase with J', ok, '; '.join(out))


def switches(t, n=60):
    """Average of q_1 for K^+ with J empty and the gluing changing at the 2m+1 points t_i.
     theta = R prod(l - t_even) dl/y^2
    + S dl/y with deg R = m, R monic, deg S = m - 1, and real periods; e_2 is the leading coefficient of S."""
    t = np.sort(np.array(t, float))
    m, ex = len(t) // 2, np.where(np.arange(len(t)) % 2 == 0, 1, 2)
    M, rhs = np.zeros((2 * m, 2 * m)), np.zeros(2 * m)
    for i in range(2 * m):
        a, b = t[i], t[i + 1]
        others = [j for j in range(len(t)) if j not in (i, i + 1)]
        sign_e = np.prod(np.sign((a + b) / 2 - t[1::2]))
        sign_y = np.prod(np.sign((a + b) / 2 - t[0::2]))

        def quad(power, sign, i=i, a=a, b=b, others=others):
            """Integral over (a, b) of sign * prod |l - t_j|^power_j * l^k, k = 0..m."""
            x, w = jacobi_nodes(n, power[i + 1], power[i])
            lam = (a + b) / 2 + (b - a) / 2 * x
            f = w * np.prod([abs(lam - t[j]) ** power[j] for j in others], axis=0) if others else w
            return sign * ((b - a) / 2) ** (power[i] + power[i + 1]
                                            + 1) * np.array([np.sum(f * lam ** k) for k in range(m + 1)])
        first = quad(np.where(ex == 2, 1, 0) - 2 * ex / 3, sign_e)
        second = quad(-ex / 3, sign_y)
        M[i], rhs[i] = np.r_[first[:m], -second[:m]], -first[m]
    s = np.linalg.solve(M, rhs)[m:]                                  # coefficients of S, lowest first
    zeros = np.roots(s[::-1])
    signs = np.all(abs(zeros.imag) < 1e-9 * (1 + abs(zeros))) and len(zeros) == m - 1
    # S keeps the sign of prod(l - t_odd) at one point of each interval, so its zeros separate t_1 < t_2 < ...
    # in this sense
    signs = signs and all(t[2 * j + 1] < z < t[2 * j + 3] for j, z in enumerate(np.sort(zeros.real)))
    return -3 * s[-1], signs


def part_d():
    rng, out, signs = np.random.default_rng(0), [], True
    for m in (1, 2, 3):
        v = [switches(np.cumsum(np.exp(rng.normal(0, 1.5, 2 * m + 1)))) for _ in range(500)]
        out.append(min(t[0] for t in v))
        signs &= all(t[1] for t in v)
    # closed form for (-1, 0, 1): average = 3 A/B, A = int l^(2/3) (1-l^2)^(-2/3),
    # B = int l^(-2/3) (1-l^2)^(-1/3) over (0, 1)
    x, w = jacobi_nodes(80, -2 / 3, 2 / 3)
    y, v = jacobi_nodes(80, -1 / 3, -2 / 3)
    x, y = (1 + x) / 2, (1 + y) / 2
    exact = 3 * np.sum(w * (1 + x) ** (-2 / 3)) / 2 / (np.sum(v * (1 + y) ** (-1 / 3)))
    err = abs(switches([-1, 0, 1])[0] - exact)
    report('D several zigzags shrunk to points', min(out) > 0 and signs and err < 1e-10,
           f'least averages {np.round(out, 4)} for 3, 5, 7 points, zeros of S as in the proof: {signs}; (-1,0,1): {exact:.6f}, error {err:.0e}')


if __name__ == '__main__':
    part_a()
    part_b()
    part_c()
    part_d()
    print('ALL PASS' if not FAIL else 'FAILED: ' + ', '.join(FAIL))
    sys.exit(bool(FAIL))

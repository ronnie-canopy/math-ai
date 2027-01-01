"""Part V, Theorem 2.14 (#266): infinitely many intervals of multiplicity three.

With the only zigzag over J_1 the half K+ of the curve is the lower half plane of kappa without slits:
lam = kappa^3 - c kappa + d is real on the slits, which lie over the other J_k.
The harmonic function u is found from a charge on the slits.

A. The fluxes of u around the slits equal the oval periods of the genus-two curve of check_glued_operator.py, which are
   computed there from the algebraic equation.
B. The identity of the proof: the integral of |theta|/(1 + lam^2) over the real points is 2 pi Re omega_1(i).
C. Intervals 4^-k (-2, -1), k = 1, 2, ..., next to J_1 = (0, 1): the entropy of the harmonic measure,
   the mean of q_1 and Re omega_1(i) converge as intervals are added.
   The sum in the theorem bounds the entropy up to a constant.
Numerical, no certification.
"""
import sys

import numpy as np

FAIL = []


def report(name, ok, note=''):
    print(('PASS ' if ok else 'FAIL ') + name + (': ' + note if note else ''))
    if not ok:
        FAIL.append(name)


class Slits:
    """J1 = (a, b) and further intervals. n nodes on each slit."""

    def __init__(self, a, b, others, n=60):
        self.c = 3 * ((b - a) / 4) ** (2 / 3)
        self.d = (a + b) / 2
        self.others = others
        x = np.cos((np.arange(n) + 0.5) * np.pi / n)
        self.lam = np.array([(p + q) / 2 + (q - p) / 2 * x for p, q in others])
        self.z = np.array([[self.kap(t) for t in row] for row in self.lam])
        self.n = n
        z = self.z.ravel()
        m = len(others)
        # u = -Im kappa - sum_k int g(kappa, s) dq_k(s), dq_k = Q(x) dx / (pi sqrt(1 - x^2)),
        # g = log|(k - conj s)/(k - s)|
        A = np.log(abs(z[:, None] - z.conj()[None, :])) / n
        for i in range(m):
            for j in range(m):
                zi, zj = self.z[i], self.z[j]
                D = abs(zi[:, None] - zj[None, :])
                blk = slice(i * n, (i + 1) * n), slice(j * n, (j + 1) * n)
                if i != j:
                    A[blk] -= np.log(D) / n
                    continue
                X = abs(x[:, None] - x[None, :])
                half = (others[i][1] - others[i][0]) / 2
                np.fill_diagonal(D, half / abs(3 * zi ** 2 - self.c))
                np.fill_diagonal(X, 1)
                # exact for log|x - y| on Chebyshev polynomials: -log 2 - sum 2 T_k(x) T_k(y)/k
                th = (np.arange(n) + 0.5) * np.pi / n
                k = np.arange(1, n)
                T = np.cos(np.outer(th, k))
                A[blk] -= (np.log(D / X) - np.log(2) - 2 * (T / k) @ T.T) / n
        self.A = A
        self.Q = np.linalg.solve(A, -z.imag).reshape(m, n) if m else np.zeros((0, n))

    def kap(self, t):
        """The point of the open lower half plane over a real t outside J_1."""
        r = np.roots([1, 0, -self.c, self.d - t])
        return r[np.argmin(r.imag)]

    def field(self, k, Q=None):
        """2 i du/dkappa of the solution, with sign so that it is -1 at infinity."""
        Q = self.Q if Q is None else Q
        k = np.asarray(k, complex)
        s = self.z.ravel()
        return -1 - 1j * ((1 / (k[..., None] - s.conj()) - 1 / (k[..., None] - s)) @ Q.ravel()) / self.n

    def e2(self):
        """theta = -(1 + e_2 / kap^2 + ...) d kap with kap^3 = lam; mean of q_1 is -3 e_2."""
        s = self.z.ravel()
        own = (1j * (s.conj() - s) @ self.Q.ravel() / self.n).real      # coefficient of 1/kappa^2
        # kappa = kap + c/(3 kap) + ..., d kappa = (1 - c/(3 kap^2)) d kap
        return own - self.c / 3

    def harmonic(self, p):
        """Harmonic measure from p: charges on the slits, and a density on the real kappa axis."""
        z = self.z.ravel()
        q = np.linalg.solve(self.A, np.log(abs((z - np.conj(p)) / (z - p)))).reshape(self.z.shape)

        def dens(x):
            out = -p.imag / (abs(x - p) ** 2 * np.pi)
            s = z
            return out + (s.imag / (abs(x[:, None] - s) ** 2 * np.pi)) @ q.ravel() / self.n
        return q, dens


def part_a():
    s = Slits(-1, 1.2, [(-6, -2), (2, 5)])
    flux = 2 * np.pi * s.Q.mean(axis=1)
    old = np.array([2.165188, 1.85861])
    report('A fluxes and oval periods of the genus-two curve', np.max(abs(abs(flux) - old)) < 1e-5, f'{flux}')


def real_grid():
    t = np.linspace(-19, 19, 260001)
    return np.sinh(t) * 0.01


def trapz(y, x):
    return np.sum((y[1:] + y[:-1]) * np.diff(x)) / 2


def part_b(s):
    x = real_grid()
    lam = x ** 3 - s.c * x + s.d
    val = trapz(-s.field(x).real / (1 + lam ** 2), x)
    im = abs(s.field(x).imag).max()
    # both sides of each slit: |f| dlam on the two sides,
    # the jump part is Q and the mean part cancels in the sum of signs
    k = 1j * 0
    for i, (p, q) in enumerate(s.others):
        th = (np.arange(4000) + 0.5) * np.pi / 4000
        t = (p + q) / 2 + (q - p) / 2 * np.cos(th)
        co = np.polynomial.chebyshev.chebfit(np.cos((np.arange(s.n) + 0.5) * np.pi / s.n), s.Q[i], s.n - 1)
        Qx = np.polynomial.chebyshev.chebval(np.cos(th), co)
        k += 2 * np.pi * np.mean(Qx / (1 + t ** 2))
    p = root_sheet_one(s, 1j)
    w = s.field(p) / (3 * p ** 2 - s.c)
    return (val + k.real), 2 * np.pi * w.real, im


def root_sheet_one(s, lam):
    r = np.roots([1, 0, -s.c, s.d - lam])
    r = r[r.imag < 0]
    assert len(r) == 1
    return r[0]


def entropy(s, p):
    q, dens = s.harmonic(p)
    x = real_grid()
    lam = x ** 3 - s.c * x + s.d
    d = dens(x)
    jac = abs(3 * x ** 2 - s.c)
    total = trapz(d, x) + q.mean(axis=1).sum()
    ent = trapz(d * np.log(np.maximum(d * (1 + lam ** 2) / np.maximum(jac, 1e-12), 1e-300)), x)
    parts = []
    for (a, b), row in zip(s.others, q):
        # density of both sides together in lam: row / (pi sqrt((t - a)(b - t))); one side has at most all of it
        th = (np.arange(s.n) + 0.5) * np.pi / s.n
        half = (b - a) / 2
        t = (a + b) / 2 + half * np.cos(th)
        parts.append(np.mean(row * np.log(np.maximum(1, row * (1 + t ** 2) / (np.pi * half * np.sin(th))))))
    return total, ent + sum(parts), parts


def part_c():
    rows = []
    for m in range(1, 13):
        oth = [(-2 * 4.0 ** -k, -4.0 ** -k) for k in range(1, m + 1)]
        s = Slits(0, 1, oth, n=40)
        p = root_sheet_one(s, 1j)
        w = (s.field(p) / (3 * p ** 2 - s.c)).real
        tot, ent, parts = entropy(s, p)
        rows.append((-3 * s.e2(), w, ent, tot, parts))
    v = np.array([r[:4] for r in rows])
    steps = abs(np.diff(v[:, :3], axis=0))
    ok = np.all(steps[-1] < 5e-3) and np.all(steps[-1] < 0.05
                                             * steps[1:4].max(axis=0)) and np.max(abs(v[:, 3] - 1)) < 1e-5
    parts = np.array(rows[-1][4])
    bound = np.array([(2 * 4.0 ** -k) ** 0.5 * np.log(np.e + 4.0 ** k) for k in range(1, 13)])
    ok &= np.max(parts / bound) < 2
    report('C bounds that are uniform in the number of intervals', ok,
           f'mean q_1 {v[0, 0]:.4f} to {v[-1, 0]:.6f}, Re omega_1(i) {v[-1, 1]:.6f}, entropy {v[0, 2]:.4f} to {v[-1, 2]:.4f}, '
           f'last steps {steps[-1]}, largest part/bound {np.max(parts / bound):.3f}')


if __name__ == '__main__':
    part_a()
    for name, s in (('genus two', Slits(-1, 1.2, [(-6, -2), (2, 5)])), ('genus zero', Slits(-1, 1.2, [])),
                    ('genus five', Slits(0, 1, [(-2 * 4.0 ** -k, -4.0 ** -k) for k in range(1, 6)]))):
        a, b, im = part_b(s)
        report(f'B integral identity, {name}', abs(a / b - 1) < 2e-4 and im < 1e-10, f'{a:.7f} {b:.7f}')
    part_c()
    print('ALL PASS' if not FAIL else 'FAILED: ' + ', '.join(FAIL))
    sys.exit(bool(FAIL))

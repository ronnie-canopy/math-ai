"""Adding ovals at fixed contact (#391, notes/gap-transfer.md).

1. Genus zero to one. For E = w^3 + 3w and a slit of half-length delta at P = i sqrt 3, E(P) = 0, the new oval has
   int dk = 2 pi a with a = Im P / log(4 Im P |E'(P)| / delta) up to a power of delta.
   Compared with the exact elliptic curve.
2. Genus three with contact seven, from formulas that do not use the slit:
   E^2 = X = p'(u) - be p(u) - ga on an elliptic curve
   (p, p' Weierstrass functions), dk = (p' + al p + b) du/E. X has three simple zeros u1 < u2 < u3 on the real circle.
   Real periods: the integrals of dk over (0, u1) and (u2, u3) vanish. The velocity is v = X'/(2(p' + al p + b)),
   a function of u, and contact seven at u3 means v' = v'' = 0 there.
   The solution for u2 - u1 = 2 d L is found from many starts, for d from 1e-15 to 0.08, and tested:
   other critical points of v, order of contact on the new oval, periods,
   and the limit v0/T^2 = 1.29504 of genus two (check_rhombic_contact.py).
3. A value of d with equal periods of dk: a periodic operator with p = 0 and contact seven in genus three.
4. Nondegeneracy in the flat model of check_even_genus_contact.py:
   the derivative of log(-T) in log l at the fixed direction has no eigenvalue one, g = 2, 4, 6, 8.
Numerical. About 40 s on eight processes."""
import sys
from multiprocessing import Pool

import numpy as np
from check_even_genus_contact import alternating, periods
from scipy.optimize import brentq, fsolve

XG, WG = np.polynomial.legendre.leggauss(60)
SG, HG = (XG + 1) / 2, WG / 2


def agm(a, b):
    for _ in range(40):
        a, b = (a + b) / 2, np.sqrt(a * b)
    return a


class Weierstrass:
    def __init__(self, g2, g3):
        r = np.roots([4, 0, -g2, -g3])
        e = np.sort(r[abs(r.imag) < 1e-9].real)[::-1]
        if len(e) == 3:
            self.L = np.pi / agm(np.sqrt(e[0] - e[2]), np.sqrt(e[0] - e[1]))
            self.w = 1j * np.pi / agm(np.sqrt(e[0] - e[2]), np.sqrt(e[1] - e[2]))
        else:
            h = np.sqrt(3 * e[0]**2 - g2 / 4)
            self.L = 2 * np.pi / agm(2 * np.sqrt(h), np.sqrt(3 * e[0] + 2 * h))
            self.w = self.L / 2 + 1j * np.pi / agm(2 * np.sqrt(h), np.sqrt(2 * h - 3 * e[0]))
        q = np.exp(2j * np.pi * self.w / self.L)
        self.n = np.arange(1, 60)
        self.c = self.n * q**self.n / (1 - q**self.n)
        self.e, self.g2, self.g3 = 1 / 3 - 8 * np.sum(self.c), g2, g3

    def __call__(self, u):
        z, s = np.pi * np.asarray(u) / self.L, np.pi / self.L
        k = 2 * np.multiply.outer(z, self.n)
        return (s * s * (1 / np.sin(z)**2 - self.e - 8 * np.sum(self.c * np.cos(k), -1)),
                s**3 * (-2 * np.cos(z) / np.sin(z)**3 + 16 * np.sum(self.c * self.n * np.sin(k), -1)))

    def sigma(self, u):
        """Odd theta function with derivative one at zero."""
        z, q = np.pi * np.asarray(u) / self.L, np.exp(2j * np.pi * self.w / self.L)**self.n
        f = 1 - 2 * np.multiply.outer(np.cos(2 * z), q) + q * q
        return self.L / np.pi * np.sin(z) * np.prod(f / (1 - q)**2, -1)


class Curve:
    """ph: (g2, g3) = (cos ph, sin ph). The zeros of X are (m - d) L, (m + d) L, (1 - 2m) L."""

    def __init__(self, ph, m, d):
        self.P = P = Weierstrass(np.cos(ph), np.sin(ph))
        L, self.m, self.d = P.L, m * P.L, d * P.L
        self.u = u = np.array([(m - d) * L, (m + d) * L, (1 - 2 * m) * L])
        if not 0 < u[0] < u[1] < u[2] < L:
            raise ArithmeticError('order of the zeros')
        x, y = (z.real for z in P(u))
        self.be = (y[2] - y[0]) / (x[2] - x[0])               # line through u3 and u1, stable as d -> 0
        self.x3, self.y3 = x[2], y[2]
        self.K = -2 / (P.sigma(u[0]) * P.sigma(u[1]) * P.sigma(2 * self.m))
        A, B = self.integral('zero'), self.integral('gap')
        self.al, self.b = np.linalg.solve(np.array([A[1:], B[1:]]), -np.array([A[0], B[0]])).real

    def X(self, u):
        """p, p' and X/((u - u1)(u - u2)), from the product of sigma functions, without cancellation."""
        s, u = self.P.sigma, np.asarray(u)
        f = [np.where(abs(u - z) < 1e-9 * self.P.L, 1, s(u - z) / np.where(u == z, 1, u - z)) for z in self.u[:2]]
        return *self.P(u), self.K * f[0] * f[1] * s(u + 2 * self.m) / s(u)**3

    def full(self, u):
        u = np.where(np.imag(u) > self.P.w.imag / 2, u - self.P.w, u)
        x, y, X = self.X(u)
        return x, y, X * (u - self.u[0]) * (u - self.u[1])

    def pair(self, c, side):
        """From the pair u1, u2 to the point c on one side, u = m + side d cosh t."""
        T = np.arccosh(abs(c - self.m) / self.d)
        out = 0
        for k in range(4):
            t = T * (k + SG) / 4
            u = self.m + side * self.d * np.cosh(t)
            x, y, X = self.X(u)
            r = np.sqrt(abs(X.real))
            out = out + np.array([np.sum(T / 4 * HG * g.real / r) for g in (y, x, x * 0 + 1)])
        return out

    def end(self, c):
        """From c to u3."""
        h = self.u[2] - c
        x, y, X = self.full(self.u[2] - h * SG**2)
        return np.array([np.sum(2 * abs(h) * SG * HG * g.real / np.sqrt(abs(X.real))) for g in (y, x, x * 0 + 1)])

    def pole(self, u0):
        """Finite part from zero to u0 in t = sqrt u, by a half circle. The integrand is even in t."""
        t = np.sqrt(complex(u0)) * np.exp(1j * np.pi * SG[::-1])
        x, y, X = self.full(t * t)
        den, dt = np.sqrt(-t**6 * X) / t**3, -1j * np.pi * t * HG[::-1]
        return np.array([np.sum(t * dt * g / den) for g in (y, x, x * 0 + 1)])

    def integral(self, which):
        if which == 'zero':
            c = .3 * self.u[0]
            return self.pole(c) + self.pair(c, -1)
        c = (self.u[1] + self.u[2]) / 2
        return self.pair(c, 1) + self.end(c)

    def oval(self):
        """int dk over the new oval."""
        t = np.pi * SG
        u = self.m - self.d * np.cos(t)
        x, y, X = self.X(u)
        r = np.sqrt(abs(X.real))
        return 2 * abs(np.sum(np.pi * HG * (y.real + self.al * x.real + self.b) / r))

    def period(self):
        """int dk from u3 to u3 + w, w a lattice point off the real line. Both ends lie over the same branch point."""
        a, w, tot, last = self.u[2], self.P.w, 0, None
        for k in range(16):
            s, h = (k + SG) / 16, HG / 16                     # u = u3 + w sin^2(pi s/2)
            x, y, X = self.full(a + w * np.sin(np.pi * s / 2)**2)
            E = np.sqrt(X)
            for j in range(len(E)):                           # continuous square root
                if last is not None and abs(E[j] - last) > abs(E[j] + last):
                    E[j] = -E[j]
                last = E[j]
            tot += np.sum((y + self.al * x + self.b) * w * np.pi / 2 * np.sin(np.pi * s) * h / E)
        return tot

    def jets(self, x=None, y=None):
        """v and its first three derivatives in u/L."""
        x, y = (self.x3, self.y3) if x is None else (x, y)
        y1, y2 = 6 * x * x - self.P.g2 / 2, 12 * x * y
        y3, y4 = 12 * (y * y + x * y1), 12 * (3 * y * y1 + x * y2)
        N = [y1 - self.be * y, y2 - self.be * y1, y3 - self.be * y2, y4 - self.be * y3]
        D = [2 * (y + self.al * x + self.b), 2 * (y1 + self.al * y), 2 * (y2 + self.al * y1), 2 * (y3 + self.al * y2)]
        v = [N[0] / D[0]]
        v.append((N[1] - v[0] * D[1]) / D[0])
        v.append((N[2] - 2 * v[1] * D[1] - v[0] * D[2]) / D[0])
        v.append((N[3] - 3 * v[2] * D[1] - 3 * v[1] * D[2] - v[0] * D[3]) / D[0])
        return [z * self.P.L**j for j, z in enumerate(v)]


def equations(p, d):
    try:
        v = Curve(p[0], p[1], d).jets()
    except (ArithmeticError, np.linalg.LinAlgError):
        return np.array([1e3, 1e3])
    return np.array([v[1] / v[0], v[2] / v[0]])


def solve(a):
    d, ph, m = a
    with np.errstate(all='ignore'):
        p, info, _ier, _ = fsolve(equations, [ph, m], args=(d,), full_output=True, xtol=1e-13)
    return (p[0] % (2 * np.pi), p[1]) if np.max(abs(info['fvec'])) < 1e-7 else None


def ratio(d):
    c = Curve(*solve((d, 3.25, .21)), d)
    return c.oval() / abs(c.period()) - 1


def genus_one(t):
    """E = -c p'/2 and dk = c^(1/3) (p + e) du on a rectangular lattice, c such that the nonreal branch values are +-2i,
    as for w^3 + 3w. The oval over w/2 has the branch values +-delta. The constant e makes the imaginary period zero,
    by Legendre's relation."""
    x = np.sqrt(1 / 12)                                       # p'' = 0 at p = +-x, g2 = 1, g3 = t
    P, up, low = Weierstrass(1., t), t + x - 4 * x**3, x - 4 * x**3 - t
    c = 4 / np.sqrt(up)
    eta = np.sum(HG * P.L * P(SG * P.L + P.w / 2)[0].real)
    e = -((eta * P.w + 2j * np.pi) / P.L / P.w).real
    return np.sqrt(low) / 2 * c, abs(eta + e * P.L) / (2 * np.pi) * c**(1 / 3)


def flux(a):
    return -periods(*a)[1]


def main():
    ok = True

    def report(name, good, text=''):
        nonlocal ok
        ok &= bool(good)
        print(('ok    ' if good else 'FAIL  ') + name, text, flush=True)
    rows = []
    for t in (.19, .192, .1924, .19244, .192449):
        de, a = genus_one(t)
        rows.append((de, a, np.sqrt(3) / np.log(24 * np.sqrt(3) / de)))
    report('genus one: size of the new oval', abs(rows[-1][1] / rows[-1][2] - 1) < 1e-4,
           '; '.join(f'delta {r[0]:.2e}: {r[1]:.6f}, {r[2]:.6f}' for r in rows))
    ds = (1e-15, 1e-12, 1e-9, 1e-6, 1e-3, .02, .05, .08)
    starts = [(.01, ph, m) for ph in np.linspace(.1, 6.2, 14) for m in np.linspace(.05, .45, 8)]
    dirs = [(2, 40), (4, 26), (6, 20), (8, 14)]
    with Pool(8) as po:
        sol, scan = po.map_async(solve, [(d, 3.25, .21) for d in ds],
                                 chunksize=1), po.map_async(solve, starts, chunksize=4)
        ells = []
        for g, n in dirs:                                     # flat model
            ell = np.ones(g)
            for _ in range(8):
                ell = flux((alternating(g), ell, n))
                ell *= g / ell.sum()
            ells.append(ell)
        jobs = [(alternating(g), ell * np.exp(.02 * s * (np.arange(g) == j)), n) for (g, n), ell in zip(dirs, ells)
                for j in range(g) for s in (1, -1)]
        R = iter(po.map(flux, jobs, chunksize=1))
        sol, scan = sol.get(), [s for s in scan.get() if s is not None]
        eig = [np.linalg.eigvals(np.array([(np.log(next(R)) - np.log(next(R))) / .04 for _ in range(g)]))
               for g, _ in dirs]
    report('genus three: one solution from all starts that converge',
           len(scan) > 50 and np.ptp(np.array(scan), axis=0).max() < 1e-6,
           f'{len(scan)} of {len(starts)}')
    lim = []
    for d, p in zip(ds, sol):
        c = Curve(*p, d)
        v, T, a = c.jets(), c.period(), c.oval() / (2 * np.pi)
        L = c.P.L
        x, y = (z.real for z in c.P(np.linspace(c.u[2] + 1e-3 * L, L * (1 - 1e-3), 4000)))
        main_arc = np.array(c.jets(x, y)[1])
        x, y = (z.real for z in c.P(c.m - c.d * np.cos(np.pi * np.linspace(0, 1, 2001))))
        w = c.jets(x, y)
        # curvature on the oval: dv/dk = v_u E/(p' + al p + b), so v_u != 0 leaves the two simple zeros E = 0
        change = np.count_nonzero(np.diff(np.sign(w[1])))
        # with E = k^3 + ..., C^3 = 1/16: v0/C divided by (C T)^2
        q = 16 * v[0] / abs(T)**2
        lim.append((d, a, q, c.oval() / abs(T)))
        good = max(abs(v[1]), abs(v[2])) < 1e-6 * abs(v[3]) and abs(T.imag) < 1e-7 * abs(T) and np.all(
            main_arc * v[0] > 0) and change == 0
        report(f'd = {d}: contact seven, only simple inflections elsewhere', good and v[0] > 0,
               f'v0/T^2 = {q:.6f}, periods {abs(T):.6f}, {2 * np.pi * a:.6f}, {change} zeros of v_u on the new oval')
    s, q = np.array([r[3] for r in lim[:4]]), np.array([r[2] for r in lim[:4]])
    q0 = np.polyfit(s, q, 3)[-1]
    report('limit of genus two', abs(q0 / 1.295038 - 1) < 2e-3, f'{q0:.5f}, expected 1.29504')
    d = brentq(ratio, 1e-4, .02, xtol=1e-12)
    report('periodic example, equal periods', abs(ratio(d)) < 1e-8, f'd = {d:.10f}, (phi, m) = {solve((d, 3.25, .21))}')
    for (g, _), e in zip(dirs, eig):
        e = np.sort(e.real)
        report(f'flat model, genus {g}: no eigenvalue one', abs(e[-1] - 1 / 3) < 1e-3 and e[0] > -.5, str(e.round(4)))
    print('PASS' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())

"""IX.2.1: sum of sqrt|E_j| <= 8500 sqrt(Q^3/pi + 4 Q P), Q = |q_1|_1 and P = |p|_1 for the eigenvalues E_j of H.

A. The constants of the proof, with rational upper bounds: energy cutoff, local bound for u_x, oscillation, final sum.
B. The energy cutoff m = |q_1|_1/(2 kappa) + |p|_1/kappa^2 >= pi/2 at an eigenvalue, kappa = |E|^(1/3), and the size of
   the ratio sqrt|E| / Lambda^(3/2), on explicit eigenfunctions exp(int(s + i t)) of many shapes,
   with the search for the largest ratios. The equation is checked for the shapes by a residual.
C. The local bound for u_x on solutions of the equation on an interval of length h with int(|q_1| + |p|) = 1/(8h), where
   q_1 is concentrated on short intervals (no bound on its height).
"""

import sys
from fractions import Fraction as Q
from itertools import pairwise
from math import pi, sqrt

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize

FAILED = []


def report(name, ok, text):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {text}")
    if not ok:
        FAILED.append(name)


PI = Q(355, 113)  # an upper bound for pi


def part_a():
    # After dilation the angular cutoff gives k < 11/10.
    k0 = Q(11, 10)
    e0 = k0**3
    r0 = Q(6, 5)
    h = Q(4)
    ok = e0 < Q(3, 2) and e0 < r0**2 and 5/r0 > h
    A = (1 + 4*PI + 4*e0 + Q(7, 16)/h) / (1 - 1/(8*h))
    ok &= A < 22
    right = PI**2/h + Q(3, 32)*(22+PI/h) + Q(3, 16)
    left = Q(25, 4)
    ok &= right < 5 < left
    bound = Q(15, 2)
    ok &= (3*bound - Q(81, 8))**2 > Q(17, 4)**2*bound
    ok &= Q(81*8, 7)/(1-bound/294) < 96
    total = (45+Q(40, 7)*bound)*96
    ok &= total < 8500
    report("A", ok, f"|E|^(1/3) <= {float(k0)} Lambda, |u_x| <= {float(A):.2f} |u|, oscillation {float(right):.2f} < {float(left)}, "
           f"constant {float(total):.0f}")


X = np.linspace(-1, 1, 6001)


def shape(par):
    """k = 1. s runs from kappa to -kappa and t = -1/2 at both ends; both on a grid mapped to the line."""
    a, c1, w1, c2, w2, c3, w3, x3 = par
    kap = sqrt(3) / 2
    a, w1, w2, w3 = (abs(v) + 0.05 for v in (a, w1, w2, w3))
    x = 14 * np.sinh(3 * X) / np.sinh(3)
    x = x / min(a, w1, w2, w3, 1.0)

    def bump(w, y):  # sech^2 and two derivatives
        g = 1 / np.cosh(np.clip(w * y, -300, 300)) ** 2
        th = np.tanh(w * y)
        return g, -2 * w * g * th, w * w * (4 * g * th * th - 2 * g * g)

    th = np.tanh(a * x)
    g0, _, _ = bump(a, x)
    b1, b1p, _ = bump(w1, x)
    s = -kap * th + c1 * b1 * np.tanh(w1 * x)
    sp = -kap * a * g0 + c1 * (b1p * np.tanh(w1 * x) + b1 * w1 * bump(w1, x)[0])
    u2, u3 = bump(w2, x), bump(w3, x - x3)
    t = -0.5 + c2 * u2[0] + c3 * u3[0]
    tp = c2 * u2[1] + c3 * u3[1]
    tpp = c2 * u2[2] + c3 * u3[2]
    q = 3 * t * t - s * s - 2 * sp
    p = -1 - 2 * s * s * t - 2 * t**3 - 3 * s * tp - sp * t - tpp
    return x, s, t, q, p


def norms(par):
    x, _, _, q, p = shape(par)
    return np.trapezoid(np.abs(q), x), np.trapezoid(np.abs(p), x)


def residual(par):
    """i u''' + i q u' + (i/2) q' u - p u - u in weak form against Gaussians."""
    x, s, t, q, p = shape(par)
    f = s + 1j * t
    w = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(x))])
    u = np.exp(w - np.max(w.real))
    ux = f * u
    worst = 0.0
    for c in (-1.0, 0.3, 2.0):
        g = np.exp(-((x - c) ** 2))
        g1 = -2 * (x - c) * g
        g2 = (4 * (x - c) ** 2 - 2) * g
        val = np.trapezoid(1j * ux * g2 + 0.5j * q * (ux * g - u * g1) - p * u * g - u * g, x)
        worst = max(worst, abs(val) / np.trapezoid(np.abs(u) * g, x))
    return worst


def part_b():
    rng = np.random.default_rng(3)
    ratio, margin, res, mixed = [], np.inf, 0.0, 0.0
    pars = [np.concatenate([rng.uniform(0.2, 2.5, 1), rng.normal(0, 0.6, 1), rng.uniform(0.2, 2.5, 1),
                            rng.normal(0, 0.6, 1),
                            rng.uniform(0.2, 2.5, 1), rng.normal(0, 0.6, 1), rng.uniform(0.2, 2.5, 1),
                            rng.normal(0, 2, 1)])
            for _ in range(1500)]
    for i, par in enumerate(pars):
        a, b = norms(par)
        margin = min(margin, a / 2 + b)
        mixed = max(mixed, (a**3/pi+4*a*b)**-.5)
        ratio.append((a + sqrt(b)) ** -1.5)
        if i < 60:
            res = max(res, residual(par))
    best = np.argsort(ratio)[::-1][:6]
    top, small = 0.0, np.inf
    for i in best:
        o = minimize(lambda v: norms(v)[0] + sqrt(norms(v)[1]), pars[i], method="Nelder-Mead",
                     options={"maxiter": 700, "xatol": 1e-4, "fatol": 1e-6})
        a, b = norms(o.x)
        top, small = max(top, (a + sqrt(b)) ** -1.5), min(small, a / 2 + b)
    margin = min(margin, small)
    report("B", margin >= pi/2 and res < 2e-3 and mixed < 8500,
           f"1500 shapes, least m {margin:.3f} >= pi/2, mixed ratio {mixed:.4f}, largest sqrt|E|/Lambda^(3/2) found {top:.4f}, residual {res:.1e}")


def part_c():
    rng = np.random.default_rng(5)
    worst = 0.0
    for _ in range(60):
        E = rng.choice([-1, 1]) * rng.uniform(0.01, 1.73)
        h = rng.uniform(4, 8) / sqrt(abs(E))
        budget = 1 / (8 * h)
        n = 3
        c = np.sort(rng.uniform(0.1 * h, 0.9 * h, n))
        w = 10.0 ** rng.uniform(-3, -1, n)
        share = rng.dirichlet(np.ones(2 * n)) * budget
        sq, sp_ = rng.choice([-1, 1], n), rng.choice([-1, 1], n)

        def coeff(x, m, c=c, w=w):
            y = np.abs(x - c) / w
            return np.sum(m * np.clip(1 - y, 0, None) / w)

        def rhs(x, v, E=E, share=share, sq=sq, sp_=sp_, coeff=coeff):
            q, p = coeff(x, sq * share[:3]), coeff(x, sp_ * share[3:])
            # Z = u'' + q u / 2, Z' = -i (E + p) u - q u' / 2
            return [v[1], v[2] - q * v[0] / 2, -1j * (E + p) * v[0] - q * v[1] / 2]

        v0 = rng.normal(size=3) + 1j * rng.normal(size=3)
        # Restart at every corner, including the peaks of narrow triangles.
        knots = np.unique(np.clip(np.r_[0., c-w, c, c+w, h], 0, h))
        maxima = np.abs(v0)
        for lo, hi in pairwise(knots):
            sol = solve_ivp(rhs, (lo, hi), v0, max_step=min(h/400, (hi-lo)/5), rtol=1e-7, atol=1e-9)
            assert sol.success
            maxima = np.maximum(maxima, np.max(np.abs(sol.y), axis=1))
            v0 = sol.y[:, -1]
        worst = max(worst, maxima[1]/maxima[0])
    report("C", worst < 22, f"largest |u_x| / |u| in 60 cases {worst:.2f}, bound 22")


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    print("ALL PASS" if not FAILED else f"FAILED: {FAILED}")
    sys.exit(bool(FAILED))

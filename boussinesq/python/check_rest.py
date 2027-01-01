"""Norm of the Green's numerator for any p; ODE order of the nonlinear system; formulas for m = 4; smooth potentials."""

from itertools import pairwise

import numpy as np
import sympy as sp
from check1 import s_dgu
from jetlib import dx, jet
from scipy.integrate import solve_ivp

R = sp.Rational

print("== prod_j adj(y_j - J)_{1p} = (-1)^{p(p-1)/2} det[e1 J^k] det[J^k e_p], random integer matrices")
rng = np.random.default_rng(3)
y = sp.Symbol("y")
for p in (2, 3, 4, 5):
    J = sp.Matrix(p, p, [int(v) for v in rng.integers(-4, 5, p * p)])
    a = sp.expand((y * sp.eye(p) - J).adjugate()[0, p - 1])
    cp = sp.expand((y * sp.eye(p) - J).det())
    lhs = sp.resultant(cp, a, y)  # monic cp: product of a over its roots
    rows = sp.Matrix.vstack(*[J[0, :] * 0 + (sp.eye(p)[0, :] * J**k) for k in range(p)])
    cols = sp.Matrix.hstack(*[J**k * sp.eye(p)[:, p - 1] for k in range(p)])
    print(p, sp.expand(lhs - (-1) ** (p * (p - 1) // 2) * rows.det() * cols.det()) == 0)

print("== leading coefficient of f'''' in S = -1/3 after g^2 = P(f, f', f'')")
F = jet("F", 0)
q1 = jet("q1", 0)
P = sp.expand(F / 3 - q1 * F**2 / 3 - F * dx(F, 2) / 3 + dx(F) ** 2 / 4)
gs = sp.Symbol("g")
g1 = dx(P) / (2 * gs)
g2 = (dx(P, 2) / 2 - g1**2) / gs
G = jet("G", 0)
Sx = s_dgu(F, G).subs({jet("G", 2): g2, jet("G", 1): g1, G: gs}, simultaneous=True)
print(sp.simplify(sp.expand(Sx).coeff(jet("F", 4))))

print("== m = 4 in wp-functions")
w11, w12 = jet("w11", 0), jet("w12", 0)


def sub(e: sp.Expr) -> sp.Expr:
    rep = {s: (-3 * dx(w11, int(s.name[3:])) if s.name.startswith("q1") else -R(3, 2) * dx(w12, int(s.name[3:])))
           for s in e.free_symbols}
    return sp.expand(e.subs(rep, simultaneous=True))


q0 = jet("q0", 0)
print("s1 =", sub(R(4, 3) * q0 * q1 + R(2, 3) * dx(q0, 2)))
print("t2 =", sub(-R(2, 3) * q0**2 + R(4, 27) * q1**3 + R(1, 3) * q1 * dx(q1, 2) + R(1, 6) * dx(q1) ** 2
                  + R(1, 18) * dx(q1, 4)))
print("wp15 =", sub(-(q0**2 / 9 + q1**3 / 27 + q1 * dx(q1, 2) / 27 - dx(q1) ** 2 / 36)))

print("== smooth non-algebro-geometric potential: q1 = exp(-x^2) + cos(x)/2, q0 = sin(2x)/3 exp(-x^2/4), at x = 0.4")
xs = sp.Symbol("x")
Q1 = sp.exp(-(xs**2)) + sp.cos(xs) / 2
Q0 = sp.sin(2 * xs) / 3 * sp.exp(-(xs**2) / 4)
f0 = sp.lambdify(xs, Q0 + sp.diff(Q1, xs) / 2)
f1 = sp.lambdify(xs, Q1)


def direct(z: complex, x0: float) -> complex:
    roots = [np.exp(2j * np.pi * k / 3) * complex(z) ** (1 / 3) for k in range(3)]
    n = sum(r.real < 0 for r in roots)

    def rhs(x, w):
        return (np.array([[0, 1, 0], [0, 0, 1], [z - f0(x), -f1(x), 0]], complex) @ w.reshape(3, -1)).ravel()
    L = 45 / abs(z) ** (1 / 3)
    out = []
    for dim, sgn in ((n, 1), (3 - n, -1)):
        q, _ = np.linalg.qr(rng.normal(size=(3, dim)) + 0j)
        g = np.linspace(x0 + sgn * L, x0, 120)
        for a, b in pairwise(g):
            q = solve_ivp(rhs, (a, b), q.ravel(), method="DOP853", rtol=1e-12, atol=1e-13).y[:, -1].reshape(3, dim)
            q, _ = np.linalg.qr(q)
        out.append(q)
    m = np.hstack(out)
    return (m @ np.diag([1.0] * n + [0.0] * (3 - n)) @ np.linalg.inv(m))[0, 2]


from check2 import recursion

f_1, _ = recursion(1, 2)
f_2, _ = recursion(2, 2)


def val(e: sp.Expr, x0: float) -> float:
    e = sp.sympify(e)
    rep = {s: sp.diff(Q1 if s.name.startswith("q1") else Q0, xs, int(s.name[3:])).subs(xs, x0) for s in e.free_symbols}
    return float(e.subs(rep).evalf())


c = {}
for j in range(3):
    c[3 * j + 1], c[3 * j + 2] = val(f_1[j], 0.4), val(f_2[j], 0.4)
for z in (50.0, 400.0, 3200.0, 300 + 200j, -400.0):
    n_plus = [np.exp(2j * np.pi * k / 3) * complex(z) ** (1 / 3) for k in range(3)]
    exact = direct(z, 0.4)
    errs = []
    for kmax in (2, 4, 5, 7, 8):
        s = sum(c.get(k, 0) * zt ** (-k) / 3 for zt in n_plus if zt.real < 0 for k in range(1, kmax + 1))
        errs.append(f"{abs(exact - s) / abs(exact):.1e}")
    print("z =", z, "relative errors keeping k <= 2, 4, 5, 7, 8:", errs)

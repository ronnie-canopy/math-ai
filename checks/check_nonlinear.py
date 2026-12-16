"""Nonlinear system for f = psi psi*, g = (psi' psi* - psi psi*')/2 with L = L_3, and what it implies."""

import sympy as sp
from check1 import q0, q1, s_dgu, t_dgu
from check2 import recursion
from jetlib import dx, jet, z

R = sp.Rational
u = sp.Symbol("w")  # z - q0 is written with z free
a = [jet("a", k) for k in range(3)]  # psi, psi', psi''
b = [jet("b", k) for k in range(3)]  # psi*, psi*', psi*''
TH = z - q0 - dx(q1) / 2
THs = -(z - q0) - dx(q1) / 2


def d(e: sp.Expr) -> sp.Expr:
    """x-derivative using psi''' = -q1 psi' + (z-q0-q1'/2) psi and the adjoint equation."""
    out = sp.Integer(0)
    for s in e.free_symbols:
        n, _, k = s.name.partition("_")
        if n in "ab" and k:
            v = a if n == "a" else b
            th = TH if n == "a" else THs
            out += sp.diff(e, s) * (v[int(k) + 1] if int(k) < 2 else -q1 * v[1] + th * v[0])
        elif k:
            out += sp.diff(e, s) * jet(n, int(k) + 1)
    return sp.expand(out)


f = a[0] * b[0]
g = (a[1] * b[0] - a[0] * b[1]) / 2
# normalization: trace of the projector psi_j (W^-1)_j. = 1
norm = a[2] * b[0] - a[1] * b[1] + a[0] * b[2] + q1 * a[0] * b[0]
print("normalization constant in x:", sp.expand(d(norm)) == 0)


def sub_fg(expr: sp.Expr) -> sp.Expr:
    fs, gs = [f], [g]
    for _ in range(6):
        fs.append(d(fs[-1]))
        gs.append(d(gs[-1]))
    rep = {s: (fs if s.name[0] == "F" else gs)[int(s.name.split("_")[1])] for s in expr.free_symbols if s.name[:2] in ("F_", "G_")}
    return sp.expand(expr.subs(rep, simultaneous=True))


F, G = jet("F", 0), jet("G", 0)
alpha = sp.expand(G**2 + q1 * F**2 / 3 + F * dx(F, 2) / 3 - dx(F) ** 2 / 4)
print("alpha[f,g] = f*N/3:", sp.expand(sub_fg(alpha) - f * norm / 3) == 0)
print("S[f,g] = -N^2/3  :", sp.expand(sub_fg(s_dgu(F, G)) + norm**2 / 3) == 0)
print("T[f,g] = 2N^3/27 :", sp.expand(sub_fg(t_dgu(F, G)) - R(2, 27) * norm**3) == 0)

print("== (5.5) of the thesis as the elimination of g")
P = sp.expand(F / 3 - q1 * F**2 / 3 - F * dx(F, 2) / 3 + dx(F) ** 2 / 4)  # = g^2
P1, P2 = dx(P), dx(P, 2)
F1, F2, F3, F4 = (dx(F, k) for k in (1, 2, 3, 4))
A, B = dx(q1), dx(q1, 2)
rest = (-R(1, 6) * F4 * F + R(1, 6) * F3 * F1 - R(1, 12) * F2**2 - R(5, 6) * q1 * F2 * F - R(5, 12) * A * F1 * F
        + R(5, 12) * q1 * F1**2 - R(1, 3) * (B / 2 + q1**2) * F**2 + R(1, 3))
# S = -1/3: 3 w f g = rest + 2 g g'' - g'^2 + q1 g^2 ; g g'' = P''/2 - P'^2/(4P), g'^2 = P'^2/(4P)
lhs = sp.expand(P * (rest + P2 + q1 * P) - R(3, 4) * P1**2)  # = 3 w f g^3
quot, rem = sp.div(sp.Poly(lhs, F), sp.Poly(F, F))
Gg = -F
G1, G2, G3, G4 = (-x for x in (F1, F2, F3, F4))
B55 = (-16 + 48 * q1**2 * Gg**2 + 32 * q1**3 * Gg**3 - 60 * q1 * G1**2 - 72 * q1**2 * Gg * G1**2 + 60 * A * Gg * G1
       + 36 * q1 * A * Gg**2 * G1 - 63 * A * G1**3 - 12 * A**2 * Gg**3 + 120 * q1 * Gg * G2 + 120 * q1**2 * Gg**2 * G2
       - 42 * q1 * G1**2 * G2 + 96 * A * Gg * G1 * G2 + 12 * G2**2 + 84 * q1 * Gg * G2**2 - 4 * G2**3 + 24 * B * Gg**2
       + 24 * q1 * B * Gg**3 - 18 * B * Gg * G1**2 + 24 * B * Gg**2 * G2 - 24 * G1 * G3 - 48 * q1 * Gg * G1 * G3
       - 24 * A * Gg**2 * G3 + 12 * G1 * G2 * G3 - 12 * Gg * G3**2 + 24 * Gg * G4 + 24 * q1 * Gg**2 * G4
       - 18 * G1**2 * G4 + 24 * Gg * G2 * G4)
print("remainder on division by f:", sp.expand(rem.as_expr()))
diff = {s: sp.expand(144 * quot.as_expr() - s * B55) for s in (1, -1)}
print("144*g^3*(z-q0)*3 bracket equals +/- second bracket of (5.5):", {k: (v if len(str(v)) < 400 else len(sp.Add.make_args(v))) for k, v in diff.items()})

print("== integration-free recursion from alpha = f/3 and S = -1/3")
N = 3
f1, g1 = recursion(1, N)
f2, g2 = recursion(2, N)
e = sp.Symbol("e")  # e = z^(-1/3)


def bil_alpha(p: sp.Expr, r: sp.Expr, s: sp.Expr, t: sp.Expr) -> sp.Expr:
    """Polarized alpha form in (f,g),(f',g') = (p,r),(s,t)."""
    return r * t + q1 * p * s / 3 + (p * dx(s, 2) + s * dx(p, 2)) / 6 - dx(p) * dx(s) / 4


def rest_s(p: sp.Expr, r: sp.Expr, s: sp.Expr, t: sp.Expr) -> sp.Expr:
    """Polarized S form without the -3 z f g term."""
    return (-R(1, 12) * (dx(p, 4) * s + p * dx(s, 4)) + R(1, 12) * (dx(p, 3) * dx(s) + dx(p) * dx(s, 3))
            - R(1, 12) * dx(p, 2) * dx(s, 2) - R(5, 12) * q1 * (dx(p, 2) * s + p * dx(s, 2))
            - R(5, 24) * A * (dx(p) * s + p * dx(s)) + R(5, 12) * q1 * dx(p) * dx(s) - R(1, 3) * (B / 2 + q1**2) * p * s
            + dx(r, 2) * t + r * dx(t, 2) - dx(r) * dx(t) + q1 * r * t + R(3, 2) * q0 * (p * t + s * r))


# series in e: 3f = sum fc[k] e^k, 3g = sum gc[k] e^k ; fc[1]=0, fc[2]=1, gc[1]=1, gc[2]=0
K = 3 * N + 2
fc: dict[int, sp.Expr] = {1: sp.Integer(0), 2: sp.Integer(1)}
gc: dict[int, sp.Expr] = {1: sp.Integer(1)}
get = lambda c, k: c.get(k, sp.Integer(0))
X, Y = sp.symbols("X Y")
for k in range(2, K + 1):
    # unknowns X = fc[k+1], Y = gc[k]; alpha at e^(k+1) : sum alpha(i,j) = fc[k+1]; S at e^k (z f g has e^-3)
    al = sum(bil_alpha(get(fc, i), get(gc, i), get(fc, k + 1 - i), get(gc, k + 1 - i)) for i in range(2, k))
    al += 2 * bil_alpha(get(fc, 1), get(gc, 1), get(fc, k), sp.Integer(0))
    eq1 = sp.expand(al + 2 * Y - X)
    sr = sum(rest_s(get(fc, i), get(gc, i), get(fc, k - 1 - i), get(gc, k - 1 - i)) for i in range(1, k - 1))
    zf = -3 * (X * 1 + Y * 1 + sum(get(fc, i) * get(gc, k + 2 - i) for i in range(3, k + 1)))
    eq2 = sp.expand(sr + zf)
    sol = sp.solve([eq1, eq2], [X, Y], dict=True)[0]
    fc[k + 1], gc[k] = sp.expand(sol[X]), sp.expand(sol[Y])
ok = True
for j in range(1, N + 1):
    ok &= sp.expand(fc[3 * j + 1] - f1[j]) == 0 and sp.expand(fc[3 * j + 2] - f2[j]) == 0 and sp.expand(gc[3 * j + 1] - g1[j]) == 0
    ok &= sp.expand(gc.get(3 * j + 2, g2[j]) - g2[j]) == 0
print("no-integration recursion reproduces f-hat, g-hat for j <=", N, ":", ok)
print("sample:", fc[4], "|", fc[5], "|", fc[7])

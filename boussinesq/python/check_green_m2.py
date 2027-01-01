"""Diagonal Green's function from adj(y-J): projector identity, factorization of the norm, numeric resolvent test."""

import mpmath as mp
import sympy as sp
from check1 import U, first_row, q1, s_dgu, t_dgu
from check2 import fg, krylov_det
from jetlib import dx, jet, jet_matrix

R = sp.Rational
F, G = jet("F", 0), jet("G", 0)
alpha = G**2 + q1 * F**2 / 3 + F * dx(F, 2) / 3 - dx(F) ** 2 / 4

print("== norm of F y + alpha over the three sheets, for the flows m = 2, 4")
for m in (2, 4):
    f, g = fg(m)

    def put(e: sp.Expr, f: sp.Expr = f, g: sp.Expr = g) -> sp.Expr:
        rep = {s: dx(f if s.name[0] == "F" else g, int(s.name.split("_")[1])) for s in e.free_symbols
               if s.name[:2] in ("F_", "G_")}
        return sp.expand(e.subs(rep, simultaneous=True))

    al = put(sp.expand(alpha))
    S, T = s_dgu(f, g), t_dgu(f, g)
    # product over roots of y^3 + S y - T of (f y + alpha)
    nrm = sp.expand(al**3 + S * al * f**2 + T * f**3)
    D = krylov_det(jet_matrix(first_row(f, g), U), 0)
    flip = {s: (-1) ** int(s.name.split("_")[1]) * s for s in D.free_symbols if "_" in s.name}
    Ds = sp.expand(D.subs(flip, simultaneous=True))
    diff = sp.expand(nrm - D * Ds)
    print(m, "norm - D(x-deriv sign flip) D:",
          diff if len(str(diff)) < 300 else f"{len(sp.Add.make_args(diff))} terms (before using stationarity)")

print("== numeric resolvent test: m = 2, q1 = -3 wp, shifted off the real axis so it is smooth and periodic")
mp.mp.dps = 30
w1, w3 = mp.mpf(1), mp.mpc(0, "0.8")  # half periods


def make_wp():
    tau = w3 / w1
    q = mp.exp(1j * mp.pi * tau)

    def th(n, v, d=0):
        return mp.jtheta(n, v, q, d)
    c = mp.pi / (2 * w1)
    return lambda x: -eta_fix(c, th) - c**2 * d2log(th, c * x)


def d2log(th, v):
    a, b, d = th(1, v), th(1, v, 1), th(1, v, 2)
    return d / a - (b / a) ** 2


def eta_fix(c, th):
    return -(c**2) * th(1, 0, 3) / th(1, 0, 1) / 3


wp = make_wp()
print("wp ~ 1/x^2:", mp.nstr(wp(mp.mpf("0.01")) * mp.mpf("0.0001"), 12))


def W(x):
    return wp(x + w3)  # real, smooth, period 2 w1


def W1(x):
    return mp.diff(W, x)


e1, e2_, e3_ = wp(w1), wp(w1 + w3), wp(w3)
g2 = -4 * (e1 * e2_ + e1 * e3_ + e2_ * e3_)
g3 = 4 * e1 * e2_ * e3_
print("e1+e2+e3 =", mp.nstr(e1 + e2_ + e3_, 5), " g2,g3 =", mp.nstr(g2, 8), mp.nstr(g3, 8))

for zz in (mp.mpc(2, "0.7"), mp.mpc(-3, "1.1"), mp.mpc("0.6", -4)):
    def rhs(x, v, zz=zz):
        return [v[1], v[2], (zz + mp.mpf(3) / 2 * W1(x)) * v[0] + 3 * W(x) * v[1]]
    per = 2 * w1
    n = 400
    h = per / n

    def transport(x0, steps, M0, zz=zz, h=h):
        M, x = M0.copy(), x0

        def A(s):
            return mp.matrix([[0, 1, 0], [0, 0, 1], [zz + mp.mpf(3) / 2 * W1(s), 3 * W(s), 0]])
        for _ in range(steps):
            a1, a2, a3 = A(x), A(x + h / 2), A(x + h)
            k1 = a1 * M
            k2 = a2 * (M + h / 2 * k1)
            k3 = a2 * (M + h / 2 * k2)
            k4 = a3 * (M + h * k3)
            M = M + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            x += h
        return M

    mp.mp.dps = 18
    x0 = mp.mpf("0.3")
    Mon = transport(x0, n, mp.eye(3))
    ev, er = mp.eig(Mon)
    dec = [j for j in range(3) if abs(ev[j]) < 1]
    inv = er**-1
    Q = mp.matrix(3, 3)
    for j in dec:
        Q += er[:, j] * inv[j, :]
    g_num = Q[0, 2]  # G(x,x) = e_1 Q e_3, Q = projection on solutions decaying at +infinity
    ys = mp.polyroots([1, 0, -g2 / 4, -(zz**2 + g3 / 4)])
    al = -W(x0)  # alpha = q1/3 for F = 1, G = 0
    terms = [(yy + al) / (3 * yy**2 - g2 / 4) for yy in ys]
    print("z =", mp.nstr(zz, 4), "| #decaying at +inf:", len(dec), "| numeric G(x,x) =", mp.nstr(g_num, 10))
    print("    single-sheet candidates  +(Fy+a)/(3y^2+S):", [mp.nstr(t, 10) for t in terms], " sum:",
          mp.nstr(sum(terms), 3))
    mp.mp.dps = 30

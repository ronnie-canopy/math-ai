"""Symmetrized jet matrix, integrating factors, Dirichlet/Neumann determinants, parity, term counts, resultant."""

import itertools
import time

import sympy as sp
from check1 import U, first_row, q0, q1, s_dgu, t_dgu
from jetlib import dx, e2, e3, jet, jet_matrix, y, z

R = sp.Rational
I3 = sp.eye(3)


def integrate_dp(expr: sp.Expr) -> sp.Expr:
    """Antiderivative of an exact differential polynomial in q0, q1 (linear algebra on an ansatz by weight)."""
    expr = sp.expand(expr)
    out = sp.Integer(0)
    by_w: dict[int, sp.Expr] = {}
    for t in sp.Add.make_args(expr):
        by_w[weight(t)] = by_w.get(weight(t), 0) + t
    for w, part in by_w.items():
        mons = monomials(w - 1)
        cs = sp.symbols(f"k0:{len(mons)}")
        eq = sp.expand(dx(sum(c * m for c, m in zip(cs, mons, strict=True))) - part)
        gens = sorted({s for s in eq.free_symbols if "_" in s.name}, key=str)
        sol = sp.solve(sp.Poly(eq, *gens).coeffs(), cs, dict=True)[0]
        out += sum(sol.get(c, c) * m for c, m in zip(cs, mons, strict=True))
    return sp.expand(out)


BASE = {"q1": 2, "q0": 3}


def weight(t: sp.Expr) -> int:
    tot = 0
    for s, e in t.as_powers_dict().items():
        if isinstance(s, sp.Symbol) and "_" in s.name:
            nm, k = s.name.split("_")
            tot += (BASE[nm] + int(k)) * int(e)
    return tot


def monomials(w: int) -> list[sp.Expr]:
    vs = [(jet(nm, k), b + k) for nm, b in BASE.items() for k in range(w - b + 1)]

    def rec(i: int, left: int) -> list[sp.Expr]:
        if left == 0:
            return [sp.Integer(1)]
        if i == len(vs):
            return []
        v, wt = vs[i]
        return [v**e * r for e in range(left // wt + 1) for r in rec(i + 1, left - e * wt)]

    return rec(0, w)


def recursion(eps: int, n: int) -> tuple[list[sp.Expr], list[sp.Expr]]:
    """Homogeneous f_l, g_l (all integration constants zero), from (2.3) of DGU."""
    f, g = [sp.Integer(eps - 1)], [sp.Integer(2 - eps)]
    a, b, c = dx(q1), dx(q1, 2), dx(q1, 3)
    for _ in range(n):
        F, G = f[-1], g[-1]
        rf = 2 * dx(G, 3) + 2 * q1 * dx(G) + a * G + 3 * q0 * dx(F) + 2 * dx(q0) * F
        rg = (3 * q0 * dx(G) + dx(q0) * G - R(1, 6) * dx(F, 5) - R(5, 6) * q1 * dx(F, 3) - R(5, 4) * a * dx(F, 2)
              - (R(3, 4) * b + R(2, 3) * q1**2) * dx(F) - (R(1, 6) * c + R(2, 3) * q1 * a) * F)
        f.append(integrate_dp(rf / 3))
        g.append(integrate_dp(rg / 3))
    return f, g


def fg(m: int) -> tuple[sp.Expr, sp.Expr]:
    n, eps = divmod(m, 3)
    f, g = recursion(eps, n)
    return (sp.expand(sum(f[n - k] * z**k for k in range(n + 1))),
            sp.expand(sum(g[n - k] * z**k for k in range(n + 1))))


def n_derivs(t: sp.Expr) -> int:
    return sum(int(s.name.split("_")[1]) * int(e) for s, e in t.as_powers_dict().items()
               if isinstance(s, sp.Symbol) and "_" in s.name)


def krylov_det(J: sp.Matrix, i: int = 0) -> sp.Expr:
    p = J.shape[0]
    v = sp.zeros(1, p)
    v[i] = 1
    rows = [v]
    for _ in range(p - 1):
        rows.append((rows[-1] * J).applyfunc(sp.expand))
    return sp.expand(sp.Matrix.vstack(*rows).det(method="berkowitz"))


if __name__ == "__main__":
    F, G = jet("F", 0), jet("G", 0)
    E1 = sp.expand(2 * dx(G, 3) + 2 * q1 * dx(G) + dx(q1) * G - 3 * (z - q0) * dx(F) + 2 * dx(q0) * F)
    E2 = sp.expand(R(1, 6) * dx(F, 5) + R(5, 6) * q1 * dx(F, 3) + R(5, 4) * dx(q1) * dx(F, 2)
          + (R(3, 4) * dx(q1, 2) + R(2, 3) * q1**2) * dx(F)
          + (R(1, 6) * dx(q1, 3) + R(2, 3) * q1 * dx(q1)) * F + 3 * (z - q0) * dx(G) - dx(q0) * G)
    J = jet_matrix(first_row(F, G), U)
    Js = J.copy()
    Js[2, 0] = sp.expand(Js[2, 0] + E1 / 2)
    print("e2(Js)=S:", sp.expand(e2(Js) - s_dgu(F, G)) == 0, " e3(Js)=T:", sp.expand(e3(Js) - t_dgu(F, G)) == 0)
    Um = sp.Matrix([[0, 1, 0], [0, 0, 1], [z - U[0], -U[1], 0]])
    Rs = (Js.applyfunc(dx) + Js * Um - Um * Js).applyfunc(sp.expand)
    exp_R = sp.zeros(3, 3)
    exp_R[2, 0], exp_R[2, 1], exp_R[1, 0] = E2, -E1 / 2, -E1 / 2
    print("defect of Js = E2 e31 - E1/2 (e32+e21):", (Rs - exp_R).applyfunc(sp.expand) == sp.zeros(3, 3))
    adj = (y * I3 - Js).adjugate().applyfunc(sp.expand)
    curve = y**3 + y * s_dgu(F, G) - t_dgu(F, G)
    rhs = -E2 * adj[0, 2] + E1 / 2 * (adj[1, 2] + adj[0, 1])
    print("d/dx curve = -E2 a13 + E1/2 (a12+a23):", sp.expand(dx(sp.expand(curve)) - rhs) == 0)
    print("a13 =", sp.collect(adj[0, 2], y))
    print("a12+a23 =", sp.collect(sp.expand(adj[0, 1] + adj[1, 2]), y))

    print("\nm=2 with d0:")
    d0 = sp.Symbol("d0")
    J2 = jet_matrix(first_row(sp.Integer(1), d0), U)
    print("  det K0 =", krylov_det(J2, 0), "\n  det K1 =", krylov_det(J2, 1))

    for m in (1, 2, 4, 5, 7, 8):
        t0 = time.time()
        Fm, Gm = fg(m)
        S, T = s_dgu(Fm, Gm), t_dgu(Fm, Gm)
        Jm = jet_matrix(first_row(Fm, Gm), U)
        S0, T0 = e2(Jm), e3(Jm)
        qt = jet("qt", 0)

        def shift(e: sp.Expr) -> sp.Expr:
            rep = {s: jet("qt", int(s.name.split("_")[1])) - jet("q1", int(s.name.split("_")[1]) + 1) / 2
                   for s in e.free_symbols if s.name.startswith("q0_")}
            return sp.expand(e.subs(rep, simultaneous=True))

        n_t = [len(sp.Add.make_args(e)) for e in (S, T, S0, T0, shift(S), shift(T), shift(S0), shift(T0))]
        odd = [sum(n_derivs(t) % 2 for t in sp.Add.make_args(e)) for e in (Fm, Gm, S, T, S0, T0)]
        degs = (sp.degree(S, z) if S.has(z) else (None if S == 0 else 0), sp.degree(T, z))
        D, N = krylov_det(Jm, 0), krylov_det(Jm, 1)
        print(f"m={m}: deg S,T={degs}; terms S,T={n_t[:2]} raw={n_t[2:4]} shifted={n_t[4:6]} rawshifted={n_t[6:]};"
              f" odd-derivative terms F,G,S,T,rawS,rawT={odd}; D lead={sp.LT(D, z) if D.has(z) else D}, N lead={sp.LT(N, z)}; {time.time()-t0:.1f}s", flush=True)
        if m <= 5:
            print("   F=", Fm, " G=", Gm)
            if m > 1:
                print("   S=", sp.collect(S, z), "\n   T=", sp.collect(T, z) if m < 5 else "")
                print("   D=", sp.collect(D, z) if m < 5 else "")

    # Zolotarev sign with zero potential
    print("\nzero potential: det K for L=d^p, P=d^m; Jacobi symbol (m/p); degree")
    for p in (2, 3, 4, 5, 6, 7, 9):
        C = sp.zeros(p, p)
        for i in range(p - 1):
            C[i, i + 1] = 1
        C[p - 1, 0] = z
        res = []
        for m in range(1, 2 * p + 1):
            if sp.gcd(m, p) == 1:
                d = krylov_det(C**m)
                js = sp.jacobi_symbol(m, p) if p % 2 else None
                ok = sp.degree(d, z) == (p - 1) * (m - 1) // 2 if d.has(z) else (p - 1) * (m - 1) == 0
                res.append((m, int(sp.LC(d, z)) if d.has(z) else int(d), js, ok))
        print(p, res)
    _ = itertools

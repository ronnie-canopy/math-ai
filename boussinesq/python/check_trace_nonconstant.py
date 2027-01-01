"""Trace formulas of all three orders (Theorems I.4.4(ii) and I.4.7, j = 0, 1, 2) for coefficients with p not
constant: the genus-one example of Proposition 5.4,
    q_1 = -3 W + (3/4) gamma^2,   p = -(gamma/2) q_1 + p0,   Q = d^2 + (2/3) q_1 + i gamma d,   W = wp(x + omega_3).

xi(lam, x) in closed form, from Proposition 5.6 and the matrix J(x, lam) of Q on the jets (algebra only, no ODE):
 - where the three eigenvalues eta of J are real (S_3), xi = 1/2 (Proposition 5.4);
 - where one is real and two are not (S_1), G_H(x, x, lam + i0) = i psi(x) conj(chi(x)) / B(psi, chi), with psi, chi
   the eigenvectors of the non-real pair, psi the one whose eigenvalue has Im eta of a fixed sign on each interval of
   S_1 (the sign is constant there, because the pair does not become real); the sign is fixed by xi -> xi_0 at infinity.

Targets, with the regularizations of Theorem 4.6 (d_5 = (2/9)(p'' + q_1 p), d_7 = (2/27) q_1 (p'' + q_1 p)):
  j = 0:  int_0^R (xi(t) + xi(-t) - 1) dt                                                  ->  (2/3) p
  j = 1:  int_0^R t (xi(t) - 5/6 - xi(-t) + 1/6) dt - (sqrt3/4pi) q_1 R^(4/3) + (sqrt3/12pi) q_1^2 R^(2/3)
                                                    ->  -(108 p^2 + 16 q_1^3 + 60 q_1 q_1'' + 45 q_1'^2 + 12 q_1'''') /
                                                    324
  j = 2:  int_0^R t^2 (xi(t) + xi(-t) - 1) dt - (sqrt3/2pi)(-(3/2) d_5 R^(4/3) + 3 d_7 R^(2/3))  ->  -d_9 (Theorem 4.6)
The remainders are O(R^(-2/3)); the limits are extrapolated (Richardson in R^(-2/3)) from R = 1e5 ... 1e8.
"""

import contextlib
import io
import multiprocessing
from functools import cache

import mpmath as mp
import sympy as sp
from check_commuting import EX2, G2, G3, d, eta, exact_part, g2, g3, lam, p0, w, wp
from check_commuting import gam as gamma_sym
from parallel import pmap

mp.mp.dps = 30
S3 = mp.sqrt(3)
E1, E2, E3 = mp.mpf("1.2"), mp.mpf("-0.2"), mp.mpf("-1.0")


def derivatives(f: sp.Expr, n: int) -> list[sp.Expr]:
    out = [f]
    for _ in range(n):
        out.append(d(out[-1]))
    return out


@cache
def _setup():
    """The jet matrix, the functions of (W, W') and the real roots of the discriminant (once per process)."""
    with contextlib.redirect_stdout(io.StringIO()) if multiprocessing.parent_process() else contextlib.nullcontext():
        jm, char = exact_part(ex=EX2)  # prints its exact checks once, in the main process
    subs = {g2: sp.Rational(G2).limit_denominator(10**6), g3: sp.Rational(G3).limit_denominator(10**6),
            gamma_sym: sp.Rational(4, 5), p0: sp.Rational(3, 10)}
    assert abs(float(subs[g2]) - G2) < 1e-12 and abs(float(subs[g3]) - G3) < 1e-12
    jet = sp.lambdify((w, wp, lam), jm.subs(subs), "mpmath")
    q1 = EX2.q1.subs(subs)
    pp = EX2.p.subs(subs)
    Q = derivatives(q1, 4)
    P = derivatives(pp, 6)
    d5 = sp.Rational(2, 9) * (P[2] + Q[0] * P[0])
    d7 = sp.Rational(2, 27) * Q[0] * (P[2] + Q[0] * P[0])
    t1 = -(108 * P[0] ** 2 + 16 * Q[0] ** 3 + 60 * Q[0] * Q[2] + 45 * Q[1] ** 2 + 12 * Q[4]) / 324
    t2 = (36 * P[0] ** 3 + 16 * P[0] * Q[0] ** 3 + 60 * P[0] * Q[0] * Q[2] + 45 * P[0] * Q[1] ** 2 + 12 * P[0] * Q[4]
          + 80 * P[1] * Q[0] * Q[1] + 28 * P[1] * Q[3] + 36 * P[2] * Q[0] ** 2 + 52 * P[2] * Q[2] + 48 * P[3] * Q[1]
          + 24 * P[4] * Q[0] + 4 * P[6]) / 162
    fns = {name: sp.lambdify((w, wp), expr.subs(subs), "mpmath") for name, expr in
           (("q1", q1), ("p", pp), ("d5", d5), ("d7", d7), ("t1", t1), ("t2", t2))}
    disc = sp.Poly(sp.discriminant(char, eta).subs(subs), lam)
    edges = sorted(mp.mpf(str(sp.re(r))) for r in disc.nroots(n=30, maxsteps=200) if abs(sp.im(r)) < 1e-20)
    return jet, fns, edges


def _case(args: tuple) -> str:
    """The three trace formulas at one point (W, sign of W'); returns the printed line, asserts the agreement."""
    w0, sign_w1 = args
    jet, fns, edges = _setup()
    w1 = sign_w1 * mp.sqrt(4 * w0**3 - G2 * w0 - G3)
    bm = mp.matrix([[fns["q1"](w0, w1), 0, 1], [0, -1, 0], [1, 0, 0]])

    def green(lam0, sign, w0=w0, w1=w1, bm=bm):
        ev, er = mp.eig(jet(w0, w1, lam0))
        ims = [mp.im(e) for e in ev]
        if max(abs(v) for v in ims) < mp.mpf(10) ** -18 * (1 + max(abs(e) for e in ev)):
            return None  # S_3: xi = 1/2
        k_psi = max(range(3), key=lambda k: sign * ims[k])
        k_chi = min(range(3), key=lambda k: sign * ims[k])
        psi, chi = er[:, k_psi], er[:, k_chi]
        b = (chi.H * bm * psi)[0]
        return 1j * psi[0] * mp.conj(chi[0]) / b

    # the sign of Im eta for psi on (edges[-1], inf) and on (-inf, edges[0]): xi -> 5/6 and 1/6
    signs = {}
    for side, target in ((1, mp.mpf(5) / 6), (-1, mp.mpf(1) / 6)):
        lam0 = side * mp.mpf(10) ** 4
        signs[side] = min((1, -1), key=lambda s, lam0=lam0, target=target: abs(mp.arg(green(lam0, s)) / mp.pi - target))

    def xi(lam0, signs=signs, green=green):
        g = green(mp.mpf(lam0), signs[1 if lam0 > 0 else -1])
        return mp.mpf(1) / 2 if g is None else mp.arg(g) / mp.pi

    pts = sorted({mp.mpf(0)} | {abs(e) for e in edges} | {mp.mpf(10) ** e for e in range(9)})
    rs = [mp.mpf(10) ** e for e in (5, 6, 7, 8)]
    vals = {0: [], 1: [], 2: []}
    acc = {0: mp.mpf(0), 1: mp.mpf(0), 2: mp.mpf(0)}
    last = mp.mpf(0)
    for r in rs:
        seg = [x for x in pts if last <= x <= r]
        acc[0] += mp.quad(lambda t: xi(t) + xi(-t) - 1, seg)
        acc[1] += mp.quad(lambda t: t * (xi(t) - mp.mpf(5) / 6 - xi(-t) + mp.mpf(1) / 6), seg)
        acc[2] += mp.quad(lambda t: t**2 * (xi(t) + xi(-t) - 1), seg)
        last = r
        qv, d5v, d7v = fns["q1"](w0, w1), fns["d5"](w0, w1), fns["d7"](w0, w1)
        vals[0].append(acc[0])
        vals[1].append(acc[1] - S3 / (4 * mp.pi) * qv * r ** (mp.mpf(4) / 3)
                       + S3 / (12 * mp.pi) * qv**2 * r ** (mp.mpf(2) / 3))
        vals[2].append(acc[2] - S3 / (2 * mp.pi) * (-mp.mpf(3) / 2 * d5v * r ** (mp.mpf(4) / 3)
                                                    + 3 * d7v * r ** (mp.mpf(2) / 3)))
    ratio = mp.mpf(10) ** (mp.mpf(2) / 3)
    targets = {0: 2 * fns["p"](w0, w1) / 3, 1: fns["t1"](w0, w1), 2: fns["t2"](w0, w1)}
    line = f"   W = {mp.nstr(w0, 3):>5}, W' {'+' if sign_w1 > 0 else '-'} (signs {signs[1]:+d}, {signs[-1]:+d}):"
    for j in (0, 1, 2):
        rich = [(ratio * vals[j][i + 1] - vals[j][i]) / (ratio - 1) for i in range(3)]
        diff = rich[-1] - targets[j]
        line += f"  j={j}: {mp.nstr(rich[-1], 9)} vs {mp.nstr(targets[j], 9)} ({mp.nstr(diff, 2)})"
        assert abs(diff) < mp.mpf(10) ** -5 * (1 + abs(targets[j])), (j, rich, targets[j])
    return line


def main() -> None:
    edges = _setup()[2]
    print(f"genus one, gamma = 4/5, p0 = 3/10, e = 1.2, -0.2, -1.0; real roots of the discriminant: {[mp.nstr(e, 8) for e in edges]}")
    cases = [(w0, s) for w0 in (E3, mp.mpf("-0.6"), mp.mpf("-0.35"), E2) for s in (1, -1)
             if not (s == -1 and w0 in (E3, E2))]  # W' = 0 at E3 and E2
    for line in pmap(_case, cases):  # one case per process
        print(line, flush=True)
    print("PASS")


if __name__ == "__main__":
    main()

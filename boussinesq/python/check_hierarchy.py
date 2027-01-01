"""Exact rational test of the sigma-function form of the whole hierarchy, for m = 3n+1 and m = 3n+2.

A curve y^3 + S(z) y - T(z) = 0 is put through g random rational points.  The points move in x so that the Abel image
moves in the direction of u_1, as power series over Q.  wp_{1k}(x) is defined by:
phi_{2g} - sum_k wp_{1k} phi_k vanishes
on the divisor (Bernatska and Leykin, Theorems 3 and 4).  With kappa = z^(-1/3) and y = kappa^(-m) Y(kappa), put

    du_k / d kappa = sum_r c[k][r] kappa^(r-1),      3 Y^b / (3 Y^2 + kappa^(2m) S) = sum_j E[j] kappa^j   (phi_2g = z^a
    y^b).

Claims tested (Theorem 8.1, with the absent second gap omitted for m = 2):
  (a) q1 = 3 (E[2] - wp_11),  q0 = (3/2) (E[3] - c[1][2] wp_11 - wp_12)                      (definitions)
  (b) for every r:  E[r+1] - sum_k c[k][r] wp_1k  =  f-hat of the r-th flow (zero if 3 | r)   (Green's differential)
  (c) moving the Abel image in the direction U_r = (c[k][r])_k is the r-th Boussinesq flow:
      d q1 / d t_r = 3 (f-hat)',   d q0 / d t_r = 3 (g-hat)'.
"""

import random
import sys
from fractions import Fraction as Fr

import sympy as sp
from check2 import recursion
from jetlib import dx, jet

Ser = list[Fr]


def mul(a: Ser, b: Ser) -> Ser:
    n = min(len(a), len(b))
    return [sum((a[i] * b[k - i] for i in range(k + 1)), Fr(0)) for k in range(n)]


def add(a: Ser, b: Ser, s: Fr = Fr(1)) -> Ser:
    return [x + s * y_ for x, y_ in zip(a, b, strict=False)]


def inv(a: Ser) -> Ser:
    out = [1 / a[0]]
    for k in range(1, len(a)):
        out.append(-sum((a[i] * out[k - i] for i in range(1, k + 1)), Fr(0)) / a[0])
    return out


def const(c: Fr, n: int) -> Ser:
    return [Fr(c)] + [Fr(0)] * (n - 1)


def pw(a: Ser, k: int) -> Ser:
    out = const(Fr(1), len(a))
    for _ in range(k):
        out = mul(out, a)
    return out


def der(a: Ser, k: int = 1) -> Ser:
    for _ in range(k):
        a = [i * a[i] for i in range(1, len(a))]
    return a


def solve(mat: list[list[Ser]], rhs: list[Ser]) -> list[Ser]:
    n = len(rhs)
    m = [row[:] + [r] for row, r in zip(mat, rhs, strict=True)]
    for c in range(n):
        p = next(i for i in range(c, n) if m[i][c][0] != 0)
        m[c], m[p] = m[p], m[c]
        iv = inv(m[c][c])
        m[c] = [mul(iv, e) for e in m[c]]
        for i in range(n):
            if i != c:
                f = m[i][c]
                m[i] = [add(e, mul(f, g), Fr(-1)) for e, g in zip(m[i], m[c], strict=True)]
    return [m[i][n] for i in range(n)]


def poly(c: list[Fr], x: Ser) -> Ser:
    out = const(Fr(0), len(x))
    for k in reversed(range(len(c))):
        out = add(mul(out, x), const(c[k], len(x)))
    return out


def rat(e: Fr) -> sp.Rational:
    return sp.Rational(e.numerator, e.denominator)


def run(m: int, normalized: bool, order: int, r_max: int, seed: int) -> bool:
    random.seed(seed)
    g = m - 1
    ds = (2 * m) // 3
    mons = sorted((3 * a + m * b, a, b) for a in range(2 * m) for b in (0, 1))
    low = [t for t in mons if t[0] <= 2 * g - 2]
    gaps = [2 * g - 1 - t[0] for t in low][::-1]
    phi = {w: next((a, b) for q, a, b in low if q == 2 * g - 1 - w) for w in gaps}
    lead = next((a, b) for q, a, b in mons if q == 2 * g)
    print(f"\nm = {m}, genus {g}, gaps {gaps}, normalized: {normalized}")

    # the curve: random S, and T through g random points, with no z^(m-1) term
    sc = [Fr(random.randint(-5, 5), random.randint(1, 3)) for _ in range(ds + 1)]
    if m % 3 == 2:
        sc[ds] = Fr(0) if normalized else Fr(random.randint(1, 5), random.randint(1, 3))
    else:
        sc[ds] = Fr(random.randint(1, 5), random.randint(1, 3))
    pts: list[tuple[Fr, Fr]] = []
    while len(pts) < g:
        cand = (Fr(random.randint(-9, 9), random.randint(1, 5)), Fr(random.randint(-9, 9), random.randint(1, 5)))
        if all(cand[0] != p[0] for p in pts):
            pts.append(cand)
    sol = solve(
        [[const(-(p[0] ** k), 1) for k in range(g)] for p in pts],
        [[-(yy**3 - zz**m + sum(c * zz**k for k, c in enumerate(sc)) * yy)] for zz, yy in pts],
    )
    tc = [s[0] for s in sol] + [Fr(0)] * (m - g) + [Fr(1)]
    assert len(tc) == m + 1 and tc[m - 1] == 0
    for zz, yy in pts:
        assert yy**3 + sum(c * zz**k for k, c in enumerate(sc)) * yy - sum(c * zz**k for k, c in enumerate(tc)) == 0

    # expansion at infinity: y = kappa^(-m) Y, Y^3 + sig Y - tau = 0
    nk = r_max + 4
    sig, tau = const(Fr(0), nk), const(Fr(0), nk)
    for k, c in enumerate(sc):
        if 2 * m - 3 * k < nk:
            sig[2 * m - 3 * k] += c
    for k, c in enumerate(tc):
        if 3 * (m - k) < nk:
            tau[3 * (m - k)] += c
    big_y = const(Fr(1), nk)
    for _ in range(nk):
        val = add(add(pw(big_y, 3), mul(sig, big_y)), tau, Fr(-1))
        big_y = add(big_y, mul(val, inv(add([3 * e for e in pw(big_y, 2)], sig))), Fr(-1))
    assert not any(add(add(pw(big_y, 3), mul(sig, big_y)), tau, Fr(-1)))
    dens = inv(add([3 * e for e in pw(big_y, 2)], sig))
    c = {k: {r: (mul([3 * e for e in pw(big_y, phi[k][1])], dens)[r - k] if r >= k else Fr(0))
             for r in range(1, r_max + 1)} for k in gaps}
    big_e = mul([3 * e for e in pw(big_y, lead[1])], dens)
    print(f"  c[1][2] = {c[1][2]},  E[1] = {big_e[1]},  E[2] = {big_e[2]},  E[3] = {big_e[3]},  top of S = {sc[ds]}")

    if m == 2:
        assert set(gaps) == {1} and c[1][2] == sc[1] / 3
        assert big_e[2] == -sc[1]**2 / 9 and big_e[3] == -4 * sc[1]**3 / 81

    def flow(zs: list[Ser], ys: list[Ser], direction: dict[int, Fr]) -> tuple[list[Ser], list[Ser]]:
        """dz_i, dy_i for the motion in which the Abel image moves in the given direction."""
        fy = [add([3 * e for e in mul(y_, y_)], poly(sc, x)) for x, y_ in zip(zs, ys, strict=True)]
        ln = len(zs[0])
        mt = [[mul(mul(pw(x, phi[k][0]), pw(y_, phi[k][1])), inv(f)) for x, y_, f in zip(zs, ys, fy, strict=True)]
              for k in gaps]
        zd = solve(mt, [const(-direction[k], ln) for k in gaps])
        yd = []
        for x, y_, f, d in zip(zs, ys, fy, zd, strict=True):
            fz = add(mul(poly([k * sc[k] for k in range(1, len(sc))], x), y_),
                     poly([k * tc[k] for k in range(1, len(tc))], x), Fr(-1))
            yd.append([-e for e in mul(mul(fz, d), inv(f))])
        return zd, yd

    e1 = {k: Fr(int(k == 1)) for k in gaps}
    zs, ys = [[p[0]] for p in pts], [[p[1]] for p in pts]
    for k in range(order):
        zd, yd = flow(zs, ys, e1)
        zs = [s + [d[k] / (k + 1)] for s, d in zip(zs, zd, strict=True)]
        ys = [s + [d[k] / (k + 1)] for s, d in zip(ys, yd, strict=True)]

    mt = [[mul(pw(x, phi[k][0]), pw(y_, phi[k][1])) for k in gaps] for x, y_ in zip(zs, ys, strict=True)]
    wp1 = dict(zip(gaps, solve(mt, [mul(pw(x, lead[0]), pw(y_, lead[1])) for x, y_ in zip(zs, ys, strict=True)]),
                   strict=True))

    full = order + 1
    q1s = [3 * e for e in add(const(big_e[2], full), wp1[1], Fr(-1))]
    q0s = [Fr(3, 2) * e for e in add(add(const(big_e[3], full), wp1[1], -c[1][2]), wp1.get(2, const(0, full)), Fr(-1))]
    rep = {jet(nm, k): rat(der(s, k)[0]) for nm, s in (("q1", q1s), ("q0", q0s)) for k in range(full)}

    def dmono(x: Ser, y_: Ser, xd: Ser, yd_: Ser, a_: int, b_: int) -> Ser:
        out = const(Fr(0), full)
        if a_:
            out = add(out, [a_ * e for e in mul(mul(pw(x, a_ - 1), pw(y_, b_)), xd)])
        if b_:
            out = add(out, [b_ * e for e in mul(mul(pw(x, a_), pw(y_, b_ - 1)), yd_)])
        return out

    ok_all = True
    for r in range(1, r_max + 1):
        n_r, eps = divmod(r, 3)
        green = big_e[r + 1] - sum((c[k][r] * wp1[k][0] for k in gaps), Fr(0))
        if eps == 0:
            ok = green == 0 and all(c[k][r] == 0 for k in gaps)
            print(f"  r = {r}: the direction U_r and the coefficient a_(r+3) vanish: {ok}")
            ok_all &= ok
            continue
        f_hat, g_hat = recursion(eps, n_r + 1)
        ok_b = sp.expand(f_hat[n_r + 1].subs(rep)) == rat(green)
        zd, yd = flow(zs, ys, {k: c[k][r] for k in gaps})
        rh = []
        for x, y_, xd, yd_ in zip(zs, ys, zd, yd, strict=True):
            v = dmono(x, y_, xd, yd_, *lead)
            for k in gaps:
                v = add(v, mul(wp1[k], dmono(x, y_, xd, yd_, *phi[k])), Fr(-1))
            rh.append(v)
        dwp = dict(zip(gaps, solve(mt, rh), strict=True))  # d wp_{1k} / d t_r
        q1_t = -3 * dwp[1][0]
        q0_t = -Fr(3, 2) * (c[1][2] * dwp[1][0] + dwp.get(2, [Fr(0)])[0])
        ok_c1 = sp.expand(3 * dx(f_hat[n_r + 1]).subs(rep)) == rat(q1_t)
        ok_c0 = sp.expand(3 * dx(g_hat[n_r + 1]).subs(rep)) == rat(q0_t)
        direction = ", ".join(f"{k}: {c[k][r]}" for k in gaps if c[k][r] != 0)
        print(f"  r = {r}: U_r = {{{direction}}} | (b) Green's coefficient: {ok_b} | (c) q1_t: {ok_c1}, q0_t: {ok_c0}")
        ok_all &= ok_b and ok_c1 and ok_c0
    if m == 5 and normalized:
        # relations between wp-functions from G_5 = -wp_22 / 2 and the coefficients of alpha_5
        p11, p12 = wp1[1][0], wp1[2][0]
        p1111, p1112, p112 = der(wp1[1], 2)[0], der(wp1[2], 2)[0], der(wp1[2])[0]
        p22 = 2 * p11**2 - p1111 / 3 + Fr(2, 3) * sc[2]
        ok14 = wp1[4][0] == p1112 / 3 - 2 * p11 * p12
        ok17 = wp1[7][0] == p11 * p12**2 - p12 * p1112 / 3 + p112**2 / 4 - p22**2 / 4
        print(f"  m = 5 relations for wp_14 and wp_17 (the second tests the constant in wp_22): {ok14}, {ok17}")
        ok_all &= ok14 and ok17
    return ok_all


if __name__ == "__main__":
    results = [
        run(m=2, normalized=True, order=9, r_max=5, seed=7),
        run(m=2, normalized=False, order=9, r_max=5, seed=11),
        run(m=4, normalized=True, order=11, r_max=8, seed=3),
        run(m=5, normalized=True, order=11, r_max=8, seed=5),
        run(m=5, normalized=False, order=11, r_max=8, seed=11),
        run(m=7, normalized=True, order=7, r_max=5, seed=17),
        run(m=8, normalized=True, order=7, r_max=5, seed=13),
    ]
    print("\nall passed:", all(results))
    sys.exit(0 if all(results) else 1)

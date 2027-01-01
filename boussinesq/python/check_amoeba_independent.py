"""Independent floating-point test of Paper 0R (bsq_0r_real_curves), Theorem 4.3, Corollary 4.4,
Lemma 4.5 (Claude, review #34/#35, 2026-12-19).

Written without reading check_amoeba.py or check_amoeba_orders.py. Codex's scripts certify the local inequalities of the
proofs at t = 2^-128; this script tests the conclusions directly at a moderate t, with its own lift.

Part A (Lemma 10.11). p = (1 + 4er)(u^2 - 1) + e(u^3/r - ru) - b e^2 r^2 u, e = b = 1/16:
  * on a 3000 x 3000 grid of the unit torus, p/u keeps distance >= b e^2 from [0, inf) (the bound -Re(p/u) >= b e^2 of
    the proof, attained at q = 0);
  * orders (0,1), (0,2), (1,1) at the log radii (0,0), (0, log 2), (log 64, 0) by winding numbers;
  * the four real values of p/u are -b e^2 at |r| = |u| = 1, the largest of them is positive on the whole perimeter of
    the rectangle 1/2 <= |r| <= 2, 3/4 <= |u| <= 5/4, and d(p/u)/du >= 0.5075 on the real rectangle.

Part B (Theorem 10.9 and Corollary 10.10, attainment). b_t of Proposition 10.7 for n = 1, 2 at t = 1/10 with the lift
nu = 2(i^2 + j^2) + ij on the triangle T' (lower hull checked unimodular and strict) and nu(C) minimal.
The amoeba is cut into slices x1 = log|z| = const: the y-roots of f(e^(x1 + i theta), y) over theta give the slice,
  its gaps the complement.
  * The orders (winding numbers) of the bounded gaps are exactly the 3n interior vertices; X = (2n+1, 1) is not one.
  * In every sampled slice both ends of the gap of the hole of v are attained at the phase theta = 0 of
    z = eps_1 e^(x1 + i theta) (65536 phases) by real roots y with sign eps_2, eps = ((-1)^v_2, (-1)^v_1): the boundary
    of the hole is the image of real points in the predicted quadrant ('attained' up to 1e-11 relative: near theta = 0
    the boundary root is flat to 3e-13 over 0.003 radians, checked in 60 digits with mpmath for n = 2, hole (4, 1),
    x1 = 51.06, so double rounding can move the sampled maximum by a few phases; the roots are polished by Newton steps,
    since companion eigenvalues lose about 1e-8 for the small roots). (Comparing log|y| values directly is limited to
    about 1e-8 by the conditioning of the cubic when the coefficients span 100 orders of magnitude, n = 2.)
Traps: near a balance of two bottom-row terms a root runs off along a tentacle within a tiny theta window, and coarse
sampling shows false gaps (they even return the order X). Gaps are accepted only if they survive 8192-point sampling,
keep their order, and persist in a neighbouring slice. At t = 1/2 the lift is not yet in the patchworking regime.
Real roots of other quadrants come within 1e-6 of the gap ends but lie outside the gap (amoeba points exponentially
close to the boundary, at the phase theta = pi), which is consistent with the single preimage of Theorem 4.3.
Run time about 3 minutes (n = 2 dominates).
"""
import numpy as np
from scipy.spatial import ConvexHull

E_ = B_ = 1 / 16


def p_pent(r, u):
    return (1 + 4 * E_ * r) * (u * u - 1) + E_ * (u ** 3 / r - r * u) - B_ * E_ * E_ * r * r * u


def winding_order(f, x1, x2, m=8192):
    th = np.linspace(0, 2 * np.pi, m + 1)
    a1 = np.unwrap(np.angle(f(np.exp(x1 + 1j * th), np.exp(x2))))
    a2 = np.unwrap(np.angle(f(np.exp(x1), np.exp(x2 + 1j * th))))
    return round((a1[-1] - a1[0]) / (2 * np.pi)), round((a2[-1] - a2[0]) / (2 * np.pi))


def part_a():
    th = np.linspace(0, 2 * np.pi, 3000, endpoint=False)
    rr, uu = np.meshgrid(np.exp(1j * th), np.exp(1j * th))
    w = p_pent(rr, uu) / uu
    dist = np.where(w.real >= 0, abs(w.imag), abs(w))
    print(f"A: min distance of p/u from [0, inf) on the unit torus {dist.min():.4e}, b e^2 = {B_ * E_ * E_:.4e}")
    assert dist.min() > 0.99 * B_ * E_ * E_
    for x, o in (((0, 0), (0, 1)), ((0, np.log(2)), (0, 2)), ((np.log(64), 0), (1, 1))):
        got = winding_order(p_pent, *x)
        print(f"A: order at log radii {np.round(x, 3)}: {got}")
        assert got == o

    def realvals(rm, um):
        return [p_pent(s1 * rm, s2 * um) / (s2 * um) for s1 in (1, -1) for s2 in (1, -1)]

    assert all(abs(v + B_ * E_ * E_) < 1e-15 for v in realvals(1.0, 1.0))
    per = min(max(realvals(rm, um)) for s in np.linspace(0, 1, 2001)
              for (rm, um) in ((0.5, 0.75 + 0.5 * s), (2.0, 0.75 + 0.5 * s), (0.5 + 1.5 * s, 0.75),
                               (0.5 + 1.5 * s, 1.25)))
    rg, ug = np.meshgrid(np.linspace(0.5, 2, 601), np.linspace(0.75, 1.25, 601))
    dmin = min(((1 + 4 * E_ * s1 * rg) * (1 + 1 / ug ** 2) + 2 * E_ * s2 * ug / (s1 * rg)).min()
               for s1 in (1, -1) for s2 in (1, -1))
    print(f"A: perimeter, min of the largest real value {per:.4f}; min d(p/u)/du on the real rectangle {dmin:.4f}")
    assert per > 0 and dmin > (1 - 8 * E_) * 41 / 25 - 5 * E_


def build(n, t):
    m = 3 * n + 2
    pts = [(i, j) for j in range(4) for i in range(m + 1) if 3 * i + m * j <= 3 * m]
    x_pt, c_pt, d_pt, e_pt = (2 * n + 1, 1), (m, 0), (0, 3), (m - 1, 0)
    tp = [q for q in pts if q not in (x_pt, c_pt)]
    nu = {q: 2 * (q[0] ** 2 + q[1] ** 2) + q[0] * q[1] for q in tp}
    hull = ConvexHull(np.array([(i, j, nu[(i, j)]) for (i, j) in tp], float))
    tris = [tuple(tp[k] for k in s) for eq, s in zip(hull.equations, hull.simplices) if eq[2] < -1e-9]

    def area2(a, b, c):
        return abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))

    def plane(tr):
        mat = np.array([[q[0], q[1], 1] for q in tr], float)
        return np.linalg.solve(mat, [nu[q] for q in tr])

    assert all(area2(*tr) == 1 for tr in tris)
    nu_c = max(int(np.ceil(pl @ [m, 0, 1])) for pl in map(plane, tris)) + 1
    while True:
        nu[c_pt] = nu_c
        pl = plane((d_pt, c_pt, e_pt))
        if all(nu[q] > pl @ [q[0], q[1], 1] + 1e-9 for q in tp if q not in (d_pt, e_pt)):
            break
        nu_c += 1
    for tr in tris:
        pl = plane(tr)
        assert all(nu[q] > pl @ [q[0], q[1], 1] + 1e-9 for q in nu if q not in tr)
    coef = {q: (-1) ** (q[0] + q[1] + q[0] * q[1]) * t ** nu[q] for q in nu}
    interior = sorted((i, j) for (i, j) in nu if j in (1, 2) and i >= 1 and 3 * i + m * j < 3 * m)
    assert len(interior) == 3 * n
    centres = {v: -np.log(t) * np.mean([plane(tr)[:2] for tr in tris if v in tr], axis=0) for v in interior}
    return coef, interior, x_pt, centres


def part_b(n, t):
    coef, interior, x_pt, centres = build(n, t)
    big_l = -np.log(t)

    def f(z, y):
        return sum(c * z ** i * y ** j for (i, j), c in coef.items())

    def ycoefs(z):
        a = [0j] * 4
        for (i, j), c in coef.items():
            a[j] += c * z ** i
        return a[::-1]

    def logy_slice(x1, nt):
        z = np.exp(x1 + 1j * np.linspace(0, 2 * np.pi, nt, endpoint=False))
        a = np.zeros((4, nt), complex)
        for (i, j), c in coef.items():
            a[j] += c * z ** i
        comp = np.zeros((nt, 3, 3), complex)
        comp[:, 0, :] = -(a[[2, 1, 0]] / a[3]).T
        comp[:, 1, 0] = 1
        comp[:, 2, 1] = 1
        return np.sort(np.log(abs(np.linalg.eigvals(comp))).ravel())

    step = 4 * big_l / 160
    found = {}
    for c in centres.values():
        for x1 in np.linspace(c[0] - 2 * big_l, c[0] + 2 * big_l, 161):
            vals = logy_slice(x1, 1024)
            for k in np.nonzero(np.diff(vals) > 0.02 * big_l)[0]:
                lo, hi = vals[k], vals[k + 1]
                o = winding_order(f, x1, 0.5 * (lo + hi), 2048)
                if o not in interior and o != x_pt:
                    continue
                fine = logy_slice(x1, 8192)
                mid = 0.5 * (lo + hi)
                lo_f, hi_f = fine[fine < mid].max(), fine[fine > mid].min()
                if hi_f - lo_f > 0.02 * big_l and winding_order(f, x1, 0.5 * (lo_f + hi_f), 8192) == o:
                    found.setdefault(o, {})[round(x1, 9)] = (lo_f, hi_f)
    for o in list(found):
        xs = sorted(found[o])
        keep = {x for x in xs if any(0 < abs(x - y) < 1.5 * step for y in xs)}
        found[o] = {x: found[o][x] for x in keep}
        if not found[o]:
            del found[o]
    print(f"B: n={n}, t={t}: orders of holes {sorted(found)}; interior vertices {interior}; X={x_pt} present: {x_pt in found}")
    assert sorted(found) == interior
    for v, rows in found.items():
        e1, e2 = (-1) ** v[1], (-1) ** v[0]
        xs = sorted(rows)
        for x1 in xs[:: max(1, len(xs) // 6)]:
            lo, hi = rows[x1]
            nt = 65536
            z = e1 * np.exp(x1 + 1j * np.linspace(0, 2 * np.pi, nt, endpoint=False))
            a = np.zeros((4, nt), complex)
            for (i, j), c in coef.items():
                a[j] += c * z ** i
            comp = np.zeros((nt, 3, 3), complex)
            comp[:, 0, :] = -(a[[2, 1, 0]] / a[3]).T
            comp[:, 1, 0] = 1
            comp[:, 2, 1] = 1
            roots = np.linalg.eigvals(comp)
            for _ in range(4):  # Newton polishing: companion eigenvalues are inaccurate for the small roots
                pv = ((a[3][:, None] * roots + a[2][:, None]) * roots + a[1][:, None]) * roots + a[0][:, None]
                dp = (3 * a[3][:, None] * roots + 2 * a[2][:, None]) * roots + a[1][:, None]
                roots = roots - pv / dp
            lg = np.log(abs(roots))
            mid = 0.5 * (lo + hi)
            below = np.where(lg < mid, lg, -np.inf)
            above = np.where(lg > mid, lg, np.inf)
            for ext in (below.max(), above.min()):
                # the extreme over all phases is attained, up to rounding, at theta = 0 by a real root of sign eps_2
                k = np.argmin(abs(lg[0] - ext))
                y = roots[0, k]
                assert abs(lg[0, k] - ext) < 1e-11 * (1 + abs(ext)), (v, x1, lg[0, k], ext)
                assert abs(y.imag) < 1e-6 * abs(y) and np.sign(y.real) == e2, (v, x1, y)
    print(f"B: every sampled gap end is attained at theta = 0 by a real root with the predicted sign of y "
          f"({sum(len(r) for r in found.values())} slices)")


def main():
    part_a()
    for n in (1, 2):
        part_b(n, 0.1)
    print("ALL PASS")


if __name__ == "__main__":
    main()

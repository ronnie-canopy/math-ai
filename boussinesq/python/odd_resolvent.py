"""The expansion of the diagonal Green's function for odd order n (Part III, Section 3), by formal diagonalization.

H = i d^n + sum_{j <= n-2} h_j d^j. Jets w = (u, u', ..., u^(n-1)), w = D V v with D = diag(theta^b), V = (omega^(ab)):
then v' = (theta Omega + R) v, R = sum_{m=1}^{n-1} theta^-m R_m, R_m = i h_(n-1-m) V^-1 E_(n-1, n-1-m) V.
The formal diagonalization v = T u, T = 1 + sum T_m theta^-m (no diagonal part), u' = (theta Omega + Lambda) u,
gives the formal projector onto the root theta
(index 0), and its (1, n) entry is theta^-(n-1) r(theta),
    r(theta) = (1/n) (sum_c T_c0) (sum_d (T^-1)_0d omega^d) = sum_m rho_m theta^-m,   rho_0 = 1/n.
The rho_m are differential polynomials in the h_j with rational coefficients (computed here in high precision, then
rationalized).

Differential polynomials are dicts {monomial: coefficient}, a monomial a sorted tuple of ((name, order), power).
"""

from fractions import Fraction
from functools import cache

import mpmath as mp

mp.mp.dps = 50

Poly = dict


def p_const(c) -> Poly:
    return {(): mp.mpc(c)} if c != 0 else {}


def p_var(name: str, order: int = 0) -> Poly:
    return {(((name, order), 1),): mp.mpc(1)}


def p_add(a: Poly, b: Poly, sb=1) -> Poly:
    out = dict(a)
    for m, c in b.items():
        v = out.get(m, 0) + sb * c
        if abs(v) < mp.mpf(10) ** (-35):
            out.pop(m, None)
        else:
            out[m] = v
    return out


def m_mul(m1: tuple, m2: tuple) -> tuple:
    d = dict(m1)
    for v, e in m2:
        d[v] = d.get(v, 0) + e
    return tuple(sorted(d.items()))


def p_mul(a: Poly, b: Poly) -> Poly:
    out: Poly = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = m_mul(m1, m2)
            out[m] = out.get(m, 0) + c1 * c2
    return {m: c for m, c in out.items() if abs(c) > mp.mpf(10) ** (-35)}


def p_scale(a: Poly, s) -> Poly:
    return {m: c * s for m, c in a.items()} if s != 0 else {}


def p_deriv(a: Poly) -> Poly:
    out: Poly = {}
    for m, c in a.items():
        for idx, ((name, order), e) in enumerate(m):
            rest = list(m)
            if e == 1:
                rest.pop(idx)
            else:
                rest[idx] = ((name, order), e - 1)
            mm = m_mul(tuple(rest), (((name, order + 1), 1),))
            out[mm] = out.get(mm, 0) + c * e
    return {m: c for m, c in out.items() if abs(c) > mp.mpf(10) ** (-35)}


def _to_q_sqrt5(v) -> tuple[Fraction, Fraction]:
    """v = p + q sqrt(5) with rational p, q (small denominators), or raise."""
    if abs(v) < mp.mpf(10) ** (-35):
        return Fraction(0), Fraction(0)
    rel = mp.pslq([v, 1, mp.sqrt(5)], maxcoeff=10**8, maxsteps=10**5)
    assert rel is not None and rel[0] != 0, v
    return Fraction(-rel[1], rel[0]), Fraction(-rel[2], rel[0])


def rationalize(a: Poly) -> dict:
    """Coefficients as ((re_p, re_q), (im_p, im_q)): re = re_p + re_q sqrt5, likewise im."""
    out = {}
    for m, c in a.items():
        re, im = _to_q_sqrt5(c.real), _to_q_sqrt5(c.imag)
        for (pp, qq), v in ((re, c.real), (im, c.imag)):
            assert abs(pp + qq * mp.sqrt(5) - v) < mp.mpf(10) ** (-30), (m, c)
        if re != (0, 0) or im != (0, 0):
            out[m] = (re, im)
    return out


def _num(pq: tuple[Fraction, Fraction]) -> str:
    p, q = pq
    if q == 0:
        return f"{p}"
    return f"{p}{'+' if q > 0 else '-'}{abs(q)}*sqrt5" if p != 0 else f"{q}*sqrt5"


def show(a: dict) -> str:
    terms = []
    for m, (re, im) in sorted(a.items(), key=lambda t: str(t[0])):
        name = "*".join(f"{v[0]}{'_' + 'x' * v[1] if v[1] else ''}{'^' + str(e) if e > 1 else ''}" for v, e in m) or "1"
        zero = (Fraction(0), Fraction(0))
        coef = f"({_num(re)})" if im == zero else (f"({_num(im)})i" if re == zero else f"({_num(re)} + ({_num(im)})i)")
        terms.append(f"{coef}*{name}")
    return " + ".join(terms) if terms else "0"


def series_r(n: int, h: dict[int, Poly], order: int) -> list[Poly]:
    """rho_0 ... rho_order of r(theta)."""
    om = [mp.exp(2j * mp.pi * a / n) for a in range(n)]
    # R_m = i h_(n-1-m) N_m, (N_m)_cd = (1/n) omega^(-c(n-1)) omega^((n-1-m) d)
    rmats = {}
    for m in range(1, n):
        hj = h.get(n - 1 - m, {})
        rmats[m] = [[p_scale(hj, 1j * om[(-c * (n - 1)) % n] * om[((n - 1 - m) * d) % n] / n) for d in range(n)]
                    for c in range(n)]
    zero = [[{} for _ in range(n)] for _ in range(n)]

    def mat_mul(a, b):
        return [[_sum([p_mul(a[i][k], b[k][j]) for k in range(n)]) for j in range(n)] for i in range(n)]

    def _sum(lst):
        out: Poly = {}
        for x in lst:
            out = p_add(out, x)
        return out

    ident = [[p_const(1) if i == j else {} for j in range(n)] for i in range(n)]
    ts = [ident]
    lams = [zero]
    for s in range(order + 1):
        x = [[{} for _ in range(n)] for _ in range(n)]
        for a in range(1, min(s, n - 1) + 1):
            prod = mat_mul(rmats[a], ts[s - a])
            x = [[p_add(x[i][j], prod[i][j]) for j in range(n)] for i in range(n)]
        if s >= 1:
            x = [[p_add(x[i][j], p_deriv(ts[s][i][j]), -1) for j in range(n)] for i in range(n)]
            for a in range(1, s):
                prod = mat_mul(ts[a], lams[s - a])
                x = [[p_add(x[i][j], prod[i][j], -1) for j in range(n)] for i in range(n)]
        lam = [[x[i][i] if i == j else {} for j in range(n)] for i in range(n)]
        if s >= 1:
            lams.append(lam)
        tn = [[{} if c == d else p_scale(x[c][d], -1 / (om[c] - om[d])) for d in range(n)] for c in range(n)]
        ts.append(tn)
    # column 0 of T and row 0 of T^-1 (series inverse: Tinv = sum (-(T - 1))^k)
    col = [_sum([ts[m][c][0] for c in range(n)]) for m in range(order + 1)]  # sum_c T_c0 by order
    tinv = [ident]
    for m in range(1, order + 1):
        acc = [[{} for _ in range(n)] for _ in range(n)]
        for a in range(1, m + 1):
            prod = mat_mul(ts[a], tinv[m - a])
            acc = [[p_add(acc[i][j], prod[i][j], -1) for j in range(n)] for i in range(n)]
        tinv.append(acc)
    row = [_sum([p_scale(tinv[m][0][d], om[d]) for d in range(n)]) for m in range(order + 1)]
    rho = []
    for m in range(order + 1):
        rho.append(p_scale(_sum([p_mul(col[a], row[m - a]) for a in range(m + 1)]), mp.mpf(1) / n))
    return rho


@cache
def stable_indices(n: int) -> tuple[int, ...]:
    return tuple(b for b in range(n) if mp.cos(2 * mp.pi * b / n) < 0)


def log_coefficients(n: int, rho: list[Poly]) -> list[Poly]:
    """c_m with log(G_H / G_0) = sum_{m >= 1} c_m zeta^-m, zeta = z^(1/n) principal, z = -i lam."""
    s_idx = stable_indices(n)
    sig = [sum(mp.exp(-2j * mp.pi * b * (n - 1 + m) / n) for b in s_idx) for m in range(len(rho))]
    # G_H / G_0 = sum g_m zeta^-m, g_0 = 1
    g = [p_scale(rho[m], sig[m] / (rho[0][()] * sig[0])) for m in range(len(rho))]
    # log(1 + y), y = sum_{m >= 1} g_m zeta^-m
    order = len(rho) - 1
    c: list[Poly] = [{} for _ in range(order + 1)]
    ypow = [p_const(1)] + [{} for _ in range(order)]  # y^k as series, updated
    ycur = [{}] + [g[m] for m in range(1, order + 1)]
    power = [p_const(1)] + [{} for _ in range(order)]
    for k in range(1, order + 1):
        new = [{} for _ in range(order + 1)]
        for a in range(order + 1):
            if not power[a]:
                continue
            for b in range(1, order + 1 - a):
                new[a + b] = p_add(new[a + b], p_mul(power[a], ycur[b]))
        power = new
        for m in range(order + 1):
            c[m] = p_add(c[m], p_scale(power[m], mp.mpf((-1) ** (k + 1)) / k))
    del ypow
    return c


def h_symmetric5() -> dict[int, Poly]:
    """H = i d^5 + (i/2)(a d^3 + d^3 a) + d b d + (i/2)(c d + d c) + e, real a, b, c, e."""
    a, b, c, e = (lambda k, s=s: p_var(s, k) for s in "abce")
    return {
        3: p_scale(a(0), 1j),
        2: p_add(p_scale(a(1), 1.5j), b(0)),
        1: p_add(p_add(p_scale(a(2), 1.5j), b(1)), p_scale(c(0), 1j)),
        0: p_add(p_add(p_scale(a(3), 0.5j), p_scale(c(1), 0.5j)), e(0)),
    }


def h_three() -> dict[int, Poly]:
    """H = i d^3 + i q d + (i/2) q' - p (Part I)."""
    return {1: p_scale(p_var("q"), 1j), 0: p_add(p_scale(p_var("q", 1), 0.5j), p_var("p"), -1)}


if __name__ == "__main__":
    import sys

    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    order = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    h = h_three() if n == 3 else h_symmetric5()
    rho = series_r(n, h, order)
    for m, r in enumerate(rho):
        print(f"rho_{m} =", show(rationalize(r)))
    c = log_coefficients(n, rho)
    for m in range(1, order + 1):
        print(f"c_{m} =", show(rationalize(c[m])))

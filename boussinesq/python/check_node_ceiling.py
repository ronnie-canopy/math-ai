"""Independent numerical check of notes/weyl-optimal.md (tilted nodes and the 4/25 ceiling, follow-up to #140).

Claude, 25 December 2026, written without check_weyl_optimal.py and without its closed forms. Every potential
is computed by direct quadrature of log|z - t| - log|z + conj t| against the node density on both rays,
splitting at the logarithmic singularity. This is a floating-point cross-check; the proof uses Codex's Arb
enclosures.

Node measure on the ray c[1-d, 1+d] (and its conjugate): pushforward of (m0 + m1 cos th + m2 cos 2th) dth/pi
under t = 1 + d cos th. P(z) = Re z + U(z), D(z) = max(0, Re(w z), Re(conj(w) z)), w = e^{2 pi i/3}.
 (a) d = 3/20, (m0, m1, m2) = (2257, 1123, 23)/10^4: on the segment (rho = 1) -P > 1/2000; on the ellipse
     rho = 7/5, P > 1/2000 and P - D > 1/2000 (direct D, not Im y). 721 angles each.
 (b) d = 4/25, m2 = 207/10^5: solve p(-1/2) = p'(-1/2) = 0 for (m0, m1) by finite differences of the
     quadrature potential; compare with (0.22912020564, 0.11888003061).
 (c) with these weights, p(x) = P_*(c(1 + d x)) >= 0 on 401 points of [-1, 1] with minimum at x = -1/2.
 (d) one-sided derivative in rho at z0 = c(1 - d/2) of P_* - Im(z/c), by Richardson extrapolation of
     difference quotients; compare with -0.000160212119.
"""

import mpmath as mp

mp.mp.dps = 30
V = mp.sqrt(3) / 2
C = V + 0.5j
W = mp.exp(2j * mp.pi / 3)


def potential(z, d, m):
    """U(z) by quadrature over theta for both rays, split at points where the kernel is singular."""

    def dens(th):
        return (m[0] + m[1] * mp.cos(th) + m[2] * mp.cos(2 * th)) / mp.pi

    total = mp.mpf(0)
    for c in (C, mp.conj(C)):
        def f(th, c=c):
            t = c * (1 + d * mp.cos(th))
            return (mp.log(abs(z - t)) - mp.log(abs(z + mp.conj(t)))) * dens(th)

        pts = [mp.mpf(0), mp.pi]
        y = z / c
        if abs(mp.im(y)) < d / 4 and 1 - d < mp.re(y) < 1 + d:  # on or near the segment: split at the peak
            th0 = mp.acos((mp.re(y) - 1) / d)
            eps = max(abs(mp.im(y)), mp.mpf(10) ** -25)
            pts = [mp.mpf(0)] + [t for t in (th0 - 100 * eps, th0 - eps, th0, th0 + eps, th0 + 100 * eps) if 0 < t
                                 < mp.pi]
            pts += [mp.pi]
        total += mp.quad(f, pts)
    return total


def P(z, d, m):
    return mp.re(z) + potential(z, d, m)


def Dfun(z):
    return max(mp.mpf(0), mp.re(W * z), mp.re(mp.conj(W) * z))


def y_of(rho, phi, d):
    w = rho * mp.exp(1j * phi)
    return 1 + d * (w + 1 / w) / 2


def main():
    ok = True
    d = mp.mpf(3) / 20
    m = [mp.mpf(2257) / 10**4, mp.mpf(1123) / 10**4, mp.mpf(23) / 10**4]
    angles = [2 * mp.pi * k / 720 for k in range(721)]
    seg = min(-P(C * (1 + d * mp.cos(ph)), d, m) for ph in angles[:361])
    ell = [C * y_of(mp.mpf(7) / 5, ph, d) for ph in angles]
    pe = [P(z, d, m) for z in ell]
    e1 = min(pe)
    e2 = min(p - Dfun(z) for p, z in zip(pe, ell, strict=True))
    print(f"(a) min -P on segment = {mp.nstr(seg, 6)}; on ellipse min P = {mp.nstr(e1, 6)}, min P - D = {mp.nstr(e2, 6)}")
    ok &= seg > mp.mpf(1) / 2000 and e1 > mp.mpf(1) / 2000 and e2 > mp.mpf(1) / 2000

    ds = mp.mpf(4) / 25
    m2 = mp.mpf(207) / 10**5
    h = mp.mpf(10) ** -6

    def p(x, m0, m1):
        return P(C * (1 + ds * x), ds, [m0, m1, m2])

    def pd(x, m0, m1):
        return (p(x + h, m0, m1) - p(x - h, m0, m1)) / (2 * h)

    # p is affine in (m0, m1): p = p00 + m0 * p10 + m1 * p01; same for p'
    x0 = mp.mpf(-1) / 2
    base = (p(x0, 0, 0), pd(x0, 0, 0))
    e0 = (p(x0, 1, 0) - base[0], pd(x0, 1, 0) - base[1])
    e1v = (p(x0, 0, 1) - base[0], pd(x0, 0, 1) - base[1])
    sol = mp.lu_solve(mp.matrix([[e0[0], e1v[0]], [e0[1], e1v[1]]]), mp.matrix([-base[0], -base[1]]))
    m0s, m1s = sol[0], sol[1]
    print(f"(b) m0 = {mp.nstr(m0s, 11)}, m1 = {mp.nstr(m1s, 11)}")
    ok &= abs(m0s - mp.mpf("0.22912020564")) < 1e-9 and abs(m1s - mp.mpf("0.11888003061")) < 1e-9

    xs = [mp.mpf(-1) + mp.mpf(k) / 200 for k in range(401)]
    vals = [p(x, m0s, m1s) for x in xs]
    kmin = min(range(len(xs)), key=lambda k: vals[k])
    print(f"(c) min p on grid = {mp.nstr(vals[kmin], 4)} at x = {mp.nstr(xs[kmin], 4)}; "
          f"next smallest away from -1/2: {mp.nstr(min(v for v, x in zip(vals, xs, strict=True) if abs(x + 0.5) > 0.05), 4)}")
    ok &= vals[kmin] > -1e-12 and abs(xs[kmin] + 0.5) < 1e-12

    phi = 2 * mp.pi / 3

    def g(rho):
        z = C * y_of(rho, phi, ds)
        return P(z, ds, [m0s, m1s, m2]) - mp.im(z / C)

    g1 = g(mp.mpf(1))
    qs = [(g(1 + hh) - g1) / hh for hh in (mp.mpf(10) ** -4, mp.mpf(10) ** -5, mp.mpf(10) ** -6)]
    rich = qs[2] + (qs[2] - qs[1]) / 9
    print(f"(d) g(1) = {mp.nstr(g1, 4)}; difference quotients {[mp.nstr(q, 9) for q in qs]}; extrapolated {mp.nstr(rich, 9)}")
    ok &= abs(rich - mp.mpf("-0.000160212119")) < 1e-8 and rich < 0
    print("ALL PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)

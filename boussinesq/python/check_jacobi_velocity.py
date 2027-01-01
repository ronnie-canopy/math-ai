"""Velocity note, Section 9 (ergodic Jacobi matrices): the theorem of Section 1 with off-diagonal coefficients.

(J u)(n) = a(n) u(n+1) + a(n-1) u(n-1) + b(n) u(n), the Wronskian W_n(f, g) = a(n) (f(n+1) g(n) - f(n) g(n+1)).
Tested on periodic Jacobi matrices, where every phase has positive measure, so the almost-sure statements hold
for each phase separately:

  A  free Jacobi a = const: v = 2 a sin(theta) = 1/(pi k'), and <n^2>/t^2 = 2 a^2 = (1/pi^2) int dE/k' (Bessel sum);
  B  period three, a = (1, 0.55, 1.4), b = (0.3, -0.5, 0.2), two energies in each band:
     (W) W_n(conj phi, phi) = i at every n; (G) G(n, m; E + i0) = i conj(phi(min)) phi(max) against a sparse resolvent
     at E + i eps, eps = 1e-3, 5e-4, 2.5e-4 (Richardson to second order in eps);
     (M) mean abs(phi)^2 over a cell = 1 / (Bloch group velocity) = pi k'(E), and the mean
     of phi^2 over 3000 sites is small;
  C  for each of the three phases, (1/pi) int_Z v^2 abs(phi(0, E))^2 dE (Gauss-Legendre in the Floquet angle) against
     direct evolution <n^2>/t^2 of delta_0 at t = 300, 600, 1200 (Richardson in t); the mean of the three predictions is
     (1/pi^2) int dE/k'; and v <= 2 max a on the Bloch table (the bound of the theorem).
  D  period two with b = 0 (pure off-diagonal disorder, a = (1, 0.4)): the same as C,
     and the phase mean equals the closed form 2 min(a)^2 = 0.32 (the bands are E^2 = a1^2 + a2^2 + 2 a1 a2 cos theta);
  E  the Deift-Simon bound of Proposition 9.3: v <= 2 abar sin(pi k) with abar = exp(mean log a),
     on the Bloch tables of B and D, with equality for constant a; and abs(Z) <= 4 abar;
  F  the periodic identities of Remark 9.2 (exact Wronskian telescoping, psi(0) = 1, d/dE by central differences):
     sum over one period of abs(phi)^2 = theta'(E) and sum over N periods of psi^2 = (e^{2iN theta} - 1) W_0(d psi/dE,
     psi); and the Cauchy-Riemann reading gamma(E + i eps)/eps -> pi k'(E) = 1/v(E) (eps = 1e-6).

Traps: the Weyl solution is the Floquet solution with W(conj psi, psi)/(2i) > 0 (the boundary value of the solution that
is square summable at +infinity), not the one with abs(multiplier) < 1, which does not exist on a band; the direct
evolution needs a box large compared with v t.
"""

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve
from scipy.special import jv


def transfer(e, a, b):
    """Monodromy on (u(n), u(n-1)) over one period, starting at site 0 (a[-1] is a(-1) = a(p-1))."""
    m = np.eye(2, dtype=complex)
    p = len(a)
    for n in range(p):
        step = np.array([[(e - b[n]) / a[n], -a[n - 1] / a[n]], [1, 0]])
        m = step @ m
    return m


def theta_of(e, a, b):
    return np.arccos(np.clip(np.trace(transfer(e, a, b)).real / 2, -1, 1))


def band_edges(a, b):
    p = len(a)
    h = np.diag(np.asarray(b, float)) + np.diag(a[:-1], 1) + np.diag(a[:-1], -1)
    ends = []
    for c in (1.0, -1.0):
        hh = h.copy()
        hh[0, p - 1] += c * a[-1]
        hh[p - 1, 0] += c * a[-1]
        ends.append(np.linalg.eigvalsh(hh))
    return np.sort(np.concatenate(ends)).reshape(-1, 2)


def weyl_phi(e, a, b, nmax):
    """phi(n) for n = -1..nmax (index i <-> site i - 1), normalized by W(conj phi, phi) = i."""
    p = len(a)
    _lam, vec = np.linalg.eig(transfer(e, a, b))  # columns (u(0), u(-1))
    for j in range(2):
        u = np.empty(nmax + 2, complex)
        u[1], u[0] = 1.0, vec[1, j] / vec[0, j]
        for k in range(nmax):  # site k from sites k, k-1
            n = k % p
            u[k + 2] = ((e - b[n]) * u[k + 1] - a[n - 1] * u[k]) / a[n]
        w = a[0] * (np.conj(u[2]) * u[1] - np.conj(u[1]) * u[2])  # W_0(conj psi, psi)
        eta = (w / 2j).real
        if eta > 0:
            return u / np.sqrt(2 * eta)
    raise RuntimeError("no Weyl solution")


def resolvent_col(e, eps, a, b, half=200000):
    n = np.arange(-half, half + 1)
    p = len(a)
    av = np.asarray(a)[n[:-1] % p]
    bv = np.asarray(b)[n % p]
    h = diags([av, bv - (e + 1j * eps), av], [-1, 0, 1], format="csc")
    rhs = np.zeros(2 * half + 1, complex)
    rhs[half] = 1.0
    return spsolve(h, rhs)[half - 3: half + 4]  # G(n, 0), n = -3..3


def pred_periodic(a, b, shift, ngl=200):
    """(1/pi) int_Z v^2 abs(phi(0))^2 dE for the phase `shift`, (1/pi) int v dE, and max v over the bands."""
    p = len(a)
    aw, bw = np.roll(a, -shift), np.roll(b, -shift)
    xs, ws = np.polynomial.legendre.leggauss(ngl)
    tot, avg, vmax = 0.0, 0.0, 0.0
    for lo, hi in band_edges(a, b):
        th_a, th_b = theta_of(lo + 1e-13, a, b), theta_of(hi - 1e-13, a, b)
        for x, wgt in zip(xs, ws, strict=True):
            th = th_a + (th_b - th_a) * (x + 1) / 2
            e = brentq(lambda ee, th=th: theta_of(ee, a, b) - th, lo, hi, xtol=1e-15)
            de = 1e-7
            dth = (theta_of(e + de, a, b) - theta_of(e - de, a, b)) / (2 * de)
            v = p / abs(dth)  # group velocity in sites per unit time
            dens = abs(weyl_phi(e, aw, bw, 1)[1]) ** 2
            je = abs(th_b - th_a) / 2 * wgt / abs(dth)
            tot += v**2 * dens * je / np.pi
            avg += v * je / np.pi
            vmax = max(vmax, v)
    return tot, avg, vmax


def evolve(a, b, shift, half, times):
    n = np.arange(-half, half + 1)
    p = len(a)
    w, vec = eigh_tridiagonal(np.asarray(b)[(n + shift) % p], np.asarray(a)[(n[:-1] + shift) % p])
    c0 = vec[half, :]
    out = []
    for t in times:
        psi = vec @ (np.exp(-1j * w * t) * c0)
        out.append(np.sum(n**2 * np.abs(psi) ** 2) / t**2)
    return np.array(out)


def part_a():
    a0 = 0.7
    th = np.linspace(0.2, 2.9, 7)
    v = 2 * a0 * np.sin(th)  # dE/dtheta for E = 2 a0 cos theta
    kprime = 1 / (np.pi * 2 * a0 * np.sin(th))  # k = theta/pi
    assert np.allclose(1 / (np.pi * kprime), v)
    for t in (50.0, 200.0):
        ns = np.arange(-int(4 * a0 * t) - 60, int(4 * a0 * t) + 61)
        assert abs(np.sum(ns**2 * jv(ns, 2 * a0 * t) ** 2) / t**2 - 2 * a0**2) < 1e-10
    # (1/pi^2) int dE/k' = (1/pi) int v dE = (1/pi) int_0^pi (2 a0 sin th)^2 dth = 2 a0^2
    print("A free Jacobi a = 0.7: v = 2a sin(theta) = 1/(pi k'), <n^2>/t^2 = 2a^2 = (1/pi^2) int dE/k'   ok")


def part_b(a, b):
    p = len(a)
    worst_w, worst_g, worst_m, worst_v = 0.0, 0.0, 0.0, 0.0
    for lo, hi in band_edges(a, b):
        for frac in (0.3, 0.71):
            e = lo + frac * (hi - lo)
            phi = weyl_phi(e, a, b, 3000)

            def site(k, phi=phi):
                return phi[k + 1]

            for n in range(40):
                w = a[n % p] * (np.conj(site(n + 1)) * site(n) - np.conj(site(n)) * site(n + 1))
                worst_w = max(worst_w, abs(w - 1j))
            r1, r2, r3 = (resolvent_col(e, eps, a, b) for eps in (1e-3, 5e-4, 2.5e-4))
            num = (8 * r3 - 6 * r2 + r1) / 3  # Richardson to second order in eps
            for k in (1, 2, 3):
                worst_g = max(worst_g, abs(num[3 + k] - 1j * np.conj(site(0)) * site(k)))
            worst_g = max(worst_g, abs(num[2] - 1j * np.conj(site(-1)) * site(0)))
            vals = phi[1:3001]
            cell = np.mean(np.abs(vals[:p]) ** 2)
            m_abs, m_sq = np.mean(np.abs(vals) ** 2), abs(np.mean(vals**2))
            worst_m = max(worst_m, m_sq / m_abs, abs(m_abs - cell) / cell)
            de = 1e-7
            dth = (theta_of(e + de, a, b) - theta_of(e - de, a, b)) / (2 * de)
            worst_v = max(worst_v, abs(1 / cell - p / abs(dth)) * abs(dth) / p)
    assert worst_w < 1e-9 and worst_g < 2e-5 and worst_m < 3e-3 and worst_v < 1e-5, (worst_w, worst_g, worst_m, worst_v)
    print(f"B period {p}: (W) abs(W - i) <= {worst_w:.1e}; (G) error {worst_g:.1e}; "
          f"abs(mean phi^2)/mean abs(phi)^2 and cell drift <= {worst_m:.1e}; 1/mean abs(phi)^2 vs Bloch velocity {worst_v:.1e}")


def k_of(e, a, b):
    """Integrated density of states of the periodic Jacobi matrix:
    (bands below + theta/pi from the band's lower end) / p."""
    p = len(a)
    for j, (lo, hi) in enumerate(band_edges(a, b)):
        if lo <= e <= hi:
            return (j + abs(theta_of(e, a, b) - theta_of(lo + 1e-13, a, b)) / np.pi) / p
    raise ValueError("not in a band")


def part_e(a, b, label):
    p = len(a)
    abar = np.exp(np.mean(np.log(a)))
    worst = 0.0
    for lo, hi in band_edges(a, b):
        for e in np.linspace(lo, hi, 41)[1:-1]:
            de = 1e-7
            dth = (theta_of(e + de, a, b) - theta_of(e - de, a, b)) / (2 * de)
            v = p / abs(dth)
            worst = max(worst, v / (2 * abar * np.sin(np.pi * k_of(e, a, b))))
    zlen = sum(hi - lo for lo, hi in band_edges(a, b))
    assert worst < 1 + 1e-5 and zlen < 4 * abar + 1e-9, (worst, zlen)
    print(f"E {label}: max v/(2 abar sin(pi k)) = {worst:.6f} (bound 1; abar = {abar:.4f}); abs(Z) = {zlen:.4f} <= 4 abar = {4 * abar:.4f}")
    return worst


def part_f(a, b):
    p = len(a)
    worst = 0.0
    for lo, hi in band_edges(a, b):
        e, h = lo + 0.37 * (hi - lo), 1e-5

        def psi(ee, n=20 * p):
            u = weyl_phi(ee, a, b, n)
            return u / u[1]  # psi(0) = 1

        ps, dps = psi(e), (psi(e + h) - psi(e - h)) / (2 * h)
        mult = ps[p + 1] / ps[1]

        def wr(f, g, n):  # W_n(f, g) = a(n) (f(n+1) g(n) - f(n) g(n+1)); index i <-> site i - 1
            return a[n % p] * (f[n + 2] * g[n + 1] - f[n + 1] * g[n + 2])

        phi = weyl_phi(e, a, b, 2 * p)
        de = 1e-7
        dth = abs(theta_of(e + de, a, b) - theta_of(e - de, a, b)) / (2 * de)
        worst = max(worst, abs(np.sum(np.abs(phi[2: p + 2]) ** 2) - dth) / dth)
        w0 = wr(dps, ps, 0)
        eps = 1e-6
        gam = np.log(max(abs(np.linalg.eigvals(transfer(e + 1j * eps, a, b))))) / p
        worst = max(worst, abs(gam / eps - dth / p) / (dth / p))
        for ncell in (1, 5, 20):
            lhs = np.sum(ps[2: ncell * p + 2] ** 2)
            worst = max(worst, abs(lhs - (mult ** (2 * ncell) - 1) * w0) / abs(w0))
    assert worst < 1e-6, worst
    print(f"F period {p}: cell sum of abs(phi)^2 = theta'(E), sum of psi^2 = (e^(2iN theta) - 1) W_0(psi_E, psi), gamma(E+i eps)/eps = 1/v, "
          f"relative error {worst:.1e}")


def part_c(a, b, label):
    p = len(a)
    times = (300.0, 600.0, 1200.0)
    preds = []
    for s in range(p):
        pr, avg, vmax = pred_periodic(a, b, s)
        d = evolve(a, b, s, 4000, times)
        rich = 2 * d[2] - d[1]
        preds.append(pr)
        print(f"   {label}, phase {s}: predicted {pr:.5f}; direct <n^2>/t^2 at t = 300, 600, 1200: {np.round(d, 5)}, "
              f"Richardson {rich:.5f}")
        assert abs(rich - pr) < 2e-3 * pr, (rich, pr)
    assert abs(np.mean(preds) - avg) < 1e-8 * avg, (np.mean(preds), avg)
    assert vmax <= 2 * max(a) + 1e-9
    spread = (max(preds) - min(preds)) / np.mean(preds)
    if np.all(b == 0) and p == 2:
        assert abs(np.mean(preds) - 2 * min(a) ** 2) < 1e-8, np.mean(preds)
        print(f"   {label}: closed form 2 min(a)^2 = {2 * min(a) ** 2:.8f}   ok")
    print(f"   {label}: mean over phases {np.mean(preds):.8f} = (1/pi^2) int dE/k' = {avg:.8f}; "
          f"phases differ by {100 * spread:.1f}%; max v = {vmax:.4f} <= 2 max a = {2 * max(a):.2f}   ok")


def main():
    part_a()
    a3, b3 = np.array([1.0, 0.55, 1.4]), np.array([0.3, -0.5, 0.2])
    part_b(a3, b3)
    part_c(a3, b3, "C period three")
    a2, b2 = np.array([1.0, 0.4]), np.array([0.0, 0.0])
    part_b(a2, b2)
    part_c(a2, b2, "D period two, b = 0")
    part_e(a3, b3, "period three")
    part_e(a2, b2, "period two, b = 0")
    eq = part_e(np.array([0.8, 0.8]), np.array([0.1, 0.1]), "constant a = 0.8")
    assert abs(eq - 1) < 1e-5, eq  # equality for constant coefficients
    part_f(a3, b3)
    part_f(a2, b2)
    print("ALL PASS")


if __name__ == "__main__":
    main()

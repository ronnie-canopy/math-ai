"""Checks for the note on asymptotic velocity of ergodic discrete Schroedinger operators
(bsq_6_ballistic_transport.tex).

H u(n) = u(n+1) + u(n-1) + V(n) u(n) on l^2(Z).  For E in Z = {gamma = 0} the Weyl solution psi (psi(0) = 1,
psi(n+1) = -m_+(E+i0, T^n omega) psi(n)) is normalized to phi = psi / sqrt(2 Im m_+), so that W(conj phi, phi) = i with
W_n(f, g) = f(n+1) g(n) - f(n) g(n+1).  The note claims:
  (G)  G(n, m, E+i0) = i conj(phi(min)) phi(max), so Im G(n, n, E+i0) = |phi(n)|^2;
  (M)  the means of |phi|^2 over both half-lines equal E[Im G(0, 0, E+i0)] = pi k'(E), and the means of phi^2 vanish;
  (V)  the velocities are +-v(E), v = 1/(pi k'(E)); for almost every omega, f = P_ac delta_0,
       ||V_asym f||^2 = (1/pi) int_Z v(E)^2 Im G_omega(0, 0, E+i0) dE, a pathwise statement (no average);
       averaged over omega this is (1/pi^2) int_Z dE / k'(E). If f is in D(X), this is also the pathwise
       position limit ||X e^{-itH} f||^2 / t^2 before averaging. Projection alone need not preserve D(X).
Tests:
  A  free operator: (G) and v = 2 sin(theta) = 1/(pi k') symbolically; sum n^2 J_n(2t)^2 = 2 t^2 = prediction * t^2.
  B  period three (every omega has positive measure, so the statements hold for each phase): (G) against a sparse
     resolvent at E + i eps (Richardson in eps); (M) over 3000 sites; v against the Bloch group velocity p/|theta'(E)|;
     (V) for each of the three phases against direct evolution of delta_0, and the phase average against
     (1/pi^2) int dE/k'.
  C  almost Mathieu, lambda = 0.5, golden frequency: (M) along two orbits at three energies in the spectrum (band
     centers of the approximant 144/233 near 0, -1.5, 1.9) from the Weyl solution at E + 5e-6 i (continued fraction over
     1.6e6 sites, mean over 1000 sites; the 0.4-0.7% shortfall of mean|phi|^2 is the decay e^{-2 eps n/v} over the
     window), and (V) pathwise for the phases 0.03, 0.1, 0.17, 0.24: direct evolution of delta_0 on 8001 sites at
     t = 1600 (0.4553, 0.5018, 0.5612, 0.6008) against sum_j |<delta_0, e_j>|^2 v(E_j)^2 with v(E) from the Bloch
     velocities of the approximant (0.4533, 0.4999, 0.5586, 0.5986).
  D  the Deift-Simon bound v(E) <= 2 sin(pi k(E)) (Deift-Simon, CMP 90 (1983), Theorem 1.4, alpha = pi k), quoted in
     Remark 6.2, on the Bloch tables of the period-three operator and of the almost Mathieu approximant 144/233:
     max v/(2 sin pi k) = 0.9130 and 0.9022 (equality only for V = 0).
Run time about 64 s (part C in parallel).
Traps: the eigenvalue spacing of a cut-off chain is a biased estimator of k' (edge states sit in the gaps); sample
phases evenly over [0, 1), not over [0, 1/p); the almost Mathieu phases theta, theta + 1/2 and -theta give the same
<n^2> (V -> -V is H -> -H up to the gauge (-1)^n), so take phases in [0, 1/4]; E = -1.1 is in a gap.
"""

import numpy as np
import sympy as sp
from parallel import pmap
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve
from scipy.special import jv

GOLD = (np.sqrt(5) - 1) / 2
LAM = 0.5
PER = np.array([0.7, -0.4, 1.1])


# ---------------------------------------------------------------- A. free operator
def part_a():
    th, n = sp.symbols("theta n", positive=True)
    phi = sp.exp(-sp.I * th * n) / sp.sqrt(2 * sp.sin(th))
    phib = sp.exp(sp.I * th * n) / sp.sqrt(2 * sp.sin(th))
    w = sp.simplify(phib.subs(n, 1) * phi.subs(n, 0) - phib.subs(n, 0) * phi.subs(n, 1))
    assert sp.simplify(w - sp.I) == 0
    e = 2 * sp.cos(th)

    def g(k):
        return sp.I * sp.exp(-sp.I * th * abs(k)) / (2 * sp.sin(th))
    assert sp.simplify(sp.expand_complex(g(1) + g(-1) - e * g(0) - 1)) == 0  # (H - E) G(., 0) = delta_0
    assert sp.simplify(sp.expand_complex(g(3) + g(1) - e * g(2))) == 0
    # k(E) = 1 - theta/pi with E = 2 cos theta, so v = 1/(pi k'(E)) = |dE/dtheta| = 2 sin theta = 1/mean|phi|^2
    kprime = sp.diff(1 - th / sp.pi, th) / sp.diff(e, th)
    assert sp.simplify(1 / (sp.pi * kprime) - 2 * sp.sin(th)) == 0
    for t in (50.0, 200.0):
        ns = np.arange(-int(4 * t) - 60, int(4 * t) + 61)
        assert abs(np.sum(ns**2 * jv(ns, 2 * t) ** 2) / t**2 - 2) < 1e-10
    print("A free: W = i, (H - E)G = delta, v = 2 sin theta = 1/(pi k'), <n^2>/t^2 = 2 = (1/pi^2) int dE/k'   ok")


# ---------------------------------------------------------------- B. period three
def monodromy(e, pot):
    m = np.eye(2, dtype=complex)
    for v in pot:
        m = np.array([[e - v, -1], [1, 0]]) @ m
    return m


def weyl_phi(e, pot, nmax):
    """phi(n), n = -1..nmax, for real e inside a band of the periodic potential pot (started at site 0)."""
    m = monodromy(e, pot)
    _lam, vec = np.linalg.eig(m)  # vec columns: (u(0), u(-1))
    best = None
    for j in range(2):
        u0, um1 = vec[0, j], vec[1, j]
        psi0, psim1 = 1.0, um1 / u0
        psi1 = (e - pot[0]) * psi0 - psim1
        mplus = -psi1 / psi0
        if mplus.imag > 0:
            best = (psim1, mplus)
    psim1, mplus = best
    psi = np.empty(nmax + 2, complex)
    psi[0], psi[1] = psim1, 1.0
    p = len(pot)
    for k in range(nmax):
        psi[k + 2] = (e - pot[k % p]) * psi[k + 1] - psi[k]
    return psi / np.sqrt(2 * mplus.imag)  # index i <-> site i - 1


def theta_of(e, pot):
    return np.arccos(np.clip(np.trace(monodromy(e, pot)).real / 2, -1, 1))


def band_edges(pot):
    p = len(pot)
    h = np.diag(pot).astype(float) + np.diag(np.ones(p - 1), 1) + np.diag(np.ones(p - 1), -1)
    lo, hi = [], []
    for c in (1.0, -1.0):
        hh = h.copy()
        hh[0, p - 1] += c
        hh[p - 1, 0] += c
        (lo if c == 1.0 else hi).append(np.linalg.eigvalsh(hh))
    ends = np.sort(np.concatenate([lo[0], hi[0]]))
    return ends.reshape(-1, 2)


def resolvent_entries(e, eps, pot, half=80000):
    n = np.arange(-half, half + 1)
    v = pot[n % len(pot)]
    h = diags([np.ones(2 * half), v - (e + 1j * eps), np.ones(2 * half)], [-1, 0, 1], format="csc")
    rhs = np.zeros(2 * half + 1, complex)
    rhs[half] = 1.0
    col = spsolve(h, rhs)  # G(n, 0)
    return col[half - 3: half + 4]  # n = -3..3


def pred_periodic(pot, shift, ngl=200):
    """(1/pi) int_Z v^2 Im G_omega(0, 0, E+i0) dE for the potential started at site `shift`, and (1/pi^2) int dE/k'."""
    p = len(pot)
    potw = np.roll(pot, -shift)
    xs, ws = np.polynomial.legendre.leggauss(ngl)
    tot, avg = 0.0, 0.0
    for a, b in band_edges(pot):
        th_a, th_b = theta_of(a + 1e-14, pot), theta_of(b - 1e-14, pot)
        for x, wgt in zip(xs, ws, strict=True):
            th = th_a + (th_b - th_a) * (x + 1) / 2
            e = brentq(lambda ee, th=th: theta_of(ee, pot) - th, a, b, xtol=1e-15)
            de = 1e-7
            dth = (theta_of(e + de, pot) - theta_of(e - de, pot)) / (2 * de)
            v = p / abs(dth)  # Bloch group velocity
            phi = weyl_phi(e, potw, 1)
            dens = abs(phi[1]) ** 2  # Im G(0,0,E+i0) for this phase
            je = abs(th_b - th_a) / 2 * wgt / abs(dth)  # dE
            tot += v**2 * dens * je / np.pi
            avg += v * je / np.pi  # (1/pi^2) int dE/k' with 1/k' = pi v
    return tot, avg


def evolve(pot_fn, half, times, extra=None):
    n = np.arange(-half, half + 1)
    w, vec = eigh_tridiagonal(pot_fn(n), np.ones(2 * half))
    c0 = vec[half, :]
    out = []
    for t in times:
        psi = vec @ (np.exp(-1j * w * t) * c0)
        out.append(np.sum(n**2 * np.abs(psi) ** 2) / t**2)
    if extra is not None:
        return np.array(out), w, c0
    return np.array(out)


def part_b():
    pot = PER
    p = len(pot)
    edges = band_edges(pot)
    worst_g, worst_m, worst_v = 0.0, 0.0, 0.0
    for a, b in edges:
        for frac in (0.3, 0.71):
            e = a + frac * (b - a)
            phi = weyl_phi(e, pot, 3000)  # sites -1..3000

            def site(k, phi=phi):
                return phi[k + 1]
            # (G): G(n, 0) for n = -1..3 against the sparse resolvent, Richardson in eps
            r1, r2 = resolvent_entries(e, 1e-3, pot), resolvent_entries(e, 5e-4, pot)
            num = 2 * r2 - r1
            for k in (1, 2, 3):
                pred = 1j * np.conj(site(0)) * site(k)
                worst_g = max(worst_g, abs(num[3 + k] - pred))
            pred = 1j * np.conj(site(-1)) * site(0)
            worst_g = max(worst_g, abs(num[3 - 1] - pred))
            # (M)
            vals = phi[1:3001]
            m_abs, m_sq = np.mean(np.abs(vals) ** 2), abs(np.mean(vals**2))
            cell = np.mean(np.abs(vals[:p]) ** 2)
            worst_m = max(worst_m, m_sq / m_abs, abs(m_abs - cell) / cell)
            # (V): 1/mean|phi|^2 = p / |theta'(E)| (Bloch group velocity) = 1/(pi k')
            de = 1e-7
            dth = (theta_of(e + de, pot) - theta_of(e - de, pot)) / (2 * de)
            worst_v = max(worst_v, abs(1 / cell - p / abs(dth)) * abs(dth) / p)
    assert worst_g < 2e-5 and worst_m < 2e-3 and worst_v < 1e-5, (worst_g, worst_m, worst_v)
    print(f"B period 3: (G) error {worst_g:.1e}; |mean phi^2|/mean|phi|^2 and cell drift <= {worst_m:.1e}; "
          f"1/mean|phi|^2 vs Bloch velocity {worst_v:.1e}")
    times = (300.0, 600.0, 1200.0)
    preds, dirs = [], []
    for s in range(p):
        pr, avg = pred_periodic(pot, s)
        d = evolve(lambda n, s=s: pot[(n + s) % p], 3000, times)
        rich = 2 * d[2] - d[1]
        preds.append(pr)
        dirs.append(rich)
        print(f"   phase {s}: predicted {pr:.5f}, direct <n^2>/t^2 at t = 300, 600, 1200: {np.round(d, 5)}, "
              f"Richardson {rich:.5f}")
        assert abs(rich - pr) < 2e-3 * pr
    # phase average of the prediction = (1/pi^2) int dE / k'(E) = (1/pi) int v(E) dE over the bands
    assert abs(np.mean(preds) - avg) < 1e-8 * avg, (np.mean(preds), avg)
    assert max(preds) - min(preds) > 20 * 2e-3 * np.mean(preds)  # the phases differ: the test is pathwise
    print(f"   mean over phases {np.mean(preds):.8f} = (1/pi^2) int dE/k' = {avg:.8f}   ok")


# ---------------------------------------------------------------- C. almost Mathieu
def amo(n, theta, alpha=GOLD):
    return 2 * LAM * np.cos(2 * np.pi * (alpha * n + theta))


def bloch_table(p, q, nt=400):
    """Band functions E_b(t) and velocities p dE_b/dt (Hellmann-Feynman) of the approximant q/p."""
    return bloch_table_pot(amo(np.arange(p), 0.0, q / p), nt)


def bloch_table_pot(v, nt=400):
    """Band functions E_b(t), t in (0, pi), and velocities p |dE_b/dt| of the periodic potential v (one period)."""
    p = len(v)
    es, vs = [], []
    for t in (np.arange(nt) + 0.5) * np.pi / nt:
        h = np.diag(v).astype(complex) + np.diag(np.ones(p - 1), 1) + np.diag(np.ones(p - 1), -1)
        h[0, p - 1] += np.exp(-1j * t)
        h[p - 1, 0] += np.exp(1j * t)
        dh = np.zeros((p, p), complex)
        dh[0, p - 1] = -1j * np.exp(-1j * t)
        dh[p - 1, 0] = 1j * np.exp(1j * t)
        ev, u = np.linalg.eigh(h)
        es.append(ev)
        vs.append(p * np.abs(np.real(np.einsum("ib,ij,jb->b", u.conj(), dh, u))))
    return np.array(es).T, np.array(vs).T  # (band, t)


def vel_of(e, es, vs):
    out = np.zeros_like(e)
    for eb, vb in zip(es, vs, strict=True):
        o = np.argsort(eb)
        inside = (e >= eb.min()) & (e <= eb.max())
        out[inside] = np.interp(e[inside], eb[o], vb[o])
    return out


TAB = None


def _init():
    global TAB
    TAB = bloch_table(233, 144)


def job_c(theta):
    d, w, c0 = evolve(lambda n: amo(n, theta), 4000, (1600.0,), extra=True)
    v = vel_of(w, *TAB)
    return np.array([d[0], np.sum(c0**2 * v**2)])


def weyl_mean(e, theta, eps, length, tail):
    """Weyl solution at e + i eps along sites 0..length,
    from the backward continued fraction m(n-1) = 1/(V(n)-z-m(n))."""
    z = e + 1j * eps
    nn = length + tail
    vv = amo(np.arange(nn + 1), theta)
    m = -np.exp(-1j * np.arccos(np.clip(e / 2, -1, 1)))
    ms = np.empty(length + 1, complex)
    for k in range(nn, 0, -1):
        m = 1.0 / (vv[k] - z - m)
        if k - 1 <= length:
            ms[k - 1] = m
    psi = np.empty(length + 1, complex)
    psi[0] = 1.0
    for k in range(length):
        psi[k + 1] = -ms[k] * psi[k]
    phi = psi / np.sqrt(2 * ms[0].imag)
    return np.mean(np.abs(phi) ** 2), abs(np.mean(phi**2))


def ds_ratio(es, vs):
    """max over the table of v / (2 sin(pi k)): Deift-Simon, Theorem 1.4 (2 sin(alpha) d alpha/dE >= 1, alpha = pi k),
    says v = 1/(pi k') <= 2 sin(pi k).  The uniform t grid samples the Floquet IDS k(E) uniformly."""
    flat = np.sort(es.ravel())
    k = (np.searchsorted(flat, es.ravel()) + 0.5) / flat.size
    return np.max(vs.ravel() / (2 * np.sin(np.pi * k)))


def part_d():
    r3 = ds_ratio(*bloch_table_pot(PER))
    r233 = ds_ratio(*bloch_table(233, 144))
    print(f"D Deift-Simon bound v <= 2 sin(pi k): max v/(2 sin pi k) = {r3:.4f} (period 3), {r233:.4f} (almost Mathieu 144/233)")
    assert r3 < 1 and r233 < 1


def part_c():
    es, vs = bloch_table(233, 144)
    centers = (es.max(1) + es.min(1)) / 2
    for target in (0.0, -1.5, 1.9):  # centers of approximant bands near these energies (inside the spectrum)
        e = centers[np.argmin(abs(centers - target))]
        v = vel_of(np.array([e]), es, vs)[0]
        res = [weyl_mean(e, th, 5e-6, 1000, 1600000) for th in (0.1, 0.6)]
        for ma, ms in res:
            print(f"C almost Mathieu E = {e:.4f}: mean|phi|^2 = {ma:.4f} (1/v from the approximant {1 / v:.4f}), "
                  f"|mean phi^2| = {ms:.4f}")
            assert abs(ma * v - 1) < 0.02 and ms < 0.05 * ma
    thetas = [0.03, 0.1, 0.17, 0.24]  # theta -> theta + 1/2 and theta -> -theta leave <n^2> unchanged
    r = pmap(job_c, thetas, initializer=_init)
    for th, (d, pr) in zip(thetas, r, strict=True):
        print(f"   phase {th}: direct <n^2>/t^2 at t = 1600 {d:.4f}, predicted {pr:.4f}")
        assert abs(d - pr) < 0.02 * pr
    assert r[:, 1].max() - r[:, 1].min() > 0.05  # the phases differ by more than the tolerance
    print("   pathwise velocity ok")


def main():
    part_a()
    part_b()
    part_c()
    part_d()
    print("ALL PASS")


if __name__ == "__main__":
    main()

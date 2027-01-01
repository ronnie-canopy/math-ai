"""Direction 3 (notes/next-directions.md): one inserted eigenvalue on a one-channel periodic background.

Exploration, not a check of a statement in a paper (Claude, 2026-12-19). Question behind it: can the strict
inequality sigma_r < 2 pi rho_ac' in Theorem VII.6.1 (equation VII.(6)) occur, i.e. |d_2| > 1/v in one channel
(n = 3, r = 1)? The dilute gas of inserted eigenvalues is built from single insertions, so the per-insertion
contributions to the two sides are compared.

Set-up. H = i L_3 with q_1 = 0.6 + 0.4 cos 2 pi x, p = 0.3 sin 2 pi x - 0.2 (one channel at every tested energy).
A real eigenvalue lam0 = 2 is inserted by double commutation (Part V, Proposition V.3.1) with the Floquet solution f
of smallest multiplier, tau = alpha + int_x^inf |f|^2. The dressed central solution is u# = u - f X / tau with
X = -i B(u, f) / (lam - lam0) (so X' = -u conj f, tested). Far to the left u# = P u with
P(y) = 1 + i f B(u, f) / ((lam - lam0) u S),  S(y) = int_y^inf |f|^2  (independent of alpha).

Compared quantities, at lam = E + i eps:
  F(eps) = <log |P|>_y                       (geometric-mean normalization of the Floquet solutions),
  M(eps) = (1/2) log(<|P|^2 |u|^2> / <|u|^2>)  (mass normalization),
  dm / |b| = excess mass of u# at real E over the flux b = B(u, u) (sum over 2N + 1 periods).

Result (printed numbers in notes/history.md, 2026-12-19):
  * background identity |d_2| = m / |b| exact (to 1e-8);
  * M'(0) = dm / |b| to about 1e-6 relative (the residue is the quadrature of dm), at E = 0.6, 1, 3, -2;
  * F'(0) differs from both by 0.08 to 0.5 per cent. The difference is c(H_1) - c(H_0) with
    c(H) = <log|u|> - (1/2) log <|u|^2> for the central Floquet solution of H; H_1 is the isospectral periodic
    operator met far to the left (q_1 + 3 (log S)''), which equals H_0 only when S is a pure exponential;
  * control, free background: H_1 = H_0, and F'(0) = M'(0) = dm / |b| = -2 Im kappa / (|k - kappa|^2 3 k^2),
    k = E^(1/3), kappa = e^(2 pi i/3) lam0^(1/3), to 1e-8 (the closed form used in VIII.3.3).
So a single insertion contributes equally to |d_2| and to 1/v up to a normalization term that cancels along a chain
of insertions (a coboundary): no strict inequality from dilute single insertions.
Proof of M'(0) = dm/|b| (Claude, 2026-12-19, any finite number of insertions, any periodic background): with u# the
dressed solution equal to u at +infinity, the Lagrange identity gives (B#(u#,u#) - B(u,u))' = 2 eps (|u#|^2 - |u|^2), so
B#(x) - B(x) = -2 eps int_x^inf (|u#|^2 - |u|^2) (the integrand decays like |muf|^(2y) at +infinity, uniformly for small
eps). Both fluxes equal b at eps = 0, so (1/2) d/deps log(B#(x)/B(x)) at 0 is -(1/b) int_x^inf (|u#|^2 - |u|^2) at real
E. Far to the left u# is a Floquet solution of H_1 with the multiplier of u,
and (|mu|^2 - 1) B = 2 eps int over a period for both, so B#/B at integer x is the mass ratio of M; let x -> -infinity.
Not proved: that the chain of left operators H_k stays in a bounded set,
so that the coboundary cancels in the gas average.

Traps: the finite difference in eps is stable from 1e-4 to 1e-5; the y grid (4001 against 16001 points) does not
move F'(0); the far-left period mean <|u|^2 (|P|^2 - 1)> is about 1e-9 (isospectrality).

Second test, a Levinson-type sum rule: (1/2 pi) int_R dm(E)/|b(E)| dE = -1, i.e. the inserted eigenvalue takes exactly
one state from the channel's density of states. Free background: the closed form integrates to -1 exactly
(int Im kappa/|k - kappa|^2 dk = pi). Periodic background q_1 = -0.6 + 0.4 cos 2 pi x, same p (one channel at every
energy; the background above has a three-channel band near E = 0.02 to 0.4, where 'central' is ambiguous and the
test does not apply): -1.00009, -1.00002, -1.00005, -1.00024 for lam0 = -3, 0.5, 2, 7, against -1.00003 for the free
background with the same quadrature (k = E^(1/3), Gauss-Legendre on |k| < 12, tail C/k^2 + D/k^3 fitted on the
outer part; the residue is the tail). The sum rule, for every channel count, is now Proposition V.3.9 (Codex,
2026-12-19), proved by a half-line rank-one identity and Parseval; check_insertion_threeband.py tests a band
with three channels. Run time about 22 s.
Run from python.
"""
import lax3
import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_ivp

TP = 2 * np.pi
Y = np.linspace(0, 1, 4001)
LAM0 = 2.0


def make(pot, q1, lam0=LAM0):
    def fund(lam):
        s = solve_ivp(lax3.rhs, (0, 1), np.eye(3, dtype=complex).ravel(), args=(-1j * lam, pot), t_eval=Y,
                      rtol=1e-13, atol=1e-15, method="DOP853")
        return s.y.reshape(3, 3, -1)

    def floquet(lam, which):
        fm = fund(lam)
        mu, v = np.linalg.eig(fm[:, :, -1])
        k = {"small": np.argmin(abs(mu)), "central": np.argmin(abs(np.log(abs(mu))))}[which]
        return mu[k], np.einsum("ajy,j->ay", fm, v[:, k])

    def bform(uj, vj):
        return np.conj(vj[2]) * uj[0] - np.conj(vj[1]) * uj[1] + np.conj(vj[0]) * uj[2] + q1 * uj[0] * np.conj(vj[0])

    muf, fj = floquet(lam0, "small")
    f = fj[0]
    i01 = np.trapezoid(abs(f) ** 2, Y)
    s_int = (i01 - cumulative_trapezoid(abs(f) ** 2, Y, initial=0)) + abs(muf) ** 2 * i01 / (1 - abs(muf) ** 2)

    def pfun(lam):
        mu, uj = floquet(lam, "central")
        buf = bform(uj, fj)
        return 1 + 1j * f * buf / ((lam - lam0) * uj[0] * s_int), mu, uj, buf

    def offsets(lam):
        p, _, uj, _ = pfun(lam)
        w = abs(uj[0]) ** 2
        return np.trapezoid(np.log(abs(p)), Y), 0.5 * np.log(np.trapezoid(abs(p) ** 2 * w, Y) / np.trapezoid(w, Y))

    def excess(e, alpha, n_per=120):
        p, _, uj, buf = pfun(e)
        u = uj[0]
        b = bform(uj, uj).mean().real
        base = -1j * f * buf / ((e - lam0) * u)
        tot = sum(np.trapezoid(abs(u) ** 2 * (abs(1 - base / (alpha * abs(muf) ** (-2 * n) + s_int)) ** 2 - 1), Y)
                  for n in range(-n_per, n_per + 1))
        far = np.trapezoid(abs(u) ** 2 * (abs(p) ** 2 - 1), Y)
        return tot / abs(b), far

    def background(e):
        g = [np.log(abs(floquet(e + s * 1e-6j, "central")[0])) for s in (1, -1)]
        _, uj = floquet(e, "central")
        return (g[0] - g[1]) / 2e-6, np.trapezoid(abs(uj[0]) ** 2, Y) / abs(bform(uj, uj).mean().real)

    def xprime_residual():
        lam = 1.3 + 0.2j
        _, _, uj, buf = pfun(lam)
        x = -1j * buf / (lam - lam0)
        return abs(np.gradient(x, Y) + uj[0] * np.conj(f))[5:-5].max() / abs(uj[0] * f).max()

    return offsets, excess, background, xprime_residual, s_int


def sum_rule(pot, q1, lam0, kmax=12.0, nodes=200):
    """(1/2 pi) int_R dm/|b| dE in k = E^(1/3), Gauss-Legendre on |k| < kmax, fitted tail C/k^2 + D/k^3."""
    _, excess, _, _, s_int = make(pot, q1, lam0)
    xg, wg = np.polynomial.legendre.leggauss(nodes)
    total = 0.0
    for side in (-1, 1):
        ks = side * (kmax / 2) * (xg + 1)
        gs = np.array([excess(k ** 3, 0.7 * s_int[0], n_per=80)[0] * 3 * k * k / TP for k in ks])
        total += np.sum(wg * (kmax / 2) * gs)
        sel = abs(ks) > 0.6 * kmax
        c, d = np.linalg.lstsq(np.vstack([np.ones(sel.sum()), 1 / abs(ks[sel])]).T, gs[sel] * ks[sel] ** 2,
                               rcond=None)[0]
        total += c / kmax + d / (2 * kmax ** 2)
    return total


def main():
    def zero(x):
        return 0.0 * x
    cases = {
        "free": ((zero, zero, zero, zero), 0.0 * Y, (1.0, 3.0)),
        "periodic": ((lambda x: 0.6 + 0.4 * np.cos(TP * x), lambda x: -0.4 * TP * np.sin(TP * x),
                      lambda x: 0.3 * np.sin(TP * x) - 0.2, lambda x: -0.3 * TP ** 2 * np.sin(TP * x)),
                     0.6 + 0.4 * np.cos(TP * Y), (0.6, 1.0, 3.0, -2.0)),
    }
    eps = 1e-5
    for name, (pot, q1, energies) in cases.items():
        offsets, excess, background, xres, s_int = make(pot, q1)
        assert xres() < 1e-6, "X' = -u conj f"
        for e in energies:
            d2, mb = background(e)
            assert abs(abs(d2) - mb) < 1e-6 * mb, (name, e, d2, mb)
            fp, mp = [(a - b) / (2 * eps) for a, b in zip(offsets(e + 1j * eps), offsets(e - 1j * eps))]
            dm1, far = excess(e, 0.7 * s_int[0])
            dm2, _ = excess(e, 3.0 * s_int[0])
            print(f"{name:8s} E={e:5.2f}: |d2|={abs(d2):.8f} m/|b|={mb:.8f}  F'={fp:+.8f}  M'={mp:+.8f}  "
                  f"dm/|b|={dm1:+.8f} (other alpha {dm2:+.8f})  far-left mean {far:.1e}")
            assert abs(dm1 - dm2) < 1e-7, "dm independent of alpha"
            assert abs(mp - dm1) < 1e-5 * abs(dm1), "mass-normalized offset = excess mass / flux"
            if name == "free":
                k, kap = np.cbrt(e), np.exp(2j * np.pi / 3) * np.cbrt(LAM0)
                exact = -2 * kap.imag / (abs(k - kap) ** 2 * 3 * k * k)
                assert abs(fp - exact) < 1e-7 and abs(mp - exact) < 1e-7, (fp, mp, exact)
            else:
                assert abs(fp - mp) > 5e-4 * abs(mp), "normalization term visible on the periodic background"
    one_channel = (lambda x: -0.6 + 0.4 * np.cos(TP * x), lambda x: -0.4 * TP * np.sin(TP * x),
                   lambda x: 0.3 * np.sin(TP * x) - 0.2, lambda x: -0.3 * TP ** 2 * np.sin(TP * x))
    for name, pot, q1, lams in (("free", (zero,) * 4, 0.0 * Y, (2.0,)),
                                ("periodic", one_channel, -0.6 + 0.4 * np.cos(TP * Y), (-3.0, 0.5, 2.0, 7.0))):
        for lam0 in lams:
            total = sum_rule(pot, q1, lam0)
            print(f"sum rule, {name:8s} lam0={lam0:+.1f}: (1/2pi) int dm/|b| dE = {total:+.6f}")
            assert abs(total + 1) < 5e-4, (name, lam0, total)
    print("ALL PASS")


if __name__ == "__main__":
    main()

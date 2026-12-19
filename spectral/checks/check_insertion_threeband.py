"""Independent test of Proposition V.3.9 across a three-channel band (Claude, review #36, 2026-12-19).

Written without reading check_insertion_sum.py. Background q_1 = 0.6 + 0.4 cos 2 pi x, p = 0.3 sin 2 pi x - 0.2, which has
three unit Floquet multipliers for E in (0.020932, 0.379068) and one elsewhere. A real eigenvalue lam0 outside that band is
inserted with the decaying Floquet solution f (multiplier nu, |nu| < 1). Tested: the sum rule of V.3.9 at the cut a = 0,

    (1/2 pi) int_R sum_u |X_u(0)|^2 / (S(0) |B(u, u)|) dE = 1,   X_u(0) = int_0^inf conj(f) u,  S(0) = int_0^inf |f|^2,

with every unit-multiplier wave u counted (three inside the band). X_u(0) and S(0) come from quadrature over one period
and the geometric series of the multipliers, not from the Lagrange formula. Quadrature: band edges by bisection in
k = E^(1/3); inside the band E = c + h sin(pi w / 2), which removes the inverse square roots of |B| at the edges; outside,
the same map in k on (-12, k_1) and (k_2, 12), with a fitted tail C/k^2 + D/k^3.
Results: lam0 = -3, 0.6, 2 give 1.000084, 1.000012, 1.000048 (band share 0.334, 0.667, 0.404). Keeping only one wave in
the band gives about 0.68 for lam0 = 2 (the trap recorded in notes/numerical-traps.md). The residue is the tail fit.
Run time about 20 s. Run from spectral/checks.
"""
import lax3
import numpy as np
from scipy.integrate import solve_ivp

TP = 2 * np.pi
POT = (lambda x: 0.6 + 0.4 * np.cos(TP * x), lambda x: -0.4 * TP * np.sin(TP * x),
       lambda x: 0.3 * np.sin(TP * x) - 0.2, lambda x: -0.3 * TP ** 2 * np.sin(TP * x))
Y = np.linspace(0, 1, 2001)
Q1 = POT[0](Y)
XG, WG = np.polynomial.legendre.leggauss(120)


def fund(lam):
    s = solve_ivp(lax3.rhs, (0, 1), np.eye(3, dtype=complex).ravel(), args=(-1j * lam, POT), t_eval=Y,
                  rtol=1e-12, atol=1e-14, method="DOP853")
    return s.y.reshape(3, 3, -1)


def bform(uj, vj):
    return np.conj(vj[2]) * uj[0] - np.conj(vj[1]) * uj[1] + np.conj(vj[0]) * uj[2] + Q1 * uj[0] * np.conj(vj[0])


def total(lam0):
    f0 = fund(lam0)
    mu0, v0 = np.linalg.eig(f0[:, :, -1])
    k0 = np.argmin(abs(mu0))
    nu = mu0[k0]
    f = np.einsum("ajy,j->ay", f0, v0[:, k0])[0]
    s0 = np.trapezoid(abs(f) ** 2, Y) / (1 - abs(nu) ** 2)

    def density(e):
        fm = fund(e)
        mu, v = np.linalg.eig(fm[:, :, -1])
        tot, cnt = 0.0, 0
        for k in range(3):
            if abs(abs(mu[k]) - 1) < 1e-7:
                uj = np.einsum("ajy,j->ay", fm, v[:, k])
                x = np.trapezoid(np.conj(f) * uj[0], Y) / (1 - np.conj(nu) * mu[k])
                tot += abs(x) ** 2 / (s0 * abs(bform(uj, uj).mean().real))
                cnt += 1
        return tot / TP, cnt

    def edge(k_lo, k_hi):
        n_lo = density(k_lo ** 3)[1]
        for _ in range(60):
            km = 0.5 * (k_lo + k_hi)
            if density(km ** 3)[1] == n_lo:
                k_lo = km
            else:
                k_hi = km
        return 0.5 * (k_lo + k_hi)

    ks = np.linspace(0.05, 1.0, 96)
    nc = [density(k ** 3)[1] for k in ks]
    ch = [i for i in range(len(ks) - 1) if nc[i] != nc[i + 1]]
    assert len(ch) == 2 and max(nc) == 3, nc
    k1, k2 = edge(ks[ch[0]], ks[ch[0] + 1]), edge(ks[ch[1]], ks[ch[1] + 1])

    def sine_int(a, b, in_k):
        c, h = 0.5 * (a + b), 0.5 * (b - a)
        out = 0.0
        for x, w in zip(XG, WG):
            t = c + h * np.sin(np.pi * x / 2)
            jac = h * np.pi / 2 * np.cos(np.pi * x / 2)
            out += w * (density(t ** 3)[0] * 3 * t * t if in_k else density(t)[0]) * jac
        return out

    band = sine_int(k1 ** 3, k2 ** 3, False)
    kmax = 12.0
    outside = sine_int(-kmax, k1, True) + sine_int(k2, kmax, True)
    tail = 0.0
    for side in (-1, 1):
        kk = side * np.linspace(0.6 * kmax, kmax, 25)
        g = np.array([density(k ** 3)[0] * 3 * k * k for k in kk])
        c, d = np.linalg.lstsq(np.vstack([np.ones(25), 1 / abs(kk)]).T, g * kk ** 2, rcond=None)[0]
        tail += c / kmax + d / (2 * kmax ** 2)
    print(f"lam0={lam0:+.1f}: |nu|={abs(nu):.4f}, band ({k1 ** 3:.6f}, {k2 ** 3:.6f}): band {band:.6f}, "
          f"outside {outside:.6f}, tail {tail:.6f}, total {band + outside + tail:.6f}")
    return band + outside + tail


def main():
    for lam0 in (-3.0, 0.6, 2.0):
        assert abs(total(lam0) - 1) < 3e-4
    print("ALL PASS")


if __name__ == "__main__":
    main()

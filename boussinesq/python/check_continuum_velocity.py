"""Checks for Section 7 of bsq_6_ballistic_transport.tex: asymptotic velocity for ergodic H = -d^2/dx^2 + V on L^2(R).

For E in Z = {gamma = 0} the Weyl solution psi (psi(0) = 1, psi'/psi = m_+(E+i0, T_x omega)) is normalized to
phi = psi / sqrt(2 Im m_+), so that W(conj phi, phi) = i with W(f, g) = f g' - f' g.  Section 8 claims:
  (G)  G(x, y, E+i0) = i conj(phi(min)) phi(max) (Kotani-Simon, Theorem 3.2, and reflectionlessness, Theorem 7.3);
  (M)  the means of |phi|^2 along the orbit equal m(E) = E[Im G(0, 0, E+i0)], and the means of phi^2 vanish;
  (V)  the velocities are +-v(E), v = 1/m(E); for a.e. omega and f in H_ac intersect H^1 intersect D(X),
       ||X e^{-itH} f||^2 / t^2 -> (1/2 pi) int_Z v(E)^2 (|<phi, f>|^2 + |<conj phi, f>|^2) dE   (pathwise);
  (B)  v(E) <= 2 sqrt(E + ||V||_infty); and m(E) = pi k'(E) by the Poisson argument in Section 8, so
       that v = 1/(pi k') <= 2 pi k(E) (Deift-Simon, Theorem 1.2 in the continuum: 2 k dk/dE >= pi^{-2}).
Tests:
  A  free operator: W = i, the Green's function, v = 2 sqrt(E) = 1/(pi k') = 2 pi k, symbolically; the prediction of (V)
     for a Gaussian equals 4 ||P f||^2, the exact limit (X(t) = X + 2 t P).
  B  period one, V = 1.5 cos 2 pi x + 0.6 sin(4 pi x + 0.4): the Weyl solution from the monodromy (fourth-order Magnus
     cells), (G) as eps -> 0, (M) against the Bloch velocity, (B); (V) for three phases: direct split-step evolution of
     a Gaussian (fourth-order Forest-Ruth splitting, extrapolated in 1/t) against the prediction computed from phi
     alone.
  C  quasi-periodic V = 0.5 (cos 2 pi x + cos 2 pi (alpha x + s)), alpha golden: (M) at three energies, Weyl solution at
     E + i eps by backward propagation over 1.2e5 (cell products by pairwise reduction), Richardson in eps, against the
     Bloch velocity of the approximant 55/89 (plane-wave basis).
  D  the same potential, (V) pathwise for three phases: direct evolution against sum_j |<f,
     e_j>|^2 v(E_j)^2 with e_j the eigenvectors of a periodic box of length 300 (Fourier pseudo-spectral) and v from the
     approximant.
  E  (B) on the Bloch table of the approximant: v <= 2 pi k and v <= 2 sqrt(E + ||V||); v/(2 pi k) <= 0.9975 below
     E = 10 and tends to one at high energy (equality for V = 0).
Results (2026-12-18): B agreement 3e-4 with the phases 9% apart; C means within 0.1% of the approximant; D agreement
0.26% with the phases 12% apart.  Run time about 3.5 minutes.
Traps: the Weyl solution at real E is the Floquet solution with Im(psi'/psi) > 0 (checked against E + i eps); Strang
splitting is not accurate enough at t = 40 (use a fourth-order composition); a Gaussian in a periodic box must be far
from the edge at the last time (box length 2 (v_max t + 40)).
"""

import numpy as np
import sympy as sp
from parallel import pmap
from scipy.linalg import eigh

S3 = np.sqrt(3.0)
GOLD = (np.sqrt(5) - 1) / 2
LC = 0.5


def vb(x):
    return 1.5 * np.cos(2 * np.pi * x) + 0.6 * np.sin(4 * np.pi * x + 0.4)


def vc(x, s=0.0, alpha=GOLD):
    return LC * (np.cos(2 * np.pi * x) + np.cos(2 * np.pi * (alpha * x + s)))


# ---------------------------------------------------------------- cells: u'' = (V - z) u, fourth-order Magnus
def cells(x0, h, vfun, z):
    """Transfer matrices of (u, u') over [x0, x0 + h], arrays broadcast over x0 and z; shape (..., 2, 2)."""
    q1 = vfun(x0 + h * (0.5 - S3 / 6)) - z
    q2 = vfun(x0 + h * (0.5 + S3 / 6)) - z
    a = (S3 * h * h / 12) * (q1 - q2)
    qb = (q1 + q2) / 2
    mu = np.sqrt(a * a + h * h * qb + 0j)
    ch = np.cosh(mu)
    small = np.abs(mu) < 1e-6
    shm = np.where(small, 1 + mu**2 / 6, np.sinh(mu) / np.where(small, 1, mu))
    t = np.empty(np.broadcast(q1, q2).shape + (2, 2), complex)
    t[..., 0, 0] = ch + shm * a
    t[..., 0, 1] = shm * h
    t[..., 1, 0] = shm * h * qb
    t[..., 1, 1] = ch - shm * a
    return t


def inv2(t):
    r = np.empty_like(t)
    r[..., 0, 0], r[..., 1, 1] = t[..., 1, 1], t[..., 0, 0]
    r[..., 0, 1], r[..., 1, 0] = -t[..., 0, 1], -t[..., 1, 0]
    return r


def monodromy(e, vfun, per=1.0, n=200):
    """Monodromy over [0, per] for an array of energies e."""
    e = np.atleast_1d(e)
    h = per / n
    m = np.broadcast_to(np.eye(2, dtype=complex), e.shape + (2, 2)).copy()
    for j in range(n):
        m = cells(j * h, h, vfun, e) @ m
    return m


def propagate(u0, du0, z, vfun, xmax, h):
    """Solution with (u, u')(0) = (u0, du0) on the grid -xmax..xmax (step h), for arrays u0, du0, z of one shape."""
    n = round(xmax / h)
    out = np.empty((2 * n + 1,) + np.shape(z), complex)
    dout = np.empty_like(out)
    vec = np.stack([u0, du0], -1)[..., None]
    out[n], dout[n] = u0, du0
    w = vec.copy()
    for j in range(n):
        w = cells(j * h, h, vfun, z) @ w
        out[n + j + 1], dout[n + j + 1] = w[..., 0, 0], w[..., 1, 0]
    w = vec.copy()
    for j in range(n):
        w = inv2(cells(-(j + 1) * h, h, vfun, z)) @ w
        out[n - j - 1], dout[n - j - 1] = w[..., 0, 0], w[..., 1, 0]
    return out, dout


def floquet_m(mono):
    """For monodromies at E (+ i eps): m_+ (|rho| < 1, or Im m > 0 at real E) and m_- = -u'/u of the other."""
    rho, vec = np.linalg.eig(mono)
    mm = vec[..., 1, :] / vec[..., 0, :]  # u'/u of the two Floquet solutions
    inband = np.all(np.abs(np.abs(rho) - 1) < 1e-7, -1)  # real energy in a band: take Im(u'/u) > 0
    ip = np.where(inband, np.argmax(mm.imag, -1), np.argmin(np.abs(rho), -1))
    idx = np.arange(mm.shape[0])
    return mm[idx, ip], -mm[idx, 1 - ip], rho[idx, ip]


# ---------------------------------------------------------------- A. free operator
def part_a():
    x, y, k = sp.symbols("x y k", positive=True)
    phi = sp.exp(sp.I * k * x) / sp.sqrt(2 * k)
    w = sp.simplify(sp.conjugate(phi) * sp.diff(phi, x) - sp.diff(sp.conjugate(phi), x) * phi)
    assert sp.simplify(w - sp.I) == 0
    g = sp.I * sp.exp(-sp.I * k * x) * sp.exp(sp.I * k * y) / (2 * k)  # i conj(phi(x)) phi(y), x <= y
    assert sp.simplify(sp.diff(g, y, 2) + k**2 * g) == 0  # (-d^2 - E) G = 0 off the diagonal
    # G_y(x+) - G_y(x-)
    jump = sp.diff(g, y).subs(y, x) - sp.diff(g.subs({x: y, y: x}, simultaneous=True), y).subs(y, x)
    assert sp.simplify(jump + 1) == 0  # (-d^2 - E) G = delta
    e = sp.symbols("E", positive=True)
    kids = sp.sqrt(e) / sp.pi  # integrated density of states of -d^2
    assert sp.simplify(1 / (sp.pi * sp.diff(kids, e)) - 2 * sp.sqrt(e)) == 0
    assert sp.simplify(2 * sp.pi * kids - 2 * sp.sqrt(e)) == 0  # Deift-Simon bound with equality
    # prediction for f = Gaussian (sigma, p0): (1/2pi) int_0^inf v^2 (|f^(k)|^2 + |f^(-k)|^2)/(2k) dE, dE = 2k dk
    sig, p0 = 1.3, 0.8
    kk = np.linspace(-40, 40, 400001)
    fh2 = np.sqrt(8 * np.pi) * sig * np.exp(-2 * sig**2 * (kk - p0) ** 2)  # |f^(k)|^2, ||f|| = 1
    pred = np.trapezoid(4 * kk**2 * fh2, kk) / (2 * np.pi)
    exact = 4 * (p0**2 + 1 / (4 * sig**2))  # 4 ||P f||^2
    assert abs(pred - exact) < 1e-10
    print(f"A free: W = i, (H - E) G = delta, v = 2 sqrt E = 1/(pi k') = 2 pi k; prediction {pred:.10f} = 4||Pf||^2 ok")


# ---------------------------------------------------------------- B. period one
def band_edges(vfun, emin, emax, de=0.002):
    es = np.arange(emin, emax, de)
    tr = np.trace(monodromy(es, vfun), axis1=-2, axis2=-1).real
    inside = np.abs(tr) <= 2
    d = np.diff(inside.astype(int))
    lo = list(es[1:][d == 1]) if not inside[0] else [es[0]] + list(es[1:][d == 1])
    hi = list(es[:-1][d == -1])
    return [(a, b) for a, b in zip(lo, hi, strict=False)]


def solve_theta(vfun, a, b, th):
    """E in [a, b] (one band) with arccos(tr/2) = th, by bisection, vectorized over th."""
    lo, hi = np.full_like(th, a - 0.002), np.full_like(th, b + 0.002)
    ta = np.trace(monodromy(np.array([a]), vfun), axis1=-2, axis2=-1).real[0]
    sgn = 1.0 if ta < 0 else -1.0  # theta increasing in E iff tr decreasing
    for _ in range(55):
        mid = (lo + hi) / 2
        t = np.arccos(np.clip(np.trace(monodromy(mid, vfun), axis1=-2, axis2=-1).real / 2, -1, 1))
        up = (t < th) if sgn < 0 else (t > th)
        lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
    return (lo + hi) / 2


def bloch_v(e, vfun, de=1e-6):
    tp = np.trace(monodromy(e + de, vfun), axis1=-2, axis2=-1).real
    tm = np.trace(monodromy(e - de, vfun), axis1=-2, axis2=-1).real
    tr = np.trace(monodromy(e, vfun), axis1=-2, axis2=-1).real
    dth = -(tp - tm) / (2 * de) / np.sqrt(4 - tr**2)  # d theta/dE, theta = arccos(tr/2)
    return 1 / np.abs(dth), np.arccos(np.clip(tr / 2, -1, 1))


def gaussian(x, sig, p0):
    return (2 * np.pi * sig**2) ** (-0.25) * np.exp(-(x**2) / (4 * sig**2) + 1j * p0 * x)


SIG, P0 = 0.35, 1.0
XF, HF = 6.0, 0.005  # f lives on [-XF, XF]; grid for the inner products


def prediction_weyl(vfun, emax, ngl=48):
    """(1/2pi) int_Z v^2 (|<phi,f>|^2 + |<conj phi,f>|^2) dE, v = 1/mean|phi|^2, with phi from the monodromy only."""
    xs, ws = np.polynomial.legendre.leggauss(ngl)
    xg = np.linspace(-XF, XF, round(2 * XF / HF) + 1)
    f = gaussian(xg, SIG, P0)
    tot = 0.0
    for a, b in band_edges(vfun, -3.0, emax):
        th = np.pi * (xs + 1) / 2
        e = solve_theta(vfun, a, b, th)
        mp, _, _ = floquet_m(monodromy(e, vfun))
        eta = mp.imag
        u, _ = propagate(np.ones_like(e, complex), mp, e.astype(complex), vfun, XF, HF)
        phi = u / np.sqrt(2 * eta)
        per = (xg >= 0) & (xg <= 1)
        mean = np.trapezoid(np.abs(phi[per]) ** 2, xg[per], axis=0)  # |phi|^2 has period one at real E
        v = 1 / mean
        c1 = np.trapezoid(np.conj(phi) * f[:, None], xg, axis=0)
        c2 = np.trapezoid(phi * f[:, None], xg, axis=0)
        dedth, _ = bloch_v(e, vfun)  # dE/dtheta, the Bloch velocity
        tot += np.sum(ws * (np.pi / 2) * dedth * v**2 * (abs(c1) ** 2 + abs(c2) ** 2)) / (2 * np.pi)
    return tot


def split_step(vfun, times, sig=SIG, p0=P0, vmax=34.0, dt=0.004):
    """<x^2>/t^2 at the given times for e^{-itH} f, fourth-order (Forest-Ruth) composition of Strang steps."""
    tmax = max(times)
    length = 2 * (vmax * tmax + 40)
    n = 1 << int(np.ceil(np.log2(length / 0.045)))
    dx = length / n
    x = (np.arange(n) - n // 2) * dx
    k = 2 * np.pi * np.fft.fftfreq(n, dx)
    psi = gaussian(x, sig, p0).astype(complex)
    w1 = 1 / (2 - 2 ** (1 / 3))
    w0 = 1 - 2 * w1
    vx = vfun(x)
    sub = []
    for w in (w1, w0, w1):
        sub.append((np.exp(-0.5j * w * dt * vx), np.exp(-1j * w * dt * k**2)))
    out, t, steps = [], 0.0, 0
    for target in sorted(times):
        nst = round(target / dt)
        while steps < nst:
            for ev, ek in sub:
                psi = ev * np.fft.ifft(ek * np.fft.fft(ev * psi))
            steps += 1
        t = steps * dt
        out.append(np.sum(x**2 * np.abs(psi) ** 2) * dx / t**2)
        edge = np.sum(np.abs(psi[np.abs(x) > 0.45 * length]) ** 2) * dx
        assert edge < 1e-7, edge
    return np.array(out)


def extrapolate(times, vals):
    t = np.array(times)
    a = np.stack([np.ones_like(t), 1 / t, 1 / t**2], 1)
    return np.linalg.lstsq(a, vals, rcond=None)[0][0]


TIMES = (10.0, 15.0, 20.0, 30.0, 40.0)


def job_b(shift):
    def vf(x):
        return vb(x + shift)

    pred = prediction_weyl(vf, 400.0)
    vals = split_step(vf, TIMES)
    return np.array([pred, extrapolate(TIMES, vals), vals[-1]])


def part_b():
    mval = 2.1  # >= max |V| (1.5 + 0.6)
    edges = band_edges(vb, -3.0, 40.0)
    es = np.array([(a + b) / 2 for a, b in edges] + [a + 0.2 * (b - a) for a, b in edges])
    mono = monodromy(es, vb)
    mp, mm, _ = floquet_m(mono)
    assert np.all(mp.imag > 0)
    assert np.max(np.abs(mm - (-np.conj(mp)))) < 1e-9  # reflectionless at real E: m_- = -conj(m_+)
    # the choice Im m > 0 is the limit of the decaying Floquet solution at E + i eps
    for eps in (1e-3, 1e-4):
        mpe, mme, rho = floquet_m(monodromy(es + 1j * eps, vb))
        assert np.all(np.abs(rho) < 1)
        err = np.max(np.abs(mpe - mp))
        assert err < 30 * eps, err
    v, _ = bloch_v(es, vb)
    u, du = propagate(np.ones_like(es, complex), mp, es.astype(complex), vb, 1.0, 0.001)
    phi, dphi = u / np.sqrt(2 * mp.imag), du / np.sqrt(2 * mp.imag)
    wr = np.conj(phi) * dphi - np.conj(dphi) * phi
    assert np.max(np.abs(wr - 1j)) < 1e-9  # W(conj phi, phi) = i at every x
    xg = np.linspace(-1, 1, 2001)
    per = xg >= 0
    mean = np.trapezoid(np.abs(phi[per]) ** 2, xg[per], axis=0)
    err_m = np.max(np.abs(mean * v - 1))
    assert err_m < 1e-7, err_m
    rho = phi[-1] / phi[1000]  # phi(1) / phi(0) = Floquet multiplier
    nper = 1000
    geo = np.sum(rho[None, :] ** (2 * np.arange(nper)[:, None]), 0)  # phi(x + j) = rho^j phi(x)
    mean2 = np.abs(np.trapezoid(phi[per] ** 2, xg[per], axis=0) * geo / nper)
    assert np.max(mean2 / mean) < 0.02
    # (G): G(x, y, E + i eps) from the Floquet solutions -> i conj(phi(x)) phi(y)
    ix, iy = 1200, 1700  # x = 0.2, y = 0.7
    errs = []
    for eps in (1e-3, 1e-4, 1e-5):
        z = es + 1j * eps
        mpe, mme, _ = floquet_m(monodromy(z, vb))
        up, _ = propagate(np.ones_like(z), mpe, z, vb, 1.0, 0.001)
        um, _ = propagate(np.ones_like(z), -mme, z, vb, 1.0, 0.001)
        g = -um[ix] * up[iy] / (mpe + mme)
        errs.append(np.max(np.abs(g - 1j * np.conj(phi[ix]) * phi[iy])))
    assert errs[-1] < 1e-3 and errs[0] / errs[-1] > 50
    # (B): v <= 2 sqrt(E + ||V||), and v = 1/(pi k') <= 2 pi k (Deift-Simon); k = (j - 1 + theta/pi) or (j - theta/pi)
    _, th = bloch_v(es, vb)
    nb = len(edges)
    j = np.concatenate([np.arange(1, nb + 1)] * 2)
    kids = np.where(j % 2 == 1, j - 1 + th / np.pi, j - th / np.pi)
    r1 = np.max(v / (2 * np.sqrt(es + mval)))
    r2 = np.max(v / (2 * np.pi * kids))
    assert r1 < 1 and r2 < 1
    print(f"B period one, {nb} bands below 40, {len(es)} energies: m_- = -conj m_+, W = i, mean|phi|^2 = 1/v_Bloch to "
          f"{err_m:.1e}, |mean phi^2|/mean|phi|^2 <= {np.max(mean2 / mean):.1e}; G(E+i eps) - i conj(phi)phi = "
          + ", ".join(f"{x:.1e}" for x in errs) + f" (eps = 1e-3..1e-5); max v/(2 sqrt(E+M)) = {r1:.3f}, "
          f"max v/(2 pi k) = {r2:.3f}")
    res = pmap(job_b, [0.0, 0.3, 0.55])
    for s, (pred, ext, raw) in zip([0.0, 0.3, 0.55], res, strict=True):
        print(f"   phase {s}: direct <x^2>/t^2 = {raw:.5f} at t = 40, extrapolated {ext:.5f}; predicted {pred:.5f}")
    err = np.max(np.abs(res[:, 1] / res[:, 0] - 1))
    spread = np.ptp(res[:, 0]) / np.mean(res[:, 0])
    print(f"   largest relative error {err:.1e}; spread of the predictions over the phases {spread:.1e}")
    assert err < 2e-3 and spread > 5 * err  # the phases differ by more than the error: the test is pathwise
    print("   pathwise velocity (period one) ok")


# ---------------------------------------------------------------- C, D, E. quasi-periodic
def approximant_table(p, q, s, kmax=22.0, nt=160):
    """Bands E_b(t) and |dE/dkappa| (Hellmann-Feynman) of V = LC (cos 2 pi x + cos 2 pi (p x/q + s)), period q."""
    n0 = int(np.ceil(q * kmax / (2 * np.pi) * 1.4))
    ns = np.arange(-n0, n0 + 1)
    dim = len(ns)
    vmat = np.zeros((dim, dim), complex)
    for d, amp in ((q, LC / 2), (-q, LC / 2), (p, LC / 2 * np.exp(2j * np.pi * s)),
                   (-p, LC / 2 * np.exp(-2j * np.pi * s))):
        idx = np.arange(max(0, -d), min(dim, dim - d))
        vmat[idx + d, idx] += amp
    es, vs = [], []
    emax = (2 * np.pi * n0 / q) ** 2 * 0.45
    for t in (np.arange(nt) + 0.5) * np.pi / nt:
        kk = (2 * np.pi * ns + t) / q
        ev, u = np.linalg.eigh(np.diag(kk**2) + vmat)
        keep = ev < emax
        es.append(ev[keep])
        vs.append(np.abs(np.einsum("nb,n,nb->b", u.conj(), 2 * kk, u).real)[keep])
    nb = min(len(e) for e in es)
    return np.array([e[:nb] for e in es]).T, np.array([v[:nb] for v in vs]).T


def vel_of(e, es, vs):
    out = np.zeros_like(e)
    for eb, vbb in zip(es, vs, strict=True):
        o = np.argsort(eb)
        inside = (e >= eb.min()) & (e <= eb.max())
        out[inside] = np.interp(e[inside], eb[o], vbb[o])
    return out


def tree_product(mats):
    """mats[0] @ mats[1] @ ... (normalized), by pairwise reduction."""
    while len(mats) > 1:
        if len(mats) % 2:
            mats = np.concatenate([mats, np.eye(2, dtype=complex)[None]])
        mats = mats[0::2] @ mats[1::2]
        mats /= np.abs(mats).max(axis=(1, 2))[:, None, None]
    return mats[0]


def job_weyl(args):
    """mean|phi_eps|^2 and |mean phi_eps^2| over [0, W] for the Weyl solution at e + i eps of vc(., s)."""
    e, s, eps = args
    h, wlen = 0.05, 400.0
    tail = 6 * 2 * np.sqrt(e + 1) / eps  # the backward iteration converges like exp(-2 eps x / v), v <= 2 sqrt(E + 1)
    z = e + 1j * eps

    def vf(x):
        return vc(x, s)

    nw, nt = int(wlen / h), int(tail / h)
    prod = np.eye(2, dtype=complex)
    chunk = 200000
    for c0 in range(0, nt, chunk):  # T(wlen)^{-1} T(wlen + h)^{-1} ... in order, in chunks
        prod = prod @ tree_product(inv2(cells(wlen + np.arange(c0, min(nt, c0 + chunk)) * h, h, vf, z)))
        prod /= np.abs(prod).max()
    vec = prod @ np.array([1.0, 1j * np.sqrt(e)])  # backward from wlen + tail
    tw = inv2(cells(np.arange(nw) * h, h, vf, z))
    u = np.empty(nw + 1, complex)
    du = np.empty(nw + 1, complex)
    w = vec / abs(vec[0])
    u[nw], du[nw] = w
    for j in range(nw - 1, -1, -1):
        w = tw[j] @ w
        u[j], du[j] = w
    m0 = du[0] / u[0]
    phi = u / u[0] / np.sqrt(2 * m0.imag)
    xs = np.arange(nw + 1) * h
    return np.array([np.trapezoid(np.abs(phi) ** 2, xs) / wlen, abs(np.trapezoid(phi**2, xs)) / wlen])


def part_c(tab):
    es, vs = tab
    centers = (es.max(1) + es.min(1)) / 2
    widths = es.max(1) - es.min(1)
    targets = []
    for tgt in (1.0, 6.0, 9.0):
        good = widths > 0.02
        i = np.argmin(np.where(good, abs(centers - tgt), np.inf))
        targets.append(centers[i])
    jobs = [(e, s, eps) for e in targets for s in (0.0, 0.3) for eps in (2e-4, 1e-4)]
    res = pmap(job_weyl, jobs).reshape(len(targets), 2, 2, 2)
    for i, e in enumerate(targets):
        v = vel_of(np.array([e]), es, vs)[0]
        for js, s in enumerate((0.0, 0.3)):
            m1, m2 = res[i, js, 0, 0], res[i, js, 1, 0]
            mr = 2 * m2 - m1  # Richardson in eps
            nu = res[i, js, 1, 1]
            print(f"C quasi-periodic E = {e:.4f}, s = {s}: mean|phi|^2 = {mr:.4f} (eps -> 0; {m2:.4f} at eps = 1e-4), "
                  f"1/v from the approximant {1 / v:.4f}; |mean phi^2| = {nu:.4f}")
            assert abs(mr * v - 1) < 0.02 and nu < 0.05 * mr


def box_prediction(s, tab, lbox=300.0, dx=0.1, ecut=400.0):
    n = round(lbox / dx)
    x = (np.arange(n) - n // 2) * dx
    k = 2 * np.pi * np.fft.fftfreq(n, dx)
    col = np.real(np.fft.ifft(k**2))
    idx = (np.arange(n)[:, None] - np.arange(n)[None, :]) % n
    h = col[idx] + np.diag(vc(x, s))
    w, vec = eigh(h, subset_by_value=(-np.inf, ecut))
    f = gaussian(x, SIG, P0) * np.sqrt(dx)
    c = vec.T @ f
    assert 1 - np.sum(abs(c) ** 2) < 1e-7  # the cutoff loses nothing
    return np.sum(abs(c) ** 2 * vel_of(w, *tab) ** 2)


def job_d(s):
    tab = approximant_table(55, 89, s)

    def vf(x):
        return vc(x, s)

    pred = box_prediction(s, tab)
    vals = split_step(vf, TIMES)
    return np.array([pred, extrapolate(TIMES, vals), vals[-1]])


def part_d():
    phases = [0.0, 0.2, 0.45]
    res = pmap(job_d, phases)
    for s, (pred, ext, raw) in zip(phases, res, strict=True):
        print(f"D quasi-periodic phase s = {s}: direct <x^2>/t^2 = {raw:.5f} at t = 40, extrapolated {ext:.5f}; "
              f"predicted {pred:.5f}")
    err = np.max(np.abs(res[:, 1] / res[:, 0] - 1))
    spread = np.ptp(res[:, 0]) / np.mean(res[:, 0])
    print(f"   largest relative error {err:.1e}; spread of the predictions over the phases {spread:.1e}")
    assert err < 0.01 and spread > 3 * err
    print("   pathwise velocity (quasi-periodic) ok")


def part_e(tab):
    es, vs = tab
    flat = np.sort(es.ravel())
    q = 89
    kids = (np.searchsorted(flat, es.ravel()) + 0.5) / flat.size * es.shape[0] / q  # Floquet IDS per unit length
    r1 = np.max(vs.ravel() / (2 * np.pi * kids))
    r2 = np.max(vs.ravel() / (2 * np.sqrt(es.ravel() + 2 * LC)))
    print(f"E bounds on the approximant 55/89: max v/(2 pi k) = {r1:.6f}, max v/(2 sqrt(E + ||V||)) = {r2:.6f}")
    assert r1 < 1 and r2 < 1


def main():
    part_a()
    part_b()
    tab = approximant_table(55, 89, 0.0)
    part_c(tab)
    part_d()
    part_e(tab)
    print("ALL PASS")


if __name__ == "__main__":
    main()

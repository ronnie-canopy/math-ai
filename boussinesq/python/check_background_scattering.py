"""Part IV, Section 6: H = D^3 - c D + V, D = -i d/dx, c = 3 kappa^2 > 0, V = 2 q D + (D q) + p of compact support.

Energies |lambda| < 2 kappa^3: lambda = -2 kappa^3 cos 3 theta, roots 2 kappa cos(theta -+ pi/3), -2 kappa cos theta.
Beyond: theta = i w (lambda < 0) or theta = pi/3 + i w (lambda > 0).
1. Lower threshold: flux unitarity, slow block, U = O(theta), logarithmic derivative of the fast transmission. The upper
   threshold is in check_two_edges.py and check_threshold_channels.py.
2. The identity sum_j S_aj conj S_bj/|v_j| = delta_ab/|v_a|, by which products of outgoing terms sum to the free kernel,
at five angles.
3. Local decay: t^(3/2) K_t without a threshold resonance; with a resonance (three coefficients adjusted by Newton's
   method) K_t against Phi(x) conj Phi(y) (it)^(-1/2) / (sqrt(3 pi kappa) (1 + |rho|^2)). One pair x, y. The theorem is
   in Scattering I.
4. Wave operators: one component, the part that converts k into sigma(k), k^2 + k sigma + sigma^2 = c, on packets:
growth N^|1/p-1/2|.
5. |t|^(1/3) times the largest mixed term in(x) conj out(y), on finite grids of x, y and at three times."""
import numpy as np
from scipy.integrate import solve_ivp

KAPPA = 1.0
C = 3 * KAPPA ** 2
A = 1.0
RNG = np.random.default_rng(359)


def bump(x, m, w):
    s = (x - m) / w
    if abs(s) >= 1:
        return 0.0, 0.0
    f = np.exp(1 - 1 / (1 - s * s))
    return f, -2 * s / (1 - s * s) ** 2 * f / w


def coefficients(x, par):
    """q, q', p from the amplitudes par = (q, p1, p2)."""
    b, db = bump(x, 0.1, 0.8)
    return par[0] * b, par[0] * db, par[1] * bump(x, -0.35, 0.6)[0] + par[2] * bump(x, 0.4, 0.55)[0]


def transfer(lam, par, xs=None):
    """Transfer of (u, Du, D^2 u) from -A to A; with xs also the first rows at the points xs."""
    def rhs(x, y):
        q, dq, p = coefficients(x, par)
        m = np.array([[0, 1, 0], [0, 0, 1], [lam - p + 1j * dq, C - 2 * q, 0]], complex)
        return (1j * m @ y.reshape(3, 3)).reshape(-1)
    s = solve_ivp(rhs, (-A, A), np.eye(3, dtype=complex).reshape(-1), method="DOP853", rtol=1e-11, atol=1e-12,
                  t_eval=xs)
    y = s.y.reshape(3, 3, -1)
    return y[:, :, -1] if xs is None else y


def roots(theta):
    return np.array([2 * KAPPA * np.cos(theta - np.pi / 3), 2 * KAPPA * np.cos(theta + np.pi / 3),
                     -2 * KAPPA * np.cos(theta)])


def jet(k):
    return np.array([1, k, k * k], complex)


def waves(theta, par, xs=None):
    """Scattering solutions. Channels: 0 = k_+ (right), 1 = k_- (left), 2 = fast k_0 (right) near theta = 0.

    Returns roots, S (rows: outgoing 0 right, 1 left, 2 right; columns: incident channel), and the values on xs."""
    k = roots(theta)
    lam = -2 * KAPPA ** 3 * np.cos(3 * theta)
    y = transfer(lam, par, xs)
    t = y if xs is None else y[:, :, -1]
    left = [jet(q) * np.exp(-1j * q * A) for q in k]
    right = [jet(q) * np.exp(1j * q * A) for q in k]
    # unknown: out left (1), out right (0, 2)
    m = np.column_stack([-right[0], t @ left[1], -right[2]])
    rhs = np.column_stack([-t @ left[0], right[1], -t @ left[2]])
    s = np.linalg.solve(m, rhs)
    if xs is None:
        return k, s, None
    inc = np.zeros((3, 3), complex)                        # jets at -A
    inc[:, 0] = left[0] + s[1, 0] * left[1]
    inc[:, 1] = s[1, 1] * left[1]
    inc[:, 2] = left[2] + s[1, 2] * left[1]
    return k, s, np.einsum("jx,jc->xc", y[0], inc)


def speeds(k):
    return 3 * k ** 2 - C


def check_thresholds(par):
    # upper threshold: V -> -V(-x) maps it to the lower one, see the text; here only the lower threshold
    for th in (1e-2, 1e-3):
        k, s, _ = waves(th, par)
        v = np.sqrt(np.abs(speeds(k)))
        u = s * v[:, None] / v[None, :]
        assert abs(u.conj().T @ u - np.eye(3)).max() < 1e-6
    slow = np.array([[s[1, 0], s[1, 1]], [s[0, 0], s[0, 1]]])
    _, s2, _ = waves(-th, par)
    r, t = (s[1, 2] + s2[1, 2]) / 2, (s[0, 2] + s2[0, 2]) / 2
    der = (s[2, 2] - s2[2, 2]) / (2 * th) / ((s[2, 2] + s2[2, 2]) / 2)
    pred = -(abs(r) ** 2 + abs(t) ** 2) / (3 * KAPPA) * np.sqrt(3) * KAPPA      # eps = sqrt 3 kappa theta
    print(f"1. slow block + 1: {abs(slow + np.eye(2)).max():.1e}, U/theta: {abs(s[2, 0]) / th:.3f} {abs(s[2, 1]) / th:.3f}, "
          f"log derivative {der:.5f}, predicted {pred:.5f}")
    assert abs(slow + np.eye(2)).max() < 0.02 and abs(der - pred) < 1e-3
    worst = 0
    for th in (0.1, 0.3, 0.5, 0.7, 0.95):
        k, s, _ = waves(th, par)
        v = np.abs(speeds(k))
        m = np.einsum("aj,bj,j->ab", s, s.conj(), 1 / v)
        worst = max(worst, abs(m - np.diag(1 / v)).max())
    print(f"2. sum of S_aj conj S_bj/|v_j| - delta_ab/|v_a|, five angles: {worst:.1e}")
    assert worst < 1e-8


def closed_wave(w, par, upper, xs):
    """Bounded solution for |lambda| > 2 kappa^3 on xs, and the fast root."""
    theta = 1j * w + (np.pi / 3 if upper else 0)
    r = roots(theta)
    lam = (-2 * KAPPA ** 3 * np.cos(3 * theta)).real
    fast = np.argmin(abs(r.imag))
    kf = r[fast].real
    others = [q for i, q in enumerate(r) if i != fast]
    dec = next(q for q in others if q.imag > 0)
    gro = next(q for q in others if q.imag < 0)
    y = transfer(lam, par, xs)
    t = y[:, :, -1]
    left, right = (lambda q: jet(q) * np.exp(-1j * q * A)), (lambda q: jet(q) * np.exp(1j * q * A))
    b, s, _ = np.linalg.solve(np.column_stack([t @ left(gro), -right(kf), -right(dec)]), -t @ left(kf))
    return kf, s, np.einsum("jx,j->x", y[0], left(kf) + b * left(gro))


def cheb(n, a, b):
    return (a + b) / 2 + (b - a) / 2 * np.cos(np.pi * (np.arange(n) + 0.5) / n)


def interp(nodes, values, x):
    """Barycentric interpolation at Chebyshev points of the first kind."""
    n = len(nodes)
    w = (-1.0) ** np.arange(n) * np.sin(np.pi * (np.arange(n) + 0.5) / n)
    m = w / (x[:, None] - nodes[None, :])
    return (m @ values) / m.sum(1)


def kernel(par, ts, xs, window=0.5):
    """K_t(xs[0], xs[1]) with a smooth cutoff at |lambda| = 2 kappa^3 cosh(3 window),
    below the narrow resonance of the second example."""
    pts = np.array(sorted({-A, *xs, A}))
    i, j = [int(np.argmin(abs(pts - x))) for x in xs]
    th = cheb(48, 0, np.pi / 3)
    dens = []
    for a in th:
        _, _, val = waves(a, par, pts)
        dk = 2 * KAPPA * np.abs(np.sin([a - np.pi / 3, a + np.pi / 3, a]))
        dens.append((val[i] * val[j].conj() * dk).sum() / (2 * np.pi))
    out = np.zeros(len(ts), complex)
    g, wt = np.polynomial.legendre.leggauss(2500)
    x = np.pi / 6 * (g + 1)
    d = interp(th, np.array(dens), x)
    out += (np.exp(2j * KAPPA ** 3 * ts[:, None] * np.cos(3 * x)) * d * wt * np.pi / 6).sum(1)
    ww = cheb(40, 0, window)
    for upper in (False, True):
        dens = []
        for a in ww:
            _, _, val = closed_wave(a, par, upper, pts)
            dens.append(val[i] * val[j].conj() * 2 * KAPPA * np.sinh(a) / (2 * np.pi))
        x = window / 2 * (g + 1)
        s = x / window
        with np.errstate(over="ignore", divide="ignore"):
            cut = 1 / (1 + np.exp(np.clip(1 / (1 - s) - 1 / np.maximum(s, 1e-300) * 1.0, -700, 700)))
        d = interp(ww, np.array(dens), x) * cut
        sign = 1 if upper else -1
        out += (np.exp(-2j * sign * KAPPA ** 3 * ts[:, None] * np.cosh(3 * x)) * d * wt * window / 2).sum(1)
    return out


def threshold_defect(par):
    v = transfer(-2 * KAPPA ** 3, par) @ jet(KAPPA)
    return v


def resonant_parameters(start):
    """Adjust three real parameters until the slow bounded wave at the lower threshold stays slow."""
    par = np.array(start, float)
    # coordinates of v on (p(kappa), p'(kappa), p(-2 kappa))
    frame = np.linalg.inv(np.column_stack([jet(KAPPA), [0, 1, 2 * KAPPA], jet(-2 * KAPPA)]).astype(complex))

    def f(p):
        a = frame @ threshold_defect(p)
        return np.array([a[1].real, a[1].imag, a[2].real, a[2].imag])
    for _ in range(40):
        r = f(par)
        if abs(r).max() < 1e-11:
            break
        jac = np.column_stack([(f(par + 1e-5 * e) - f(par - 1e-5 * e)) / 2e-5 for e in np.eye(3)])
        step = np.linalg.lstsq(jac, -r, rcond=None)[0]
        par = par + step * min(1, 1.5 / np.abs(step).max())
    a = frame @ threshold_defect(par)
    return par, a[0], np.abs(r).max()


def check_decay(par, res, tau):
    ts = np.array([20.0, 40, 80, 160])
    xs = (-0.3, 0.45)
    k = np.abs(kernel(par, ts, xs)) * ts ** 1.5
    print("3. no resonance: t^(3/2) |K_t|:", *(f"{v:.4f}" for v in k))
    assert k.max() < 5 * k[0]
    pts = np.array([-A, *xs, A])
    phi = transfer(-2 * KAPPA ** 3, res, pts)[0].T @ jet(KAPPA) * np.exp(-1j * KAPPA * A)
    rho2 = abs(tau) ** 2
    lead = np.exp(2j * KAPPA ** 3 * ts) * phi[1] * phi[2].conj() / (np.sqrt(3 * np.pi * KAPPA)
                                                                    * (1 + rho2)) * (1j * ts) ** -0.5
    k = kernel(res, ts, xs)
    err = np.abs(k - lead) * ts ** 1.5
    print(f"   resonance with |rho| = {abs(tau):.4f}: |K_t| sqrt t:", *(f"{v:.4f}" for v in np.abs(k) * np.sqrt(ts)),
          " leading term:", f"{abs(lead[0]) * np.sqrt(ts[0]):.4f}", " t^(3/2) |difference|:",
          *(f"{v:.3f}" for v in err))
    assert err.max() < 5 * err[0] and err[-1] / ts[-1] ** 1.5 < 0.05 * abs(lead[-1])


def check_lp(par):
    """The converted part K f(x) = int R(k) hat f(k) e^{i sigma(k) x} dk/2 pi, x < -A, from k_+ to k_-."""
    th = np.linspace(0.25, 0.75, 4001)
    nodes = cheb(24, 0.25, 0.75)
    r = interp(nodes, np.array([waves(a, par)[1][1, 0] for a in nodes]), th + 1e-13)
    k, sig = 2 * KAPPA * np.cos(th - np.pi / 3), 2 * KAPPA * np.cos(th + np.pi / 3)
    assert abs(k ** 2 + k * sig + sig ** 2 - C).max() < 1e-12
    dk = np.abs(np.gradient(k, th)) * (th[1] - th[0])
    chi = np.sin(np.pi * (th - 0.25) / 0.5) ** 4

    def norm(v, dx, p):
        return np.abs(v).max() if p == np.inf else ((np.abs(v) ** p).sum() * dx) ** (1 / p)
    dx = 0.5

    def field(pts, freq, amp, shift):
        """sum amp exp(i(pts freq + shift))"""
        return np.concatenate([np.exp(1j * np.outer(b, freq)) @ (amp * np.exp(1j * shift))
                               for b in np.array_split(pts, 1 + len(pts) // 500)])
    rows = []
    packet = norm(field(np.arange(-300, 300, dx), k, chi * dk, 0), dx, 1)
    focus = field(np.arange(-300, 300, dx), sig, r * chi * dk, 0)
    for n in (320.0, 640, 1280):
        # p < 2: a packet at y = n; its image lives where x sigma'(k) = n
        g = field(-np.arange(1, 1.5 * n, dx), sig, r * chi * dk, -n * k)
        one = norm(g, dx, 1) / packet
        # p > 2: data whose image focuses at x = -n
        f = field(np.arange(0, 6 * n, dx), k, chi * dk, n * sig)
        rows.append((one, norm(focus, dx, 4) / norm(f, dx, 4), norm(focus, dx, 2) / norm(f, dx, 2)))
    rows = np.array(rows)
    slope = np.log2(rows[1:] / rows[:-1])
    print("4. conversion, exponents of N for p = 1 (1/2), p = 4 (1/4), p = 2 (0):", np.round(slope[-1], 3))
    assert abs(slope[-1] - [0.5, 0.25, 0]).max() < 0.05


def check_dispersion(par):
    """Mixed terms in(x) conj out(y) of the three-channel energies, far from the support."""
    nodes = cheb(40, 0, np.pi / 3)
    s = np.array([waves(a, par)[1] for a in nodes])
    g, wt = np.polynomial.legendre.leggauss(4000)
    th, wt = np.pi / 6 * (g + 1), wt * np.pi / 6
    s = np.stack([[interp(nodes, s[:, a, j], th) for j in range(3)] for a in range(3)])
    k = roots(th)
    dk = 2 * KAPPA * np.abs(np.sin([th - np.pi / 3, th + np.pi / 3, th]))
    side_in, side_out = (-1, 1, -1), (1, -1, 1)
    best = {}
    for t in (10.0, 40, 160):
        phase = np.exp(2j * KAPPA ** 3 * t * np.cos(3 * th))
        top = 0
        for j in range(3):
            for a in range(3):
                amp = s[a, j].conj() * dk[j] * wt * phase / (2 * np.pi)
                x = side_in[j] * np.linspace(A, 12 * t, 60)
                y = side_out[a] * np.linspace(A, 12 * t, 60)
                val = np.einsum("xq,yq->xy", np.exp(1j * np.outer(x, k[j])) * amp, np.exp(-1j * np.outer(y, k[a])))
                top = max(top, np.abs(val).max())
        best[t] = top * t ** (1 / 3)
    print("5. t^(1/3) sup |mixed terms|:", *(f"{v:.3f}" for v in best.values()))
    assert best[160] < 1.3 * best[10]


def main():
    par = np.array([0.7, 1.5, -1.1])
    check_thresholds(par)
    res, tau, defect = resonant_parameters((-3.28, 9.62, 3.82))
    print(f"   resonant parameters {np.round(res, 6)}, defect {defect:.0e}, rho e^(2 i kappa A) = {tau:.4f}")
    assert defect < 1e-8 and np.abs(res).max() > 0.5
    check_decay(par, res, tau)
    check_lp(par)
    check_dispersion(par)
    print("PASS")


if __name__ == "__main__":
    main()

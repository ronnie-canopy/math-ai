"""Second-order test for issue 322 (notes/oblique-second-order.md).

Free background, first-order perturbations q = Q, p = -Q'/(2 sqrt 3) with Q flat at the split, alpha = exp(-2 pi i/3).
1. Integrates the Riccati equation of V.5.3 to second order at the real-energy edge arg z = -pi/6 and compares with
   v1 = L[Q_l]((1 - gamma) z)/(3 z) and with the flux identity 2 Re(kappa u2) = 3 |v1|^2, kappa = 3 exp(i pi/3).
2. Checks the first-order row l = alpha L[Q_r]((alpha - gamma) z)/(3 z) by quadrature.
3. Builds N = eta T from the mixed boundary value problem and checks Re[eta (conj N + Q_r)] = 0 on the edge, the reality
   of N on its axis and its decay on every ray up to the imaginary axis.
4. Control: for N = eta/2, one member of the pair unperturbed, the same expression does not vanish.
"""

import numpy as np
from scipy.integrate import quad, solve_ivp

AL = np.exp(-2j * np.pi / 3)
GA = AL.conjugate()
C = -1 / (2 * np.sqrt(3))
E_ETA, E_R = 1.0, 2.0
ok = True


def report(name, value, bound, above=False):
    global ok
    good = bool(np.isfinite(value)) and (value > bound if above else value < bound)
    ok &= good
    print(f"{'PASS' if good else 'FAIL'}  {name}: {value:.3e} ({'>' if above else '<'} {bound:g})")


def levy(y, c):
    """Density with Laplace transform exp(-c sqrt(s)), and its derivative."""
    if y <= 1e-4:
        return 0.0, 0.0
    f = c / (2 * np.sqrt(np.pi)) * y**-1.5 * np.exp(-c * c / (4 * y))
    return f, f * (-1.5 / y + c * c / (4 * y * y))


def second_order(z, profile, depth=60.0):
    """First- and second-order cone coordinates (alpha, gamma) at the split, by integration from x = -depth."""
    lab = np.array([1, AL, GA])

    def rhs(x, w):
        t1, t2 = w[:2], w[2:]
        f, df = profile(-x)
        q, dq = f, -df
        rho = -1j * C * dq - dq / 2 - lab * z * q
        r = np.outer(lab, rho) / (3 * z * z)
        lin = (lab[1:] - 1) * z
        d1 = lin * t1 + r[1:, 0]
        d2 = lin * t2 + r[1:, 1:] @ t1 - t1 * r[0, 0]
        return np.concatenate([d1, d2])

    s = solve_ivp(rhs, (-depth, 0), np.zeros(4, complex), method="DOP853", rtol=1e-11, atol=1e-15, max_step=0.05)
    assert s.success and s.t[-1] == 0 and np.isfinite(s.y[:, -1]).all()
    return s.y[:2, -1], s.y[2:, -1]


def eta(s):
    return np.exp(-E_ETA * np.sqrt(s + 0j))


def right(rho):
    """Transform of Q_r continued to (alpha - gamma) z on the edge, argument -2 pi/3."""
    return np.exp(-E_R * np.sqrt(rho) * np.exp(-1j * np.pi / 3))


kappa = 3 * np.exp(1j * np.pi / 3)
e1 = e2 = e3 = 0.0
for R in (1.0, 2.0, 4.0):
    z = R * np.exp(-1j * np.pi / 6)
    t1, t2 = second_order(z, lambda y: levy(y, 1.0))
    v = eta((1 - GA) * z) / (3 * z)
    e1 = np.maximum(e1, abs(t1[1] / v - 1))
    e2 = np.maximum(e2, abs(t1[0]) / abs(v))
    e3 = np.maximum(e3, abs(2 * (kappa * t2[0]).real / (3 * abs(v) ** 2) - 1))
report("first order, gamma coordinate against the Laplace transform", e1, 1e-6)
report("first order, alpha coordinate vanishes", e2, 1e-6)
report("flux identity at second order", e3, 1e-5)

z = 3 * np.exp(0.4j)
sig = (AL - GA) * z


def row_forcing(y):
    q, dq = levy(y, E_R)
    return np.exp(-sig * y) * AL / (3 * z * z) * (-1j * C * dq - dq / 2 - GA * z * q)


num = sum(quad(lambda y, g=g: g(row_forcing(y)), 0, 40, limit=400, epsabs=1e-13)[0] * u
          for g, u in ((np.real, 1), (np.imag, 1j)))
report("row from the right layer", abs(num / (AL / (3 * z) * np.exp(-E_R * np.sqrt(sig))) - 1), 1e-6)

# T = N/eta: real on arg 0, Re T = h on arg -pi/3 for rho >= 1 (cut off smoothly below).
L, n = 60.0, 2**14
tt = (np.arange(n) - n // 2) * (2 * L / n)
rho = np.exp(np.clip(tt, -60, 24))
cut = np.where(tt <= -1, 0.0,
               np.where(tt >= 0, 1.0, 0.5 + 0.5 * np.tanh(np.tan(np.pi * (np.clip(tt, -0.999999, -1e-6) + 0.5)))))
# right / conj(eta), no overflow
ratio = np.exp(np.sqrt(rho) * (E_ETA * np.exp(1j * np.pi / 6) - E_R * np.exp(-1j * np.pi / 3)))
h = -ratio.real * cut
hh = np.fft.fft(np.fft.ifftshift(h)) / n
k = np.fft.fftfreq(n, d=2 * L / n) * 2 * np.pi


def T(t, th):
    """Value at log-radius t and argument th, -pi/3 <= th <= 0."""
    return np.sum(hh * np.exp(1j * k * t)
                  * np.exp(np.clip(-k * th - np.logaddexp(k * np.pi / 3, -k * np.pi / 3) + np.log(2), -700, 50)))


res = im = 0.0
ctrl = 0.0
for t in np.linspace(0.5, 4, 15):
    r = np.exp(t)
    s = r * np.exp(-1j * np.pi / 3)
    N = eta(s) * T(t, -np.pi / 3)
    size = abs(eta(s)) * (abs(N) + abs(right(r)))
    res = np.maximum(res, abs((eta(s) * (np.conj(N) + right(r))).real) / size)
    im = np.maximum(im, abs(T(t, 0.0).imag) / abs(T(t, 0.0)))
    ctrl = np.maximum(ctrl, abs((eta(s) * (np.conj(eta(s) / 2) + right(r))).real)
                      / (abs(eta(s)) * (abs(eta(s)) / 2 + abs(right(r)))))
report("equation for N on the edge", res, 1e-6)
report("N real on its axis", im, 1e-8)
report("control N = eta/2 does not solve it", ctrl, 0.3, above=True)


def N_any(r, th):
    """N at argument th in [-pi/2, 0], below -pi/3 by the reflection identity."""
    s = r * np.exp(1j * th)
    if th >= -np.pi / 3 - 1e-12:
        return eta(s) * T(np.log(r), th)

    def rgt(angle, c):
        return np.exp(np.sqrt(r) * (c - E_R * np.exp(1j * (angle - np.pi / 3) / 2)))

    mir = -2 * np.pi / 3 - th
    return eta(s) * (-np.conj(T(np.log(r), mir)) - rgt(th, E_ETA * np.exp(-1j * mir / 2))
                     - np.conj(rgt(mir, 0.0)) * np.exp(E_ETA * np.sqrt(s)))


jump = np.max([abs(N_any(r, -np.pi / 3 - 1e-9) / N_any(r, -np.pi / 3) - 1) for r in (2.0, 10.0, 30.0)])
report("continuation of N is continuous at the edge", jump, 1e-5)
rates = [-np.log(abs(N_any(r, th))) / np.sqrt(r) for th in np.linspace(-np.pi / 2, 0, 7) for r in (100.0, 300.0)]
predicted = E_R * np.cos(5 * np.pi / 12) + E_ETA * (np.cos(np.pi / 4) - np.cos(np.pi / 12))
report("N decays on every ray to -pi/2", np.min(rates), 0.0, above=True)
report("its least rate against the predicted 0.2588", abs(np.min(rates) / predicted - 1), 1e-3)
print("ALL PASS" if ok else "SOME FAILED")
raise SystemExit(0 if ok else 1)

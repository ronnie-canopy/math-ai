"""Theorem V.5.5 (thm:weylfibres): independent test (Claude, 2026-12-19), including the iteration of (i) and of (ii).

Background q1 = 0.3 + 0.8 cos(1.3x), p = 0.5 sin(0.7x) - 0.2 cos(2.1x) on (-inf, 0]. Seeds integrated backward from 0 with
tau as an extra state (dense output); the transformed coefficients are built from the seed jets; Weyl functions from
forward integration on [-L, 0] (the left Weyl solution is forward dominant). Compares with (i), (ii) and the iteration
(i) twice, (ii) twice at distinct alpha.
"""
import numpy as np
from scipy.integrate import solve_ivp

L = 18.0


def base(x):
    return 0.3 + 0.8 * np.cos(1.3 * x), -0.8 * 1.3 * np.sin(1.3 * x), 0.5 * np.sin(0.7 * x) - 0.2 * np.cos(2.1 * x)


def jetmat(coef, lam, x):
    q1, q1x, p = coef(x)
    return np.array([[0, 1, 0], [0, 0, 1], [-0.5 * q1x - 1j * (lam + p), -q1, 0]], complex)


def seed(coef, lam0, jet0, t):
    def rhs(x, s):
        f = s[:3]
        return np.concatenate([jetmat(coef, lam0, x) @ f, [-abs(f[0]) ** 2]])
    sol = solve_ivp(rhs, (0.0, -L - 1), np.concatenate([np.array(jet0, complex), [t]]),
                    method="DOP853", rtol=1e-12, atol=1e-14, dense_output=True)
    assert sol.success
    return sol.sol


def transform(coef, dense):
    def new(x):
        s = dense(x)
        f, fx, fxx, tau = s[0], s[1], s[2], s[3].real
        q1, q1x, p = coef(x)
        t1 = -abs(f) ** 2
        t2 = -2 * (fx * np.conj(f)).real
        t3 = -2 * ((fxx * np.conj(f)).real + abs(fx) ** 2)
        l2 = t2 / tau - (t1 / tau) ** 2
        l3 = t3 / tau - 3 * t2 * t1 / tau**2 + 2 * t1**3 / tau**3
        im1 = (fx * np.conj(f)).imag
        im2 = (fxx * np.conj(f)).imag
        return q1 + 3 * l2, q1x + 3 * l3, p - 3 * (im2 / tau - im1 * t1 / tau**2)
    return new


def weyl(coef, lam):
    sol = solve_ivp(lambda x, w: jetmat(coef, lam, x) @ w, (-L, 0.0), np.array([1, 0.3, 0.1], complex),
                    method="DOP853", rtol=1e-12, atol=1e-30)
    u = sol.y[:, -1]
    return u[1] / u[0], u[2] / u[0]


def main():
    lams = [1.0 + 2.0j, -0.7 + 1.1j, 0.3 + 3.0j]
    m0 = {lam: weyl(base, lam) for lam in lams}
    worst = 0.0
    # (i) at alpha = 0.4, t = 0.7
    a, t = 0.4, 0.7
    c1 = transform(base, seed(base, a, (0, 0, 1), t))
    for lam in lams:
        m1, m2 = weyl(c1, lam)
        e = max(abs(m1 - m0[lam][0]), abs(m2 - (m0[lam][1] + 1j / (t * (lam - a)))))
        worst = max(worst, e)
    print(f"(i): max error {worst:.1e}")
    # (ii) at alpha = -0.3, t = 0.9, h = 0.6 - 0.4i; also at the seed energy
    a2, t2, h = -0.3, 0.9, 0.6 - 0.4j
    nu = 1 / (2 * t2)
    lam0 = a2 + 1j * nu
    c2 = transform(base, seed(base, lam0, (0, 1, h), t2))
    w2 = 0.0
    for lam in [*lams, lam0]:
        mb = m0.get(lam) or weyl(base, lam)
        m1, m2 = weyl(c2, lam)
        pred1 = np.conj(h) + (lam - a2 - 1j * nu) / (lam - a2 + 1j * nu) * (mb[0] - np.conj(h))
        w2 = max(w2, abs(m1 - pred1), abs((m2 - h * m1) - (mb[1] - h * mb[0])))
    print(f"(ii), h = {h}: max error {w2:.1e} (includes lambda = lambda_0, where m1 = conj h)")
    # iteration of (i): second seed for the transformed operator, alpha_2 = -1.1, t_2 = 0.5
    a3, t3 = -1.1, 0.5
    c11 = transform(c1, seed(c1, a3, (0, 0, 1), t3))
    w3 = 0.0
    for lam in lams:
        m1, m2 = weyl(c11, lam)
        pred2 = m0[lam][1] + 1j / (t * (lam - a)) + 1j / (t3 * (lam - a3))
        w3 = max(w3, abs(m1 - m0[lam][0]), abs(m2 - pred2))
    print(f"(i) twice: max error {w3:.1e}")
    # iteration of (ii) with the same h: alpha = 0.8, t = 0.6
    a4, t4 = 0.8, 0.6
    nu4 = 1 / (2 * t4)
    c22 = transform(c2, seed(c2, a4 + 1j * nu4, (0, 1, h), t4))
    w4 = 0.0
    for lam in lams:
        m1, m2 = weyl(c22, lam)
        R = ((lam - a2 - 1j * nu) / (lam - a2 + 1j * nu)) * ((lam - a4 - 1j * nu4) / (lam - a4 + 1j * nu4))
        pred1 = np.conj(h) + R * (m0[lam][0] - np.conj(h))
        w4 = max(w4, abs(m1 - pred1), abs((m2 - h * m1) - (m0[lam][1] - h * m0[lam][0])))
    print(f"(ii) twice: max error {w4:.1e}")
    # the coefficients stay bounded and real: sample sup norms
    xs = np.linspace(-L, 0, 2001)
    for name, c in [("(i)", c1), ("(ii)", c2), ("(i)x2", c11), ("(ii)x2", c22)]:
        vals = np.array([c(x) for x in xs])
        assert np.max(np.abs(vals.imag)) < 1e-9
        print(f"{name}: sup abs q1 {np.max(np.abs(vals[:, 0])):.3f}, sup abs p {np.max(np.abs(vals[:, 2])):.3f}")
    assert max(worst, w2, w3, w4) < 1e-6
    print("ALL PASS")


if __name__ == "__main__":
    main()

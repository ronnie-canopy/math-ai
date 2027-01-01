"""Exact frontier of the scalar semigroup of IX.6.3 (notes/phase-frontier.md): extremal potentials c/(1+kx)^3.

A. Exact: the Euler-Lagrange equations make h = Lambda e^{-beta}/t linear in x and r h^3 constant. The momentum
   matrix M with M_13 = 0 satisfies M' = [A, M] for r = c/h^3, h quadratic.
B. The transfer matrices of c/(1+kx)^3 in closed form: agreement with the ODE and with the cost integral.
C. Small phase: the minimum of B(A-1) + mu log B over the family tends to the constants K_mu of notes/simon-phase.md.
D. Finite phase: no trial phase (discretized minimization) falls below the family; the best comes within 6e-3.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize, minimize_scalar


def exact():
    t, F, L, P, b, th = sp.symbols("t F Lambda Pi beta theta", positive=True)
    dth = 2 * P / (t * L)
    rhs = {th: dth, b: -sp.Rational(3, 4) * t * dth**2, L: sp.exp(-b) * sp.cos(3 * th), P: sp.exp(-b) * sp.sin(3 * th)}

    def dt(e):
        return sp.diff(e, t) + sum(sp.diff(e, v) * w for v, w in rhs.items())

    def dx(e):                                  # dx = -2 F e^{-beta} t^{-2} dt, F = f_*
        return -dt(e) * t**2 * sp.exp(b) / (2 * F)

    h = L * sp.exp(-b) / t
    assert sp.simplify(dt(dx(h))) == 0
    z = sp.exp(b) * t / F * (1 - sp.I * t * dth / 2)    # C'/C = b + i y
    c2 = dx(z) + z**2
    c3 = sp.expand(dx(c2) + c2 * z)
    assert sp.simplify(sp.re(c3.subs({v: sp.Symbol(v.name, positive=True) for v in (t, F, L, P, b, th)}))) == 0
    r = sp.simplify(c3 / sp.I)
    assert sp.simplify(dt(r * h**3)) == 0
    x, c, q0, q1, q2 = sp.symbols("x c q0 q1 q2", real=True)
    q = q0 + q1 * x + q2 * x**2
    r = c / q**3
    A = sp.Matrix([[0, 1, 0], [0, 0, 1], [sp.I * r, 0, 0]])
    d, e = q.diff(x), q.diff(x, 2)
    M = sp.Matrix([[-d, q, 0], [-e, 0, q], [sp.I * r * q, -e, d]])
    assert sp.simplify(M.diff(x) - A * M + M * A) == sp.zeros(3)


def transfer(c, k):
    """u''' = i c u/(1+kx)^3 on [0,1]: powers of 1+kx, exponentials for k = 0."""
    if abs(k) < 1e-6:
        z = np.roots([1, 0, 0, -1j * c])
        V = np.vander(z, 3, increasing=True).T
        return V @ np.diag(np.exp(z)) @ np.linalg.inv(V)
    z = np.roots([1, -3, 2, -1j * c / k**3])

    def jet(R):
        return np.array([R**z, k * z * R**(z - 1), k * k * z * (z - 1) * R**(z - 2)])
    return jet(1. + k) @ np.linalg.inv(jet(1. + 0j))


def data(c, k):
    T = transfer(c, k)
    C = T[0, 2]
    f = np.sqrt(abs(C) / 2)
    return np.angle(C), f * (T[0, 1] / C).real, f * (T[1, 2] / C).real


def family(alpha, k):
    """(A, B) at phase alpha: first c > 0 on the branch from c = 0."""
    hi = 60 * alpha * (1 + k)**1.5
    while data(hi, k)[0] < alpha:
        hi *= 1.3
    c = brentq(lambda c: data(c, k)[0] - alpha, 0, hi, xtol=1e-13)
    return c, *data(c, k)[1:]


def best(alpha, mu):
    def g(k):
        _, A, B = family(alpha, k)
        return B * (A - 1) + mu * np.log(B)
    r = minimize_scalar(lambda y: g(np.exp(y) - 1), bounds=(-2.5, 4), method="bounded", options={"xatol": 1e-9})
    return r.fun, np.exp(r.x) - 1


def formulas():
    for c, k in ((9., -.4), (25., 1.5), (14., 0.)):
        def rhs(x, y, c=c, k=k):
            T, J = y[:9].reshape(3, 3), y[9]
            r = c / (1 + k * x)**3
            D = np.vstack([T[1], T[2], 1j * r * T[0]])
            if x < 1e-3:
                return np.r_[D.reshape(-1), 0 * J]
            C, dC = T[0, 2], T[1, 2]
            f, b = np.sqrt(abs(C) / 2), (dC / C).real
            # e^{-s}(1 - e^{-beta} cos 3 theta) ds without the factor f_*
            g = (1 - (C**3).real / abs(C)**3 / (f * b)) / f * b / 2
            return np.r_[D.reshape(-1), g]
        s = solve_ivp(rhs, (0, 1), np.r_[np.eye(3).reshape(-1), 0].astype(complex), method="DOP853", rtol=1e-11,
                      atol=1e-13)
        T = s.y[:9, -1].reshape(3, 3)
        assert np.abs(T - transfer(c, k)).max() < 1e-8 * np.abs(T).max()
        _, A, _ = data(c, k)
        J = s.y[9, -1].real * np.sqrt(abs(T[0, 2]) / 2)
        assert abs(A - 1 - J) < 1e-5


def direct(alpha, mu, n=300, span=5.0):
    s = np.linspace(-span, 0, n + 1)
    step = s[1] - s[0]
    gx, gw = np.polynomial.legendre.leggauss(4)
    gx, gw = (gx + 1) / 2, gw / 2
    kn, mid = np.linspace(-span, 0, 12), (s[1:] + s[:-1]) / 2

    def cost(p):
        v = np.exp(np.interp(mid, kn, p))
        v *= alpha / v.sum()
        th, be = np.r_[0, np.cumsum(v)], np.r_[0, np.cumsum(.75 * v * v / step)]
        J = 0.
        for x, w in zip(gx, gw, strict=True):
            t, b = th[:-1] + x * v, be[:-1] + x * (be[1:] - be[:-1])
            J += w * step * np.sum(np.exp(-s[:-1] - x * step) * (1 - np.exp(-b) * np.cos(3 * t)))
        return mu * be[-1] + np.exp(be[-1]) * J
    return minimize(cost, 3 * kn, method="BFGS", options={"maxiter": 200}).fun


if __name__ == "__main__":
    exact()
    print("A. h linear, r h^3 constant, M' = [A, M]: exact")
    formulas()
    print("B. closed form agrees with the ODE and the cost integral")
    for mu, K in ((.25, 1.16471936), (1., 2.25), (4., 4.65887744)):
        v = [best(a, mu)[0] / a**2 for a in (.04, .02)]
        print(f"C. mu = {mu}: {(4 * v[1] - v[0]) / 3:.6f}, K = {K}")
        assert abs((4 * v[1] - v[0]) / 3 - K) < 2e-5
    for alpha, mu in ((.3, 1.), (.5, 4.), (.5, .25)):
        e, k = best(alpha, mu)
        d = direct(alpha, mu)
        print(f"D. alpha = {alpha}, mu = {mu}: family {e:.6f} at k = {k:.3f}, trial phases {d:.6f}")
        assert e < d < (1 + 6e-3) * e
    print("PASS")

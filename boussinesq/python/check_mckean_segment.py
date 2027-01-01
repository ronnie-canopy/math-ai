"""Part II, remark after Proposition 5.4 (`prop:threepointsmall`): three-point eigenvalues for real q_1,
q_0 (McKean's case).

Claims tested. (a) The first-order formula of Proposition II.5.4(i) holds for complex P; for real q_1 = hQ and real
q_0 = hR (P = -iR) it gives a_n^- = conj(a_n^+), so mu_n(x) moves on the segment between the two zeros of E_M, on the
line where z = -i lambda is real. (b) Beyond first order (h = 0.3, 1.0): mu_n(x) is real in z and lies in
[r_n^-, r_n^+] (the zeros of E_M near mu_n^0), as Badanin and Korotyaev prove for small coefficients
(arXiv:2406.09668, Theorem 1.5(ii), (1.44)). (c) The endpoints are attained: at a branch point r the double
multiplier is real, the Floquet solution f can be taken real, and D(r, x*) = 0 at each zero x* of f, because
f(x*) = f(x*+1) = f(x*+2) = 0. Hence the range of mu_n over a period is the whole closed segment, as for the
Dirichlet eigenvalues of Hill's equation. Control: q_0 = i h R (self-adjoint H) gives non-real mu_n (an ellipse).
Arithmetic: floating point, monodromy by lax3 (rtol 1e-12); n = 1, -1, 2. Run time about 1-2 min.
"""

import numpy as np
from lax3 import monodromy
from scipy.optimize import brentq

TW = 2*np.pi
W = np.exp(2j*np.pi/3)


def pot(h, c):
    """q_1 = hQ, q_0 = c h R; lax3 takes p with q_0 = i p."""
    def q(x):
        return np.cos(TW*x) + 0.5*np.sin(2*TW*x) + 0.3

    def dq(x):
        return -TW*np.sin(TW*x) + TW*np.cos(2*TW*x)

    def r(x):
        return 0.7*np.sin(TW*x + 0.3) + 0.4*np.cos(2*TW*x) + 0.2

    def dr(x):
        return 0.7*TW*np.cos(TW*x + 0.3) - 0.8*TW*np.sin(2*TW*x)
    return (lambda x: h*q(x), lambda x: h*dq(x), lambda x: -1j*c*h*r(x), lambda x: -1j*c*h*dr(x)), q, r


def d_fun(lam, x, p):
    m = monodromy(lam, x, p)
    m2 = m @ m
    return m[0, 1]*m2[0, 2] - m[0, 2]*m2[0, 1]


def e_fun(lam, p):
    m = monodromy(lam, 0.0, p)
    t, s = np.trace(m), np.trace(np.linalg.inv(m))
    return t*t*s*s - 4*t**3 - 4*s**3 + 18*t*s - 27


def secant(f, a, b, tol=1e-13):
    fa, fb = f(a), f(b)
    for _ in range(80):
        a, fa, b = b, fb, b - fb*(b - a)/(fb - fa)
        fb = f(b)
        if abs(b - a) < tol*max(1, abs(b)):
            return b
    raise RuntimeError("secant")


def fourier(f, k, m=512):
    xs = np.arange(m)/m
    return np.mean(f(xs)*np.exp(-2j*np.pi*k*xs))


def first_order(n, h, c, x):
    _, q, r = pot(h, c)
    t = TW*n/np.sqrt(3)

    def big_p(s):
        return -1j*c*r(s)
    a = {s: 0.5*t*fourier(q, s*n) - 1j*fourier(big_p, s*n) for s in (1, -1)}
    mu1 = 1j*t**3 - 1j*h*t*fourier(q, 0) - h*fourier(big_p, 0)
    return mu1 + h/np.sqrt(3)*(W*a[1]*np.exp(TW*1j*n*x) - W**2*a[-1]*np.exp(-TW*1j*n*x)), a


def main():
    # (a) first order, McKean case: error ratio about 4 per halving of h (order h^2), and a^- = conj a^+.
    for n in (1, 2):
        errs = []
        for h in (0.04, 0.02):
            p = pot(h, 1)[0]
            mu0 = 1j*(TW*n/np.sqrt(3))**3
            e = max(abs(secant(lambda lam, x=x, p=p: d_fun(lam, x, p), mu0 + 0.01, mu0 - 0.01j)
                        - first_order(n, h, 1, x)[0])
                    for x in np.linspace(0, 1, 7)[:-1])
            errs.append(e)
        a = first_order(n, 0.04, 1, 0.0)[1]
        assert abs(a[-1] - np.conj(a[1])) < 1e-12 and 3 < errs[0]/errs[1] < 5, (n, errs)
        print(f"(a) n={n}: a^- = conj a^+; first-order error {errs[0]:.2e} -> {errs[1]:.2e} (ratio {errs[0]/errs[1]:.2f})")
    # (b), (c) and the control
    for c, name in ((1, "real q_0"), (1j, "control q_0 = i h R")):
        for h in (0.3, 1.0):
            p = pot(h, c)[0]
            for n in (1, -1, 2):
                mu0 = 1j*(TW*n/np.sqrt(3))**3
                xs = np.linspace(0, 1, 13)[:-1]
                zmu = np.array([-1j*secant(lambda lam, x=x, p=p: d_fun(lam, x, p), mu0 + 0.1, mu0 - 0.1j) for x in xs])
                if c == 1j:
                    assert np.max(abs(zmu.imag)) > 1e-2
                    print(f"    {name}, h={h}, n={n}: max |Im z(mu)| = {np.max(abs(zmu.imag)):.2f} (not real)")
                    continue
                rs = sorted((-1j*secant(lambda lam, p=p: e_fun(lam, p), g, g + 0.05)).real
                            for g in (mu0 + 3j*h, mu0 - 3j*h))
                assert np.max(abs(zmu.imag)) < 1e-8 and rs[0] - 1e-8 < zmu.real.min() and zmu.real.max() < rs[1] + 1e-8
                hits = []
                for r in rs:   # (c): the real Floquet solution at the branch point and its zeros
                    m = monodromy(1j*r, 0.0, p)
                    ev = np.linalg.eigvals(m)
                    rho = min(((ev[i] + ev[j])/2 for i in range(3) for j in range(i)),
                              key=lambda z: min(abs(ev[i] - ev[j]) for i in range(3) for j in range(i)
                                                if abs((ev[i] + ev[j])/2 - z) < 1e-12))
                    assert abs(rho.imag) < 1e-6*abs(rho)
                    v = np.linalg.svd(m - rho.real*np.eye(3))[2][-1].conj()
                    v = v*np.exp(-1j*np.angle(v[np.argmax(abs(v))]))
                    assert np.max(abs(v.imag)) < 1e-5

                    def f0(x, r=r, p=p, v=v):
                        return (monodromy(1j*r, 0.0, p, period=x) @ v.real)[0].real if x > 0 else v.real[0]
                    grid = np.linspace(1e-9, 1, 41)
                    vals = [f0(x) for x in grid]
                    zeros = [brentq(f0, grid[i], grid[i+1], xtol=1e-12) for i in range(40) if vals[i]*vals[i+1] < 0]
                    assert zeros
                    for x0 in zeros[:2]:
                        z0 = -1j*secant(lambda lam, x0=x0, p=p: d_fun(lam, x0, p), 1j*r + 0.01, 1j*r - 0.01j)
                        assert abs(z0 - r) < 1e-7*abs(r), (z0, r)
                    hits.append(len(zeros))
                print(f"(b,c) {name}, h={h}, n={n}: z(mu_n(x)) real, in [{rs[0]:.5f}, {rs[1]:.5f}]; "
                      f"each endpoint is the eigenvalue at the zeros of the real Floquet solution ({hits} zeros per period)")
    print("ALL PASS")


if __name__ == "__main__":
    main()

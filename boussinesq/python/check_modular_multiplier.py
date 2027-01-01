"""notes/modular-forms.md: Floquet multipliers of the genus one operator and Hecke's Eisenstein series of weight one.

L_3 = d^3 - 3 wp d - (3/2) wp' on the lattice Z + tau Z, psi = sigma(x-a)/sigma(x) exp(zeta(a) x), a = r + s tau.
Tests at 25 digits: L_3 psi = -(1/2) wp'(a) psi; psi(x+1) = exp(Z_{r,s}(tau) - 2 pi i s) psi(x); Z has weight one and
wp'(a) weight three under tau -> -1/tau; the mean of wp over a period is -pi^2 E_2/3; the three solutions a_i of
wp'(a) = c have sum zero in the lattice and sum of zeta(a_i) equal to the corresponding quasi-period.
"""
import mpmath as m

m.mp.dps = 25
PI = m.pi


def terms(tau):
    q = m.exp(2j * PI * tau)
    return [(n, q ** n / (1 - q ** n)) for n in range(1, 60)]


def eta(tau):                                                    # zeta(u+1) - zeta(u) = pi^2 E_2 / 3
    return PI ** 2 / 3 * (1 - 24 * sum(n * c for n, c in terms(tau)))


def zeta(u, tau):
    return eta(tau) * u + PI * m.cot(PI * u) + 4 * PI * sum(c * m.sin(2 * PI * n * u) for n, c in terms(tau))


def wp(u, tau):
    return -eta(tau) + (PI * m.csc(PI * u)) ** 2 - 8 * PI ** 2 * sum(n * c * m.cos(2 * PI * n * u)
                                                                     for n, c in terms(tau))


def dwp(u, tau):
    return -2 * PI ** 3 * m.cot(PI * u) * m.csc(PI * u) ** 2 + 16 * PI ** 3 * sum(n * n * c * m.sin(2 * PI * n * u)
                                                                                  for n, c in terms(tau))


def hecke(r, s, tau):
    e = eta(tau)
    return zeta(r + s * tau, tau) - r * e - s * (tau * e - 2j * PI)


def main():
    err = {}
    x = m.mpc("0.31", "0.23")
    for tau, r, s in ((m.mpc("0.1", "0.9"), m.mpf(1) / 5, m.mpf(2) / 5), (m.mpc(0, "1.3"), m.mpf(1) / 3, m.mpf(1) / 7)):
        a = r + s * tau

        def chi(t, tau=tau, a=a):
            return zeta(t - a, tau) - zeta(t, tau) + zeta(a, tau)

        c0, c1, c2 = chi(x), m.diff(chi, x), m.diff(chi, x, 2)
        lam = c2 + 3 * c0 * c1 + c0 ** 3 - 3 * wp(x, tau) * c0 - 1.5 * dwp(x, tau)
        mult = m.exp(m.quad(chi, [x, x + 0.5, x + 1]))
        # Evaluate the second multiplier by theta quotients, avoiding
        # the strip restriction of the Fourier expansion of zeta.

        def wave(z, tau=tau, a=a):
            nome = m.exp(1j*PI*tau)
            theta = m.jtheta(1, PI*(z-a), nome)/m.jtheta(1, PI*z, nome)
            return theta*m.exp(z*(zeta(a, tau)-a*eta(tau)))

        tests = {"second period": wave(x+tau)/wave(x)-m.exp(tau*hecke(r, s, tau)+2j*PI*r),
                 "translation": hecke(r, s, tau+1)-hecke(r+s, s, tau),
                 "eigenvalue": lam + dwp(a, tau) / 2, "multiplier": mult - m.exp(hecke(r, s, tau) - 2j * PI * s),
                 "weight 1": hecke(r, s, -1 / tau) - tau * hecke(-s, r, tau),
                 "weight 3": dwp(r - s / tau, -1 / tau) - tau ** 3 * dwp(-s + r * tau, tau),
                 "mean": m.quad(lambda t, tau=tau: wp(t, tau), [x, x + 0.5, x + 1]) + eta(tau)}
        c = dwp(a, tau)
        g2 = 60 * PI ** 4 / 45 * (1 + 240 * sum(n ** 3 * k for n, k in terms(tau)))
        cubic = m.polyroots([4, 0, -g2, wp(a, tau) * g2 - 4 * wp(a, tau) ** 3], maxsteps=200, extraprec=80)
        pts = [a]
        for e in sorted(cubic, key=lambda e, tau=tau, a=a: abs(e - wp(a, tau)))[1:]:
            grid = [(i + 0.5) / 12 + (j + 0.5) / 12 * tau for i in range(12) for j in range(12)]
            u = m.findroot(lambda t, tau=tau, e=e: wp(t, tau) - e,
                           min(grid, key=lambda t, tau=tau, e=e: abs(wp(t, tau) - e)))
            pts.append(u if abs(dwp(u, tau) - c) < abs(dwp(u, tau) + c) else -u)
        t = sum(pts)
        k = m.nint(m.im(t) / m.im(tau))
        j = m.nint(m.re(t - k * tau))
        tests["sheets, sum of a"] = t - j - k * tau
        tests["sheets, sum of zeta"] = sum(zeta(p, tau) for p in pts) - j * eta(tau) - k * (tau * eta(tau) - 2j * PI)
        for name, v in tests.items():
            err[name] = max(err.get(name, 0), float(abs(v)))
    for name, v in err.items():
        print(f"{name:22s} {v:.1e}")
    ok = max(err.values()) < 1e-12
    print("ALL PASS" if ok else "FAIL")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()

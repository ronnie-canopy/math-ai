"""The explicit constant in Theorem I.4.5 (thm:ac): C = 4.45 including absence of zeros.
The former 23.3 threshold is retained for comparison. F checks the new strict cone certificate exactly.

The proof (cones in place of the roughness theorem) needs, after scaling to M = 1, delta < gamma (and delta < 0.3 gamma
for no zeros), with delta = ||R_1|| <= (|lam|^(-4/3) + |lam|^(-2/3))^(1/2) and gamma = (sqrt3/4) |lam|^(1/3).
 A. The roots of t + 1 = (3/16) t^3 and t + 1 = (27/1600) t^3, t = |lam|^(2/3): |lam| = 4.4440 and 23.293.
 B. ||V^-1 D^-1 Q D V|| equals the length of the third row of D^-1 Q D (V / sqrt3 is unitary), for random data.
 C. The conclusions at |lam| = 4.45 M^3 for periodic coefficients with M = 1 (|q_1| <= 1, |q_1'| + |p| <= 1):
    exactly one Floquet multiplier of modulus one, B(phi, phi) < 0 for its Floquet solution,
    and at both thresholds the bounded solution has no zeros (its minimum modulus over a period, relative to the
    maximum).
 D. The lower bound: q_1 = 1, p = 1 (M = 1) has three multipliers of modulus one just above lam = -(1 + 2/(3 sqrt3)).
 E. A better lower bound for the theorem as stated (the rate mu in (i)): for q_1 = 1, p = -1 (M = 1) the solutions are
    e^{ikx} with k^3 - k + 1 = lam. For lam > 1 + 2/(3 sqrt3) there is one real root r and the pair -r/2 +- i eta,
    eta = sqrt(3 r^2 - 4)/2, and (i) needs eta >= mu = (sqrt3/4) lam^(1/3). Equality: lam = r^3 - r + 1 with
        (r^3 - r + 1)^2 = (64/27)(3 r^2 - 4)^3,   r > 2/sqrt3,
    so lam_* = 1.949863318...; (i) fails for 0.615 < lam < lam_* (three real roots below 1.385, eta < mu above), checked
    also by Floquet multipliers at lam_* -+ 0.01. Over constant (q_1, p) with M <= 1 (a 41 x 41 grid, both signs of lam)
    no larger lam fails: the corner is the worst constant case. Periodic coefficients: search_constant_c.py.
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def part_a() -> None:
    t = sp.Symbol("t", positive=True)
    out = []
    for g2, name in ((sp.Rational(3, 16), "cones (i)"), (sp.Rational(27, 1600), "no zeros (iii)")):
        roots = [r for r in sp.Poly(g2 * t**3 - t - 1, t).nroots(n=30) if r.is_real and r > 0]
        assert len(roots) == 1
        lam = roots[0] ** sp.Rational(3, 2)
        out.append(lam)
        print(f"A. {name}: t = {roots[0]:.10f}, |lam| = t^(3/2) = {lam:.10f}")
    assert out[0] < 4.45 and out[1] < 23.3
    # (3/16) = (sqrt3/4)^2 and 27/1600 = (0.3 sqrt3/4)^2
    assert sp.Rational(3, 16) == (sp.sqrt(3) / 4) ** 2 and sp.Rational(27, 1600) == (
        sp.Rational(3, 10) * sp.sqrt(3) / 4) ** 2


def part_b() -> None:
    w = np.exp(2j * np.pi / 3)
    v = np.array([[w ** (i * j) for j in range(3)] for i in range(3)])
    rng = np.random.default_rng(7)
    worst = 0.0
    for _ in range(200):
        z = complex(*rng.normal(size=2)) * rng.uniform(0.5, 20)
        d = np.diag([1, z, z * z])
        q = np.zeros((3, 3), complex)
        q[2, 0], q[2, 1] = complex(*rng.normal(size=2)), rng.normal()
        r1 = np.linalg.inv(d @ v) @ q @ d @ v
        row = np.array([q[2, 0] / z**2, q[2, 1] / z])
        worst = max(worst, abs(np.linalg.norm(r1, 2) - np.linalg.norm(row)) / np.linalg.norm(row))
    print(f"B. ||R_1|| against the length of the row, 200 random cases: largest relative difference {worst:.1e}")
    assert worst < 1e-12


def monodromy(lam: float, q1, dq1, p, period: float) -> np.ndarray:
    def rhs(x, y):
        m = y.reshape(3, 3)
        a = np.array([[0, 1, 0], [0, 0, 1], [-1j * lam - 1j * p(x) - 0.5 * dq1(x), -q1(x), 0]], dtype=complex)
        return (a @ m).ravel()
    s = solve_ivp(rhs, (0, period), np.eye(3, dtype=complex).ravel(), rtol=1e-12, atol=1e-13, method="DOP853")
    return s.y[:, -1].reshape(3, 3)


def floquet_on_circle(lam, q1, dq1, p, period):
    mono = monodromy(lam, q1, dq1, p, period)
    ev, er = np.linalg.eig(mono)
    mods = np.abs(ev)
    return ev, er, mods


def lagrange(u: np.ndarray, x: float, q1) -> complex:
    b = np.array([[q1(x), 0, 1], [0, -1, 0], [1, 0, 0]], dtype=complex)
    return complex(np.conj(u) @ b @ u)


def part_c() -> None:
    pairs = {
        "q_1 = 0.9 cos x, p = 0.1 sin 3x": (lambda x: 0.9 * np.cos(x), lambda x: -0.9 * np.sin(x),
                                            lambda x: 0.1 * np.sin(3 * x), 2 * np.pi),
        "q_1 = 0.25 cos 2x, p = 0.4 sin x - 0.1": (lambda x: 0.25 * np.cos(2 * x), lambda x: -0.5 * np.sin(2 * x),
                                                   lambda x: 0.4 * np.sin(x) - 0.1, 2 * np.pi),
        "q_1 = 1, p = 1": (lambda x: 1.0 + 0 * x, lambda x: 0 * x, lambda x: 1.0 + 0 * x, 1.0),
        "q_1 = 1, p = -1": (lambda x: 1.0 + 0 * x, lambda x: 0 * x, lambda x: -1.0 + 0 * x, 1.0),
    }
    print("C. conclusions at the thresholds, M <= 1")
    for name, (q1, dq1, p, per) in pairs.items():
        xs = np.linspace(0, per, 2001)
        assert np.max(np.abs(q1(xs))) <= 1 + 1e-12 and np.max(np.abs(dq1(xs)) + np.abs(p(xs))) <= 1 + 1e-12, name
        for lam in (4.45, -4.45, 23.3, -23.3):
            _, er, mods = floquet_on_circle(lam, q1, dq1, p, per)
            unit = np.abs(mods - 1) < 1e-7
            assert unit.sum() == 1, (name, lam, mods)
            j = int(np.argmax(unit))
            jet = er[:, j]
            bphi = lagrange(jet, 0.0, q1)
            assert bphi.real < 0, (name, lam)
            line = f"   {name}, lam = {lam:+}: |multipliers| = " + ", ".join(f"{m:.3g}" for m in sorted(mods))
            line += f"; B(phi, phi) = {bphi.real:.3f}"
            if abs(lam) >= 4.45:
                def rhs(x, y, lam=lam, q1=q1, dq1=dq1, p=p):
                    return np.array([[0, 1, 0], [0, 0, 1], [-1j * lam - 1j * p(x) - 0.5 * dq1(x), -q1(x), 0]]) @ y
                sol = solve_ivp(rhs, (0, per), jet, t_eval=xs, rtol=1e-11, atol=1e-13, method="DOP853")
                mod = np.abs(sol.y[0])
                line += f"; min |phi| / max |phi| over a period = {mod.min() / mod.max():.3f}"
                assert mod.min() > 0.5 * mod.max()
            print(line)
    print("   PASS")


def part_d() -> None:
    q1, dq1, p = (lambda x: 1.0 + 0 * x), (lambda x: 0 * x), (lambda x: 1.0 + 0 * x)
    bound = 1 + 2 / (3 * np.sqrt(3))
    for lam in (-bound + 0.01, -bound - 0.01):
        _, _, mods = floquet_on_circle(lam, q1, dq1, p, 1.0)
        n_unit = int(np.sum(np.abs(mods - 1) < 1e-7))
        print(f"D. q_1 = p = 1 (M = 1), lam = {lam:.4f}: {n_unit} multipliers of modulus one")
        assert n_unit == (3 if lam > -bound else 1)
    print("   so no constant below 1 + 2/(3 sqrt3) = 1.3849 works.  PASS")


def part_e() -> None:
    r = sp.Symbol("r", positive=True)
    poly = sp.Poly(27 * (r**3 - r + 1) ** 2 - 64 * (3 * r**2 - 4) ** 3, r)
    roots = [x for x in poly.nroots(n=30) if x.is_real and x > 2 / sp.sqrt(3)]
    assert len(roots) == 1
    lam_star = roots[0] ** 3 - roots[0] + 1
    eta = sp.sqrt(3 * roots[0] ** 2 - 4) / 2
    assert abs(eta - sp.sqrt(3) / 4 * lam_star ** sp.Rational(1, 3)) < 1e-25
    print(f"E. q_1 = 1, p = -1: (i) fails up to lam_* = {sp.N(lam_star, 15)} (r = {sp.N(roots[0], 12)})")
    assert abs(float(lam_star) - 1.949863318) < 1e-9
    q1, dq1, p = (lambda x: 1.0 + 0 * x), (lambda x: 0 * x), (lambda x: -1.0 + 0 * x)
    for lam, fails in ((float(lam_star) - 0.01, True), (float(lam_star) + 0.01, False)):
        _, _, mods = floquet_on_circle(lam, q1, dq1, p, 2 * np.pi)
        rate = np.log(mods.max()) / (2 * np.pi)
        assert (rate < np.sqrt(3) / 4 * lam ** (1 / 3)) == fails, (lam, rate)
    worst = 0.0
    for c in np.linspace(-1, 1, 41):
        for pp in np.linspace(-1, 1, 41):
            for lam in np.linspace(1.2, 2.2, 101):
                for sign in (1, -1):
                    kr = np.roots([1, 0, -c, -pp - sign * lam])
                    et = np.max(np.abs(kr.imag))
                    if et < np.sqrt(3) / 4 * lam ** (1 / 3):
                        worst = max(worst, lam)
    print(f"   largest failing |lam| over constant (q_1, p) with M <= 1, grid step 0.01: {worst:.2f}")
    assert worst <= float(lam_star) + 1e-12
    print("   so no constant below 1.9498 works for the theorem as stated.  PASS")


def part_f() -> None:
    # Order growing, center, decaying. The rank-one perturbation lands in
    # the Fourier image of e_3 and kills that line. Remove the three phases.
    proj = sp.ones(3) / 3
    form = sp.diag(5, -1, -1)
    coeff = sp.Rational(3, 5)
    for sign in (1, -1):
        order = [0, 1, 2] if sign > 0 else [2, 1, 0]
        a = form.extract(order, order)
        real = sign * sp.diag(2, 0, -2) - sp.eye(3)
        cert = 45 * (2 * a * real - coeff * a * proj * a - (sp.eye(3) - proj) / coeff)
        cert = cert.extract(order, order)
        assert cert == sp.Matrix([[175, 70, 70], [70, 31, 16], [70, 16, 211]])
        minors = [cert[:j, :j].det() for j in range(1, 4)]
        assert minors == [175, 525, 70875]
        print(f"F. time direction {sign:+}, exact leading minors {minors}")
    # A possible zero has center = -(growing + decaying). Summing
    # the two strict cone inequalities would give a negative square.
    x, y = sp.symbols("x y", real=True)
    assert sp.expand(4 * (x**2 + y**2) - 2 * (x + y)**2 - 2 * (x - y)**2) == 0


def main() -> None:
    part_f()
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    print("ALL PASS")


if __name__ == "__main__":
    main()

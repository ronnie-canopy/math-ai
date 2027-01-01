"""xi for constant coefficients q_1 = c (real), q_0 = i d (d real):
an exact test of Theorem I.4.4 and Proposition II.2.1(iii).

H = i L_3 acts on e^{ikx} as k^3 - c k - d, so G_H(mu) = (1/2 pi) int dk/(k^3 - c k - d - mu) = i sum 1/(3 k_j^2 - c)
over the roots k_j of k^3 - c k - d - mu in the upper half plane. For mu = lam + i0 a real root k moves to
k + i0/(3k^2 - c), so it counts if and only if 3k^2 - c > 0. This gives xi(lam) = arg G_H(lam + i0)/pi exactly.

Tested (mpmath, 30 digits):
 0. G_H from residues against the integral at a complex mu;
 1. Proposition 5.2(iii) and the example after it: xi = 1/2 where k^3 - c k = lam + d has three real roots (c > 0),
 and not elsewhere;
 2. Theorem 4.4(i): int (xi - xi0) y^2/(lam^2 + y^2) dlam -> 2d/3;
 3. Theorem 4.4(iii): y^(2/3) int (xi - xi0) [lam/(lam^2 + y^2) - lam/(lam^2 + 64 y^2)] dlam -> c/4;
 4. the coefficient -(5/96) c^2 of the remainder in Theorem 4.4(iii).
"""

import mpmath as mp

mp.mp.dps = 30
C, D = mp.mpf(3), mp.mpf("0.7")


def g_h(mu):
    """Residue formula, mu in the closed upper half plane (real mu means mu + i0)."""
    ks = mp.polyroots([1, 0, -C, -(D + mu)], maxsteps=200, extraprec=60)
    total = mp.mpc(0)
    for k in ks:
        if abs(mp.im(k)) < mp.mpf(10) ** -20:  # real root: counts if it moves up
            if 3 * mp.re(k) ** 2 - C > 0:
                total += 1 / (3 * mp.re(k) ** 2 - C)
        elif mp.im(k) > 0:
            total += 1 / (3 * k**2 - C)
    return 1j * total


def xi(lam):
    return mp.arg(g_h(mp.mpf(lam))) / mp.pi


def xi0(lam):
    return mp.mpf(5) / 6 if lam > 0 else mp.mpf(1) / 6


mu = mp.mpc("0.4", "1.3")
direct = mp.quad(lambda k: 1 / (k**3 - C * k - D - mu), [-mp.inf, -2, 0, 2, mp.inf]) / (2 * mp.pi)
print("0. residues vs integral at mu = 0.4 + 1.3i:", mp.nstr(abs(g_h(mu) - direct), 3))
assert abs(g_h(mu) - direct) < mp.mpf(10) ** -20

# three real roots of k^3 - c k = lam + d  <=>  |lam + d| < 2 (c/3)^(3/2)
half = 2 * (C / 3) ** mp.mpf(1.5)
lo, hi = -D - half, -D + half
print(f"1. Sigma_3 = ({mp.nstr(lo, 8)}, {mp.nstr(hi, 8)})")
for lam in (lo - 1, lo + mp.mpf("0.01"), (lo + hi) / 2, hi - mp.mpf("0.01"), hi + 1):
    print(f"   lam = {mp.nstr(lam, 6):>9}  xi = {mp.nstr(xi(lam), 15)}")
    inside = lo < lam < hi
    assert (abs(xi(lam) - mp.mpf(1) / 2) < mp.mpf(10) ** -25) == inside

# the integrands have jumps at lo, hi and 0; split the integrals there
pts = sorted([lo, hi, mp.mpf(0)])


def integral(f):
    return mp.quad(f, [-mp.inf, pts[0], pts[1], pts[2], mp.inf], maxdegree=10)


errs = {}
print("2. Theorem 4.4(i): target 2d/3 =", mp.nstr(2 * D / 3, 12))
for y in (10, 100, 1000, 10000):
    v = integral(lambda lam, y=y: (xi(lam) - xi0(lam)) * y**2 / (lam**2 + y**2))
    print(f"   y = {y:6d}  {mp.nstr(v, 12)}   error {mp.nstr(v - 2 * D / 3, 3)}")
    errs[("i", y)] = abs(v - 2 * D / 3)
print("3. Theorem 4.4(iii): target c/4 =", mp.nstr(C / 4, 12))
for y in (10, 100, 1000, 10000):
    v = y ** (mp.mpf(2) / 3) * integral(lambda lam, y=y: (xi(lam) - xi0(lam)) * (lam / (lam**2 + y**2)
                                                                                 - lam / (lam**2 + 64 * y**2)))
    print(f"   y = {y:6d}  {mp.nstr(v, 12)}   error {mp.nstr(v - C / 4, 3)}")
    errs[("ii", y)] = abs(v - C / 4)
for part in ("i", "ii"):
    # O(y^(-2/3)): the error times y^(2/3) stays bounded and the error at y = 10^4 is small
    scaled = [errs[(part, y)] * y ** (mp.mpf(2) / 3) for y in (100, 1000, 10000)]
    print(f"   part ({part}): error * y^(2/3) at y = 1e2, 1e3, 1e4: {[mp.nstr(t, 4) for t in scaled]}")
    assert errs[(part, 10000)] < mp.mpf("0.0015") and max(scaled) < 3 * min(scaled)
print("PASS")

# 4. The remainder in Theorem 4.4(iii): by the exponential representation the integral in 3. equals
#    Re log(G_H/G_0)(iy) - Re log(G_H/G_0)(8iy) exactly, and times y^(2/3) it should be
#    c/4 - (5/96) c^2 y^(-2/3) + O(y^(-4/3)). G_0(iy) = (i/3) y^(-2/3).
print("4. Theorem 4.4(iii), remainder: target coefficient -(5/96) c^2 =", mp.nstr(-5 * C**2 / 96, 12))


def re_log_ratio(y):
    return mp.re(mp.log(g_h(1j * y) / (1j / (3 * y ** (mp.mpf(2) / 3)))))


coefs = []
for y in (mp.mpf(10) ** 4, mp.mpf(10) ** 6, mp.mpf(10) ** 8):
    v = y ** (mp.mpf(2) / 3) * (re_log_ratio(y) - re_log_ratio(8 * y))
    coef = (v - C / 4) * y ** (mp.mpf(2) / 3)
    coefs.append(coef)
    print(f"   y = {mp.nstr(y, 3):>6}  (value - c/4) * y^(2/3) = {mp.nstr(coef, 12)}")
# the error of the coefficient is O(y^(-2/3)): 1e-2 relative at y = 1e6 is ample
assert abs(coefs[-1] + 5 * C**2 / 96) < mp.mpf(10) ** -4
print("PASS")

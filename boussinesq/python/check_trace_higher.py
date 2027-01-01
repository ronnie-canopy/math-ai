"""Higher trace formulas (Theorem I.4.7, j = 1 and j = 2), tested where the Green's function is algebraic
(the integrals up to R = 1e8 need xi in closed form):

    lim_{R -> inf} [ int_{-R}^{R} lam (xi - xi_0) dlam - (sqrt3/4pi) q1 R^(4/3) + (sqrt3/12pi) q1^2 R^(2/3) ] = Re b_6,
    Re b_6 = -(108 (Im q0)^2 + 16 q1^3 + 60 q1 q1'' + 45 q1'^2 + 12 q1'''') / 324      (check_resolvent_coeffs.py).

The integrand is combined as lam (phi(lam) - phi(-lam)) on (0, R), phi = xi - xi_0; the error is O(R^(-2/3)) (the
first term left is Re b_8), and the limit is extrapolated in R^(-2/3).

 A. constant coefficients q1 = c = 3, q0 = i d, d = 0.7 (exact residue formula): Re b_6 = -d^2/3 - 4 c^3/81;
 B. genus one, q1 = -3W, q0 = 0 (Proposition 5.1(i)): Re b_6 = -(W'^2 + 2 g3)/12, W'^2 = 4W^3 - g2 W - g3, at four
    values of W(x); here xi(-lam) = 1 - xi(lam) and xi = 1/2 on the band.
 C. j = 2, constant coefficients as in A: the limit is -d_9 = (36 d^3 + 16 d c^3)/162.
"""

import mpmath as mp

mp.mp.dps = 30
S3 = mp.sqrt(3)


def fp_limit(odd_part, q1, breaks):
    """odd_part(lam) = phi(lam) - phi(-lam) for lam > 0. Returns the extrapolated limit and the raw values."""
    rs = [mp.mpf(10) ** e for e in (5, 6, 7, 8)]
    pts = sorted(set(breaks + [mp.mpf(10) ** e for e in range(1, 9)]))
    vals, acc, last = [], mp.mpf(0), mp.mpf(0)
    for r in rs:
        seg = [p for p in pts if last <= p <= r]
        acc += mp.quad(lambda t: t * odd_part(t), seg)
        last = r
        vals.append(acc - S3 / (4 * mp.pi) * q1 * r ** (mp.mpf(4) / 3)
                    + S3 / (12 * mp.pi) * q1**2 * r ** (mp.mpf(2) / 3))
    # Richardson in h = R^(-2/3), ratio 10^(2/3) between steps
    q = mp.mpf(10) ** (mp.mpf(2) / 3)
    rich = [(q * vals[i + 1] - vals[i]) / (q - 1) for i in range(len(vals) - 1)]
    return rich[-1], vals, rich


# ---------------------------------------------------------------- A
C, D = mp.mpf(3), mp.mpf("0.7")


def g_const(mu):
    ks = mp.polyroots([1, 0, -C, -(D + mu)], maxsteps=300, extraprec=80)
    tot = mp.mpc(0)
    for k in ks:
        if abs(mp.im(k)) < mp.mpf(10) ** -22:
            if 3 * mp.re(k) ** 2 - C > 0:
                tot += 1 / (3 * mp.re(k) ** 2 - C)
        elif mp.im(k) > 0:
            tot += 1 / (3 * k**2 - C)
    return 1j * tot


def xi_c(lam):
    return mp.arg(g_const(mp.mpf(lam))) / mp.pi


def odd_c(t):
    return (xi_c(t) - mp.mpf(5) / 6) - (xi_c(-t) - mp.mpf(1) / 6)


half = 2 * (C / 3) ** mp.mpf(1.5)
target = -(D**2) / 3 - 4 * C**3 / 81
lim, vals, rich = fp_limit(odd_c, C, [mp.mpf(0), abs(-D + half), abs(-D - half)])
print("A. constant coefficients c = 3, d = 0.7")
print("   truncated, R = 1e5..1e8:", [mp.nstr(v, 10) for v in vals])
print("   Richardson:            ", [mp.nstr(v, 10) for v in rich])
print(f"   limit {mp.nstr(lim, 10)}   Re b_6 = -d^2/3 - 4c^3/81 = {mp.nstr(target, 10)}   difference {mp.nstr(lim - target, 2)}")
assert abs(lim - target) < mp.mpf(10) ** -5

# ---------------------------------------------------------------- B
e1, e2, e3 = mp.mpf("1.2"), mp.mpf("-0.2"), mp.mpf("-1.0")
g2 = -4 * (e1 * e2 + e1 * e3 + e2 * e3)
g3 = 4 * e1 * e2 * e3
ystar = mp.sqrt(g2 / 12)  # critical point of P(y) = 4y^3 - g2 y - g3 in (e2, e1)
lam_c = mp.sqrt(-(4 * ystar**3 - g2 * ystar - g3) / 4)


def xi_g1(lam, w):
    """lam > lam_c: one real root and a conjugate pair, which stays non-real for all lam > lam_c. For large lam the
    growing sheet is y ~ z^(2/3) = lam^(2/3) e^(-i pi/3), so by continuity it is the member with Im y < 0. (The
    Herglotz property cannot decide: the pair gives G values with the same imaginary part.)"""
    z = -1j * mp.mpf(lam)
    ys = mp.polyroots([1, 0, -g2 / 4, -(z**2 + g3 / 4)], maxsteps=300, extraprec=80)
    yp = min(ys, key=lambda y: mp.im(y))
    assert mp.im(yp) < 0 and sum(1 for y in ys if mp.im(y) < 0) == 1
    if lam > 1000:  # agrees with the large-|z| choice of check_xi_boundary.py
        assert yp == min(ys, key=lambda y: abs(y - z ** (mp.mpf(2) / 3)))
    return mp.arg(1j * (yp - w) / (3 * yp**2 - g2 / 4)) / mp.pi


print(f"\nB. genus one, e = 1.2, -0.2, -1.0, lam_c = {mp.nstr(lam_c, 12)}")
for w in (e3, mp.mpf("-0.6"), mp.mpf("-0.35"), e2):
    def odd_g(t, w=w):
        if t < lam_c:
            return mp.mpf(1) / 2 - mp.mpf(5) / 6 - (mp.mpf(1) / 2 - mp.mpf(1) / 6)
        return 2 * xi_g1(t, w) - 1 - mp.mpf(2) / 3

    q1 = -3 * w
    target = -((4 * w**3 - g2 * w - g3) + 2 * g3) / 12
    lim, vals, rich = fp_limit(odd_g, q1, [mp.mpf(0), lam_c])
    print(f"   W = {mp.nstr(w, 3):>5}: limit {mp.nstr(lim, 10)}   -(W'^2 + 2g3)/12 = {mp.nstr(target, 10)}   "
          f"difference {mp.nstr(lim - target, 2)}")
    assert abs(lim - target) < mp.mpf(10) ** -5

# ---------------------------------------------------------------- C
# Theorem 4.6 for j = 2, constant coefficients q1 = c, p = d (as in A). The even part of xi - xi_0 has the terms
# k = 5, 7 (k = 3 has epsilon_3 = 0), with phi_k^+ + phi_k^- = (sqrt3/2pi) * (-2 d_5, 2 d_7), so
#   D_2(R) = (sqrt3/2pi) (-(3/2) d_5 R^(4/3) + 3 d_7 R^(2/3)),  d_5 = (2/9) c d,  d_7 = (2/27) c^2 d,
# and the limit is -d_9 = (36 d^3 + 16 d c^3)/162 for constant coefficients (check_borg.py, check_resolvent_coeffs.py
# 11). The first term left is k = 11, of order R^(-2/3).
print("\nC. j = 2, constant coefficients c = 3, d = 0.7")


def even_c(t):
    return (xi_c(t) - mp.mpf(5) / 6) + (xi_c(-t) - mp.mpf(1) / 6)


d5, d7 = 2 * C * D / 9, 2 * C**2 * D / 27
rs = [mp.mpf(10) ** e for e in (5, 6, 7, 8)]
pts = sorted({mp.mpf(0), abs(-D + half), abs(-D - half)} | {mp.mpf(10) ** e for e in range(1, 9)})
vals2, acc, last = [], mp.mpf(0), mp.mpf(0)
for r in rs:
    acc += mp.quad(lambda t: t**2 * even_c(t), [p for p in pts if last <= p <= r])
    last = r
    vals2.append(acc - S3 / (2 * mp.pi) * (-mp.mpf(3) / 2 * d5 * r ** (mp.mpf(4) / 3) + 3 * d7 * r ** (mp.mpf(2) / 3)))
qr = mp.mpf(10) ** (mp.mpf(2) / 3)
rich2 = [(qr * vals2[i + 1] - vals2[i]) / (qr - 1) for i in range(len(vals2) - 1)]
target2 = (36 * D**3 + 16 * D * C**3) / 162
print("   truncated, R = 1e5..1e8:", [mp.nstr(v, 10) for v in vals2])
print("   Richardson:            ", [mp.nstr(v, 10) for v in rich2])
print(f"   limit {mp.nstr(rich2[-1], 10)}   -d_9 = (36 d^3 + 16 d c^3)/162 = {mp.nstr(target2, 10)}   "
      f"difference {mp.nstr(rich2[-1] - target2, 2)}")
assert abs(rich2[-1] - target2) < mp.mpf(10) ** -5
# D. Pure translation q1 = 0: G_H(mu) = G_0(mu + p). Check the proof at finite radius
# before passing to the boundary, then against the exact moment of the step in xi.


def check_contour(p, j):
    radius, eps = mp.mpf(2), mp.mpf("0.25")

    def f(z):
        return -2 * (mp.log(z + p) - mp.log(z)) / 3

    def arc(theta, shift):
        z = radius * mp.exp(mp.j * theta)
        return mp.j * z**(j + 1) * f(z + mp.j * shift)

    diameter = mp.quad(lambda t: t**j * f(t + mp.j * eps), sorted([-radius, -p, 0, radius]))
    shifted_arc = mp.quad(lambda theta: arc(theta, eps), [0, mp.pi])
    assert abs(diameter + shifted_arc) < mp.mpf("1e-24"), (p, j, "closed contour")
    # Integral of (2/3) lambda^j from -p to 0, with orientation for either sign of p.
    moment = -2 * (-p)**(j + 1) / (3 * (j + 1))
    boundary = -mp.im(mp.quad(lambda theta: arc(theta, 0), [0, mp.pi])) / mp.pi
    assert abs(boundary - moment) < mp.mpf("1e-24"), (p, j, "boundary moment")


for shift_p in (D, -D):
    for power in (0, 1, 2, 5):
        check_contour(shift_p, power)
print("PASS including the shifted logarithm and boundary moments for both signs of p")

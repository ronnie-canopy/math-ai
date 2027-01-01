"""High-energy behaviour of xi on the real axis for algebro-geometric coefficients (Proposition II.2.5 and Corollary
I.4.3).

Claim: if G_H(x, x, mu) is an algebraic function of z = -i mu with no branch point for |z| > R, then
log(G_H / G_0) = sum_k b_k z^(-k/3) converges up to the real axis, with b_1 = 0, b_2 = q1/3, b_3 = 2 q0/3,
b_4 = -q1^2/18, and for real lam, |lam| > R,
    xi(lam) - xi_0(lam) = (1/pi) sum_k Im(b_k e^(+- i pi k/6)) |lam|^(-k/3)     (+ for lam > 0),
so that
    xi(lam) = 5/6 + (sqrt3/6pi) q1 lam^(-2/3) - (sqrt3/36pi) q1^2 lam^(-4/3) + O(lam^(-5/3)),     lam -> +inf,
    xi(lam) = 1/6 - (sqrt3/6pi) q1 |lam|^(-2/3) + (sqrt3/36pi) q1^2 |lam|^(-4/3) + O(|lam|^(-5/3)), lam -> -inf,
the even part xi(lam) + xi(-lam) - 1 is O(|lam|^(-5/3)), hence integrable, and
    int_0^inf (xi(lam) + xi(-lam) - 1) dlam = (2/3) Im q0.

Tested (mpmath, 40 digits):
 A. constant coefficients q1 = c = 3, q0 = i d, d = 0.7 (exact residue formula): the two expansions, the order
    of the even part, and the integral of the even part against 2d/3;
 B. genus one, q1 = -3 W, q0 = 0 (paper 2, Proposition 5.1(i)): the two expansions at four values of W(x).
"""

import mpmath as mp

mp.mp.dps = 40
S3 = mp.sqrt(3)
K2 = S3 / (6 * mp.pi)
K4 = S3 / (36 * mp.pi)


def xi0(lam):
    return mp.mpf(5) / 6 if lam > 0 else mp.mpf(1) / 6


def predicted(lam, q1):
    s = 1 if lam > 0 else -1
    a = abs(lam)
    return xi0(lam) + s * K2 * q1 * a ** (-mp.mpf(2) / 3) - s * K4 * q1**2 * a ** (-mp.mpf(4) / 3)


# ---------------------------------------------------------------- A: constant coefficients
C, D = mp.mpf(3), mp.mpf("0.7")


def g_const(mu):
    ks = mp.polyroots([1, 0, -C, -(D + mu)], maxsteps=300, extraprec=80)
    total = mp.mpc(0)
    for k in ks:
        if abs(mp.im(k)) < mp.mpf(10) ** -30:
            if 3 * mp.re(k) ** 2 - C > 0:
                total += 1 / (3 * mp.re(k) ** 2 - C)
        elif mp.im(k) > 0:
            total += 1 / (3 * k**2 - C)
    return 1j * total


def xi_const(lam):
    return mp.arg(g_const(mp.mpf(lam))) / mp.pi


print("A. constant coefficients c = 3, d = 0.7")
print("   (xi - two-term expansion) * |lam|^(5/3), and even part * |lam|^(5/3)")
rem = []
for e in range(3, 13, 2):
    lam = mp.mpf(10) ** e
    rp = (xi_const(lam) - predicted(lam, C)) * lam ** (mp.mpf(5) / 3)
    rm = (xi_const(-lam) - predicted(-lam, C)) * lam ** (mp.mpf(5) / 3)
    ev = (xi_const(lam) + xi_const(-lam) - 1) * lam ** (mp.mpf(5) / 3)
    rem.append((rp, rm, ev))
    print(f"   lam = 1e{e:<3d} {mp.nstr(rp, 10):>16} {mp.nstr(rm, 10):>16}   even: {mp.nstr(ev, 10)}")
# bounded remainders, and the even part has a nonzero limit (d != 0)
assert all(abs(r) < 1 for t in rem for r in t)
assert abs(rem[-1][2] - rem[-2][2]) < mp.mpf(10) ** -5 * abs(rem[-1][2]) and abs(rem[-1][2]) > mp.mpf("0.01")

half = 2 * (C / 3) ** mp.mpf(1.5)
jumps = sorted({abs(-D - half), abs(-D + half)})  # 1.3 and 2.7: ends of Sigma_3 seen from lam and -lam
# integrate over decades up to L = 1e8; the tail beyond L is e5 (3/2) L^(-2/3) + O(L^(-4/3)), with e5 the limit of
# (even part) * lam^(5/3) found above
L = mp.mpf(10) ** 8
val = mp.quad(lambda t: xi_const(t) + xi_const(-t) - 1,
              [0, jumps[0], jumps[1]] + [mp.mpf(10) ** j for j in range(1, 9)])
tail = rem[-1][2] * mp.mpf(3) / 2 * L ** (-mp.mpf(2) / 3)
print("   int_0^inf (xi(lam) + xi(-lam) - 1) dlam =", mp.nstr(val + tail, 15), f"(tail beyond 1e8: {mp.nstr(tail, 3)})")
print("   2d/3                                    =", mp.nstr(2 * D / 3, 15))
assert abs(val + tail - 2 * D / 3) < mp.mpf(10) ** -8

# ---------------------------------------------------------------- B: genus one
e1, e2, e3 = mp.mpf("1.2"), mp.mpf("-0.2"), mp.mpf("-1.0")
g2 = -4 * (e1 * e2 + e1 * e3 + e2 * e3)
g3 = 4 * e1 * e2 * e3


def xi_g1(lam, w):
    """Proposition 5.1(i): G_H = i (y+ - W)/(3 y+^2 - g2/4), y^3 - (g2/4) y = z^2 + g3/4, z = -i lam.
    For large |z| the growing sheet is y ~ z^(2/3) on the principal branch (psi ~ e^(z^(1/3) x), y ~ zeta^2)."""
    z = -1j * mp.mpf(lam)
    ys = mp.polyroots([1, 0, -g2 / 4, -(z**2 + g3 / 4)], maxsteps=300, extraprec=80)
    target = z ** (mp.mpf(2) / 3)
    yp = min(ys, key=lambda y: abs(y - target))
    return mp.arg(1j * (yp - w) / (3 * yp**2 - g2 / 4)) / mp.pi


print("\nB. genus one, e = 1.2, -0.2, -1.0: (xi - two-term expansion) * |lam|^(5/3), q1 = -3 W")
for w in (e3, mp.mpf("-0.6"), mp.mpf(0), e2):
    q1 = -3 * w
    out = []
    for e in (4, 6, 8, 10):
        lam = mp.mpf(10) ** e
        out.append((xi_g1(lam, w) - predicted(lam, q1)) * lam ** (mp.mpf(5) / 3))
        out.append((xi_g1(-lam, w) - predicted(-lam, q1)) * lam ** (mp.mpf(5) / 3))
    print(f"   W = {mp.nstr(w, 3):>5}: " + "  ".join(mp.nstr(r, 6) for r in out))
    assert all(abs(r) < 1 for r in out)
    # q0 = 0: the even part vanishes identically (Proposition 5.1(iii))
    assert abs(xi_g1(1000, w) + xi_g1(-1000, w) - 1) < mp.mpf(10) ** -30
print("PASS")

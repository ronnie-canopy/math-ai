"""Free third-order operator H = i d^3 on L^2(R): diagonal Green's function and its xi function.

G(z) = (1/2 pi) int dk / (k^3 - z), Im z > 0. Residues at the two roots of k^3 = z in the upper half plane give
G(z) = (i/3) (k_0^{-2} + k_1^{-2}). Claims: Im G > 0 (Herglotz), G ~ c z^{-2/3}, and on the real axis
arg G(lambda + i0) / pi = 5/6 for lambda > 0 and 1/6 for lambda < 0.
"""

import mpmath as mp

mp.mp.dps = 30


def g_residues(z: mp.mpc) -> mp.mpc:
    roots = [z ** (mp.mpf(1) / 3) * mp.exp(2j * mp.pi * n / 3) for n in range(3)]
    upper = [k for k in roots if mp.im(k) > 0]
    assert len(upper) == 2
    return 1j / 3 * sum(k**-2 for k in upper)


def g_integral(z: mp.mpc) -> mp.mpc:
    return mp.quad(lambda k: 1 / (k**3 - z), [-mp.inf, -1, 0, 1, mp.inf]) / (2 * mp.pi)


for z in (mp.mpc(2, 1), mp.mpc(-3, 0.5), mp.mpc(0.1, 4)):
    a, b = g_residues(z), g_integral(z)
    print(f"z = {z}: residues {mp.nstr(a, 12)}, integral {mp.nstr(b, 12)}, Im G > 0: {mp.im(a) > 0}")
    assert abs(a - b) < 1e-15

for lam in (mp.mpf(5), mp.mpf(-5)):
    xi = mp.arg(g_residues(mp.mpc(lam, 1e-20))) / mp.pi
    print(f"xi_0({lam}) = {mp.nstr(xi, 15)}")
    assert abs(xi - (mp.mpf(5) / 6 if lam > 0 else mp.mpf(1) / 6)) < 1e-15

# The remark "Why 5/6 and 1/6" of Part I: at lambda + i0, Im G_0 = pi * (density of states) = 1/(6 |lambda|^(2/3)),
# from the one real root of k^3 = lambda, while |G_0| = 1/(3 |lambda|^(2/3)); so sin(pi xi_0) = 1/2,
# and Re G_0 (the principal value) is odd in lambda, negative for lambda > 0.
# For -d^2 the principal value vanishes on the spectrum and xi = 1/2 there.
for lam in (mp.mpf(5), mp.mpf(-5), mp.mpf("0.3"), mp.mpf(-7)):
    g = g_residues(mp.mpc(lam, 1e-25))
    a = abs(lam) ** (mp.mpf(2) / 3)
    assert abs(mp.im(g) - 1 / (6 * a)) < 1e-15 and abs(abs(g) - 1 / (3 * a)) < 1e-15
    assert abs(mp.re(g) + mp.sign(lam) * mp.sqrt(3) / (6 * a)) < 1e-15
    k = mp.sign(lam) * mp.cbrt(abs(lam))  # the real root; density of states dk/dlambda / (2 pi)
    assert abs(mp.im(g) - mp.pi / (2 * mp.pi) / (3 * k**2)) < 1e-15
    g2 = 1j / (2 * mp.sqrt(mp.mpc(lam, 1e-25)))  # -d^2: (1/2 pi) int dk/(k^2 - z) = i/(2 sqrt z)
    assert abs(mp.re(g2)) < 1e-12 if lam > 0 else abs(mp.im(g2)) < 1e-12
print("Im G_0 = 1/(6|lambda|^(2/3)), |G_0| = 1/(3|lambda|^(2/3)), Re G_0 = -sgn(lambda) sqrt3/(6|lambda|^(2/3)); -d^2: xi = 1/2, 0")
print("ALL PASS")

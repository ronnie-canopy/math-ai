"""Independent test (Claude, 2026-12-19) of VII.5.6 (thm:solitonslopes), written without check_soliton_slopes.py:
(1) e^{-iax} psi = det(M - e l)/det M = <prod A(a,E_j)^{s_j}> (principal-minor average), random J = 5;
(2) sum of the three g over cube roots = 0 and prod A = 1;
(3) -D_+ gamma_2 = W(k)/(3k^2) by finite differences of g, uniform density on [1,2], L = 6;
(4) (1/2 pi) Laplacian of gamma_1 = mu/L near [1,2]: vertical jump D_+ g(a_-) + D_- = 2 pi w(E)/L (flux form of the
Laplacian). Tests the algebra from the product formula on; not the infinite-volume passage. Under 1 s."""
import itertools

import numpy as np
from scipy.integrate import quad

rng = np.random.default_rng(7)


def kap(t):
    return np.exp(2j * np.pi / 3) * np.cbrt(t)


def A(a, t):
    return (a - kap(t)) / (a - np.conj(kap(t)))


# (1)
J = 5
E = rng.uniform(1, 2, J) * rng.choice([-1, 1], J)
k = np.array([np.exp(2j * np.pi / 3) * np.cbrt(t) if t > 0 else np.exp(1j * np.pi / 3) * np.cbrt(-t) for t in E])
assert np.allclose(k**3, E) and np.all(k.imag > 0)
c = rng.uniform(0.2, 3, J)
x = 0.37
a = 0.4 - 0.3j
e = np.exp(1j * k * x)
C = 1j * np.outer(e, e.conj()) / (k[:, None] - k.conj()[None, :])
M = np.diag(1 / c) + C
l = 1j * e.conj() / (a - k.conj())
lhs = np.linalg.det(M - np.outer(e, l)) / np.linalg.det(M)
num = den = 0
for S in itertools.product([0, 1], repeat=J):
    idx = [i for i in range(J) if S[i]]
    w = np.prod([1 / c[j] for j in range(J) if not S[j]]) * (np.linalg.det(C[np.ix_(idx, idx)]) if idx else 1)
    num += w * np.prod([(a - k[i]) / (a - k[i].conj()) for i in idx])
    den += w
print("(1) Gram/principal-minor identity:", abs(lhs - num / den))
assert abs(lhs - num / den) < 1e-12 and abs(den - np.linalg.det(M)) < 1e-10 * abs(den)

# (2)-(4), uniform mu on [1,2], L = 6
L = 6.0


def g(a):
    re = quad(lambda t: np.log(abs(A(a, t))), 1, 2, limit=200, points=[1.5])[0]
    return -a.imag - re / L


def roots(z):
    r = np.cbrt(abs(z)) * np.exp(1j * np.angle(z) / 3)
    return [r * np.exp(2j * np.pi * m / 3) for m in range(3)]


z = 1.3 + 0.2j
print("(2) sum g:", sum(g(a) for a in roots(z)), " prod A:", abs(np.prod([A(a, 1.4) for a in roots(z)]) - 1))
assert abs(sum(g(a) for a in roots(z))) < 1e-9
for Ek in (0.5, 1.27, 1.61, 3.0):
    kk = np.cbrt(Ek)
    h = 1e-6

    def a0(zz, kk=kk):
        return min(roots(zz), key=lambda a: abs(a - kk))
    d = (g(a0(Ek + 1j * h)) - g(a0(Ek + 0j))) / h
    W = 1 - quad(lambda t, kk=kk: 2 * kap(t).imag / abs(kk - kap(t))**2, 1, 2)[0] / L
    print(f"(3) E={Ek}: -D+gamma2={-d:.8f}  W/(3k^2)={W / (3 * kk**2):.8f}")
    assert abs(-d - W / (3 * kk**2)) < 1e-5
for Ek in (1.27, 1.61):
    lo = np.cbrt(Ek) * np.exp(-2j * np.pi / 3)

    def am(zz, lo=lo):
        return min(roots(zz), key=lambda a: abs(a - lo))
    gs = [g(am(Ek + 1j * s)) for s in (1e-4, 2e-4)]
    gm = [g(am(Ek - 1j * s)) for s in (1e-4, 2e-4)]
    g0 = g(am(Ek + 1e-12j))
    jump = (4 * gs[0] - gs[1] - 3 * g0) / 2e-4 + (4 * gm[0] - gm[1] - 3 * g0) / 2e-4
    print(f"(4) E={Ek}: D+ + D- of gamma1 = {jump:.6f}, 2 pi w/L = {2 * np.pi / L:.6f}")
    assert abs(jump - 2 * np.pi / L) < 2e-3
print("ALL PASS")

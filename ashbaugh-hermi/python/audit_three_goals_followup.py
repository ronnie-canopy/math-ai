"""Claude. Checks for notes/three-goals-review.md.

1. Dimension 10 of the sharp Berezin shift by two endpoints, in ball arithmetic.
2. Pair disagreement for rank-one kernels, on random discrete densities (floating point diagnostic).
3. A two-vertex forest where the pair term fails, in exact arithmetic.
4. Entropy form with the full semiclassical coefficient, dimensions 1 to 12, one particle.
5. Determinant bounds of Goal 3 on random symmetric contractions (floating point diagnostic).
"""
import numpy as np
from flint import arb, ctx

ctx.prec = 160
pi, e = arb.pi(), arb(1).exp()

d, p, n = 10, 5, 6
b = pi * e * d / 6
R2 = arb(120) ** (arb(1) / 5) / pi                      # squared radius at volume one
lam = (arb(4 * d**3 * n * (n + 1))) ** (arb(1) / 3) / R2   # lower bound for the first eigenvalue


def gain(z):
    """Test quantity A(z); the Amos estimate alone needs A >= 1."""
    x = b / z
    y = (1 - x) ** n
    return x * y / (1 - y) ** 2 * d**2 * (d + 2) / (12 * b * R2)


def turan(z):
    """Upper bound for I_(p-1) I_(p+1) / I_p^2 at kappa R, from two steps of the recurrence."""
    x2 = 12 * z * R2 / (d + 2)
    r = d + 2 + x2 / (p + 2 + ((p + 2) ** 2 + x2).sqrt())     # lower bound for r_(p+1)
    return d / r + x2 / r**2


za, zb = arb(77 * d) / 10, arb(82 * d) / 10
assert za > b and n * lam > (n - 1) * za + b, "low energies"
assert gain(za) > turan(zb), "middle"
assert gain(zb) > 1, "high energies"
print("d = 10:", "slack at low energies", n * lam - (n - 1) * za - b)
print("        A(za) =", gain(za), "> Turan quotient at zb <=", turan(zb), "; A(zb) =", gain(zb))

rng = np.random.default_rng(5)
least = np.inf
for _ in range(20000):
    m, k = rng.integers(2, 6), rng.integers(2, 8)
    th = rng.dirichlet(np.ones(m) * rng.choice([0.2, 1, 5]))
    f = rng.dirichlet(np.ones(k) * rng.choice([0.1, 1, 10]), size=m)
    loss = -np.log(np.prod(f ** th[:, None], axis=0).sum())
    D = 2 - 2 * np.sqrt(f) @ np.sqrt(f).T
    pair = sum(th[i] * th[j] * D[i, j] for i in range(m) for j in range(i))
    if pair > 1e-9:
        least = min(least, loss / pair)
assert least >= 1
print("rank one: least ratio loss / pair term on 20000 samples", round(least, 5))
q, delta = 1e-6, 1e-3                                    # sharpness of the constant 1
g, f = np.array([1.0, 0.0]), np.array([1 - delta, delta])
loss = -np.log((f**q * g ** (1 - q)).sum())
print("near the extremal case the ratio is", round(loss / (q * (1 - q) * (2 - 2 * np.sqrt(1 - delta))), 5))

lo = hi = None
for _ in range(1500):
    m, s = rng.integers(1, 5), rng.integers(1, 4)
    U, _ = np.linalg.qr(rng.normal(size=(m, m)))
    A = (U * rng.choice([0, 1, rng.uniform()], size=m)) @ U.T
    H = rng.normal(size=(m, s, s)) * rng.choice([0.2, 1, 3])
    H = (H + H.transpose(0, 2, 1)) / 2
    C = np.kron(A, np.eye(s))
    G = np.zeros((m * s, m * s))
    E = G.copy()
    ev = [0.0]
    for i in range(m):
        w, Q = np.linalg.eigh(H[i])
        ev += list(w)
        G[i*s:i*s+s, i*s:i*s+s] = H[i]
        E[i*s:i*s+s, i*s:i*s+s] = (Q * np.exp(w)) @ Q.T
    loss = (np.linalg.slogdet(np.eye(m * s) + C @ (E - np.eye(m * s)))[1] - np.trace(C @ G)) / 2
    V = np.trace(C @ G @ G - C @ G @ C @ G)
    r = max(ev) - min(ev)
    if V > 1e-6:
        a, c = (np.expm1(-r) + r) / r**2 * V / 2, (np.expm1(r) - r) / r**2 * V / 2
        lo = min(lo, loss / a) if lo else loss / a
        hi = max(hi, loss / c) if hi else loss / c
assert lo >= 1 - 1e-7 and hi <= 1 + 1e-7
print("Goal 3 on 1500 samples: loss/lower >=", round(lo, 5), " loss/upper <=", round(hi, 5))

from fractions import Fraction as Q

x, w = (Q(1), Q(2)), Q(1)                                # vertex rates and one edge weight
det = (x[0] + w) * (x[1] + w) - w * w
theta = (x[0] * (x[1] + w) / det, x[1] * (x[0] + w) / det)
# centers b_i^2 = x_i / theta_i, so sqrt(theta_i) b_i = sqrt(x_i); A_12 sqrt(x_1 x_2) = x_1 x_2 w / det
quad = sum(xi * (1 - t) for xi, t in zip(x, theta)) - 2 * x[0] * x[1] * w / det
assert quad == 0 and x[0] / theta[0] != x[1] / theta[1]
print("forest with rates 1, 2 and weight 1: loss 0 with squared centers", x[0] / theta[0], x[1] / theta[1])

signs = []
for k in range(1, 13):
    full = 4 * pi * (arb(k) / 2 + 1).gamma() ** (arb(2) / k) / (k + 2) + pi * e / 6
    gap = pi * e / 2 - full
    assert gap < 0 or gap > 0
    signs.append(bool(gap > 0))
    D = (arb(k) / 2 + 1).lgamma() + arb(k) / 2 * (2 * e / (k + 2)).log()
    assert abs(full - pi * e / 6 - 2 * pi / e * (2 * D / k).exp()) < arb(10) ** -30
assert signs == [False] * 6 + [True] * 6
print("ground state against the full coefficient: fails for d = 1..6, holds for d = 7..12")
print("ALL PASS")

"""Independent end-to-end test of notes/critical-density.md (#127), formula (1).

For w = (1+x^2)^(-1/8), q_1 = -4 w''/w, p = 0, the diagonal Green function of
H = i d^3 + i q_1 d + (i/2) q_1' at x = 0 is computed directly from the Weyl solutions:
N_+ (two-dimensional, decaying at +infinity) and N_- (decaying at -infinity) are integrated
from free jets at +-30 |z|^(-1/3) to 0, and G = i (1 - P)_{13} by VII Lemma 2.1(iv), with P the
projector onto the jets of N_+ along N_-. This uses neither the scaled equation nor the pairing
of the note. Prediction: G = -1/(S z [log(1/(-i z)) + B_0]) with S = c = 2/3,
B_0 = 2M/c - log c + 2K + pi/2, M = log 2 + (2/3) log(3/2), K = (log 2 - 3 gamma)/2.
The relative error must decrease with |z| (observed rate about |z|^(1/2)), and omitting B_0
must be clearly worse.
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

x = sp.symbols("x", real=True)
w = (1 + x**2) ** sp.Rational(-1, 8)
q1 = sp.simplify(-4 * sp.diff(w, x, 2) / w)
q1f = sp.lambdify(x, q1)
dq1f = sp.lambdify(x, sp.diff(q1, x))


def rhs(t, Y, z):
    out = []
    for k in range(len(Y) // 3):
        u, du, ddu = Y[3 * k:3 * k + 3]
        out += [du, ddu, -1j * z * u - q1f(t) * du - dq1f(t) / 2 * u]
    return out


def green(z, K=30):
    mus = np.roots([1, 0, 0, 1j * z])  # i mu^3 = z
    X = K * abs(z) ** (-1 / 3)
    plus = [m for m in mus if m.real < 0]
    minus = [m for m in mus if m.real > 0]
    Y0 = np.concatenate([[1, m, m * m] for m in plus]).astype(complex)
    yp = solve_ivp(rhs, [X, 0], Y0, args=(z,), rtol=1e-11, atol=1e-14, method="DOP853").y[:, -1].reshape(2, 3).T
    Y0 = np.array([1, minus[0], minus[0] ** 2], complex)
    ym = solve_ivp(rhs, [-X, 0], Y0, args=(z,), rtol=1e-11, atol=1e-14, method="DOP853").y[:, -1].reshape(1, 3).T
    W = np.hstack([yp, ym])
    P = W @ np.diag([1, 1, 0]) @ np.linalg.inv(W)
    return 1j * (np.eye(3) - P)[0, 2]


c = 2 / 3
M = np.log(2) + (2 / 3) * np.log(1.5)
K = (np.log(2) - 3 * np.euler_gamma) / 2
B0 = 2 * M / c - np.log(c) + 2 * K + np.pi / 2
ok = True
errs = []
for z in (1e-4j, 1e-6j, 1e-8j, 1e-6 * np.exp(2.6j)):
    G = green(z)
    pred = -1 / (c * z * (np.log(1 / (-1j * z)) + B0))
    pred0 = -1 / (c * z * np.log(1 / (-1j * z)))
    e, e0 = abs(G / pred - 1), abs(G / pred0 - 1)
    errs.append(e)
    print(f"z={z:.1e}: rel. error {e:.2e} (without B_0: {e0:.2e})")
    ok &= e < 2e-3 and e0 > 0.1
ok &= errs[0] > errs[1] > errs[2]
print(f"B_0 = {B0:.6f}")
print("ALL PASS" if ok else "SOME FAIL")

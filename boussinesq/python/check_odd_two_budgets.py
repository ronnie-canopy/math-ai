"""Eigenvalues of i d^n + r_0 + i (g_0 d + d g_0): the two budgets Q = |g_0|_1, P = |r_0|_1, in odd order n.

1. Exponents: kappa^(n-2)/Q and |E|^((n-2)/(n-1)) / (Q^(1/(n-1)) P^((n-2)/(n-1))) are invariant under dilation, agree at
   kappa = P/Q, and follow from the bound with both ranges at scale s = P/Q (sympy).
2. The flux of r_0, g_0: the commutator with phi contains 2 g_0 phi' |u|^2 only (sympy).
3. g_0 alone: for n = 5, 7, 9 an even piecewise constant g_0 with r_0 = 0 for which 1 is an eigenvalue.
   The matching is a square real system. A Krawczyk test in ball arithmetic proves a zero with invertible derivative.
"""
import sys

import numpy as np
import sympy as sp
from flint import acb, acb_mat, arb, ctx
from scipy.linalg import expm
from scipy.optimize import least_squares

FAIL = []


def report(name, ok, detail=""):
    print(f"{'ok  ' if ok else 'FAIL'} {name} {detail}")
    if not ok:
        FAIL.append(name)


# 1. exponents
n, ka, Q, P, s, t = sp.symbols("n kappa Q P s t", positive=True)
high = ka**(n - 2) / Q
low = ka**(n * (n - 2) / (n - 1)) / (Q**(1 / (n - 1)) * P**((n - 2) / (n - 1)))


def zero(e):
    return sp.simplify(sp.expand_log(sp.log(e), force=True))


dil = {ka: t * ka, Q: t**(n - 2) * Q, P: t**(n - 1) * P}
report("dilation",
       zero(high.subs(dil, simultaneous=True) / high) == 0 and zero(low.subs(dil, simultaneous=True) / low) == 0)
report("switch", zero((high / low).subs(ka, P / Q)) == 0)
factor = P**(n - 2) / Q**(n - 1)
report("from one scale",
       zero((ka / s)**(n - 2) * factor / high.subs(ka, ka).subs(s, P / Q)).subs(s, P / Q).simplify() == 0
       and sp.simplify(zero((ka / s)**(n * (n - 2) / (n - 1)) * factor / low).subs(s, P / Q)) == 0)

# 2. flux of the coefficients, in weak form with real and imaginary parts of u
x = sp.symbols("x", real=True)
a, b, g, r, ph = (sp.Function(f)(x) for f in ("a", "b", "g", "r", "phi"))
u, ub = a + sp.I * b, a - sp.I * b


def V(w):
    return r * w + sp.I * (g * sp.diff(w, x) + sp.diff(g * w, x))


comm = sp.expand(ub * (V(ph * u) - ph * V(u)))
report("flux of the coefficients", sp.simplify(comm - 2 * sp.I * g * sp.diff(ph, x) * u * ub) == 0)


# 3. g_0 alone at E = 1. Even piecewise constant g_0, h per piece, the last piece reaches the center with length h / 2.
# A solution that decays on the left continues to one that decays on the right if (after a phase) the even entries of
# its jet at the center are real and the odd ones imaginary. Unknowns: k complex coefficients, one real part fixed,
# and two of the constants of g_0. These are n real equations in n unknowns.
def generators(m):
    A = np.diag(np.ones(m - 1), 1).astype(complex)
    A[-1, 0] = -1j
    Z = np.zeros((m, m))
    Z[m - 2, 0] = Z[m - 1, 1] = -1
    return A, Z


def exponents(m):
    """Solutions of i z^m = 1 with positive real part, as multiples of pi: z = exp(i pi t)."""
    return [t for t in (sp.Rational(4 * j - 1, 2 * m) for j in range(-m, m)) if -sp.Rational(1, 2) < t
            < sp.Rational(1, 2)]


def center(gs, h, m):
    A, Z = generators(m)
    v = np.array([[np.exp(1j * np.pi * float(t) * j) for t in exponents(m)] for j in range(m)])
    for i, c in enumerate(gs):
        v = expm((h / 2 if i == len(gs) - 1 else h) * (A + c * Z)) @ v
    return v


def equations(v, c):
    w = v @ c
    return np.array([w[j].imag if j % 2 == 0 else w[j].real for j in range(len(w))])


def best_vector(v):
    """Unit c with the smallest residual, as a real linear problem."""
    k = v.shape[1]
    M = np.array([equations(v, q) for q in np.vstack([np.eye(k), 1j * np.eye(k)])]).T
    q = np.linalg.svd(M)[2][-1]
    return q[:k] + 1j * q[k:], M


def certify(gs, h, m, prec=256):
    """Krawczyk test in ball arithmetic. Returns True if a true zero lies within 1e-9 of the floating one."""
    ctx.prec = prec
    k, half = m // 2, len(gs)
    c, _ = best_vector(center(gs, h, m))
    piv = int(np.argmax(abs(np.concatenate([c.real, c.imag]))))
    x0 = np.concatenate([c.real, c.imag, gs])
    free = [i for i in range(2 * k) if i != piv]
    A, Z = generators(m)
    Zb = acb_mat(Z.tolist())
    Ab = acb_mat([[acb(z.real, z.imag) for z in row] for row in A])
    V = acb_mat([[(acb(0, 1) * arb.pi() * arb(int((t * j).p)) / int((t * j).q)).exp() for t in exponents(m)]
                 for j in range(m)])

    def evaluate(vals, pair, jacobian):
        """Equations at the balls vals, and columns of the derivative in the free coefficients and the pair of
        constants."""
        cb = acb_mat([[acb(vals[i], vals[k + i])] for i in range(k)])
        mats, ders = [], []
        for i in range(half):
            H = arb(h) / (2 if i == half - 1 else 1)
            L = (Ab + Zb * vals[2 * k + i]) * H
            if jacobian and i in pair:
                D = Zb * H
                big = acb_mat([[L[a_, b_] if a_ < m and b_ < m else L[a_ - m, b_ - m] if a_ >= m and b_ >= m
                                else D[a_, b_ - m] if a_ < m else 0 for b_ in range(2 * m)]
                               for a_ in range(2 * m)]).exp()
                mats.append(acb_mat([[big[a_, b_] for b_ in range(m)] for a_ in range(m)]))
                ders.append((i, acb_mat([[big[a_, b_ + m] for b_ in range(m)] for a_ in range(m)])))
            else:
                mats.append(L.exp())
        v = V
        for M in mats:
            v = M * v

        def real(w):
            return [w[j, 0].imag if j % 2 == 0 else w[j, 0].real for j in range(m)]
        if not jacobian:
            return real(v * cb), None
        cols = []
        for i in free:
            cols.append(real(v * acb_mat([[acb(0, 1) if i == q + k else acb(1 if i == q else 0)] for q in range(k)])))
        for i, D in ders:
            w = V
            for q in range(half):
                w = (D if q == i else mats[q]) * w
            cols.append(real(w * cb))
        return None, cols
    mid = [arb(float(q)) for q in x0]
    rad = 1e-9
    for pair in ((half - 2, half - 1), (0, half - 1), (1, half - 2)):
        idx = [*free, *(2 * k + i for i in sorted(pair))]
        F, _ = evaluate(mid, pair, False)
        box = [arb(float(q), rad) if i in idx else mid[i] for i, q in enumerate(x0)]
        _, cols = evaluate(box, pair, True)
        J0 = np.array([[float(q.mid()) for q in col] for col in cols]).T
        if np.linalg.cond(J0) > 1e10:
            continue
        C = np.linalg.inv(J0)
        ok = True
        for r_ in range(m):
            shift = sum((arb(C[r_, j]) * F[j] for j in range(m)), arb(0))
            err = arb(0)
            for q in range(m):
                ent = sum((arb(C[r_, j]) * cols[q][j] for j in range(m)), arb(0)) - (1 if q == r_ else 0)
                err += abs(ent) * arb(rad)
            ok = ok and bool(abs(shift) + err < arb(rad))
        if ok:
            return True
    return False


for m, J, h, amp in ((5, 4, 0.4, 3), (7, 5, 0.4, 4), (9, 6, 0.4, 10)):
    k = m // 2

    def residual(gs, h=h, m=m):
        v = np.linalg.qr(center(gs, h, m))[0]
        c, M = best_vector(v)
        return M @ np.concatenate([c.real, c.imag])
    good = None
    for seed in range(60):
        sol = least_squares(residual, np.random.default_rng(seed).normal(size=J) * amp, max_nfev=60, xtol=1e-15,
                            ftol=1e-15,
                            gtol=1e-15)
        if np.max(abs(sol.fun)) < 1e-11 and np.max(abs(sol.x)) < 60 and certify(sol.x, h, m):
            good = sol.x
            break
    report(f"g_0 alone, n={m}: certified zero", good is not None, "" if good is None else f"seed {seed}, Q = "
           f"{h * (2 * np.sum(abs(good)) - abs(good[-1])):.1f}, g_0 = {np.round(good, 3).tolist()}")

print("ALL PASS" if not FAIL else f"FAILED: {FAIL}")
sys.exit(bool(FAIL))

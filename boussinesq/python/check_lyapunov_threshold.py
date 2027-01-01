"""Original computer certificate for the high-energy splitting in I.4.8 (Claude, 2026-12-19).
For the stronger proof in modified jets see check_cubic_forms.py.

Setting (Theorem I.4.5, proof of (i)).  After the scaling of that proof, |q1| <= 1 and |q1'| + |p| <= 1 (M <= 1).
With z = -i lambda, zeta the cube root of z with |arg zeta| <= pi/6, D = diag(1, zeta, zeta^2), V = (omega^{jk}),
the jets w = D V v satisfy v' = (Theta + R) v with Theta = diag(zeta, omega zeta, omega^2 zeta) and
    R = V^{-1} e_3 (alpha zeta^-2, beta zeta^-1, 0) V,   alpha = -i p - q1'/2,   beta = -q1,
so (Re alpha, Im alpha) lies in the diamond |Im| + 2|Re| <= 1 and beta in [-1, 1].  R is affine in (alpha, beta),
so a matrix inequality that holds at the eight vertices holds for every admissible pointwise value.

Claim certified here.  Put kappa = 11/50 and C_* = 31/20, r = |lambda|^(1/3).
(1) For every lambda with Im lambda >= 0 and |lambda| = C_* there is a Hermitian A (constant on an arc of
    arguments) with  A M + M^* A > 0  for M = Theta/r - kappa + R/r at all eight vertices.
(2) For real lambda with |lambda| = C_* the same holds with -kappa in place of kappa (the second splitting).
Monotonicity in r: M(r) = Theta_0 -+ kappa + R(r)/r, where Theta_0 depends only on arg lambda, and R(r)/r at
r >= r_0 equals R(r_0)/r_0 with (alpha, beta) replaced by ((r_0/r)^3 alpha, (r_0/r)^2 beta), again admissible.
So (1) and (2) at |lambda| = C_* imply them for all |lambda| >= C_*.

Method.  A is found numerically by a semidefinite program (cvxpy, Clarabel: maximize t with A M_v + M_v^* A >= t,
-1 <= A <= 1), rounded to rationals, and the inequality is then proved in ball arithmetic (python-flint) for all
arguments in an arc, given as a ball: the three leading principal minors of each Hermitian matrix A M_v + M_v^* A
are enclosed by balls with positive real parts (Sylvester's criterion).  Arcs are bisected until this succeeds.
The SDP is only a way to find A; it plays no role in the proof.

Comparisons.  (a) The diagonal form A = diag(1, -1, -1) with the shift sqrt(3)/4 used in Theorem I.4.5 is guaranteed to work
above 4.45 and may also work below it (tested at 4.3 and 4.6 on the real axis, here in floating point).
(b) Constant coefficients q1 = 1, p = -1 have three real wave numbers for abs(lambda - 1) < 2/(3 sqrt(3)), so no splitting
of type (1, 2) exists there, and the SDP with all eight vertices cannot have positive margin at lambda = 1.3.  (With that single
vertex alone it is feasible, with A of inertia (0, 3): the inertia (1, 2) is forced only because the vertex set has 0 in
its convex hull, where Lyapunov's inertia theorem applies to Theta/r - kappa.)
Traps: the principal cube root must be taken of z = -i lambda (not lambda); V^{-1} = conj(V)/3.
"""

import itertools
import sys
import time
from fractions import Fraction

import numpy as np
from flint import acb, arb

try:
    import cvxpy as cp
except ImportError:  # pragma: no cover
    sys.exit("cvxpy is required (uv sync, or pip install cvxpy)")

KAPPA = Fraction(11, 50)
CSTAR = Fraction(31, 20)
W = np.exp(2j * np.pi / 3)
VN = np.array([[W ** (j * k) for k in range(3)] for j in range(3)])
VERTS = [(Fraction(1, 2), Fraction(0)), (Fraction(-1, 2), Fraction(0)), (Fraction(0), Fraction(1)),
         (Fraction(0), Fraction(-1))]
VERTS = [(a, b) for a in VERTS for b in (Fraction(1), Fraction(-1))]


def mats_float(theta, r, kappa, sign, verts=VERTS):
    zeta = r * np.exp(1j * (theta - np.pi / 2) / 3)
    th = np.diag([zeta, W * zeta, W * W * zeta]) / r - sign * kappa * np.eye(3)
    vi3 = VN.conj()[:, 2] / 3
    out = []
    for (ar, ai), b in verts:
        a = float(ar) + 1j * float(ai)
        row = np.array([a / zeta**2, float(b) / zeta, 0]) @ VN
        out.append(th + np.outer(vi3, row) / r)
    return out


def sdp(ms):
    A = cp.Variable((3, 3), hermitian=True)
    t = cp.Variable()
    cons = [A @ M + M.conj().T @ A >> t * np.eye(3) for M in ms] + [A << np.eye(3), A >> -np.eye(3)]
    cp.Problem(cp.Maximize(t), cons).solve(solver="CLARABEL")
    An = (A.value + A.value.conj().T) / 2
    return An, min(np.linalg.eigvalsh(An @ M + M.conj().T @ An).min() for M in ms)


def rational(x, den=10**8):
    return Fraction(round(x * den), den)


def to_acb_matrix(An):
    """Enclose the rational Hermitian matrix after rounding."""
    A = [[None] * 3 for _ in range(3)]
    for j in range(3):
        A[j][j] = acb(q(rational(An[j, j].real)))
        for k in range(j + 1, 3):
            re, im = rational(An[j, k].real), rational(An[j, k].imag)
            A[j][k] = acb(q(re), q(im))
            A[k][j] = acb(q(re), q(-im))
    return A


def q(x):
    return arb(x.numerator) / arb(x.denominator)


def mats_ball(theta_mid, theta_rad, sign):
    """Ball enclosures of M_v for all arguments theta in [theta_mid - rad, theta_mid + rad], |lambda| = C_*."""
    r = q(CSTAR) ** (arb(1) / 3)
    th = arb(theta_mid, theta_rad)
    ang = (th - arb.pi() / 2) / 3
    e = acb(ang.cos(), ang.sin())  # zeta / r
    w = acb(arb(-1) / 2, arb(3).sqrt() / 2)
    V = [[w ** (j * k) for k in range(3)] for j in range(3)]
    vi3 = [V[j][2].conjugate() / 3 for j in range(3)]  # V^{-1} e_3
    kap = q(KAPPA) * sign
    diag = [e, w * e, w * w * e]
    out = []
    for (ar, ai), b in VERTS:
        a = acb(q(ar), q(ai))
        row0 = [a / (r * e) ** 2 / r, acb(q(b)) / (r * e) / r, acb(0)]
        row = [sum((row0[i] * V[i][k] for i in range(3)), acb(0)) for k in range(3)]
        M = [[vi3[j] * row[k] for k in range(3)] for j in range(3)]
        for j in range(3):
            M[j][j] += diag[j] - kap
        out.append(M)
    return out


def certify(A, Ms):
    """True if every A M + M^* A is positive definite, by Sylvester's criterion in ball arithmetic."""
    for M in Ms:
        F = [[sum((A[j][i] * M[i][k] + M[i][j].conjugate() * A[i][k] for i in range(3)), acb(0))
              for k in range(3)] for j in range(3)]
        m1 = F[0][0]
        m2 = F[0][0] * F[1][1] - F[0][1] * F[1][0]
        m3 = (F[0][0] * (F[1][1] * F[2][2] - F[1][2] * F[2][1]) - F[0][1] * (F[1][0] * F[2][2] - F[1][2] * F[2][0])
              + F[0][2] * (F[1][0] * F[2][1] - F[1][1] * F[2][0]))
        if not all(m.real > 0 for m in (m1, m2, m3)):
            return False
    return True


def inertia(An):
    """Exact inertia (n_plus, n_minus) of the rounded Hermitian matrix: its characteristic polynomial has real
    roots, so Descartes' rule of signs counts the positive roots exactly (and the negative ones from p(-t))."""
    import sympy as sp
    t = sp.symbols("t")
    A = sp.Matrix(3, 3, lambda j, k: sp.Rational(rational(An[j, k].real)) + sp.I * sp.Rational(rational(An[j, k].imag)))
    A = (A + A.H) / 2
    cp_ = sp.Poly(sp.expand((A - t * sp.eye(3)).det()), t)
    coeffs = cp_.all_coeffs()
    assert all(sp.im(c) == 0 for c in coeffs)

    def changes(cs):
        cs = [c for c in cs if c != 0]
        return sum(1 for a, b in itertools.pairwise(cs) if a * b < 0)
    assert coeffs[-1] != 0
    neg = [c * (-1) ** (len(coeffs) - 1 - i) for i, c in enumerate(coeffs)]
    return changes(coeffs), changes(neg)


def cover(lo, hi, sign, depth=0, stats=None):
    """Certify the whole arc [lo, hi] of arguments by bisection; returns the number of arcs used."""
    mid, rad = (lo + hi) / 2, (hi - lo) / 2
    An, _ = sdp(mats_float(mid, float(CSTAR) ** (1 / 3), float(KAPPA), sign))
    if certify(to_acb_matrix(An), mats_ball(mid, rad * (1 + 1e-9), sign)):
        assert inertia(An) == ((1, 2) if sign > 0 else (2, 1)), inertia(An)
        stats.append((lo, hi))
        return
    assert depth < 18, f"no certificate near theta = {mid}"
    cover(lo, mid, sign, depth + 1, stats)
    cover(mid, hi, sign, depth + 1, stats)


def main():
    t0 = time.time()
    r0 = float(CSTAR) ** (1 / 3)
    # (1) first splitting on the closed upper half plane, |lambda| = C_*
    arcs = []
    cover(0.0, np.pi, +1, stats=arcs)
    print(f"(1) first splitting, kappa = {KAPPA}, |lambda| = {CSTAR}: arguments [0, pi] certified with {len(arcs)} arcs;"
          f" smallest arc {min(b - a for a, b in arcs):.2e}")
    # (2) second splitting on the real axis, both signs of lambda (theta = 0 and pi), as degenerate balls
    for th in (0.0, np.pi):
        An, mg = sdp(mats_float(th, r0, float(KAPPA), -1))
        ok = certify(to_acb_matrix(An), mats_ball(th, 1e-15, -1)) and inertia(An) == (2, 1)
        print(f"(2) second splitting at theta = {th:.4f}: SDP margin {mg:.4f}, certified with inertia (2,1): {ok}")
        assert ok
    # numerical threshold for kappa = 0.22 (floating point, for the text)
    lo, hi = 1.2, 1.6
    for _ in range(30):
        m = (lo + hi) / 2
        if sdp(mats_float(0.0, m ** (1 / 3), float(KAPPA), +1))[1] > 1e-7:
            hi = m
        else:
            lo = m
    print(f"numerical infimum of the method at kappa = 0.22 on the real axis: |lambda| = {hi:.5f}")
    # (a) the diagonal form of Theorem I.4.5 with shift sqrt(3)/4
    A0 = np.diag([1.0, -1.0, -1.0])
    for lam, expect in ((4.3, False), (4.6, True)):
        ms = mats_float(0.0, lam ** (1 / 3), np.sqrt(3) / 4, +1)
        # order of the exponents at theta = 0: Re(zeta) > 0 first, then Re(w zeta) = 0, Re(w^2 zeta) < 0
        ok = min(np.linalg.eigvalsh(A0 @ M + M.conj().T @ A0).min() for M in ms) > 0
        # the diagonal cone in the paper uses only delta < gamma, so it is weaker than this check; we only
        # require that the diagonal form works above 4.45
        if expect:
            assert ok, lam
        print(f"(a) diag(1,-1,-1), shift sqrt(3)/4, lambda = {lam}: positive = {ok}")
    # (b) constant coefficients q1 = 1, p = -1 (alpha = i, beta = -1) lie in the set: no (1,2) splitting at 1.3
    for kap in (0.05, 0.22, 0.4):
        mg = sdp(mats_float(0.0, 1.3 ** (1 / 3), kap, +1))[1]
        print(f"(b) all vertices at lambda = 1.3, kappa = {kap}: best margin {mg:.2e} (must be <= 0)")
        assert mg <= 1e-6
    # (c) constant coefficients with M <= 1 at |lambda| = C_*: exactly one real root of k^3 - q1 k - p = lambda
    worst = 0
    for q1 in np.linspace(-1, 1, 41):
        for p in np.linspace(-1, 1, 41):
            for lam in (float(CSTAR), -float(CSTAR)):
                ks = np.roots([1, 0, -q1, -p - lam])
                nreal = sum(abs(k.imag) < 1e-9 for k in ks)
                worst = max(worst, nreal)
    print(f"(c) constant coefficients, |q1| <= 1, |p| <= 1, lambda = +-{CSTAR}: at most {worst} real wave number(s)")
    assert worst == 1
    # (d) periodic coefficients with M = 1 at lambda = +-1.56: moduli of the Floquet multipliers > 1, = 1, < 1
    from scipy.integrate import solve_ivp

    def monodromy(q1f, dq1f, pf, lam, T):
        def f(x, y):
            Y = y.reshape(3, 3)
            A = np.array([[0, 1, 0], [0, 0, 1], [-1j * lam - 1j * pf(x) - dq1f(x) / 2, -q1f(x), 0]])
            return (A @ Y).ravel()
        sol = solve_ivp(f, (0, T), np.eye(3, dtype=complex).ravel(), rtol=1e-11, atol=1e-12)
        assert sol.success and sol.t[-1] == T
        return sol.y[:, -1].reshape(3, 3)
    # (q1, q1', p, period), each with M = 1: ||q1|| = 1 and ||q1'|| + ||p|| = 1
    cases = [(lambda x: np.cos(x), lambda x: -np.sin(x), lambda x: 0 * x, 2 * np.pi),
             (lambda x: np.cos(x / 2), lambda x: -np.sin(x / 2) / 2, lambda x: np.sin(x) / 2, 4 * np.pi),
             (lambda x: 1 + 0 * x, lambda x: 0 * x, lambda x: -1 + 0 * x, 1.0)]
    for q1f, dq1f, pf, T in cases:
        for lam in (1.56, -1.56):
            mods = np.sort(np.abs(np.linalg.eigvals(monodromy(q1f, dq1f, pf, lam, T))))
            print(f"(d) periodic case, lambda = {lam}: multiplier moduli {np.round(mods, 6)}")
            assert mods[0] < 1 - 1e-6 and abs(mods[1] - 1) < 1e-7 and mods[2] > 1 + 1e-6
    print(f"time {time.time() - t0:.1f} s")
    print("ALL PASS")


if __name__ == "__main__":
    main()

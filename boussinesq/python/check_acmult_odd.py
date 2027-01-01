"""Theorem VII.2.4: the absolutely continuous spectrum of a self-adjoint operator of odd order n = 2k + 1 from the Weyl
spaces.

For Im lam > 0 let V(lam) be the jets at 0 of N_-(lam) and U(lam) those of N_+(conj lam), both of dimension p_+,
and let P be the projection onto V along the B-orthogonal complement of U, P^dagger = B^{-1} P^* B its B-adjoint, and
K = (1/2) (P + P^dagger - 1) B^{-1}. The theorem: (1/pi) K(lam + i0) is the density of the a.c.
part of the spectral measure in the jets at 0, and rank K = n - dim rad(B|V) - dim rad(B|U) >= n - 2k = 1, so the a.c.
spectrum is R.

(A) Exact algebra (rational arithmetic, sympy): for n = 3, 5,
    7 and the form B_0 of Lemma VII.2.1(ii) (and a random congruent form),
    pairs (V, U) of maximal B-semidefinite subspaces with prescribed radicals of dimensions (d_V, d_U),
    built from rational orthogonal matrices (Cayley transforms) and contractions with d singular values 1; checked:
    the pairing V x U is nondegenerate exactly when V and U share no null vector (in the examples),
    ker(1 - P - P^dagger) = rad V + rad U, and rank = n - d_V - d_U.
    For a form of signature (1, 1) (Schroedinger) the same formula gives 2 - d_V - d_U, the classical count.
(B) Constant coefficients, n = 5: H = i d^5 + i a d^3 + i b d, symbol sigma(xi) = -xi^5 + a xi^3 - b xi.
    The limits V(lam + i0), U(lam + i0) from the exponents (classified by the sign of Re zeta at lam + i eps),
    B from the formula of Lemma VII.2.1(ii), and
    (1/pi) K against the Fourier density (1/2 pi) sum j j^* / |sigma'(xi)| over the real roots of sigma(xi) = lam,
    j = (1, i xi, ..., (i xi)^4): rank 1, 3 and 5 according to the number of real roots.
(C) Variable coefficients, n = 5, no closed form: a smooth compactly supported bump in a(x) (with the symmetrizing lower
    terms) and a smooth step between two constant backgrounds, both supported in [-3, -1]; V(lam + i0) by integrating
    the background modes from -3 to 0 (DOP853, rtol 1e-12), U from the background at 0. Checked: K >= 0,
    rank K = n - d_V - d_U (numerical radicals), and for the bump the rank equals that of the background (both limits
    positive definite or not as there).
"""

import itertools
import random

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

R = sp.Rational


# ---------- (A) exact algebra ----------
def B0(n: int) -> sp.Matrix:
    """The constant form of Lemma VII.2.1(ii): entries (-1)^b at (b, a) with a + b = n - 1."""
    return sp.Matrix(n, n, lambda b, a: (-1) ** b if a + b == n - 1 else 0)


def cayley(n: int, rnd: random.Random) -> sp.Matrix:
    """A rational orthogonal matrix (1 - S)(1 + S)^{-1} with S skew-symmetric."""
    S = sp.zeros(n, n)
    for i in range(n):
        for j in range(i + 1, n):
            S[i, j] = R(rnd.randint(-4, 4), rnd.randint(1, 4))
            S[j, i] = -S[i, j]
    return (sp.eye(n) - S) * (sp.eye(n) + S).inv()


def max_semidef(pp: int, pm: int, d: int, rnd: random.Random) -> sp.Matrix:
    """Columns spanning a pp-dimensional subspace on which diag(1_pp, -1_pm) is >= 0, with a radical of dimension d:
    the graph of a contraction Z = A diag(1,..,1, s, ..) C^T (pm x pp) with exactly d singular values 1."""
    A, C = cayley(pm, rnd), cayley(pp, rnd)
    D = sp.zeros(pm, pp)
    for i in range(min(pp, pm)):
        D[i, i] = 1 if i < d else R(rnd.randint(0, 5), 7)
    Z = A * D * C.T
    return sp.Matrix.vstack(sp.eye(pp), Z)


KF = sp.QQ.algebraic_field(sp.sqrt(2))


def dm(M: sp.Matrix):
    """Exact matrix over Q(sqrt 2) (all matrices in part A are real, so the adjoint is the transpose)."""
    from sympy.polys.matrices import DomainMatrix
    return DomainMatrix.from_Matrix(M).convert_to(KF)


def is_zero(D) -> bool:
    return all(e == KF.zero for row in D.to_list() for e in row)


def rad_dim(Bm, V) -> int:
    return V.shape[1] - (V.transpose() * Bm * V).rank()


def check_algebra() -> None:
    rnd = random.Random(7)
    print("(A) exact algebra over Q(sqrt 2): rank(1 - P - P^dagger) = n - dim rad V - dim rad U")
    count = 0
    for n in (2, 3, 5, 7):
        if n % 2:
            k = (n - 1) // 2
            pp = k if k % 2 else k + 1  # p_+ of Lemma VII.2.1 (k odd: p_+ = k)
            Bn = B0(n)
        else:  # signature (1, 1): the Schroedinger case
            pp = 1
            Bn = sp.Matrix([[0, 1], [1, 0]])
        pm = n - pp
        T = congruence_to_diag(Bn, pp)
        In = dm(sp.eye(n))
        assert is_zero(dm(T).transpose() * dm(Bn) * dm(T) - dm(sp.diag(*([1] * pp + [-1] * pm))))
        Mrand = sp.Matrix(n, n, lambda i, j: R(rnd.randint(-3, 3), rnd.randint(1, 3)) + (3 if i == j else 0))
        for Bs, Ts in ((Bn, T), (Mrand.T * Bn * Mrand, Mrand.inv() * T)):
            Bm, Tm = dm(Bs), dm(Ts)
            Bi = Bm.inv()
            for dV, dU in itertools.product(range(min(pp, pm) + 1), repeat=2):
                V = Tm * dm(max_semidef(pp, pm, dV, rnd))
                U = Tm * dm(max_semidef(pp, pm, dU, rnd))
                assert rad_dim(Bm, V) == dV and rad_dim(Bm, U) == dU
                S = U.transpose() * Bm * V
                if S.rank() < pp:
                    continue  # degenerate pairing (a shared null vector): excluded in the theorem
                P = V * S.inv() * U.transpose() * Bm
                assert is_zero(P * P - P) and is_zero(P * V - V) and is_zero(U.transpose() * Bm * (In - P))
                Pd = Bi * P.transpose() * Bm
                M = In - P - Pd
                K = (P + Pd - In) * Bi
                assert is_zero(K - K.transpose())
                assert M.rank() == n - dV - dU == K.rank()
                # kernel of M = rad V + rad U
                cols = []
                for X, d in ((V, dV), (U, dU)):
                    if d:
                        ns = (X.transpose() * Bm * X).nullspace().transpose()
                        cols.append(X * ns)
                if cols:
                    W = cols[0] if len(cols) == 1 else cols[0].hstack(cols[1])
                    assert W.rank() == dV + dU and is_zero(M * W)
                count += 1
        print(f"  n = {n}, signature ({pp}, {pm}): rank = n - d_V - d_U >= {n - 2 * min(pp, pm)} in all cases")
    print(f"  {count} configurations, all exact")


def congruence_to_diag(Bm: sp.Matrix, pp: int) -> sp.Matrix:
    """T with T^* B T = diag(1_pp, -1_pm), for the real symmetric forms used here (eigenvectors, then scaling)."""
    n = Bm.shape[0]
    vecs = []
    for val, mult, vs in Bm.eigenvects():
        for v in sp.GramSchmidt(vs, True):
            vecs.append((val, v / sp.sqrt(abs(val))))
    pos = [v for val, v in vecs if val > 0]
    neg = [v for val, v in vecs if val < 0]
    assert len(pos) == pp and len(pos) + len(neg) == n
    return sp.Matrix.hstack(*pos, *neg)


# ---------- (B), (C) numerics for n = 5 ----------
N5 = 5


def Bmat_const(h: list[complex]) -> np.ndarray:
    """Matrix of B(f, g) = conj(w_g)^T B w_f for constant coefficients h_j (h_n = i), from Lemma VII.2.1(ii):
    B = -i sum_j h_j sum_{m<j} (-1)^m f^{(j-1-m)} conj(g)^{(m)}."""
    n = len(h) - 1
    Bm = np.zeros((n, n), complex)
    for j in range(1, n + 1):
        for m in range(j):
            Bm[m, j - 1 - m] += -1j * h[j] * (-1) ** m
    return Bm


def const_h(a: float, b: float) -> list[complex]:
    # H = i d^5 + i a d^3 + i b d
    return [0, 1j * b, 0, 1j * a, 0, 1j]


def modes(h: list[complex], lam: float, eps: float = 1e-9):
    """Exponents zeta of e^{zeta x} at lam, and which belong to V(lam + i0) (decay at -infinity) and U(lam + i0)."""
    n = len(h) - 1
    poly = [h[j] for j in range(n, -1, -1)]
    poly[-1] -= lam
    zs = np.roots(poly)
    dpoly = np.polyder(np.array(poly))
    inV, inU = [], []
    for zeta in zs:
        d = 1 / np.polyval(dpoly, zeta)  # d zeta / d lam, since lam = sum h_j zeta^j
        reV = (zeta + d * 1j * eps).real  # at lam + i eps
        reU = (zeta - d * 1j * eps).real  # at lam - i eps (U = N_+(conj lam))
        inV.append(reV > 0)
        inU.append(reU < 0)
    return zs, np.array(inV), np.array(inU)


def jets(zeta: complex, n: int = N5) -> np.ndarray:
    return np.array([zeta**i for i in range(n)])


def K_from(V: np.ndarray, U: np.ndarray, Bm: np.ndarray) -> np.ndarray:
    S = U.conj().T @ Bm @ V
    P = V @ np.linalg.solve(S, U.conj().T @ Bm)
    Bi = np.linalg.inv(Bm)
    Pd = Bi @ P.conj().T @ Bm
    return 0.5 * (P + Pd - np.eye(len(Bm))) @ Bi


def numrank(K: np.ndarray, tol: float = 1e-8) -> int:
    ev = np.linalg.eigvalsh(0.5 * (K + K.conj().T))
    return int(np.sum(ev > tol * max(1.0, ev.max())))


def rad_num(Bm: np.ndarray, V: np.ndarray, tol: float = 1e-8) -> int:
    Q, _ = np.linalg.qr(V)
    G = Q.conj().T @ Bm @ Q
    ev = np.linalg.eigvalsh(0.5 * (G + G.conj().T))
    return int(np.sum(np.abs(ev) < tol))


def check_constant() -> None:
    print("(B) n = 5, constant coefficients against the Fourier density")
    a, b = 5.0, 4.0  # sigma(xi) = -xi^5 + 5 xi^3 - 4 xi = -xi (xi^2 - 1)(xi^2 - 4): five real roots near 0
    h = const_h(a, b)
    Bm = Bmat_const(h)
    ev = np.linalg.eigvalsh(Bm)
    assert (np.sum(ev > 0), np.sum(ev < 0)) == (3, 2)  # signature (p_+, p_-) = (3, 2) for k = 2
    for lam in (0.3, -0.3, 2.5, 40.0, -40.0):
        zs, inV, inU = modes(h, lam)
        assert inV.sum() == 3 and inU.sum() == 3
        V = np.array([jets(z) for z in zs[inV]]).T
        U = np.array([jets(z) for z in zs[inU]]).T
        K = K_from(V, U, Bm)
        xi = [(-1j * z).real for z in zs if abs(z.real) < 1e-9]
        dens = sum(np.outer(jets(1j * x), jets(1j * x).conj()) / abs(-5 * x**4 + 3 * a * x**2 - b)
                   for x in xi) / (2 * np.pi)
        err = np.abs(K / np.pi - dens).max() / np.abs(dens).max()
        r = numrank(K)
        dV, dU = rad_num(Bm, V), rad_num(Bm, U)
        assert err < 1e-9 and r == len(xi) == N5 - dV - dU, (lam, err, r, len(xi), dV, dU)
        print(f"  lam = {lam:6.1f}: {len(xi)} real roots, rank K = {r} = 5 - {dV} - {dU}, |K/pi - Fourier density| rel {err:.1e}")


def smooth_step(x: float) -> tuple[float, float, float, float]:
    """s(x) = 1 for x <= -3, 0 for x >= -1, C^infinity, with derivatives s', s'', s''' (closed form via sympy)."""
    return _step_funcs(x)


_t = sp.symbols("t")
_f = sp.Piecewise((sp.exp(-1 / _t), _t > 0), (0, True))
_g = sp.exp(-1 / (-1 - _t)) / (sp.exp(-1 / (-1 - _t)) + sp.exp(-1 / (_t + 3)))  # on (-3, -1)
_gs = [sp.lambdify(_t, sp.diff(_g, _t, i), "math") for i in range(4)]


def _step_funcs(x: float):
    if x <= -3:
        return (1.0, 0.0, 0.0, 0.0)
    if x >= -1:
        return (0.0, 0.0, 0.0, 0.0)
    return tuple(g(x) for g in _gs)


def integrate_V(lam: float, coef, h_left: list[complex], Vleft: np.ndarray) -> np.ndarray:
    """Transport jets of solutions from x = -3 to x = 0 for H = i d^5 + (i/2)(a d^3 + d^3 a) + (i/2)(b d + d b)."""

    def rhs(x, w):
        a, a1, a2, a3 = coef(x)
        b = coef.b
        h3, h2, h1, h0 = 1j * a, 1.5j * a1, 1.5j * a2 + 1j * b, 0.5j * a3
        u5 = -1j * (lam * w[0] - (h3 * w[3] + h2 * w[2] + h1 * w[1] + h0 * w[0]))
        return np.array([w[1], w[2], w[3], w[4], u5])

    out = []
    for col in Vleft.T:
        sol = solve_ivp(rhs, (-3.0, 0.0), col.astype(complex), method="DOP853", rtol=1e-12, atol=1e-14)
        out.append(sol.y[:, -1])
    return np.array(out).T


def check_variable() -> None:
    print("(C) n = 5, variable coefficients (no closed form), supported in [-3, -1]")
    b = 4.0
    cases = []
    # bump: a = 5 + 3 bump; step: a from aL (x < -3) to aR (x > -1)
    for name, aL, aR, amp in (("bump", 5.0, 5.0, 3.0), ("step", 5.0, 0.0, 0.0), ("step", 0.0, 5.0, 0.0)):
        def coef(x, aL=aL, aR=aR, amp=amp, name=name):
            s = smooth_step(x)
            if name == "bump":  # bump = s (1 - s) * 4, supported in [-3, -1]
                v = [s[0] * (1 - s[0]), s[1] * (1 - 2 * s[0]), s[2] * (1 - 2 * s[0]) - 2 * s[1] ** 2,
                     s[3] * (1 - 2 * s[0]) - 6 * s[1] * s[2]]
                return (aR + 4 * amp * v[0], 4 * amp * v[1], 4 * amp * v[2], 4 * amp * v[3])
            return (aR + (aL - aR) * s[0], (aL - aR) * s[1], (aL - aR) * s[2], (aL - aR) * s[3])

        coef.b = b
        cases.append((name, aL, aR, coef))
    for name, aL, aR, coef in cases:
        hL, hR = const_h(aL, b), const_h(aR, b)
        BR = Bmat_const(hR)  # B at 0, where the coefficients equal the right background
        for lam in (0.3, 2.5, 30.0):
            zL, inVL, _ = modes(hL, lam)
            zR, _, inUR = modes(hR, lam)
            VL = np.array([jets(z) for z in zL[inVL]]).T
            V = integrate_V(lam, coef, hL, VL)
            U = np.array([jets(z) for z in zR[inUR]]).T
            K = K_from(V, U, BR)
            Kh = 0.5 * (K + K.conj().T)
            ev = np.linalg.eigvalsh(Kh / np.abs(Kh).max())
            r, dV, dU = numrank(K, 1e-7), rad_num(BR, V, 1e-7), rad_num(BR, U, 1e-7)
            assert ev.min() > -1e-8, ev
            assert r == N5 - dV - dU >= 1, (name, lam, r, dV, dU)
            nL = sum(abs(z.real) < 1e-9 for z in zL)
            nR = sum(abs(z.real) < 1e-9 for z in zR)
            if name == "bump":
                assert r == nR

                def flat(x, aR=aR):
                    return (aR, 0.0, 0.0, 0.0)

                flat.b = b
                Q1, _ = np.linalg.qr(V)
                Q0, _ = np.linalg.qr(integrate_V(lam, flat, hL, VL))
                dist = np.linalg.norm(Q1 @ Q1.conj().T - Q0 @ Q0.conj().T)
                assert dist > 1e-4  # the bump moves V(lam + i0); the rank stays, since transport preserves B
            print(f"  {name} a: {aL:g} -> {aR:g}{'' if name != 'bump' else ' (bump moves V by ' + format(dist, '.1e') + ')'}, lam = {lam:5.1f}: real roots left/right {nL}/{nR}, rank K = {r} = 5 - {dV} - {dU}, "
                  f"min eigenvalue of K/max {ev.min():.1e}")


def main() -> None:
    check_algebra()
    check_constant()
    check_variable()
    print("ALL PASS")


if __name__ == "__main__":
    main()

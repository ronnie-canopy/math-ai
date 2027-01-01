"""Many eigenvalues at a fixed size of the coefficients, by gluing copies (Proposition IV.4.1(ii)).

Proposition 2.9(i) bounds the number N of eigenvalues by c_1 + c_2 a M. Part (ii):
N copies of one pair with an eigenvalue, each retuned in three real parameters and placed at gaps l, have N eigenvalues;
with l = (2 log N + C) / gamma this is proved, so a M <= C N log(N + 1).
    The single copy is the even pair of the note after Proposition 2.2,
    q_1 = s beta(x/b), p = t beta(x/b) + u (x/b) beta(x/b),   b = 3/2,
with the eigenvalue lam_0 = -19.5957892927 at s = 36.0844744518, t = 2, u = 0 (proved there in ball arithmetic).

In the coordinates (c_1, c_2, c_3) of psi = c_1 e^(zeta t) + c_2 e^(i k t) + c_3 e^(-conj(zeta) t), t = x - (edge), the
solution that decays at -infinity is e_1 left of the first copy, the one that decays at +infinity is e_3 right of the
last; lam is an eigenvalue if and only if the two lines agree at one (every) point. The residual used here is the cross
product of the two unit jets at the right edge of copy j (six real numbers, of rank three on the null cone of B).

 A. One copy: the first column (d, alpha, beta) of the transfer matrix at lam_0 has d = alpha = 0; the coordinate
    gamma = (Im(zeta^2 d conj(beta)) / |beta|^2, alpha / beta) of Theorem 2.12 has an invertible 3 x 3 derivative in
    (s, t, u) (the hypothesis of the proof, here for a family of three explicit directions), and d'(lam_0) != 0.
 B. The coupling: copies solved one by one (eigenvalues lam_j), glued at gaps l = 1, ..., 4 without retuning. The
    residual falls like exp(-rate l); the proof needs rate >= gamma = Re zeta.
 C. Chains of N = 2, 4, 8 copies at gap 1, retuned by Newton's method (Jacobian by differences, copy by copy). Then the
    eigenvalues are checked independently: the decaying solutions from both ends, integrated by DOP853 through the whole
    glued pair, are parallel at the centre of every copy. M, a M and N / (a M).
 D. (`--big`, slow) N = 16, 32, 64 at gap 1; on the Mac mini about 2, 10 and 60 minutes.

Trap: copies that touch (gap 0) are coupled too strongly: Newton's method leaves the neighbourhood. Order the
eigenvalues by the golden ratio (k phi mod 1), so that neighbouring copies have eigenvalues far apart.
"""

import sys
import time

import numpy as np
from lax3 import rhs, zeta_plus
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.optimize import least_squares

B_HALF = 1.5  # each copy has support in [-b, b]
LAM0, S0 = -19.5957892927443, 36.0844744517989  # the certified eigenvalue (t = 2, u = 0)
NSTEP = 1500
XS = np.linspace(-B_HALF, B_HALF, 2 * NSTEP + 1)  # RK4 nodes and midpoints
TT = XS / B_HALF
INSIDE = np.abs(TT) < 1
GAP = 1 - np.where(INSIDE, TT * TT, 0.5)
BUMP = np.where(INSIDE, np.exp(1 - 1 / GAP), 0.0)
DBUMP = np.where(INSIDE, BUMP * (-2 * TT / GAP**2), 0.0) / B_HALF
GOLDEN = (np.sqrt(5) - 1) / 2


def bump(t: float) -> float:
    return float(np.exp(1 - 1 / (1 - t * t))) if abs(t) < 1 else 0.0


def dbump(t: float) -> float:
    return bump(t) * (-2 * t / (1 - t * t) ** 2) if abs(t) < 1 else 0.0


def transfer(lam: float, c: np.ndarray) -> np.ndarray:
    """Transfer matrix of the jets (psi, psi', psi'') from -b to b for the copy with parameters c = (s, t, u),
    by RK4."""
    s, t, u = c
    q1 = s * BUMP
    a20 = -1j * lam - 1j * (t * BUMP + u * TT * BUMP) - 0.5 * s * DBUMP
    h = 2 * B_HALF / NSTEP
    m = np.eye(3, dtype=complex)

    def f(k: int, m: np.ndarray) -> np.ndarray:
        return np.array([m[1], m[2], a20[k] * m[0] - q1[k] * m[1]])

    for i in range(NSTEP):
        f1 = f(2 * i, m)
        f2 = f(2 * i + 1, m + h / 2 * f1)
        f3 = f(2 * i + 1, m + h / 2 * f2)
        f4 = f(2 * i + 2, m + h * f3)
        m = m + h / 6 * (f1 + 2 * f2 + 2 * f3 + f4)
    return m


def roots(lam: float) -> np.ndarray:
    zeta = zeta_plus(lam)
    return np.array([zeta, 1j * float(np.cbrt(lam)), -np.conj(zeta)])


def free(lam: float, length: float) -> np.ndarray:
    return expm(length * np.array([[0, 1, 0], [0, 0, 1], [-1j * lam, 0, 0]], dtype=complex))


def combine(lams: list[float], mats: list[list[np.ndarray]], gap: float) -> np.ndarray:
    """mats[j][i] = transfer matrix of copy i at lam_j. The cross products of the unit decaying jets at copy j."""
    n = len(mats[0])
    out = []
    for j, lam in enumerate(lams):
        r = roots(lam)
        fr = free(lam, gap)
        u = np.array([1, r[0], r[0] ** 2])
        for i in range(j + 1):
            u = mats[j][i] @ (fr @ u if i else u)
            u /= np.linalg.norm(u)
        v = np.array([1, r[2], r[2] ** 2])
        for i in range(n - 1, j, -1):
            v = np.linalg.solve(fr, np.linalg.solve(mats[j][i], v))
            v /= np.linalg.norm(v)
        w = np.cross(u, v)
        out += [w.real, w.imag]
    return np.concatenate(out)


def one_copy(lam: float) -> np.ndarray:
    """Parameters (s, t, u) of a single copy with the eigenvalue lam, from the certified one."""
    sol = least_squares(lambda c: combine([lam], [[transfer(lam, c)]], 0.0), [S0, 2.0, 0.0], xtol=1e-15, ftol=1e-15,
                        gtol=1e-15)
    return sol.x


def eigenvalues(n: int, spread: float = 3.0) -> list[float]:
    return [LAM0 + spread * (((k * GOLDEN) % 1.0) - 0.5) for k in range(n)]


def size_m(c: np.ndarray) -> float:
    s, t, u = c
    return float(max(np.max(np.abs(s * BUMP)) ** 0.5,
                     (np.max(np.abs(s * DBUMP)) + np.max(np.abs(t * BUMP + u * TT * BUMP))) ** (1 / 3)))


def chain(n: int, gap: float) -> tuple[list[float], np.ndarray, np.ndarray, float, int]:
    """Newton's method for the 3 n parameters; returns lams, the start, the solution, the residual, the steps."""
    lams = eigenvalues(n)
    x = np.concatenate([one_copy(lam) for lam in lams])
    start = x.copy()
    for step in range(12):
        cs = x.reshape(n, 3)
        mats = [[transfer(lam, c) for c in cs] for lam in lams]
        r = combine(lams, mats, gap)
        if np.max(np.abs(r)) < 1e-9:
            return lams, start, x, float(np.max(np.abs(r))), step
        jac = np.zeros((r.size, 3 * n))
        e = 1e-6
        for i in range(n):  # the parameters of copy i enter only through its own transfer matrices
            for k in range(3):
                plus, minus = cs[i].copy(), cs[i].copy()
                plus[k] += e
                minus[k] -= e
                mp = [row[:i] + [transfer(lam, plus)] + row[i + 1:] for lam, row in zip(lams, mats, strict=True)]
                mm = [row[:i] + [transfer(lam, minus)] + row[i + 1:] for lam, row in zip(lams, mats, strict=True)]
                jac[:, 3 * i + k] = (combine(lams, mp, gap) - combine(lams, mm, gap)) / (2 * e)
        x = x + np.linalg.lstsq(jac, -r, rcond=1e-10)[0]
    raise AssertionError(f"no convergence for N = {n}, gap {gap}: residual {np.max(np.abs(r)):.1e}")


def first_column(lam: float, c: np.ndarray) -> np.ndarray:
    """(d, alpha, beta): the solution that is e^(zeta (x + b)) left of the copy, in exponentials at x = b."""
    jet = transfer(lam, c) @ np.array([1, roots(lam)[0], roots(lam)[0] ** 2])
    return np.linalg.solve(np.vander(roots(lam), 3, increasing=True).T, jet)


def gamma(lam: float, c: np.ndarray) -> np.ndarray:
    d, alpha, beta = first_column(lam, c)
    zeta = zeta_plus(lam)
    ratio = alpha / beta
    return np.array([(zeta**2 * d * np.conj(beta)).imag / abs(beta) ** 2, ratio.real, ratio.imag])


def part_a() -> None:
    print("== A: one copy, the certified eigenvalue and the three directions")
    c0 = np.array([S0, 2.0, 0.0])
    d, alpha, beta = first_column(LAM0, c0)
    print(f"   lam_0 = {LAM0}: |d / beta| = {abs(d / beta):.1e}, |alpha / beta| = {abs(alpha / beta):.1e}")
    assert abs(d / beta) < 1e-8 and abs(alpha / beta) < 1e-8
    svs = []
    for e in (1e-4, 1e-5):  # RK4 makes gamma accurate to about 1e-9, so the difference quotients to about 1e-9 / e
        jac = np.array([(gamma(LAM0, c0 + e * row) - gamma(LAM0, c0 - e * row)) / (2 * e) for row in np.eye(3)]).T
        svs.append(np.linalg.svd(jac, compute_uv=False))
        print(f"   derivative of gamma in (s, t, u), step {e:.0e}: singular values {np.array2string(svs[-1], precision=4)}")
    assert svs[1][-1] > 10 * 1e-9 / 1e-5 and abs(svs[0][-1] - svs[1][-1]) < 0.05 * svs[1][-1]
    e = 1e-5
    dl = (first_column(LAM0 + e, c0)[0] - first_column(LAM0 - e, c0)[0]) / (2 * e)
    dg = (gamma(LAM0 + e, c0) - gamma(LAM0 - e, c0)) / (2 * e)
    print(f"   d'(lam_0) = {dl:.4e} (|d'/beta| = {abs(dl / beta):.3f}), d gamma / d lam = {np.array2string(dg, precision=4)}")
    assert abs(dl / beta) > 1e-2


def part_b() -> None:
    print("\n== B: the coupling of copies solved one by one, against the gap")
    lams = eigenvalues(3)
    cs = [one_copy(lam) for lam in lams]
    gaps = np.array([1.0, 2.0, 3.0, 4.0])
    res = []
    for gap in gaps:
        mats = [[transfer(lam, c) for c in cs] for lam in lams]
        res.append(np.max(np.abs(combine(lams, mats, gap))))
        print(f"   gap {gap:.0f}: residual {res[-1]:.2e}")
    rate = -np.polyfit(gaps, np.log(res), 1)[0]
    rate_proof = min(zeta_plus(lam).real for lam in lams)
    print(f"   fitted rate {rate:.3f}; gamma = min Re zeta = {rate_proof:.3f}")
    assert rate > 0.9 * rate_proof


def verify(lams: list[float], x: np.ndarray, gap: float) -> float:
    """The decaying solutions from both ends, by DOP853 through the glued pair, at the centre of every copy."""
    n = len(lams)
    cs = x.reshape(n, 3)
    period = 2 * B_HALF + gap
    centres = period * np.arange(n)

    def which(y: float) -> int:
        return int(np.clip(np.rint(y / period), 0, n - 1))

    def q1(y: float) -> float:
        i = which(y)
        return cs[i][0] * bump((y - centres[i]) / B_HALF)

    def dq1(y: float) -> float:
        i = which(y)
        return cs[i][0] / B_HALF * dbump((y - centres[i]) / B_HALF)

    def p(y: float) -> float:
        i = which(y)
        t = (y - centres[i]) / B_HALF
        return (cs[i][1] + cs[i][2] * t) * bump(t)

    pot = (q1, dq1, p, lambda y: 0.0)
    left, right = -B_HALF, centres[-1] + B_HALF
    worst = 0.0
    for j, lam in enumerate(lams):
        r = roots(lam)
        opts = {"args": (-1j * lam, pot), "rtol": 1e-12, "atol": 1e-14, "method": "DOP853"}
        u = solve_ivp(rhs, (left, centres[j]), np.array([1, r[0], r[0] ** 2], dtype=complex), **opts).y[:, -1]
        v = solve_ivp(rhs, (right, centres[j]), np.array([1, r[2], r[2] ** 2], dtype=complex), **opts).y[:, -1]
        worst = max(worst, float(np.linalg.norm(np.cross(u / np.linalg.norm(u), v / np.linalg.norm(v)))))
    return worst


def part_c(sizes: tuple[int, ...] = (2, 4, 8), gap: float = 1.0) -> None:
    print(f"\n== {'C' if sizes[0] < 16 else 'D'}: chains of copies at gap {gap:g}, retuned")
    for n in sizes:
        t0 = time.time()
        lams, start, x, res, steps = chain(n, gap)
        worst = verify(lams, x, gap)
        a = (n * 2 * B_HALF + (n - 1) * gap) / 2
        m = max(size_m(c) for c in x.reshape(n, 3))
        print(f"   N = {n:2d}: residual {res:.1e} after {steps} Newton steps, retuning {np.max(np.abs(x - start)):.2e};"
              f" DOP853: |u x v| <= {worst:.1e};  a = {a:.2f}, M = {m:.4f}, a M = {a * m:.1f}, N/(a M) = {n / (a * m):.4f}"
              f"  ({time.time() - t0:.0f} s)")
        assert res < 1e-9 and worst < 1e-7 and m < 6.1


def main() -> None:
    part_a()
    part_b()
    part_c()
    if "--big" in sys.argv:
        part_c(sizes=(16, 32, 64))
    print("\nALL PASS")


if __name__ == "__main__":
    main()

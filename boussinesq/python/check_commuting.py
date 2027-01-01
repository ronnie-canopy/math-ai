"""A symmetric operator Q that commutes with H = i L_3, and xi = 1/2 where its three eigenvalues are real.

Paper 2, Lemma 5.3 and Proposition 5.4. Let Q be a formally symmetric differential operator with [Q, H] = 0. On the
three-dimensional space ker(H - lam), Q acts on the jets (u, u', u'') at x as a matrix J(x, lam). Then
    conj(J(x, conj(lam)))^T Bm(x) = Bm(x) J(x, lam),       Bm = [[q_1, 0, 1], [0, -1, 0], [1, 0, 0]],
which says B(Q u, v) = B(u, Q v) for H u = lam u, H v = conj(lam) v, with the Lagrange form B of Lemma 2.2. The
characteristic polynomial det(eta - J) does not depend on x and is real for real lam. Where its three roots are real
and distinct, the common eigenfunctions are orthogonal for B, exactly one of them has B(psi, psi) > 0, and
    G_H(x, x, lam + i0) = i |psi(x)|^2 / B(psi, psi),       xi(lam, x) = 1/2.

Two examples, with W(x) = wp(x + omega_3), which is real, smooth and periodic:
 1. genus 4:  q_1 = -24 W, q_0 = 0,  Q = i P_5,
    P_5 = d^5 - 40 W d^3 - 60 W' d^2 + (40 W^2 + 38 g2) d + 160 W W'.
 2. genus 1 with q_0 not constant:  q_1 = -3 W + (3/4) gamma^2,  q_0 = i p,  p = -(gamma/2) q_1 + p0,
    Q = d^2 + (2/3) q_1 + i gamma d.

Part A is exact (sympy, with wp'' = 6 wp^2 - g2/2 and wp'^2 = 4 wp^3 - g2 wp - g3): [Q, H] = 0, Q = Q^*, the
identity above, and the curve. Part B is numerical: the Green's function from the monodromy matrix against the
formula, and xi = 1/2 exactly on the set where the cubic has three real roots.
"""

import itertools
from collections.abc import Callable
from dataclasses import dataclass

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

w, wp, g2, g3, lam, gam, p0, eta = sp.symbols("w wp g2 g3 lam gamma p0 eta", real=True)
Op = list[sp.Expr]  # coefficients of a differential operator, index = power of d/dx


def red(f: sp.Expr) -> sp.Expr:
    """Reduce powers of wp' by wp'^2 = 4 wp^3 - g2 wp - g3."""
    out = sp.Integer(0)
    for (k,), c in sp.Poly(sp.expand(f), wp).terms():
        out += c * (4 * w**3 - g2 * w - g3) ** (k // 2) * wp ** (k % 2)
    return sp.expand(out)


def d(f: sp.Expr) -> sp.Expr:
    return red(sp.diff(f, w) * wp + sp.diff(f, wp) * (6 * w**2 - g2 / 2))


def compose(a: Op, b: Op) -> Op:
    out: Op = [sp.Integer(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            der = bj
            for k in range(i + 1):  # d^i b_j = sum_k C(i, k) b_j^(k) d^(i - k)
                out[i - k + j] += sp.binomial(i, k) * ai * der
                der = d(der)
    return [red(c) for c in out]


def commutator(a: Op, b: Op) -> Op:
    return [red(x - y) for x, y in zip(compose(a=a, b=b), compose(a=b, b=a), strict=True)]


def adjoint(a: Op) -> Op:
    """Formal adjoint: sum_k (-1)^k d^k conj(a_k)."""
    out: Op = [sp.Integer(0)] * len(a)
    for k, ak in enumerate(a):
        power: Op = [sp.Integer(0)] * k + [sp.Integer(-1) ** k]
        for j, c in enumerate(compose(a=power, b=[sp.conjugate(ak)])):
            out[j] += c
    return [red(c) for c in out]


def jet_matrix(q: Op, h: Op) -> sp.Matrix:
    """Matrix of Q on the jets (u, u', u'') of the solutions of h u = 0, h of order three."""
    comp = sp.Matrix([[0, 1, 0], [0, 0, 1], [-h[0] / h[3], -h[1] / h[3], -h[2] / h[3]]])
    rows = [sp.Matrix([[1, 0, 0]])]
    for _ in range(len(q) - 1):
        rows.append((rows[-1].applyfunc(d) + rows[-1] * comp).applyfunc(red))
    rho = sp.zeros(1, 3)
    for qk, rk in zip(q, rows, strict=True):
        rho += qk * rk
    out = [rho.applyfunc(red)]
    for _ in range(2):
        out.append((out[-1].applyfunc(d) + out[-1] * comp).applyfunc(red))
    return sp.Matrix.vstack(*out)


@dataclass(frozen=True)
class Example:
    name: str
    q1: sp.Expr
    p: sp.Expr
    q: Op
    params: dict[sp.Symbol, float]


IMAG = sp.I
EX1 = Example(name="genus 4: q_1 = -24 W, q_0 = 0, Q = i P_5",
              q1=-24 * w, p=sp.Integer(0),
              q=[IMAG * 160 * w * wp, IMAG * (40 * w**2 + 38 * g2), -IMAG * 60 * wp, -IMAG * 40 * w, sp.Integer(0),
                 IMAG],
              params={})
Q1_2 = -3 * w + sp.Rational(3, 4) * gam**2
EX2 = Example(name="genus 1: q_1 = -3 W + (3/4) gamma^2, p = -(gamma/2) q_1 + p0, Q = P_2 + i gamma d",
              q1=Q1_2, p=-gam / 2 * Q1_2 + p0,
              q=[sp.Rational(2, 3) * Q1_2, IMAG * gam, sp.Integer(1)],
              params={gam: 0.8, p0: 0.3})

E1, E2, E3 = 1.2, -0.2, -1.0
G2: float = -4 * (E1 * E2 + E1 * E3 + E2 * E3)
G3: float = 4 * E1 * E2 * E3
PERIOD: float = float(2 * mp.quad(lambda s: 1 / mp.sqrt((s**2 + E1 - E2) * (s**2 + E1 - E3)), [0, mp.inf]))
EPS: float = 1e-7


def exact_part(ex: Example) -> tuple[sp.Matrix, sp.Expr]:
    """Part A. Returns the jet matrix J(w, wp, lam) and the characteristic polynomial in eta."""
    q0 = IMAG * ex.p
    h: Op = [IMAG * (d(ex.q1) / 2 + q0) - lam, IMAG * ex.q1, sp.Integer(0), IMAG]  # H - lam
    assert all(c == 0 for c in commutator(a=ex.q, b=h)), "[Q, H] = 0"
    assert all(red(x - y) == 0 for x, y in zip(adjoint(a=ex.q), ex.q, strict=True)), "Q = Q^*"
    assert all(red(x - y) == 0 for x, y in zip(adjoint(a=h), h, strict=True)), "H = H^*"
    jm = jet_matrix(q=ex.q, h=h)
    bm = sp.Matrix([[ex.q1, 0, 1], [0, -1, 0], [1, 0, 0]])
    diff = (jm.conjugate().T * bm - bm * jm).applyfunc(red)  # lam is a real symbol: this is conj(J(conj(lam)))^T
    assert diff == sp.zeros(3, 3), "B(Q u, v) = B(u, Q v)"
    char = red((eta * sp.eye(3) - jm).det())
    assert not char.has(w) and not char.has(wp), "the curve does not depend on x"
    assert sp.im(char) == 0, "real for real lam"
    print(f"   [Q, H] = 0, Q = Q^*, conj(J)^T Bm = Bm J: exact.  det(eta - J) = {sp.collect(char, eta)}")
    return jm, char


def run(ex: Example) -> None:
    print(f"\n== {ex.name}")
    jm, char = exact_part(ex=ex)
    subs = {g2: G2, g3: G3, **ex.params}
    jet_fn = sp.lambdify((w, wp, lam), jm.subs(subs), "numpy")
    char_num = sp.Poly(char.subs(subs), eta)
    cubic: Callable[[complex], np.ndarray] = sp.lambdify(lam, char_num.all_coeffs(), "numpy")
    disc = sp.Poly(sp.discriminant(char, eta).subs(subs), lam)  # exact discriminant first, numbers afterwards
    edges = sorted(float(r) for r in disc.nroots(n=30, maxsteps=200) if abs(sp.im(r)) < 1e-12)
    q1_fn, dq1_fn, p_fn = (sp.lambdify((w, wp), f.subs(subs), "numpy") for f in (ex.q1, d(ex.q1), ex.p))

    def rhs(x: float, v: np.ndarray, z: complex) -> np.ndarray:
        w0, w1, m = v[0].real, v[1].real, v[2:].reshape(3, 3)
        a = np.array([[0, 1, 0], [0, 0, 1], [z - 1j * p_fn(w0, w1) - 0.5 * dq1_fn(w0, w1), -q1_fn(w0, w1), 0]],
                     dtype=complex)
        return np.concatenate([[w1, 6 * w0**2 - G2 / 2], (a @ m).ravel()])

    def state(x0: float) -> tuple[float, float]:
        s = solve_ivp(lambda x, v: [v[1], 6 * v[0] ** 2 - G2 / 2], (0, x0), [E3, 0.0], rtol=1e-13, atol=1e-14,
                      method="DOP853")
        return float(s.y[0, -1]), float(s.y[1, -1])

    def floquet(lam0: complex, x0: float) -> tuple[np.ndarray, np.ndarray]:
        w0, w1 = state(x0=x0)
        v0 = np.concatenate([[w0, w1], np.eye(3).ravel()]).astype(complex)
        s = solve_ivp(rhs, (x0, x0 + PERIOD), v0, args=(-1j * lam0,), rtol=1e-12, atol=1e-13, method="DOP853")
        return np.linalg.eig(s.y[2:, -1].reshape(3, 3))

    def lagrange(u: np.ndarray, v: np.ndarray, x0: float) -> complex:
        bm = np.array([[q1_fn(*state(x0=x0)), 0, 1], [0, -1, 0], [1, 0, 0]], dtype=complex)
        return complex(np.conj(v) @ bm @ u)

    def eigenvalue(vec: np.ndarray, lam0: complex, x0: float) -> tuple[complex, float]:
        """Eigenvalue of Q on a solution with the given jet, and the relative residual."""
        jv = jet_fn(*state(x0=x0), lam0) @ vec
        e = complex(np.vdot(vec, jv) / np.vdot(vec, vec))
        return e, float(np.linalg.norm(jv - e * vec) / np.linalg.norm(jv))

    x0 = 0.37
    print("   1. Floquet solutions are eigenfunctions of Q; the solution that decays at -infinity at lam and the one")
    print("      that decays at +infinity at conj(lam) have conjugate eigenvalues")
    for lam0 in (0.4 + 0.3j, -2.5 + 0.2j, 7 + 1j):
        ev, er = floquet(lam0=lam0, x0=x0)
        evc, erc = floquet(lam0=np.conj(lam0), x0=x0)
        roots = np.roots(cubic(lam0))
        res = 0.0
        for j in range(3):
            e, r = eigenvalue(vec=er[:, j], lam0=lam0, x0=x0)
            res = max(res, r, float(np.min(np.abs(roots - e)) / (1 + abs(e))))
        e_minus, _ = eigenvalue(vec=er[:, int(np.argmax(np.abs(ev)))], lam0=lam0, x0=x0)
        e_plus, _ = eigenvalue(vec=erc[:, int(np.argmin(np.abs(evc)))], lam0=np.conj(lam0), x0=x0)
        print(f"      lam = {lam0!s:>10}  residual {res:.1e}   eta_- = {e_minus:.6f}   conj(eta of chi_+) = {np.conj(e_plus):.6f}")
        assert res < 1e-6 and abs(e_minus - np.conj(e_plus)) < 1e-6 * (1 + abs(e_minus))

    print(f"   2. real lam; the number of real eta changes at the real roots of the discriminant: {np.round(edges, 6)}")
    inner = [a + t * (b - a) for a, b in itertools.pairwise(edges) for t in (0.2, 0.5, 0.8)]
    lams = np.sort(np.concatenate([np.linspace(1.15 * edges[0] - 1, 1.15 * edges[-1] + 1, 41), inner]))
    worst_in, min_out, n_in, worst_formula, worst_orth = 0.0, 1.0, 0, 0.0, 0.0
    for lam0 in lams:
        if min(abs(lam0 - e) for e in edges) < 1e-2:
            continue
        roots = np.roots(cubic(float(lam0)))
        three_real = bool(np.all(np.abs(roots.imag) < 1e-9))
        ev, er = floquet(lam0=complex(lam0, EPS), x0=x0)
        on_circle = int(np.sum(np.abs(np.abs(ev) - 1) < 1e-4))
        assert on_circle == (3 if three_real else 1), (lam0, ev)
        inv = np.linalg.inv(er)
        grow = int(np.argmax(np.abs(ev)))
        green = complex(-1j * sum(er[0, j] * inv[j, 2] for j in range(3) if j != grow))
        xi = float(np.angle(green) / np.pi)
        if not three_real:
            min_out = min(min_out, abs(xi - 0.5))
            continue
        n_in += 1
        worst_in = max(worst_in, abs(xi - 0.5))
        _, vecs = np.linalg.eig(jet_fn(*state(x0=x0), float(lam0)))  # no differential equation here: algebra only
        forms = [lagrange(u=vecs[:, j], v=vecs[:, j], x0=x0).real for j in range(3)]
        assert sum(f > 0 for f in forms) == 1, forms
        for j, k in itertools.combinations(range(3), 2):
            scale = float(np.sqrt(abs(forms[j] * forms[k])))
            worst_orth = max(worst_orth, abs(lagrange(u=vecs[:, j], v=vecs[:, k], x0=x0)) / scale)
        pos = int(np.argmax(forms))
        formula = 1j * abs(vecs[0, pos]) ** 2 / forms[pos]
        worst_formula = max(worst_formula, abs(green - formula) / abs(formula))
    print(f"      {n_in} values of lam with three real eta: |xi - 1/2| <= {worst_in:.1e}; exactly one B(psi, psi) > 0;")
    print(f"      B-orthogonality {worst_orth:.1e}; G_H(lam + i0) against i |psi|^2 / B(psi, psi): {worst_formula:.1e}")
    print(f"      {len(lams) - n_in} values outside: three or one multiplier on the unit circle as predicted, min |xi - 1/2| = {min_out:.3f}")
    assert n_in >= 5 and worst_in < 1e-5 and worst_formula < 1e-5 and worst_orth < 1e-6


if __name__ == "__main__":
    for example in (EX1, EX2):
        run(ex=example)
    print("\nALL PASS")

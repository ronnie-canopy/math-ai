"""The absolutely continuous spectrum of H from the boundary lines of the Weyl solutions (Theorem I.5.1 and Corollary
III.2.6).

For Im z > 0 let v, u be the jets at 0 of psi_- (spanning N_-(z)) and chi (spanning N_+(conj z)), beta = B(v, u).
The jets in x and x' at 0 of the kernel (G(x, x', z) - conj G(x', x, z)) / (2i) form the matrix
    K(z) = (1/2) (v u^* / beta + u v^* / conj(beta) - B^-1),       B = [[q_1, 0, 1], [0, -1, 0], [1, 0, 0]],
and at a real energy E the absolutely continuous part of H is multiplication by E on L^2(R, C^3; K(E + i0) dE / pi).
So the multiplicity is rank K(E + i0) = rank(P + P^dagger - 1), P the projection on [v] along the B-complement of [u]:
    3 if [v] = [u] (then inside the ball D of B-positive lines),
    1 + (number of the lines [v], [u] inside D) otherwise; never 0.

 A. Exact (sympy, rational jets): the rank of P + P^dagger - 1 in the four configurations (both lines null, one null,
    both positive and distinct, equal and positive), and for a form of signature (1, 1) (the Schroedinger case:
    rank = number of lines inside the disc, that is of half-line m-functions with Im m > 0).
 B. Constant coefficients q_1 = 12 (closed form): K(E + i0) / pi equals the Fourier density
    (1/2 pi) sum_k j_k j_k^* / |3 k^2 - 12| over the real roots of k^3 - 12 k = E, j_k = (1, i k, -k^2);
    rank 3 at E = 5,
    -3 and rank 1 at E = 20.
 C. Smooth step q_1 = 6 (1 -+ tanh x) and a bump q_1 = 12 exp(-x^2) (no closed form; lines by integrating the dominant
    direction from -+60): at E = 5 the step has one line inside D and rank 2 (two bounded solutions), the bump rank 1;
    at E = 20 both have rank 1. The small eigenvalues fall like eps.
 D. Quasi-periodic coefficients of `check_kotani.py`: at E = 5 (gamma = 0) the three eigenvalues of K stay away from 0
    as eps decreases (multiplicity three, Corollary III.2.6),
    at E = 25 (gamma > 0) two of them tend to 0 (multiplicity one).
 E. Numerically, K is positive definite for 2000 random pairs of lines inside D (proved by congruence).
    Part A checks the congruence exactly, including differently scaled equal lines.
"""

import numpy as np
import sympy as sp
from check_ergodic import BETA, make_pot
from check_kotani import bform, dominant_line
from parallel import pmap


def b_mat(q1: float) -> np.ndarray:
    return np.array([[q1, 0, 1], [0, -1, 0], [1, 0, 0]], dtype=complex)


def kmat(v: np.ndarray, u: np.ndarray, q1: float) -> np.ndarray:
    beta = bform(v, u, q1)
    return 0.5 * (np.outer(v, u.conj()) / beta + np.outer(u, v.conj()) / np.conj(beta) - np.linalg.inv(b_mat(q1)))


# ---------------------------------------------------------------- A
def exact_rank(bm: sp.Matrix, v: sp.Matrix, u: sp.Matrix) -> int:
    def form(a, b):  # B(a, b) = b^* B a
        return sp.nsimplify(sp.expand((b.H * bm * a)[0]))

    beta = form(v, u)
    assert beta != 0
    p = v * (u.H * bm) / beta
    pd = u * (v.H * bm) / sp.conjugate(beta)
    q = sp.eye(bm.shape[0]) - p
    k = (v*u.H/beta + u*v.H/sp.conjugate(beta) - bm.inv())/2
    diff = 2*bm*k*bm - (p.H*bm*p - q.H*bm*q)
    assert diff.applyfunc(sp.simplify).is_zero_matrix
    return (p + pd - sp.eye(bm.shape[0])).applyfunc(sp.simplify).rank()


def part_a() -> None:
    print("== A: exact ranks of P + P^dagger - 1")
    i = sp.I
    q1 = sp.Rational(3)
    bm = sp.Matrix([[q1, 0, 1], [0, -1, 0], [1, 0, 0]])

    def jet(a, b, c, t):  # B(jet, jet) = q1 - a^2 - b^2 + 2 c
        return sp.Matrix([1, a + i * b, c + i * t])

    null1, null2 = jet(1, 2, sp.Rational(1, 1), 5), jet(-2, 1, 1, -1)  # c = (a^2 + b^2 - q1)/2
    pos1, pos2 = jet(1, 0, 2, 1), jet(0, 1, 3, -2)
    for (v, u), want, label in (((null1, null2), 1, "both null"), ((pos1, null2), 2, "v inside D, u null"),
                                ((null1, pos2), 2, "v null, u inside D"), ((pos1, pos2), 3, "both inside D, distinct"),
                                ((pos1, 3 * pos1), 3, "equal, inside D")):
        bvv, buu = sp.expand((v.H * bm * v)[0]), sp.expand((u.H * bm * u)[0])
        r = exact_rank(bm, v, u)
        print(f"   {label:24s}: B(v,v) = {bvv}, B(u,u) = {buu}, rank = {r}")
        assert r == want
    # a form of signature (1, 1): the Schroedinger case
    j2 = sp.Matrix([[0, i], [-i, 0]])
    in1, in2 = sp.Matrix([1, -2 * i]), sp.Matrix([1, -3 * i])  # B(v, v) = 4 and 6 > 0
    on1, on2 = sp.Matrix([1, 2]), sp.Matrix([1, -5])  # real jets: null
    for (v, u), want, label in (((on1, on2), 0, "both on the circle"), ((in1, on2), 1, "one inside"),
                                ((in1, in2), 2, "both inside")):
        bvv = sp.expand((v.H * j2 * v)[0])
        r = exact_rank(j2, v, u)
        print(f"   signature (1,1), {label:18s}: B(v,v) = {bvv}, rank = {r}")
        assert r == want


# ---------------------------------------------------------------- B
def part_b() -> None:
    print("\n== B: constant coefficients q_1 = 12 against the Fourier density")
    c = 12.0
    for e, want in ((5.0, 3), (-3.0, 3), (20.0, 1)):
        z = e + 1e-9j
        rz, rzc = np.roots([1, 0, c, 1j * z]), np.roots([1, 0, c, 1j * np.conj(z)])
        v, u = rz[np.argmax(rz.real)], rzc[np.argmin(rzc.real)]
        k = kmat(np.array([1, v, v**2]), np.array([1, u, u**2]), c) / np.pi
        ks = [r.real for r in np.roots([1, 0, -c, -e]) if abs(r.imag) < 1e-9]
        f = sum(np.outer([1, 1j * r, -(r**2)], np.conj([1, 1j * r, -(r**2)])) / abs(3 * r**2 - c)
                for r in ks) / (2 * np.pi)
        ev = np.linalg.eigvalsh(k)
        rank = int(np.sum(ev > 1e-6))
        print(f"   E = {e:5.1f}: {len(ks)} real roots; max |K/pi - Fourier| = {np.abs(k - f).max():.1e}; eigenvalues of K/pi"
              f" {np.array2string(ev, precision=4)}; rank {rank}")
        assert np.abs(k - f).max() < 1e-7 and rank == want == len(ks)


# ---------------------------------------------------------------- C
def step(sign: float):
    return (lambda x: 6 * (1 - sign * np.tanh(x))), (lambda x: -6 * sign / np.cosh(x) ** 2), (lambda x: 0 * x), None


def bump():
    return (lambda x: 12 * np.exp(-(x**2))), (lambda x: -24 * x * np.exp(-(x**2))), (lambda x: 0 * x), None


POTS = {"step, q_1 = 12 on the left": lambda: step(1.0), "step, q_1 = 12 on the right": lambda: step(-1.0),
        "bump": bump}


def c_case(args: tuple) -> tuple:
    name, e, eps = args
    pot = POTS[name]()
    z = e + 1j * eps
    v = dominant_line(z, -60.0, pot)[0]
    u = dominant_line(np.conj(z), 60.0, pot)[0]
    q1 = float(pot[0](0.0))
    ev = np.linalg.eigvalsh(kmat(v, u, q1))
    return (*ev, bform(v, v, q1).real / np.linalg.norm(v) ** 2, bform(u, u, q1).real / np.linalg.norm(u) ** 2)


def part_c() -> None:
    print("\n== C: smooth step and bump (no closed form)")
    cases = [(n, e, eps) for n in POTS for e in (5.0, 20.0) for eps in (1e-2, 1e-3)]
    res = pmap(c_case, cases)
    want = {("step, q_1 = 12 on the left", 5.0): 2, ("step, q_1 = 12 on the right", 5.0): 2, ("bump", 5.0): 1}
    for j in range(0, len(cases), 2):
        name, e, _ = cases[j]
        r1, r2 = res[j], res[j + 1]
        ev1, ev2 = np.array(r1[:3]), np.array(r2[:3])
        small = ev2 < 0.2 * ev1  # eigenvalues that fall like eps
        rank = 3 - int(np.sum(small))
        print(f"   {name:28s} E = {e:4.1f}: eigenvalues of K at eps = 1e-2 {np.array2string(ev1, precision=5)},"
              f" 1e-3 {np.array2string(ev2, precision=5)}; B(v,v), B(u,u) (unit jets) = {r2[3]:.4f}, {r2[4]:.4f}; rank {rank}")
        assert rank == want.get((name, e), 1)
        assert rank == 1 + int(r2[3] > 0.1) + int(r2[4] > 0.1)


# ---------------------------------------------------------------- D
def d_case(args: tuple) -> np.ndarray:
    e, eps = args
    pot = make_pot(BETA, 0.3, 12.0)
    z = e + 1j * eps
    reach = 40.0 / eps
    v = dominant_line(z, -reach, pot)[0]
    u = dominant_line(np.conj(z), reach, pot)[0]
    return np.linalg.eigvalsh(kmat(v, u, float(pot[0](0.0))))


def part_d() -> None:
    print("\n== D: quasi-periodic coefficients of check_kotani.py")
    epss = (0.1, 0.03, 0.01)
    res = pmap(d_case, [(e, eps) for e in (5.0, 25.0) for eps in epss])
    for k, e in enumerate((5.0, 25.0)):
        evs = np.array(res[3 * k:3 * k + 3])
        print(f"   E = {e:4.1f}: eigenvalues of K for eps = 0.1, 0.03, 0.01:")
        for eps, ev in zip(epss, evs, strict=True):
            print(f"      {eps:5.2f}: {np.array2string(ev, precision=5)}")
        if e == 5.0:
            assert evs[-1].min() > 0.5 * evs[0].min() > 0  # all three stay: multiplicity three
        else:
            assert evs[-1][1] < 0.15 * evs[0][1] and evs[-1][0] < 0.15 * evs[0][0] and evs[-1][2] > 0.5 * evs[0][2]


# ---------------------------------------------------------------- E
def part_e() -> None:
    print("\n== E: positivity of K for random lines inside D (congruence test)")
    rng = np.random.default_rng(1)
    q1 = 2.0
    w, vec = np.linalg.eigh(b_mat(q1))
    ipos = int(np.argmax(w))
    pos = vec[:, ipos] / np.sqrt(w[ipos])
    negs = [vec[:, j] / np.sqrt(-w[j]) for j in range(3) if j != ipos]
    mins = []
    for _ in range(2000):
        zs = []
        for _ in range(2):
            zz = rng.normal(size=2) + 1j * rng.normal(size=2)
            zs.append(zz * rng.uniform(0, 1) / np.linalg.norm(zz))
        v, u = (pos + zz[0] * negs[0] + zz[1] * negs[1] for zz in zs)
        mins.append(np.linalg.eigvalsh(kmat(v, u, q1)).min())
    print(f"   smallest eigenvalue over 2000 pairs: {min(mins):.2e}")
    assert min(mins) > 0


def main() -> None:
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    print("\nALL PASS")


if __name__ == "__main__":
    main()

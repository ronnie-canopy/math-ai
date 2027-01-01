"""Every phase where all channels are open (notes/every-phase-odd.md, #218).

 1. For random maximal positive V, K = (P_V - P_{V^perp}) B^-1 / 2 is positive,
    2 K B is a reflection and det(2K) = 1/|det B|, for signatures (1,2), (3,2), (3,4) (n = 3, 5, 7);
 2. order three, periodic coefficients, energies with three channels: the exponent T_1 of the positive channel satisfies
    T_1(E + i eps)/eps -> 2 <e_1* K_V e_1> (spatial mean) = |dk_1/dE|, the reciprocal speed,
    so no density is left for singular spectra;
 3. order three, reflection principle: V(E + i eps) and U(E + i eps) approach the same line, linearly in eps,
 uniformly in the phase.
Tested against: the Floquet exponents by differences in the energy. Published special case: Kotani theory for n = 2.
Arithmetic: numpy; transfers from check_right_limits.py (Runge-Kutta, step 1/400).
Traps met: the generalized eigenvector must be chosen by the sign of the form, not by the order of the phases.
Run time: about 5 seconds on an M-series Mac.
"""

import numpy as np
from check_right_limits import EDGE, periodic, positive_mode, transfer
from lax3 import b_matrix


def projections(v: np.ndarray, b: np.ndarray) -> np.ndarray:
    return v @ np.linalg.inv(v.conj().T @ b @ v) @ v.conj().T @ b


def test_reflection() -> None:
    rng = np.random.default_rng(3)
    for p, q in ((1, 2), (3, 2), (3, 4)):
        n = p + q
        s = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        b = s.conj().T @ np.diag([1.0] * p + [-1.0] * q) @ s
        z = rng.normal(size=(q, p)) + 1j * rng.normal(size=(q, p))
        z *= 0.8 / np.linalg.norm(z, 2)
        pv = projections(np.linalg.inv(s) @ np.vstack([np.eye(p), z]), b)
        k = (2 * pv - np.eye(n)) @ np.linalg.inv(b) / 2
        low = np.linalg.eigvalsh((k + k.conj().T) / 2).min()
        err = max(np.abs((2 * k @ b) @ (2 * k @ b) - np.eye(n)).max(),
                  abs(np.linalg.det(2 * k) * abs(np.linalg.det(b)) - 1))
        assert low > 0 and err < 1e-8, (low, err)
    print("1. K > 0, reflection and determinant for n = 3, 5, 7")


def test_slope() -> None:
    e = np.array([-0.55, -0.2, 0.1, 0.45]) * EDGE
    q = periodic(0)[0]
    one = transfer(0, 1, e, periodic)
    v = positive_mode(one, q)
    # spatial mean of |psi|^2 for flux one: 2 <e_1* K_V e_1>
    m = 200
    mean, w = np.zeros(len(e)), v.copy()
    vals = [np.abs(w[:, 0]) ** 2]
    for j in range(m):
        w = np.einsum("eij,ej->ei", transfer(j / m, (j + 1) / m, e, periodic), w)
        vals.append(np.abs(w[:, 0]) ** 2)
    mean = np.trapezoid(np.array(vals), dx=1 / m, axis=0)
    d = 1e-4

    def phase(x: np.ndarray) -> np.ndarray:
        t = transfer(0, 1, x, periodic)
        u = positive_mode(t, q)
        return np.angle(np.einsum("ei,ij,ejk,ek->e", u.conj(), b_matrix(q), t, u))

    speed = np.abs(np.angle(np.exp(1j * (phase(e + d) - phase(e - d))))) / (2 * d)
    slopes = []
    for eps in (1e-2, 1e-3, 1e-4):
        ev = np.linalg.eigvals(transfer(0, 1, e + 1j * eps, periodic))
        slopes.append(np.log(np.abs(ev)).max(axis=1) / eps)
    print("2. T_1/eps at 1e-4:", slopes[-1].round(5), " mean:", mean.round(5), " dk/dE:", speed.round(5))
    assert np.max(np.abs(slopes[-1] - mean)) < 1e-3 and np.max(np.abs(speed - mean)) < 1e-4


def test_analytic() -> None:
    e = np.linspace(-0.6, 0.6, 7) * EDGE
    out = []
    for eps in (1e-2, 1e-3):
        worst = 0.0
        for x0 in np.linspace(0, 1, 9)[:-1]:
            b = b_matrix(periodic(x0)[0])
            ev, er = np.linalg.eig(transfer(x0, x0 + 1, e + 1j * eps, periodic))
            for i in range(len(e)):
                order = np.argsort(-np.abs(ev[i]))
                v = er[i][:, order[0]]
                # B-orthogonal to the two decaying solutions
                u = np.linalg.svd(er[i][:, order[1:]].conj().T @ b)[2][-1].conj()
                c = abs(u.conj() @ b @ v) ** 2 / ((v.conj() @ b @ v).real * (u.conj() @ b @ u).real)
                worst = max(worst, np.sqrt(max(c - 1, 0)))
        out.append(worst)
    print("3. largest distance of V and U over energies and phases at eps = 1e-2, 1e-3:",
          " ".join(f"{w:.2e}" for w in out))
    assert 5 < out[0] / out[1] < 20


if __name__ == "__main__":
    test_reflection()
    test_slope()
    test_analytic()
    print("all every-phase checks passed")

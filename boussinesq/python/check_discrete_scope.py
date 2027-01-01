"""Scoping checks for a discrete analogue of the Boussinesq Lax operator (notes/discrete-analogue.md).

Four claims of the note are tested numerically (numpy, double precision, tolerances 1e-9 unless stated).

A. Self-adjoint lattice operators have no chirality.  For H = sum_{|j|<=k} c_j(n) S^j self-adjoint and periodic,
   at nonreal z exactly k Floquet multipliers lie inside the unit circle (the continuum operator i d^3 has the split
   1 : 2).  At real E the multipliers are closed under w -> 1/conj(w), and the signs of regular crossing
   velocities sum to zero.  Tested for k = 1, 2, 3 and random complex coefficients of period 1 to 4.

B. The trigonal operator L = S^{-1} + b + c S + d S^2 ... is written here as
   (L psi)(n) = psi(n+1) + b(n) psi(n) + c(n) psi(n-1) + d(n) psi(n-2), d != 0, span [-2, 1].
   Its solution space is three dimensional; for large abs(z) one multiplier is large and two are small.
   Periodic Green's function on the diagonal, the discrete counterpart of Paper 0, Theorem 4.1 for P = S^N:
       G(m, m; z) = (Pi_s(m+1))_{21} = -adj(w_u - M(m+1))_{21} / F_w(z, w_u),
   with M(m+1) the monodromy on (psi(n), psi(n-1), psi(n-2)) from n = m+1, Pi_s its spectral projection onto
   abs(w) < 1, w_u the single multiplier outside the unit circle and F(z, w) = det(w - M).  Compared with the
   Bloch integral (1/2pi) int [(L(theta) - z)^{-1}]_{mm} d theta (trapezoidal rule, exponentially convergent).

C. A unitary walk with index one, U = C(n) diag(S^2, S^{-1}) on l^2(Z; C^2), (U psi)(n) = C_n (psi_1(n-2), psi_2(n+1)).
   Kitaev's flux sum over the half line equals 1 for any unitary coins (Asch-Bourget-Joye, J. Math. Phys. 61 (2020),
   Remark 2.3).  For nonzero diagonal coin entries and nonzero lambda the solution space has dimension three; for
   abs(lambda) = 1 the multipliers are closed under w -> 1/conj(w), one or three are unimodular,
   each is an eigenphase crossing of the Bloch matrix,
   and the sum of the signs of regular crossing velocities equals the winding number +-1 of det U(theta).
    For abs(lambda) < 1 the split
   of the multipliers about the unit circle is 1 : 2 (or 2 : 1), as for the continuum operator i d^3 at nonreal z.

Traps: the Bloch matrix of a span [-a, b] operator with period N < a + b has wrapped entries that must be added, not
overwritten; multipliers of the Floquet monodromy are those of the shift by N, so compare with exp(i theta).
"""

from __future__ import annotations

import numpy as np

RNG = np.random.default_rng(20261220)
TOL = 1e-9


def bloch_matrix(coef: dict[int, np.ndarray], N: int, theta: float) -> np.ndarray:
    """N x N Bloch matrix of (A psi)(n) = sum_j coef[j][n mod N] psi(n + j) on psi(n + N) = e^{i theta} psi(n)."""
    A = np.zeros((N, N), dtype=complex)
    for j, cj in coef.items():
        for n in range(N):
            m = n + j
            A[n, m % N] += cj[n % N] * np.exp(1j * theta * (m // N))
    return A


def multipliers_from_symbol(coef: dict[int, np.ndarray], N: int, z: complex) -> np.ndarray:
    """Roots w of det(A(w) - z) = 0, A(w) the Bloch matrix with e^{i theta} = w, via the companion of the monodromy.

    For a scalar span [-a, b] operator the monodromy is the product of companion transfer matrices.
    """
    a = -min(coef)
    b = max(coef)
    dim = a + b
    M = np.eye(dim, dtype=complex)
    for n in range(N):
        # psi(n+b) = (z psi(n) - sum_{j != b} c_j(n) psi(n+j)) / c_b(n); state (psi(n+b-1), ..., psi(n-a))
        T = np.zeros((dim, dim), dtype=complex)
        cb = coef[b][n % N]
        for j in range(-a, b):
            cj = coef.get(j, np.zeros(N))[n % N] - (z if j == 0 else 0.0)
            T[0, b - 1 - j] = -cj / cb
        T[1:, :-1] = np.eye(dim - 1)
        M = T @ M
    return np.linalg.eigvals(M)


def random_selfadjoint(k: int, N: int) -> dict[int, np.ndarray]:
    coef = {0: RNG.normal(size=N).astype(complex)}
    for j in range(1, k + 1):
        cj = RNG.normal(size=N) + 1j * RNG.normal(size=N)
        if j == k:
            cj += 2.0 * np.sign(cj.real)  # keep the outer band away from zero
        coef[j] = cj
        coef[-j] = np.array([np.conj(cj[(n - j) % N]) for n in range(N)])
    return coef


def check_A() -> None:
    worst = 0.0
    for k in (1, 2, 3):
        for N in (1, 2, 3, 4):
            coef = random_selfadjoint(k, N)
            Hs = [bloch_matrix(coef, N, t) for t in np.linspace(0, 2 * np.pi, 7)]
            for H in Hs:
                assert np.allclose(H, H.conj().T, atol=TOL)
            for _ in range(5):
                z = complex(RNG.normal() * 3, RNG.choice([-1, 1]) * (0.1 + RNG.random()))
                w = multipliers_from_symbol(coef, N, z)
                assert np.sum(np.abs(w) < 1) == k, (k, N, z, np.abs(w))
            # real energy: pairing w <-> 1/conj(w) and zero signed crossing count
            thetas = np.linspace(0, 2 * np.pi, 4001)
            bands = np.array([np.linalg.eigvalsh(bloch_matrix(coef, N, t)) for t in thetas])
            for E in RNG.uniform(bands.min(), bands.max(), size=5):
                w = multipliers_from_symbol(coef, N, complex(E))
                inv = 1 / np.conj(w)
                d = max(np.min(np.abs(inv - x)) for x in w)
                worst = max(worst, d / max(1.0, np.max(np.abs(w))))
                s = np.sign(bands - E)
                up = np.sum((s[:-1] < 0) & (s[1:] > 0))
                down = np.sum((s[:-1] > 0) & (s[1:] < 0))
                assert up == down, (k, N, E, up, down)
                n_unimod = np.sum(np.abs(np.abs(w) - 1) < 1e-6)
                assert n_unimod == up + down, (k, N, E, n_unimod, up, down)
    assert worst < 1e-7, worst
    print(f"A  self-adjoint span +-k: k of 2k multipliers inside at nonreal z; pairing defect {worst:.1e}; "
          "net crossing number 0 at every tested E")


def trigonal_coef(N: int) -> dict[int, np.ndarray]:
    return {
        1: np.ones(N, dtype=complex),
        0: 0.4 * (RNG.normal(size=N) + 1j * RNG.normal(size=N)),
        -1: 0.4 * (RNG.normal(size=N) + 1j * RNG.normal(size=N)),
        -2: 0.5 + 0.3 * (RNG.normal(size=N) + 1j * RNG.normal(size=N)),
    }


def green_bloch(coef: dict[int, np.ndarray], N: int, z: complex, m: int, K: int = 512) -> complex:
    tot = 0.0
    for t in 2 * np.pi * np.arange(K) / K:
        A = bloch_matrix(coef, N, t) - z * np.eye(N)
        tot += np.linalg.inv(A)[m, m]
    return tot / K


def monodromy3(coef: dict[int, np.ndarray], N: int, z: complex, start: int) -> np.ndarray:
    """Monodromy on Psi(n) = (psi(n), psi(n-1), psi(n-2)) from n = start to n = start + N."""
    M = np.eye(3, dtype=complex)
    for n in range(start, start + N):
        b, c, d = coef[0][n % N], coef[-1][n % N], coef[-2][n % N]
        T = np.array([[z - b, -c, -d], [1, 0, 0], [0, 1, 0]], dtype=complex)
        M = T @ M
    return M


def adjugate(A: np.ndarray) -> np.ndarray:
    n = A.shape[0]
    C = np.zeros_like(A)
    for i in range(n):
        for j in range(n):
            minor = np.delete(np.delete(A, i, 0), j, 1)
            C[i, j] = (-1) ** (i + j) * np.linalg.det(minor)
    return C.T


def check_B() -> None:
    worst = 0.0
    for N in (1, 2, 3, 5):
        coef = trigonal_coef(N)
        for z in (4.0 + 1.0j, -3.5 + 2.0j, 0.5 - 5.0j):
            w = multipliers_from_symbol(coef, N, z)
            assert np.sum(np.abs(w) > 1) == 1 and np.sum(np.abs(w) < 1) == 2, (N, z, np.abs(w))
            for m in range(N):
                g_bloch = green_bloch(coef, N, z, m)
                M = monodromy3(coef, N, z, m + 1)
                ev, V = np.linalg.eig(M)
                Pi_s = V @ np.diag((np.abs(ev) < 1).astype(complex)) @ np.linalg.inv(V)
                g_proj = Pi_s[1, 0]
                wu = ev[np.argmax(np.abs(ev))]
                Fw = np.prod([wu - e for e in ev if abs(e - wu) > 1e-12])
                g_adj = -adjugate(wu * np.eye(3) - M)[1, 0] / Fw
                worst = max(worst, abs(g_bloch - g_proj), abs(g_proj - g_adj))
    assert worst < 1e-9, worst
    print(f"B  span [-2,1] operator: split 1 large : 2 small; G(m,m) = (Pi_s)_21 = -adj(w_u - M)_21/F_w, "
          f"max difference from the Bloch integral {worst:.1e}")


def random_unitary2() -> np.ndarray:
    Z = RNG.normal(size=(2, 2)) + 1j * RNG.normal(size=(2, 2))
    Q, R = np.linalg.qr(Z)
    return Q @ np.diag(np.diag(R) / np.abs(np.diag(R)))


def walk_entries(C: list[np.ndarray], n: int) -> list[tuple[tuple[int, int], tuple[int, int], complex]]:
    """Nonzero entries U[(n, alpha), (m, beta)] of row block n for (U psi)(n) = C_n (psi_1(n-2), psi_2(n+1))."""
    Cn = C[n % len(C)]
    out = []
    for alpha in range(2):
        out.append(((n, alpha), (n - 2, 0), Cn[alpha, 0]))
        out.append(((n, alpha), (n + 1, 1), Cn[alpha, 1]))
    return out


def walk_monodromy(C: list[np.ndarray], lam: complex) -> np.ndarray:
    """Transfer of U psi = lam psi on X(n) = (psi_1(n), psi_1(n-1), psi_2(n)) over one period."""
    N = len(C)
    M = np.eye(3, dtype=complex)
    for n in range(N):
        A = lam * C[n].conj().T  # lam C_n^{-1}
        A1 = lam * C[(n + 1) % N].conj().T
        a1, b1 = A1[0, 0], A1[0, 1]
        c, d = A[1, 0], A[1, 1]
        # psi_2(n+1) = c psi_1(n) + d psi_2(n);  psi_1(n+1) = (psi_1(n-1) - b1 psi_2(n+1)) / a1
        T = np.array([
            [-b1 * c / a1, 1 / a1, -b1 * d / a1],
            [1, 0, 0],
            [c, 0, d],
        ], dtype=complex)
        M = T @ M
    return M


def walk_bloch(C: list[np.ndarray], theta: float) -> np.ndarray:
    N = len(C)
    U = np.zeros((2 * N, 2 * N), dtype=complex)
    for n in range(N):
        for (row, col, val) in walk_entries(C, n):
            r = 2 * row[0] + row[1]
            mcol = col[0]
            U[r, 2 * (mcol % N) + col[1]] += val * np.exp(1j * theta * (mcol // N))
    return U


def check_C() -> None:
    worst_pair = 0.0
    seen = set()
    for N in (1, 2, 3):
        C = [random_unitary2() for _ in range(N)]
        # Kitaev flux through the cut between sites -1 and 0
        flux = 0.0
        for n in range(-4, 5):
            for (x, y, val) in walk_entries(C, n):
                if x[0] >= 0 > y[0]:
                    flux += abs(val) ** 2
                if x[0] < 0 <= y[0]:
                    flux -= abs(val) ** 2
        assert abs(flux - 1) < TOL, flux
        for Ub in (walk_bloch(C, 0.3), walk_bloch(C, 2.1)):
            assert np.allclose(Ub @ Ub.conj().T, np.eye(2 * N), atol=TOL)
        # winding of det U(theta): the net crossing number of any eigenphase (spectral flow)
        ts = np.linspace(0, 2 * np.pi, 2001)
        dets = np.array([np.linalg.det(walk_bloch(C, t)) for t in ts])
        winding = round(float(np.sum(np.angle(dets[1:] / dets[:-1]))) / (2 * np.pi))
        assert abs(winding) == 1, winding
        for phi in RNG.uniform(-np.pi, np.pi, size=8):
            lam = np.exp(1j * phi)
            w = np.linalg.eigvals(walk_monodromy(C, lam))
            inv = 1 / np.conj(w)
            worst_pair = max(worst_pair, max(np.min(np.abs(inv - x)) for x in w) / max(1, np.max(np.abs(w))))
            unimod = w[np.abs(np.abs(w) - 1) < 1e-6]
            assert len(unimod) in (1, 3), (N, phi, np.abs(w))
            seen.add(len(unimod))
            net = 0
            for w0 in unimod:
                t0 = np.angle(w0)
                ev, V = np.linalg.eig(walk_bloch(C, t0))
                i = np.argmin(np.abs(ev - lam))
                assert abs(ev[i] - lam) < 1e-8, (N, phi, abs(ev[i] - lam))  # transfer and Bloch agree
                v = V[:, i] / np.linalg.norm(V[:, i])
                h = 1e-6
                dU = (walk_bloch(C, t0 + h) - walk_bloch(C, t0 - h)) / (2 * h)
                vel = (v.conj() @ dU @ v / (1j * lam)).real
                assert abs(vel) > 1e-6
                net += int(np.sign(vel))
            assert net == winding, (N, phi, net, winding)
        for r in (0.5, 0.9, 1.2, 2.0):
            splits = set()
            for phi in RNG.uniform(-np.pi, np.pi, size=6):
                w = np.linalg.eigvals(walk_monodromy(C, r * np.exp(1j * phi)))
                splits.add(int(np.sum(np.abs(w) < 1)))
            assert len(splits) == 1 and splits.pop() in (1, 2), (N, r, splits)
    assert worst_pair < 1e-7, worst_pair
    print(f"C  walk C(n) diag(S^2, S^-1): flux 1; unimodular multipliers {sorted(seen)}, all Bloch crossings, "
          f"signed crossing count = winding of det; pairing defect {worst_pair:.1e}; constant split 1:2 off the circle")


def main() -> None:
    check_A()
    check_B()
    check_C()
    print("ALL PASS")


if __name__ == "__main__":
    main()

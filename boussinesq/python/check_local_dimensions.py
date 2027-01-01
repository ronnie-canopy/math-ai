"""Part VII, Proposition 3.11: local dimensions at one energy in odd order.

(A) Exact: for a flux form B and a positive matrix A with eigenvalues a_1 <= ... <= a_n and |x* B y|^2 <= x*Ax y*Ay, the
    products a_i a_(n+1-i) are at least s^2, s the least singular value of B. Random indefinite B, A = |B| conjugated.
(B) Symbolic: a tail c cos((k'-k)x)/x couples two simple real frequencies by a matrix N/x with N^2 = -c^2/(4 P'(k)
P'(k')).
(C) Orders three and five at energy zero, P(-i d) + v with v a sum of such tails. The solutions on both half-lines are
    integrated, bases adapted to the two isotropic flags and with the same flux matrix are joined (the compact
    transfer of IX.5.2), and the mean matrix A_L is compared with diag(L^(2 s_j)).
Finite lengths: (C) tests exponents and products, it does not prove limits.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

rng = np.random.default_rng(3)


def part_a():
    worst = np.inf
    for _ in range(400):
        n = int(rng.choice([3, 5, 7]))
        g = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        b = g + g.conj().T
        h = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        a = h @ np.diag(np.exp(rng.normal(size=n) * 2)) @ h.conj().T
        w, q = np.linalg.eigh(a)
        root = q @ np.diag(w ** -0.5) @ q.conj().T
        a = a * np.linalg.norm(root @ b @ root, 2)          # now |x*By|^2 <= x*Ax y*Ay, with equality somewhere
        w = np.linalg.eigvalsh(a)
        s = np.linalg.svd(b, compute_uv=False)[-1]
        worst = min(worst, (w * w[::-1]).min() / s ** 2)
    print(f"(A) least a_i a_(n+1-i) / s^2 over 400 samples: {worst:.4f} (must be >= 1)")
    return worst >= 1 - 1e-9


def part_b():
    c, p, q = sp.symbols("c p q", real=True, nonzero=True)
    n = -sp.I * c / 2 * sp.Matrix([[0, 1 / p], [1 / q, 0]])
    ok = sp.simplify(n * n + c ** 2 / (4 * p * q) * sp.eye(2)) == sp.zeros(2)
    flux = sp.diag(p, q)
    ok = ok and sp.simplify(n.H * flux + flux * n) == sp.zeros(2)
    print("(B) N^2 = -c^2/(4 P'(k)P'(k')) and N is skew for the flux:", ok)
    return bool(ok)


def standardize(r, b):
    """Adapted basis (columns ordered by growth) with antidiagonal flux matrix; only slower columns are added.

    The slow and the fast member of a pair get equal norms, so that no large constant hides a small power."""
    r = r.copy()
    n = r.shape[1]
    for i in range(n // 2):
        j = n - 1 - i
        r[:, j] /= r[:, i].conj() @ b @ r[:, j]
        r[:, j] -= r[:, i] * (r[:, j].conj() @ b @ r[:, j]) / 2
        t = np.sqrt(np.linalg.norm(r[:, j]) / np.linalg.norm(r[:, i]))
        r[:, i] *= t
        r[:, j] /= t
        for m in range(i + 1, j):
            r[:, m] -= r[:, i] * (r[:, j].conj() @ b @ r[:, m])
    m = n // 2
    r[:, m] /= np.sqrt(abs(r[:, m].conj() @ b @ r[:, m]))
    return r


def part_c(roots, exps, top=3000.0, x0=5.0):
    n = len(roots)
    k = np.array(roots) - np.mean(roots)
    dp = np.array([np.prod([k[j] - k[l] for l in range(n) if l != j]) for j in range(n)])
    root = np.sqrt(abs(dp))
    flux = np.diag(np.sign(dp)).astype(complex)               # u = sum c_j e^(i k_j x) / sqrt|P'(k_j)|
    pairs = [(2 * l, 2 * l + 1) for l in range(n // 2)]
    amp = [2 * s * np.sqrt(-dp[a] * dp[b]) for (a, b), s in zip(pairs, exps)]
    nmat = np.zeros((n, n), complex)
    for (a, b), s in zip(pairs, exps):
        nmat[a, b], nmat[b, a] = -1j * s * flux[a, a], -1j * s * flux[b, b]
    s = np.sort(np.concatenate([[0.0], exps, -np.array(exps)]))
    grid = np.unique(np.concatenate([np.linspace(x0, 60, 1500), np.geomspace(60, top, 60000)]))
    sides, gram = [], []
    for sign in (1, -1):
        def rhs(t, y, sign=sign):
            x = sign * t
            v = sum(c * np.cos((k[b] - k[a]) * x) for (a, b), c in zip(pairs, amp)) / t
            e = np.exp(1j * k * x) / root
            y = y.reshape(n, n)
            return (-1j * sign * v * (np.sign(dp) * e.conj())[:, None] * (e @ y)[None, :]).ravel()

        ev, vec = np.linalg.eig(sign * nmat)                 # on the left t = -x reverses the sign of N
        vec = vec[:, np.argsort(ev.real)]
        sol = solve_ivp(rhs, (top, x0), (vec * top ** s).astype(complex).ravel(), method="DOP853", rtol=1e-9,
                        atol=1e-12,
                        t_eval=grid[::-1])
        y = sol.y[:, ::-1].T.reshape(-1, n, n)
        std = standardize(y[0], flux)
        gram.append(std.conj().T @ flux @ std)
        change = np.linalg.solve(y[0], std)
        sides.append(np.einsum("ti,tij->tj", np.exp(1j * np.outer(sign * grid, k)) / root, y @ change))
        slower = max(abs(change[i, j]) for i in range(n) for j in range(n) if i > j)
        assert slower < 1e-9, "a faster solution was added"
    match = np.abs(gram[0] - gram[1]).max()
    ls = np.geomspace(100, top, 6)
    scaled = []
    for length in ls:
        m = grid <= length * (1 + 1e-12)
        a = sum(np.trapezoid(np.einsum("ti,tj->tij", u[m].conj(), u[m]), grid[m], axis=0) for u in sides) / length
        d = (length ** (1 + 2 * s) - x0 ** (1 + 2 * s)) / (1 + 2 * s) / length
        scaled.append(np.linalg.eigvalsh(a / np.sqrt(np.outer(d, d))))
    scaled = np.array(scaled)
    drift = np.abs(np.polyfit(np.log(ls), np.log(scaled), 1)[0]).max()
    print(f"(C) order {n}, exponents 2s_j = {np.round(2 * s, 2)}; flux matrices of the two ends agree to {match:.1e}")
    for length, row in zip(ls, scaled):
        print(f"    L = {length:6.0f}: eigenvalues of A_L relative to diag(L^(2s_j)):", np.round(row, 3))
    print(f"    largest residual power of L: {drift:.3f}")
    return match < 1e-8 and drift < 0.08


if __name__ == "__main__":
    ok = [part_a(), part_b(), part_c([0.0, 1.0, 2.7], [0.3]), part_c([0.0, 1.0, 2.7, 4.1, 6.2], [0.35, 0.15])]
    print("ALL PASS" if all(ok) else f"FAIL {ok}")
    raise SystemExit(0 if all(ok) else 1)

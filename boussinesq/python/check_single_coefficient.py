"""One coefficient of positive order suffices (notes/single-coefficient.md, #231).

H = i d^n + one term of order j >= 1 of Paper IX, (divform): r_m (j = 2m) or g_m (j = 2m + 1), n = 2k + 1.

1. Numerical, n = 3..11 (exact counterpart in check_single_symbol.py):
   det(z - A_lambda - c C) = z^n + i lambda - c (symbol) z^j up to the constant, and the matrix of C in the
   eigenbasis of A_lambda is (left factor)(z'^m z^m) or (left factor) z'^m z^m (z + z'), hence without zero entries.
2. Certified (Krawczyk test in ball arithmetic, python-flint), n = 5, 7, 9 and every j from 1 to n - 2:
   a coefficient equal to c on
   (-w, w) and zero elsewhere for which E = 1 is an eigenvalue. The real n x n system for (w, c, null vector) has an
   invertible Jacobian, so smoothing both edges and retuning width and height preserves the eigenvalue 1.
3. Controls: r_0 alone has no such example (the smallest singular value of the matching matrix stays away from zero),
   and a smooth profile for n = 5, r_1 is solved by Newton's method with an independent integrator.
4. Exact (Gaussian integers), n = 5..13, g_m with m >= 1: the commutators and weights used in the existence proof, and
   the sign change of the first simple root string (absent for m = k - 1).
"""
import numpy as np
from flint import acb, acb_mat, arb, arb_mat, ctx
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.optimize import root
from scipy.special import expit

ctx.prec = 160

# starting points (n, type, m): (half width w, height c), found by minimizing the smallest singular value
START = {
    (5, "g", 0): (1.931258, -1.458139), (5, "r", 1): (1.9461693635, -3.582349975),
         (5, "g", 1): (1.3792135833, 1.8364803318),
    (7, "g", 0): None, (7, "r", 1): (2.0663612077, -3.9720601632), (7, "g", 1): (1.6569996431, -2.4127785063),
    (7, "r", 2): (1.6559606460, 4.5331818182), (7, "g", 2): (2.0349714516, 3.7337870763),
    (9, "g", 0): None, (9, "r", 1): (2.1089122972, -4.1628097252), (9, "g", 1): (1.7729418041, 2.7073427384),
    (9, "r", 2): (1.7807823071, 5.7183529868), (9, "g", 2): (1.5671301696, -2.8698524604),
    (9, "r", 3): (1.5608143899, -4.9589642360), (9, "g", 3): (1.9488952793, 4.0545456270),
}


def gen(n, typ, m):
    """The matrix R_m or G_m of (oddcanonical)."""
    k, s, S = n // 2, (-1) ** m, np.zeros((n, n), complex)
    if typ == "r":
        S[m, m] = s
    else:
        S[m, m + 1], S[m + 1, m] = 1j * s, -1j * s
    return np.array([1j * (-1) ** j * S[2 * k - j] for j in range(n)])


def base(n, lam):
    A = np.diag(np.ones(n - 1), 1).astype(complex)
    A[-1, 0] = -1j * lam
    return A


def roots(n, lam):
    """The solutions z of z^n = -i lam."""
    return (-1j * lam + 0j) ** (1 / n) * np.exp(2j * np.pi * np.arange(n) / n)


def growing(n):
    z = roots(n, 1.0)
    z = z[z.real > 1e-9]
    assert len(z) == n // 2
    return z


# 1. symbol and matrix entries ----------------------------------------------------------------------------------------
def structure():
    rng = np.random.default_rng(3)
    low = np.inf
    for n in range(3, 12, 2):
        k = n // 2
        for typ in "rg":
            for m in range(k):
                j, C = 2 * m + (typ == "g"), gen(n, typ, m)
                B0 = np.array([[(-1) ** b if a + b == n - 1 else 0 for a in range(n)] for b in range(n)])
                assert np.array_equal(C.conj().T @ B0 + B0 @ C, np.zeros((n, n)))
                # characteristic polynomial: constant term i lam, one extra term at z^j, imaginary for r and real for g
                for lam, c in ((2, 3), (-5, 1), (1, -7)):
                    p = np.poly(base(n, lam) + c * C)
                    want = np.zeros(n + 1, complex)
                    want[0], want[-1] = 1, 1j * lam
                    extra = p[n - j] - want[n - j]
                    want[n - j] += extra
                    assert np.allclose(p, want, atol=1e-8), (n, typ, m)
                    assert abs(extra.real if typ == "r" else extra.imag) < 1e-8
                    assert abs(abs(extra) - abs(c) * (1 if typ == "r" else 2)) < 1e-8
                lam = rng.uniform(0.5, 2)
                z = roots(n, lam)
                V = z[None, :] ** np.arange(n)[:, None]
                M = np.linalg.solve(V, C @ V)
                shape = (z[:, None] * z[None, :]) ** m * (1 if typ == "r" else z[:, None] + z[None, :])
                ratio = M / shape
                assert np.allclose(ratio, ratio[:, :1], atol=1e-9)
                low = min(low, abs(M).min())
        d = np.array([a - b for i, a in enumerate(roots(n, 1.0)) for l, b in enumerate(roots(n, 1.0)) if i != l])
        gap = abs(d[:, None] - d[None, :]) + 9 * np.eye(len(d))
        assert gap.min() > 1e-3
    print(f"1. symbol, entries (least {low:.3f}) and distinct differences, n = 3..11: OK")


# 2. certified steps --------------------------------------------------------------------------------------------------
def to_acb(M):
    return acb_mat([[acb(complex(x).real, complex(x).imag) for x in row] for row in M])


def ball_roots(n):
    """Balls for the roots of z^n = -i with positive real part."""
    out = []
    for q in range(n):
        t = (arb(-1) / 2 + 2 * q) / n           # angle / pi
        c = t.cos_pi()
        if float(c.mid()) > 1e-9:
            assert c > 0
            out.append(acb(c, t.sin_pi()))
    assert len(out) == n // 2
    return out


class System:
    """Im(D^-1 exp(w (A + c C)) V a) = 0, D = diag(i^j), with one real component of a fixed to one."""

    def __init__(self, n, typ, m):
        self.n, self.k = n, n // 2
        self.A, self.C = to_acb(base(n, 1.0)), to_acb(gen(n, typ, m))
        z = ball_roots(n)
        self.V = acb_mat([[z[i] ** j for i in range(self.k)] for j in range(n)])
        self.fix = None

    def matrices(self, w, c):
        n = self.n
        big = [[acb(0)] * (2 * n) for _ in range(2 * n)]
        for a in range(n):
            for b in range(n):
                big[a][b] = big[n + a][n + b] = (self.A[a, b] + acb(c) * self.C[a, b]) * acb(w)
                big[a][n + b] = self.C[a, b] * acb(w)
        E = acb_mat(big).exp()
        T = acb_mat([[E[a, b] for b in range(n)] for a in range(n)])
        Tc = acb_mat([[E[a, n + b] for b in range(n)] for a in range(n)])
        gen_c = acb_mat([[self.A[a, b] + acb(c) * self.C[a, b] for b in range(n)] for a in range(n)])
        return [self.real(X * self.V) for X in (T, gen_c * T, Tc)]

    def real(self, W):
        """The real n x 2k matrix of (Re a, Im a) -> Im(D^-1 W a)."""
        unit = [acb(1), acb(0, -1), acb(-1), acb(0, 1)]
        U = [[unit[j % 4] * W[j, i] for i in range(self.k)] for j in range(self.n)]
        return arb_mat([[u.imag for u in row] + [u.real for u in row] for row in U])

    def value(self, x):
        M, Mw, Mc = self.matrices(x[0], x[1])
        a = list(x[2:])
        a.insert(self.fix, arb(1))
        a = arb_mat([[t] for t in a])
        F, Fw, Fc = M * a, Mw * a, Mc * a
        cols = [i for i in range(2 * self.k) if i != self.fix]
        J = arb_mat([[Fw[r, 0], Fc[r, 0]] + [M[r, i] for i in cols] for r in range(self.n)])
        return F, J

    def mid(self, w, c):
        return np.array([[float(t.mid()) for t in row] for row in self.matrices(arb(w), arb(c))[0].tolist()])

    def certify(self, w, c):
        s = np.linalg.svd(self.mid(w, c))
        v = s[2][-1]
        self.fix = int(abs(v).argmax())
        v = v / v[self.fix]
        x = [arb(w), arb(c)] + [arb(t) for i, t in enumerate(v) if i != self.fix]
        for _ in range(7):
            F, J = self.value(x)
            step = J.mid().solve(F.mid())
            x = [(x[i] - step[i, 0]).mid() for i in range(self.n)]
        F, J = self.value(x)
        Y = J.mid().inv().mid()
        rad = arb(0, 1e-12)
        _, JX = self.value([t + rad for t in x])
        eye = arb_mat([[int(a == b) for b in range(self.n)] for a in range(self.n)])
        D = eye - Y * JX
        YF = Y * F
        worst = 0.0
        for i in range(self.n):
            move = -YF[i, 0] + sum((D[i, l] * rad for l in range(self.n)), arb(0))
            assert abs(move) < arb(1e-12) / 2, "Krawczyk test fails"
            worst = max(worst, float(abs(move).upper()) / 1e-12)
        sv = np.linalg.svd(np.array([[float(t.mid()) for t in row] for row in J.tolist()]), compute_uv=False)[-1]
        assert not JX.det().contains(0)
        assert x[0] > arb(1) / 2 and abs(x[1]) > 1
        return float(x[0].mid()), float(x[1].mid()), worst, sv


def smallest(n, typ, m, w, c):
    """Smallest singular value of the matching matrix, by floating point."""
    z = growing(n)
    W = z[None, :] ** np.arange(n)[:, None]
    q = int(np.ceil(w * (1 + abs(c) ** 0.7)))
    T = expm(w / q * (base(n, 1.0) + c * gen(n, typ, m)))
    for _ in range(q):
        W = np.linalg.qr(T @ W)[0]
    W = W / (1j ** np.arange(n))[:, None]
    return np.linalg.svd(np.hstack([W.imag, W.real]), compute_uv=False)[-1]


def start(n, typ, m):
    """A starting point by a grid and local minimization, for the entries without one in START."""
    from scipy.optimize import minimize
    grid = sorted((smallest(n, typ, m, w, c), w, c) for w in np.arange(0.6, 3.4, 0.1) for c in np.arange(-6, 6.1, 0.4)
                  if c)
    for _, w, c in grid[:12]:
        r = minimize(lambda x: np.log(smallest(n, typ, m, abs(x[0]), x[1]) + 1e-15), (w, c), method="Nelder-Mead",
                     options={"xatol": 1e-12, "fatol": 1e-6, "maxiter": 400})
        if r.fun < np.log(1e-9):
            return abs(r.x[0]), r.x[1]
    raise AssertionError((n, typ, m))


def certified():
    for (n, typ, m), guess in START.items():
        w, c = guess or start(n, typ, m)
        w, c, worst, sv = System(n, typ, m).certify(w, c)
        j = 2 * m + (typ == "g")
        print(f"   n={n} {typ}_{m} (j={j}): w={w:.10f} c={c:+.10f}  norm={2 * w * abs(c):.4f}  image/box={worst:.1e}  "
              f"least singular value of the Jacobian={sv:.3f}")
    print("2. certified steps with the eigenvalue 1, n = 5, 7, 9, every j from 1 to n - 2: OK")


# 3. controls ---------------------------------------------------------------------------------------------------------
def controls():
    for n in (3, 5, 7):
        low = min(smallest(n, "r", 0, w, c) for w in np.arange(0.2, 4, 0.2) for c in np.arange(-10, 10.1, 0.5))
        print(f"   n={n} r_0 alone: least singular value on the grid {low:.4f}")
        assert low > 1e-4
    n, k = 5, 2
    A, C, z = base(n, 1.0), gen(n, "r", 1), growing(n)

    def profile(x, w):          # smooth, one near zero, zero for |x| >= w + 0.3
        s = (w + 0.3 - abs(x)) / 0.6
        if s <= 0 or s >= 1:
            return float(s >= 1)
        return expit(1 / (1 - s) - 1 / s)

    def solve(par, full=False):
        w, c, a = par[0], par[1], np.array([1, 0], complex) + np.array([1j * par[2], par[3] + 1j * par[4]])
        L = w + 0.3
        y0 = (z[None, :] ** np.arange(n)[:, None]) @ a

        def rhs(x, y):
            return (A + c * profile(x, w) * C) @ y
        if not full:
            y = solve_ivp(rhs, (-L, 0), y0, rtol=1e-11, atol=1e-12, method="DOP853").y[:, -1]
            return (y / 1j ** np.arange(n)).imag
        y = solve_ivp(rhs, (-L, L), y0, rtol=1e-11, atol=1e-12, method="DOP853").y[:, -1]
        zz = roots(n, 1.0)
        b = np.linalg.solve(zz[None, :] ** np.arange(n)[:, None], y)
        return abs(b[zz.real > -1e-9]).max() / abs(b).max()

    s = System(n, "r", 1)
    w, c = START[(5, "r", 1)]
    v = np.linalg.svd(s.mid(w, c))[2][-1]
    a = v[:k] + 1j * v[k:]
    a = a / a[0].real
    r = root(solve, [w, c, a[0].imag, a[1].real, a[1].imag], tol=1e-12)
    bad = solve(r.x, full=True)
    print(f"3. smooth profile n=5, r_1: w={r.x[0]:.6f} c={r.x[1]:.6f}, residual {abs(r.fun).max():.1e}, "
          f"nondecaying part on the right {bad:.1e}")
    assert abs(r.fun).max() < 1e-8 and bad < 1e-7


# 4. commutators of the existence proof -------------------------------------------------------------------------------
def commutators():
    def br(X, Y):
        return X @ Y - Y @ X
    for n in range(5, 14, 2):
        k = n // 2
        J = np.array([[(-1) ** b if a + b == n - 1 else 0 for a in range(n)] for b in range(n)])

        def e(a, b, z=1, n=n, J=J):       # E_ab and its mirror image, an element of the Lie algebra of J
            X = np.zeros((n, n), complex)
            X[a, b] = z
            return X - J @ X.conj().T @ J if (a, b) != (n - 1 - b, n - 1 - a) else X
        assert np.array_equal(J @ J, np.eye(n))
        for m in range(1, k):
            top = 2 * k - m
            H = np.diag([k - a if m <= a <= top else 0 for a in range(n)]).astype(complex)
            N = np.diag(np.ones(n - 1), 1).astype(complex)
            Nin = np.zeros((n, n), complex)
            for a in range(m, top):
                Nin[a, a + 1] = 1
            Nb = e(m - 1, m)
            assert np.array_equal(Nb, N * (Nb != 0))
            Yl = np.zeros((n, n), complex)
            Yl[-1, 0] = -1j                         # - i lambda Y at lambda = 1
            Q = N - Nin - Nb
            assert np.array_equal(br(H, Nin), Nin) and np.array_equal(br(H, Nb), -(k - m) * Nb)
            assert not br(H, Q + Yl).any()
            # lowering the first index: null row vector v = e_m
            for r in range(m - 1, 0, -1):
                E1, first = e(r, m), br(e(r, m), Q + Yl)
                assert np.array_equal(first, -e(r - 1, m)) and not br(E1, first).any()
            E0 = e(0, m)
            one = br(E0, Q + Yl)
            two = br(E0, one)
            assert not br(E0, Q).any() and not br(E0, two).any()
            want = np.zeros((n, n), complex)
            want[top, m] = two[top, m]
            assert np.array_equal(two, want) and two[top, m] in (2j, -2j)       # inner i R_0 direction
            U = np.zeros((n, n), complex)
            U[0, -1] = 1j
            h0 = br(U, Q + Yl)
            assert np.array_equal(h0, br(U, Yl)) and np.array_equal(abs(h0), np.diag([1] + [0] * (n - 2) + [1]))
            assert np.array_equal(br(U, h0), br(U, h0)[0, -1] / 1j * U)
            assert np.array_equal(U.conj().T @ J + J @ U, 0 * J) and np.array_equal(Yl.conj().T @ J + J @ Yl, 0 * J)
            S = e(m, m + 1)
            half = expm(np.pi * (S - S.T))[m, m].real       # the simple root string beginning at e_m
            assert abs(half - (1 if m == k - 1 else -1)) < 1e-9 or m == k - 1
            if m == k - 1:
                S = Nin
                assert expm(np.pi * np.sqrt(2) * (S - S.T))[m, m].real > 1 - 1e-9
    print("4. commutators, weights and signs of the existence proof, n = 5..13: OK")


structure()
certified()
controls()
commutators()
print("ALL PASS")

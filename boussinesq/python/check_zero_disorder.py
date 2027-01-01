"""The zero-energy law for arbitrary disorder (notes/zero-law-disorder.md, #235). p = 0, S = -d^2 - q_1/4,
delta = sqrt(h).

Left half-line solution of L_3 g = h g: g'/g = 2r, (g'' + q g/2)/g = 2(r^2 + s^2). Put M = r + i s.
1. Symbolic: M' = -M^2 - q/4 + i h/(4s), the Riccati equation of S at the self-consistent energy i h/(4s).
   For S psi = i d psi, L_3 |psi|^2 = -4 d Im(psi' conj psi). The pairing of two jets is 2(r - r')^2 + 2 s^2 + 2 s'^2.
2. Random cells (two-valued amplitude, constant on each cell, so all transfers are exact exponentials):
   the derivative of 2 E r in h is E Im G_H(ih); 2 E r_H(ih) <= 2 E r_S(i C sqrt h);
   pointwise lower bound Im G_H(ih) >= c / (1/|G_S|^2 + h (K_-^2 + K_+^2)) with K = |g|_2 + |k|_2, g = |psi/psi(0)|^2,
   k = 4 int g from the decaying end, and c = 1/6.
3. The law: h E Im G_H(ih) against delta^2 E |G_S(i delta)|^2, for a two-valued law with a homoclinic match.
   The exponent is at most log(1/p)/(2 kappa), far below 1/2, and 1/2 for an amplitude with a density.
"""
import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.optimize import brentq


def symbolic():
    h, q, r, s, d = sp.symbols("h q r s d", real=True)
    P = 2 * (r**2 + s**2)
    dr = (P - q / 2 - (2 * r) ** 2) / 2                     # from v1' = v2, v2' = v3 - q v1/2
    dP = h - q * (2 * r) / 2 - P * 2 * r                    # from v3' = h v1 - q v2/2
    ds = (dP - 4 * r * dr) / (4 * s)
    M = r + sp.I * s
    assert sp.simplify(sp.expand(dr + sp.I * ds - (-M**2 - q / 4 + sp.I * h / (4 * s)))) == 0
    x = sp.symbols("x", real=True)
    # q = 4Q, psi = a + i b, psi'' = -(Q + i d) psi
    Q, a, b = (sp.Function(n, real=True)(x) for n in ("Q", "a", "b"))
    rule = {a.diff(x, 2): -Q * a + d * b, b.diff(x, 2): -Q * b - d * a}

    def D(e):
        return sp.expand(e.diff(x).subs(rule))
    g = a**2 + b**2
    lhs = D(D(D(g))) + 4 * Q * D(g) + 2 * Q.diff(x) * g
    assert sp.expand(lhs + 4 * d * (b.diff(x) * a - a.diff(x) * b)) == 0
    r2, s2 = sp.symbols("r2 s2", real=True)
    assert sp.expand(P + 2 * (r2**2 + s2**2) - 4 * r * r2 - (2 * (r - r2) ** 2 + 2 * s**2 + 2 * s2**2)) == 0
    print("1. Riccati equation, |psi|^2 identity and pairing: OK")


def matched_word():
    """Exact cone and flux checks for the strengthened lower bound D+."""
    x, y, z, v, w, t = sp.symbols("x y z v w t", real=True)
    m = sp.Matrix([[x, y], [y, z]])
    # Determinant one and expanding axis sent to the contracting axis.
    b = sp.Matrix([[0, -1], [1, t]])
    out = b*m*b.T
    assert out[0, 0] == z and (b.inv()*m*b.inv().T)[1, 1] == x
    assert sp.expand(out.det()-m.det()) == 0
    # Cubic flow on the positive cone. The zero-energy action is Sym².
    q, h = sp.symbols("q h")
    a = sp.Matrix([[0, 1], [-q/4, 0]])
    dm = a*m+m*a.T+sp.diag(0, h*x/2)
    assert sp.expand(z*dm[0, 0]+x*dm[1, 1]-2*y*dm[0, 1]-h*x*x/2) == 0
    assert sp.expand((y-v)**2+(z-y*y)+(w-v*v)-(z+w-2*y*v)) == 0
    # Perturbed block normalized by its largest eigenvalue. Sup norm
    # errors at most h in each component, contraction factors 1/4,1/16.
    for n in range(1, 20):
        small = sp.Rational(1, 16)**n
        for sign in (-1, 1):
            column = sp.Matrix([1, 1, 1])
            step = sp.diag(1, sp.Rational(1, 4), sp.Rational(1, 16))
            for _ in range(n):
                column = step*column+sign*small*sp.ones(3, 1)
            assert column[0] >= sp.Rational(1, 2)
            assert abs(column[1]) <= 3*sp.sqrt(small)
            assert abs(column[2]) <= 3*small
    print("Matched word, cone flux and perturbed block: OK")


def cubic(q, h, dx):
    return expm(dx * np.array([[0, 1, 0], [-q / 2, 0, 1], [h, -q / 2, 0]]))


def second(q, d, dx):
    return expm(dx * np.array([[0, 1], [-(q / 4 + 1j * d), 0]]))


def left_run(T, cells, v):
    """Jets, normalized to first entry one, after each step for a batch of cell sequences (batch, cells)."""
    out = []
    for j in range(cells.shape[1]):
        v = np.einsum("bij,bj->bi", T[cells[:, j]], v)
        v = v / v[:, :1]
        out.append(v)
    return np.array(out)


def weyl(q, cells, h, d):
    """(M_H, M_S) for the left half-lines given by the sequences, last cell next to the point."""
    t3 = np.array([cubic(x, h, 1.0) for x in q])
    t2 = np.array([second(x, d, 1.0) for x in q])
    b = len(cells)
    v = left_run(t3, cells, np.tile([1.0, 0.0, 2.0], (b, 1)))[-1]
    r = v[:, 1] / 2
    s = np.sqrt(np.maximum(v[:, 2] / 2 - r**2, 0))
    m = left_run(t2, cells, np.tile([1.0, 1.0j], (b, 1)))[-1][:, 1]
    return r + 1j * s, m


def green(ML, MR):
    """Im G_H from the two cubic Weyl data; the right one is given by reflection, M -> -conj."""
    return 1 / (2 * (ML.real + MR.real) ** 2 + 2 * ML.imag**2 + 2 * MR.imag**2)


def comparison():
    rng = np.random.default_rng(5)
    q = np.array([-9.0, 7.0])
    steps, batch, warm = 4000, 60, 60
    cells = rng.integers(0, 2, (batch, steps))
    sub = 8                                                     # points per cell

    def exponent(gen, v0):
        T = np.array([gen(x, 1.0) for x in q])
        v = np.tile(v0, (batch, 1)).astype(complex)
        tot = 0.0
        for j in range(steps):
            v = np.einsum("bij,bj->bi", T[cells[:, j]], v)
            n = np.linalg.norm(v, axis=1)
            v /= n[:, None]
            tot += np.log(n).sum() if j >= warm else 0
        return tot / (batch * (steps - warm))

    def gH(h):
        return exponent(lambda x, dx: cubic(x, h, dx), [1.0, 0, 2.0])

    def gS(d):
        return exponent(lambda x, dx: second(x, d, dx), [1.0, 1.0j])
    base = 2 * gS(0.0)
    assert abs(gH(0.0) - base) < 1e-3
    for h in (1e-1, 1e-2, 1e-4):
        up, low = gH(h) - base, 2 * gS(np.sqrt(h)) - base
        print(f"   h={h:.0e}: gamma_H(ih) - 2 gamma_S(0) = {up:.5f}, 2 gamma_S(i sqrt h) - 2 gamma_S(0) = {low:.5f}")
        assert -1e-4 < up < 2 * gS(2 * np.sqrt(h)) - base
    # derivative in h against the Green function averaged over positions in the cell
    h, e = 0.05, 2e-3
    num = (gH(h + e) - gH(h - e)) / (2 * e)
    n = 20000
    seq = rng.integers(0, 2, (n, 60))
    seqR = rng.integers(0, 2, (n, 60))
    mid = rng.integers(0, 2, n)
    acc = []
    for i in range(sub):
        x = (i + 0.5) / sub
        tl = np.array([cubic(a, h, x) for a in q])[mid]
        tr = np.array([cubic(a, h, 1 - x) for a in q])[mid]
        ML = weyl(q, seq, h, 1.0)[0]
        MR = weyl(q, seqR, h, 1.0)[0]
        res = []
        for M, t in ((ML, tl), (MR, tr)):
            v = np.stack([np.ones(n), 2 * M.real, 2 * abs(M) ** 2], 1)
            v = np.einsum("bij,bj->bi", t, v)
            v /= v[:, :1]
            res.append(v[:, 1] / 2 + 1j * np.sqrt(np.maximum(v[:, 2] / 2 - v[:, 1] ** 2 / 4, 0)))
        acc.append(green(*res).mean())
    print(f"   derivative of the exponent at h={h}: {num:.4f}, E Im G_H: {np.mean(acc):.4f}")
    assert abs(num - np.mean(acc)) < 0.03 * num
    print("2a. exponents and derivative: OK")


def pointwise():
    """The lower bound for single samples with a fine grid, including K_-, K_+."""
    rng = np.random.default_rng(8)
    q, m, L = np.array([-9.0, 7.0]), 50, 24
    worst = np.inf
    for h in (1e-2, 1e-5, 1e-8):
        d = np.sqrt(h)
        t2 = np.array([second(x, d, 1 / m) for x in q])
        for _ in range(150):
            side = []
            for _ in range(2):
                c = rng.integers(0, 2, L)
                MH, MS = weyl(q, c[None], h, d)
                y = np.array([1.0, 1.0j])
                vals = [y[0]]
                for a in np.repeat(c, m):
                    y = t2[a] @ y
                    vals.append(y[0])
                g = abs(np.array(vals) / vals[-1]) ** 2
                w = np.full(len(g), 1 / m)
                w[[0, -1]] /= 2
                k = 4 * np.concatenate([[0], np.cumsum((g[1:] + g[:-1]) / (2 * m))])
                K = np.sqrt((g**2 * w).sum()) + np.sqrt((k**2 * w).sum())
                gap = 2 * (MH.real - MS.real) ** 2 + 2 * MS.imag**2
                assert gap[0] <= h * K**2 / 4 * 1.05 and MH.imag[0] <= np.sqrt(h / 2) * K * 1.05
                side.append((MH[0], MS[0], K))
            (A, a, Ka), (B, b, Kb) = side
            GS = 1 / abs(a + b)
            worst = min(worst, green(A, B) * (GS**-2 + h * (Ka**2 + Kb**2)))
    print(f"2b. half-line estimates and pointwise lower bound: least ratio {worst:.3f}")
    assert worst > 1 / 6


def law():
    rng = np.random.default_rng(11)
    kappa, p = 1.5, 0.7
    # square well with energy 0
    w = brentq(lambda w: 2 * kappa * np.cos(w) - np.sin(w) * (w - kappa**2 / w), 0.3, 3.0)
    laws = {"two-valued": (np.array([-4 * kappa**2, 4 * w**2]), np.array([p, 1 - p])), "density": (None, None)}
    hs = 10.0 ** -np.arange(3, 12, 1.0)
    n, L = 120000, 70
    for name, (q, pr) in laws.items():
        if q is None:
            q = np.linspace(-9, 9, 1501)
            pr = np.full(len(q), 1 / len(q))
        A = rng.choice(len(q), (n, L), p=pr)
        B = rng.choice(len(q), (n, L), p=pr)
        yh, ys = [], []
        for h in hs[: 9 if name == "two-valued" else 4]:
            d = np.sqrt(h)
            MA, mA = weyl(q, A, h, d)
            MB, mB = weyl(q, B, h, d)
            yh.append(h * green(MA, MB).mean())
            ys.append(d**2 * np.mean(1 / abs(mA + mB) ** 2))
        yh, ys = np.array(yh), np.array(ys)
        t = np.log(hs[: len(yh)])
        sh, ss = np.polyfit(t, np.log(yh), 1)[0], np.polyfit(t, np.log(ys), 1)[0]
        print(f"   {name}: exponent of h E Im G_H {sh:.3f}, of delta^2 E|G_S|^2 {ss:.3f}, ratios {np.round(yh / ys, 2)}")
        assert abs(sh - ss) < 0.05 and (yh / ys).min() > 0.1 and (yh / ys).max() < 3
        if name == "two-valued":
            bound = np.log(1 / p) / (2 * kappa)
            print(f"   bound from one homoclinic word: {bound:.3f}")
            assert sh < bound + 0.03
        else:
            assert abs(sh - 0.5) < 0.08
    print("3. exponents: OK")


if __name__ == "__main__":
    symbolic()
    matched_word()
    comparison()
    pointwise()
    law()
    print("ALL PASS")

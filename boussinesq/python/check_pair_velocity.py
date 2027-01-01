"""Part II, position and the commuting pair (thm:noeigen, thm:pairvelocity).

For L = d^3 + q_1 d + q_1'/2 + q_0 and a commuting P let J(x, z) be the matrix of P on jets,
F(z, y) = det(y - J), a = adj(y - J)_13 (numerator of the Green's function) and
  M = int_0^x a + first row of (J + 2y - tr J) J_z,   coefficients to the left of the powers of z = L, y = P.
(A) Exactly over Q(g_2, g_3), W = wp(x + omega_3): [L, M] = F_y(L, P) and [P, M] = -F_z(L, P), for the
    genus-one pair with nonconstant q_0 (order two) and the genus-four pair of order five.
(B) H = iL, Q = i^m P on Bloch fibres: g_* has no zero at a real point of the curve, V = F_eta(H, Q) g_*(H, Q)^(-1) has
    the band slopes as eigenvalues, and -3d^2 - q_1 + i[H, K] = V with K bounded.
(C) Genus one: V = -(3P^2 - g_2/4)(P - <W>)^(-1), and <W> lies in the gap of P. Control:
without the row part of M the identity fails.
(D) thm:perposition, smooth periodic coefficients without a commuting operator:
    the transport generator G(k) of the Bloch projections is bounded uniformly in the cutoff and in k,
    with entries O(1/(kappa_j^2 + kappa_l^2)). For Schroedinger operators the
    entry at the n-th gap grows like kappa/gap. The corrected position i(d/dk - G) is exactly linear in time (finite
    differences in k).
"""

import sys
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from operators import product

W, V, Z, X = sp.symbols("W V Z X")  # wp, wp', a primitive of wp, x
g2, g3, z, y = sp.symbols("g2 g3 z y")
CUBIC = 4 * W**3 - g2 * W - g3


def red(e):
    """Normal form: degree at most one in V."""
    poly = sp.Poly(sp.expand(e), V)
    out = 0
    for (k,), c in poly.terms():
        out += c * CUBIC ** (k // 2) * V ** (k % 2)
    return sp.expand(out)


def der(e):
    e = sp.expand(e)
    return red(sp.diff(e, W) * V + sp.diff(e, V) * (6 * W**2 - g2 / 2) + sp.diff(e, Z) * W + sp.diff(e, X))


def wpower(k):
    """Primitive of W^k."""
    if k == 0:
        return X
    if k == 1:
        return Z
    # (W^(k-2) V)' = (k-2) W^(k-3) V^2 + W^(k-2) (6 W^2 - g_2/2)
    out = W ** (k - 2) * V + sp.Rational(2 * k - 3, 2) * g2 * wpower(k - 2)
    if k > 2:
        out += (k - 2) * g3 * wpower(k - 3)
    return sp.expand(out / (4 * k - 2))


def primitive(e):
    out = 0
    for (i, j), c in sp.Poly(red(e), W, V).terms():
        assert j < 2
        out += c * (W ** (i + 1) / (i + 1) if j else wpower(i))
    assert red(der(out) - e) == 0
    return sp.expand(out)


def mul(a, b):
    return {k: w for k, v in product(a, b, 0, der).items() if (w := red(v)) != 0}


def add(a, b, s=1):
    out = {k: red(a.get(k, 0) + s * b.get(k, 0)) for k in set(a) | set(b)}
    return {k: v for k, v in out.items() if v != 0}


def power(a, n):
    out = {0: sp.Integer(1)}
    for _ in range(n):
        out = mul(out, a)
    return out


def quantize(e, ell, pp, tail=None):
    """Sum of coefficient * tail * L^a P^b."""
    out = {}
    for (a, b), c in sp.Poly(sp.expand(e), z, y).terms():
        op = mul(power(ell, a), power(pp, b))
        op = mul(tail, op) if tail else op
        out = add(out, mul({0: c}, op))
    return out


def data(q1, q0, pp):
    c0 = red(der(q1) / 2 + q0)
    ell = {3: sp.Integer(1), 1: q1, 0: c0}
    assert add(mul(ell, pp), mul(pp, ell), -1) == {}
    jets = [sp.Matrix([[1, 0, 0]]), sp.Matrix([[0, 1, 0]]), sp.Matrix([[0, 0, 1]])]

    def step(r):
        return sp.Matrix([[red(der(r[0]) + r[2] * (z - c0)), red(der(r[1]) + r[0] - r[2] * q1), red(der(r[2]) + r[1])]])

    while len(jets) <= max(pp) + 2:
        jets.append(step(jets[-1]))
    row = sum((c * jets[k] for k, c in pp.items()), sp.zeros(1, 3)).applyfunc(red)
    rows = [row, step(row), step(step(row))]
    jm = sp.Matrix.vstack(*rows)
    curve = red((y * sp.eye(3) - jm).det(method="berkowitz"))
    assert not curve.has(W) and not curve.has(V)
    a = red((y * sp.eye(3) - jm).adjugate()[0, 2])
    r = ((jm + (2 * y - jm.trace()) * sp.eye(3)) * jm.diff(z))[0, :].applyfunc(red)
    prim = sum(primitive(c) * z**i * y**j for (i, j), c in sp.Poly(a, z, y).terms())
    rop = {}
    for j in range(3):
        rop = add(rop, quantize(r[j], ell, pp, {j: sp.Integer(1)}))
    # A coefficient of r stands to the left of d^j, and quantize puts c * d^j * L^a P^b.
    m = add(quantize(prim, ell, pp), rop)
    fy, fz = sp.diff(curve, y), sp.diff(curve, z)
    assert add(add(mul(ell, m), mul(m, ell), -1), quantize(fy, ell, pp), -1) == {}
    assert add(add(mul(pp, m), mul(m, pp), -1), quantize(fz, ell, pp)) == {}
    print("  F =", sp.factor(curve), "| order of M", max(m), "| order of the row part", max(rop))
    return ell, curve, a, prim, rop


def pairs():
    gam, p0 = sp.Rational(4, 5), sp.Rational(3, 10)
    q1 = -3 * W + sp.Rational(3, 4) * gam**2
    # q_0 = i p, P = d^2 + (2/3) q_1 + i gamma d
    one = (q1, sp.expand(sp.I * (-gam * q1 / 2 + p0)), {2: sp.Integer(1), 1: sp.I * gam, 0: sp.expand(2 * q1 / 3)})
    five = {5: sp.Integer(1), 3: -40 * W, 2: -60 * V, 1: 40 * W**2 + 38 * g2, 0: 160 * W * V}
    return {"genus 1, nonconstant q_0": one, "genus 1": (-3 * W, sp.Integer(0), {2: sp.Integer(1), 0: -2 * W}),
            "genus 4": (-24 * W, sp.Integer(0), five)}


def fibres(name, q1, pp, res, nmodes, ntest):
    _, curve, a, prim, rop = res
    e1, e2, e3 = 1.2, -0.2, -1.0
    vals = {g2: 2 * (e1**2 + e2**2 + e3**2), g3: 4 * e1 * e2 * e3}
    mod = (e2 - e3) / (e1 - e3)
    period = float(2 * mp.ellipk(mod) / mp.sqrt(e1 - e3))
    n = 256
    xs = np.arange(n) * period / n
    sn = [mp.ellipfun("sn", mp.mpf(t) * mp.sqrt(e1 - e3), m=mod) for t in xs]
    w = np.array([float(e3 + (e2 - e3) * s**2) for s in sn])
    freq = 2 * np.pi / period * np.fft.fftfreq(n, 1 / n)
    dw = np.fft.ifft(1j * freq * np.fft.fft(w)).real
    mean = w.mean()
    coef = np.fft.fft(w - mean)
    zp = np.fft.ifft(np.where(freq == 0, 0, coef / np.where(freq == 0, 1, 1j * freq))).real  # Z - <W> x, periodic
    modes = np.arange(-nmodes, nmodes + 1)

    def mult(e):
        f = sp.lambdify((W, V, Z), sp.sympify(e).subs(vals), "numpy")(w, dw, zp) * np.ones(n)
        hat = np.fft.fft(f) / n
        return hat[(modes[:, None] - modes[None, :]) % n]

    # a_* = mean of a; the bounded part of the primitive replaces Z by Z - <W> x and drops X.
    astar = sum(sp.sympify(sp.diff(primitive(c), X) + mean * sp.diff(primitive(c), Z)).subs(vals) * z**i * y**j
                for (i, j), c in sp.Poly(a, z, y).terms())
    bounded = prim.subs(X, 0)
    fy = sp.diff(curve, y).subs(vals)
    worst = control = 0
    norm = []
    mpow = np.linalg.matrix_power
    for theta in (0.37, 1.9):
        k = (theta + 2 * np.pi * modes) / period
        d = np.diag(1j * k)

        def op(coeffs, d=d):
            return sum(mult(c) @ mpow(d, j) for j, c in coeffs.items())

        ell = op({3: 1, 1: q1, 0: der(q1) / 2})
        p = op(pp)

        def poly(e, left=False, ell=ell, p=p):
            out = 0
            for (i, j), c in sp.Poly(sp.expand(e), z, y).terms():
                mat = mpow(ell, i) @ mpow(p, j)
                out = out + (mult(c) @ mat if left else complex(c) * mat)
            return out

        nn, fmat = poly(astar), poly(fy)
        lpart = poly(bounded, True)
        full = lpart + op(rop)
        ninv = np.linalg.inv(nn)
        h = 1j * ell
        ev, u = np.linalg.eigh((h + h.conj().T) / 2)
        order = np.argsort(abs(ev))[:ntest]
        u = u[:, order]
        vel = -fmat @ ninv  # i[iL, M] = -[L, M]
        cur = -3 * d @ d - mult(q1)
        for corr, kind in ((full, 0), (lpart, 1)):
            kk = corr @ ninv
            err = np.abs(u.conj().T @ (cur + 1j * (h @ kk - kk @ h) - vel) @ u).max()
            if kind:
                control = max(control, err)
            else:
                worst = max(worst, err)
                norm.append(np.linalg.norm(u.conj().T @ kk @ u, 2))
        # Hellmann-Feynman slopes of the bands against the eigenvalues of V.
        slope = np.sort(np.linalg.eigvals(u.conj().T @ vel @ u).real)
        dk = np.sort(np.array([np.vdot(u[:, j], cur @ u[:, j]).real for j in range(ntest)]))
        assert np.abs(slope - dk).max() < 1e-5, (name, np.abs(slope - dk).max())
    # Real points of the curve: Q = i^m P, eta = i^m y, z = -i lam.
    m = max(pp)
    fa, fc = sp.lambdify((z, y), astar, "numpy"), sp.Poly(curve.subs(vals), y)
    cs = [sp.lambdify(z, c, "numpy") for c in fc.all_coeffs()]
    low = np.inf
    for lam in np.linspace(-60, 60, 4001):
        for root in np.roots([complex(c(-1j * lam)) for c in cs]):
            if abs((1j**m * root).imag) < 1e-7:
                low = min(low, abs(fa(-1j * lam, root)) / (1 + abs(lam)) ** ((2 * m - 2) / 3))
    print(f"  {name}: identity {worst:.1e}, without the row part {control:.2f}, |K| {max(norm):.3f}, min |g_*|/(1+|lam|)^((2m-2)/3) {low:.3f}")
    assert worst < 1e-5 and control > 1e-2 and low > 1e-3
    exact = {g2: sp.Rational(124, 25), g3: sp.Rational(24, 25)}  # e_j = 6/5, -1/5, -1
    fe = curve.subs(exact)
    assert abs(vals[g2] - exact[g2]) + abs(vals[g3] - exact[g3]) < 1e-12
    assert sp.groebner([fe, sp.diff(fe, y), sp.diff(fe, z)], y, z).exprs == [1]  # nonsingular
    if name == "genus 1":
        assert e3 < mean < e2
        assert sp.simplify(astar - (y - mean)) == 0


def fibre(k, n, order):
    """Fibre of i d^3 + i q_1 d + i q_1'/2 - p (order 3) or of -d^2 + q (order 2), period one, and its k-derivative."""
    modes = np.arange(-n, n + 1)
    kap = np.diag(k + 2 * np.pi * modes).astype(complex)

    def mult(c):
        out = np.zeros((2 * n + 1,) * 2, complex)
        for m, v in c.items():
            out += np.diag(np.full(2 * n + 1 - abs(m), v), -m)
        return out

    q = mult({0: 1.5, 1: 6.0, -1: 6.0, 2: 2 - 1j, -2: 2 + 1j})
    if order == 2:
        return kap @ kap + q, 2 * kap
    p = mult({1: 5j, -1: -5j, 3: 2.0, -3: 2.0})
    # i q d + i q'/2 = -(q kappa + kappa q)/2
    return kap @ kap @ kap - (q @ kap + kap @ q) / 2 - p, 3 * kap @ kap - q


def generator(k, n, order):
    h, a = fibre(k, n, order)
    ev, u = np.linalg.eigh(h)
    am = u.conj().T @ a @ u
    den = ev[None, :] - ev[:, None] + np.eye(len(ev))
    with np.errstate(divide="ignore", invalid="ignore"):  # numerically closed gaps of the control
        g = am / den
    np.fill_diagonal(g, 0)  # <u_l, d_k u_j> = <u_l, H' u_j> / (E_j - E_l)
    return ev, u, g, np.diag(am).real


def periodic():
    ks = np.linspace(-np.pi, np.pi, 81) + 0.0123
    sizes = {}
    for n in (12, 24, 48):
        inner, decay = 0, 0
        for k in np.append(ks, (0, np.pi)):
            ev, _, g, _ = generator(k, n, 3)
            keep = np.argsort(abs(ev))[: 2 * n - 7]  # drop the modes near the cutoff
            g = g[np.ix_(keep, keep)]
            assert np.isfinite(g).all()
            inner = max(inner, np.linalg.norm(g, 2))
            kk = abs(ev[keep]) ** (2 / 3)
            w = kk[:, None] + kk[None, :]
            decay = max(decay, (abs(g) * w)[w > 800].max())
        assert round(inner, 3) == 0.123, inner
        sizes[n] = inner
        print(f"  order 3, modes {n}: sup |G| {inner:.4g}, weighted entries {decay:.3g}")
        assert decay < 30
    assert abs(sizes[48] - sizes[24]) < 1e-6 * sizes[24]
    # Control: order two at the edges k = pi, 0 of the first gaps.
    grow = []
    for gap in range(1, 7):
        ev, _, g, _ = generator(np.pi * (gap % 2), 24, 2)
        grow.append((ev[gap] - ev[gap - 1], abs(g[gap, gap - 1])))
    print("  order 2, (gap, entry):", ", ".join(f"({a:.3g}, {b:.3g})" for a, b in grow))
    assert grow[-1][1] > 100 * grow[0][1]
    assert np.isfinite(grow).all()
    assert np.isclose(grow[0][1], 0.56, rtol=0.02)
    assert np.isclose(grow[-1][1], 1.2e5, rtol=0.05)
    assert all(abs(a * b / (2 * np.pi * j) - 1) < 0.35 for j, (a, b) in enumerate(grow, 1))
    # Exact linear motion, with d/dk by central differences of a smooth family of states.
    n, k, step, t = 14, 0.7, 1e-4, 0.013
    modes = np.arange(-n, n + 1)

    def state(kk):
        return np.exp(-((kk + 2 * np.pi * modes) ** 2) / 300 + 0.3j * kk * modes)

    def moved(kk, tt):
        h, _ = fibre(kk, n, 3)
        ev, u = np.linalg.eigh(h)
        return u @ (np.exp(-1j * tt * ev) * (u.conj().T @ state(kk)))

    def corrected(tt):
        _, u, g, _ = generator(k, n, 3)
        d = (8 * (moved(k + step, tt) - moved(k - step, tt)) - moved(k + 2 * step, tt)
             + moved(k - 2 * step, tt)) / (12 * step)
        return 1j * (d - u @ (g @ (u.conj().T @ moved(k, tt))))

    ev, u, _, vel = generator(k, n, 3)
    back = u @ (np.exp(1j * t * ev) * (u.conj().T @ corrected(t)))
    err = np.linalg.norm(back - corrected(0) - t * (u @ (vel * (u.conj().T @ state(k)))))
    print(f"  linear motion in one fibre {err:.1e}, displacement {np.linalg.norm(back - corrected(0)):.3g}")
    assert err < 1e-6


def main():
    print("(A) exact operator identities")
    ps = pairs()
    results = {}
    for name, args in ps.items():
        print(" ", name)
        results[name] = data(*args)
    print("(B), (C) Bloch fibres")
    fibres("genus 1", ps["genus 1"][0], ps["genus 1"][2], results["genus 1"], 24, 13)
    fibres("genus 4", ps["genus 4"][0], ps["genus 4"][2], results["genus 4"], 20, 11)
    print("(D) periodic coefficients, no commuting operator")
    periodic()
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""Codex. Verify and strengthen Tanaka's planar bounds using the pinned data.

Run with Python 3 and the path to certificates.json.gz from
https://github.com/tomato414941/truth-mines/tree/b1af94d39838e39119c3044a0d65557fdd409a8f/experiments/buckling-plate-eigenvalue-ratio-bounds
Only the data are used. See the planar subsection of plate-ratios.tex.
Each entry in a differential expression is a coefficient and four exponents
for x^p y^q times the (i,j) derivative of u. Integrate the derivatives of the
first factor onto the other factors to obtain a symmetric differential operator.
"""

import gzip
import hashlib
import json
import sys
from collections import defaultdict
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path


def powers(n):
    return [(k - j, j) for k in range(n + 1) for j in range(k + 1)]


def positive(tri):
    assert all(len(row) == i + 1 for i, row in enumerate(tri))
    a = [
        [Q(tri[max(i, j)][min(i, j)]) for j in range(len(tri))] for i in range(len(tri))
    ]
    b = [row[:] for row in a]
    for j in range(len(b)):
        assert b[j][j] > 0
        for i in range(j + 1, len(b)):
            if b[i][j]:
                f = b[i][j] / b[j][j]
                for k in range(j + 1, len(b)):
                    b[i][k] -= f * b[j][k]
    return a


def derive(terms, axis):
    out = []
    for c, key in terms:
        if key[axis]:
            nxt = list(key)
            nxt[axis] -= 1
            out.append((c * key[axis], tuple(nxt)))
        nxt = list(key)
        nxt[axis + 2] += 1
        out.append((c, tuple(nxt)))
    return out


def laplace(terms):
    return sum((derive(derive(terms, i), i) for i in (0, 1)), [])


def check_cell(buck, L, t, cell):
    lo, hi = [Q(cell[k]) if cell[k] is not None else None for k in ("lo", "hi")]
    n = 2 if None not in (lo, hi) else 1
    rows = [
        [(1, ab + ij)]
        for ab in powers(n)
        for ij in powers(2)
        if not (buck and sum(ab) == n and ij == (0, 0))
    ]
    G, R = map(positive, cell["Z"])
    assert len(G) == len(rows) and len(R) == 2 * n
    u, x, y, xx, xy, yy = [[(1, ab + (0, 0))] for ab in powers(2)]
    radial = xx + yy
    P = [x, y]
    const = Q(0)
    if n == 2:
        assert lo < hi
        P.extend([xx + [(-1, yy[0][1])], radial + [(-(lo + hi) / 2, u[0][1])]])
        const += (t - 1) * ((hi - lo) / 2) ** 2 * R[3][3]

    # Symmetric differential operator associated to each real quadratic form.
    op = defaultdict(Q)

    def product(weight, terms, others):
        if not weight:
            return
        for c, (p, q, a, b) in terms:
            for d, (r, s, e, f) in others:
                # Half of each polarization, common factor 1/2 omitted.
                for i, j, k, l in ((a, b, e, f), (e, f, a, b)):
                    for v in range(min(p + r, i) + 1):
                        for w in range(min(q + s, j) + 1):
                            fac = (
                                comb(i, v)
                                * comb(j, w)
                                * comb(p + r, v)
                                * comb(q + s, w)
                                * factorial(v)
                                * factorial(w)
                                * (-1) ** (i + j)
                            )
                            op[p + r - v, q + s - w, k + i - v, l + j - w] += (
                                weight * c * d * fac
                            )

    def denom(weight, U, V):
        if buck:
            for i in (0, 1):
                product(weight, derive(U, i), derive(V, i))
        else:
            product(weight, U, V)

    def energy(weight, U, V):
        product(weight, laplace(U), laplace(V))

    for i, U in enumerate(rows):
        for j, V in enumerate(rows):
            product(G[i][j], U, V)
    for i, U in enumerate(P):
        for j, V in enumerate(P):
            energy(R[i][j] / L, U, V)
            denom(-t * R[i][j], U, V)

    # Only the equation, centering, normalization and overlap inequalities
    # are needed. Ignore the divergence and null-Lagrangian multipliers.
    mon = powers(2 * n)
    co = list(map(Q, cell["mu"][-len(mon) - min(4, len(P) + 1):]))
    for c, ab in zip(co, mon):
        V = [(1, ab + (0, 0))]
        energy(c, u, V)
        denom(-L * c, u, V)
    for c, V in zip(co[len(mon): -1], P[:3]):
        denom(c, u, V)
    denom(co[-1], u, u)
    const -= co[-1]
    for tag, value, sign in [("lower", lo, 1), ("upper", hi, -1)]:
        if value is not None:
            coeff = Q(cell["nu"][tag])
            assert coeff >= 0
            denom(sign * coeff, u, radial)
            const -= sign * coeff * value
    assert const < 0
    assert not any(op.values()), [(k, v) for k, v in op.items() if v][:5]
    # A diagonal majorant for R, then the analytic trace estimate.
    z = [sum(map(abs, row)) for row in R]
    H = max(z[:2]) * (Q(6, 15) if buck else Q(80, 100))
    if n == 2:
        if buck:
            assert hi <= Q(3, 10)
            H += z[2] * (24 * hi / 15 + Q(64, 225)) + z[3] * (24 * hi / 15 + Q(16, 225))
        else:
            assert 0 <= lo < hi <= Q(1, 5) and hi * (100 * hi + 40) < Q(7, 2) ** 2
            M = Q(2) + Q(7, 2)
            H += z[2] * (24 * M - 16) / 100 + z[3] * (24 * M - 32) / 100
    assert H > 0
    return lo, hi, -const, H


def main(path):
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    data = Path(path).read_bytes()
    assert (
        hashlib.sha256(data).hexdigest()
        == "dc3214240c5d3e08d3473bc95bedb6f3e55ad78f6ee33953b5587d70526c1f31"
    )
    obj = json.loads(gzip.decompress(data))
    for name, L, t in [("buckling", 15, Q(991, 500)), ("plate", 100, Q(2501, 500))]:
        block = obj[name]
        assert Q(block["lam1"]) == L and Q(block["t"]) == t
        cells = [check_cell(name == "buckling", L, t, row) for row in block["cells"]]
        assert cells[0][0] is None and cells[-1][1] is None
        assert all(a[1] == b[0] and a[1] is not None for a, b in zip(cells, cells[1:]))
        assert len(cells) == (35 if name == "buckling" else 16)
        delta = Q(1, 2500) if name == "buckling" else Q(3, 12500)
        margin = min((t - 1) * c / (H + c) for _, _, c, H in cells)
        assert margin > delta
        # The same diagonal-majorant argument cannot certify twice this gain.
        assert margin < 2 * delta
        print(
            f"{name}: {len(cells)} cells. Bound < {t - delta}, minimum gain {float(margin):.10f}."
        )
        print("Smallest certificate constant", min(c[2] for c in cells))
        # Negative control. Perturb the equation multiplier at weight 1.
        bad = dict(block["cells"][0])
        bad["mu"] = list(bad["mu"])
        bad["mu"][-9] = str(Q(bad["mu"][-9]) + 1)
        try:
            check_cell(name == "buckling", L, t, bad)
        except AssertionError:
            print("Perturbed equation multiplier rejected.")
        else:
            raise AssertionError("Negative control was accepted")


if __name__ == "__main__":
    main(
        sys.argv[1]
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[1]
        / "references/tanaka-plate-certificates.json.gz"
    )

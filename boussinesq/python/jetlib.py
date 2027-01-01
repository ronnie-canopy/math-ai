"""Differential-polynomial tools for checking the jet-matrix formulas (p = 3, DGU normalization)."""

from functools import cache, lru_cache

import sympy as sp

z, y = sp.symbols("z y")
MAX_ORDER: int = 24


@cache
def jet(name: str, k: int) -> sp.Symbol:
    """k-th x-derivative of the function `name`, as an independent symbol."""
    return sp.Symbol(f"{name}_{k}")


def dx(expr: sp.Expr, times: int = 1) -> sp.Expr:
    """Total x-derivative on the jet symbols name_k."""
    for _ in range(times):
        expr = _derivative(expr)
    return expr


@lru_cache(maxsize=512)
def _derivative(expr: sp.Expr) -> sp.Expr:
    """Reuse common prefixes of repeated total derivatives of immutable expressions."""
    out = sp.Integer(0)
    for s in expr.free_symbols:
        if "_" in s.name:
            name, k = s.name.rsplit("_", 1)
            out += sp.diff(expr, s) * jet(name, int(k) + 1)
    return sp.expand(out)


def jet_matrix(top_row: list[sp.Expr], u: list[sp.Expr]) -> sp.Matrix:
    """Rows of J from its first row; L = d^p + sum u_j d^j, so psi^(p) = z psi - sum u_j psi^(j)."""
    p = len(u)
    rows = [[sp.expand(e) for e in top_row]]
    for _ in range(p - 1):
        prev = rows[-1]
        rows.append([
            sp.expand(
                dx(prev[r]) + (prev[r - 1] if r else 0) + prev[p - 1] * ((z if r == 0 else 0) - u[r])
            )
            for r in range(p)
        ])
    return sp.Matrix(rows)


def e2(m: sp.Matrix) -> sp.Expr:
    n = m.shape[0]
    return sp.expand(sum(m[i, i] * m[j, j] - m[i, j] * m[j, i] for i in range(n) for j in range(i + 1, n)))


def e3(m: sp.Matrix) -> sp.Expr:
    return sp.expand(m.det(method="berkowitz"))

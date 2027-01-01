"""Exact products of scalar pseudo-differential operators in left coefficient form."""

from collections.abc import Callable
from math import comb

import sympy as sp

PsiDO = dict[int, sp.Expr]


def product(a: PsiDO, b: PsiDO, cutoff: int, derivative: Callable[[sp.Expr], sp.Expr]) -> PsiDO:
    """Apply the generalized Leibniz rule, keeping orders >= cutoff.

    Each right coefficient needs just one chain of derivatives, shared by
    all left terms. For m < 0 use binom(m,k) = (-1)^k binom(k-m-1,k).
    """
    out: PsiDO = {}
    for n, coeff in b.items():
        derivatives = [coeff]
        for m, left in a.items():
            limit = m + n - cutoff
            if m >= 0:
                limit = min(m, limit)
            for k in range(limit + 1):
                if k == len(derivatives):
                    derivatives.append(derivative(derivatives[-1]))
                if derivatives[k] == 0:
                    break
                weight = comb(m, k) if m >= 0 else (-1)**k * comb(k-m-1, k)
                power = m + n - k
                out[power] = out.get(power, 0) + weight * left * derivatives[k]
    return {n: value for n, expr in out.items() if (value := sp.expand(expr)) != 0}

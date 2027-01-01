"""Which flows of the Boussinesq hierarchy keep H = i L_3 self-adjoint (q_1 real, q_0 = i p with p real)?

L_3 = d^3 + q_1 d + q_1'/2 + q_0 and P_r = (L_3^(r/3))_+, the differential part of the fractional power, r not
divisible by 3. The flow is  d L_3 / d t_r = [P_r, L_3] = a_r d + a_r'/2 + b_r,  that is  q_1,t = a_r, q_0,t = b_r.

Claim (paper 2, Section 2). For q_1 real and q_0 purely imaginary:
    P_r^* = (-1)^r P_r   (formal adjoint),
    r odd:   a_r is real and b_r purely imaginary, so the flow keeps the reality conditions for real t_r;
    r even:  a_r is purely imaginary and b_r real, so it keeps them for purely imaginary t_r.
So Q = i^r P_r is formally symmetric, and a combination sum_r c_r P_r gives a symmetric i^m (...) exactly when c_r is
real for r = m mod 2 and imaginary otherwise.

Exact check for r = 1, 2, 4, 5, 7, 8 with differential polynomials in jet variables. L_3^(1/3) is computed as a
pseudo-differential series d + u_1 d^-1 + u_2 d^-2 + ..., truncated far enough for the positive parts to be exact.
"""

from functools import lru_cache
from itertools import pairwise

import sympy as sp

DEPTH: int = 30  # number of jet variables
TRUNC: int = 9  # keep pseudo-differential orders >= -TRUNC
A = sp.symbols(f"a0:{DEPTH}", real=True)  # q_1 and its derivatives
C = sp.symbols(f"c0:{DEPTH}", real=True)  # p and its derivatives, q_0 = i p
Series = dict[int, sp.Expr]  # order of d  ->  coefficient


NEXT = {v: w for jets in (A, C) for v, w in pairwise(jets)}


@lru_cache(maxsize=512)
def dx(f: sp.Expr) -> sp.Expr:
    out = sp.Integer(0)
    for v in f.free_symbols:
        if v in NEXT:
            out += sp.diff(f, v) * NEXT[v]
    assert not f.has(A[-1]) and not f.has(C[-1]), "increase DEPTH"
    return sp.expand(out)


def multiply(a: Series, b: Series, cutoff: int = -TRUNC) -> Series:
    """Product of two pseudo-differential series: (f d^i)(g d^j) = sum_k binom(i, k) f g^(k) d^(i + j - k)."""
    out: Series = {}
    for i, f in a.items():
        for j, g in b.items():
            der = g
            k = 0
            while i + j - k >= cutoff and (i < 0 or k <= i) and der != 0:
                out[i + j - k] = out.get(i + j - k, sp.Integer(0)) + sp.binomial(i, k) * f * der
                k += 1
                if i + j - k >= cutoff and (i < 0 or k <= i):
                    der = dx(der)
    return {n: sp.expand(c) for n, c in out.items() if sp.expand(c) != 0}


def positive(a: Series) -> Series:
    return {n: c for n, c in a.items() if n >= 0}


def subtract(a: Series, b: Series) -> Series:
    out = {n: sp.expand(a.get(n, 0) - b.get(n, 0)) for n in set(a) | set(b)}
    return {n: c for n, c in out.items() if c != 0}


def adjoint(a: Series) -> Series:
    """Formal adjoint of a differential operator: sum_k (-1)^k d^k conj(a_k)."""
    out: Series = {}
    for k, c in a.items():
        for n, e in multiply(a={k: sp.Integer(-1) ** k}, b={0: sp.conjugate(c)}).items():
            out[n] = sp.expand(out.get(n, sp.Integer(0)) + e)
    return {n: c for n, c in out.items() if c != 0}


Q1, Q0 = A[0], sp.I * C[0]
L3: Series = {3: sp.Integer(1), 1: Q1, 0: A[1] / 2 + Q0}


def cube_root() -> Series:
    """L_3^(1/3): the coefficient of d^(2 - k) in Lambda^3 is 3 u_k + (terms with u_j, j < k)."""
    root: Series = {1: sp.Integer(1)}
    for k in range(1, TRUNC + 1):
        cube = multiply(multiply(root, root, 1 - k), root, 2 - k)
        u_k = sp.expand((L3.get(2 - k, sp.Integer(0)) - cube.get(2 - k, sp.Integer(0))) / 3)
        if u_k != 0:
            root[-k] = u_k
    cube = multiply(a=multiply(a=root, b=root), b=root)
    assert all(n < 3 - TRUNC for n in subtract(a=cube, b=L3)), "Lambda^3 = L_3 up to the truncation"
    return root


def main() -> None:
    root = cube_root()
    print(f"L_3^(1/3) = d + ({root[-1]}) d^-1 + ({sp.factor(root[-2])}) d^-2 + ...   (cube checked to order d^{3 - TRUNC})")

    power: Series = {0: sp.Integer(1)}
    ok = True
    for r in range(1, 9):
        # The remaining 8-r factors can raise the order by at most 8-r.
        power = multiply(a=power, b=root, cutoff=r - 8)
        if r % 3 == 0:
            continue
        assert r - 1 <= TRUNC - 1
        p_r = positive(a=power)
        flow = subtract(a=multiply(a=p_r, b=L3), b=multiply(a=L3, b=p_r))
        assert max(flow, default=0) <= 1, "the commutator has order at most one"
        a_r = flow.get(1, sp.Integer(0))
        b_r = sp.expand(flow.get(0, sp.Integer(0)) - dx(a_r) / 2)
        symmetric = subtract(a=adjoint(a=p_r), b={n: (-1) ** r * c for n, c in p_r.items()}) == {}
        if r % 2:
            parity = sp.im(a_r) == 0 and sp.re(b_r) == 0
        else:
            parity = sp.re(a_r) == 0 and sp.im(b_r) == 0
        ok = ok and symmetric and parity and (a_r != 0 or b_r != 0)
        kind = "real t: q_1,t real, q_0,t imaginary" if r % 2 else "imaginary t: q_1,t imaginary, q_0,t real"
        print(f"r = {r}: order of P_r = {max(p_r)},  P_r^* = (-1)^r P_r: {symmetric},  {kind}: {parity}")
        if r <= 2:
            print(f"       q_1,t = {a_r}   q_0,t = {b_r}     (a_k = d^k q_1, c_k = d^k p, q_0 = i p)")
    assert ok
    print("ALL PASS")


if __name__ == "__main__":
    main()

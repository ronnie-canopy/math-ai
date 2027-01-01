"""Tests for notes/tree-zeta.md.

1. (n-1)! * sum of r_k(q)^(-n) = (1 - q)^(n-1) T(K_n; 1, q), where -r_k(q) are the zeros of the deformed
   exponential E_q(x) = sum q^(n(n-1)/2) x^n / n!. Exact power sums from Newton's identities against
   trees listed one by one, and floating-point zeros.
2. Expansion of the zeros as q tends to one.
   The first zero is never below 1/(e(1 - q)). Zeros of J_nu with nu = 1/eps have the same Airy term.
3. The tree transform against Psi(tau) (1 + 7 sqrt(tau) / (3 sqrt(n))).
"""
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from math import comb, factorial, sqrt

import mpmath as mp
import numpy as np
from check_graph_rate import transform
from check_mixed_claude import tree_polynomial
from scipy.special import ai_zeros

ALPHA = -ai_zeros(200)[0]


def psi(tau):
    return sqrt(8 * np.pi * tau) * np.exp(-(2 * tau)**(1 / 3) * ALPHA).sum()


def power_sums(q, top):
    """Sums of r_k^(-n), n <= top, exactly, from E_q(x) = prod(1 + x / r_k)."""
    e = [q**comb(n, 2) / factorial(n) for n in range(top + 1)]
    p = [None]
    for n in range(1, top + 1):
        p.append((-1)**(n - 1) * n * e[n] + sum((-1)**(i - 1) * e[i] * p[n - i] for i in range(1, n)))
    return p


def zeros(eps, count, digits):
    """First zeros by sign changes, multiprecision. The search and the series share a fixed range."""
    mp.mp.dps = digits
    eps = mp.mpf(eps)
    q = mp.exp(-eps)
    unit = 1 / (mp.e * eps)
    top = unit * (1 + 4 * eps**(mp.mpf(2) / 3) * ALPHA[count]) * mp.exp(eps * count)
    terms, n = [mp.mpf(1)], 0
    while n < 20 or terms[-1] * top**n > mp.mpf(10)**(-digits):
        n += 1
        terms.append(terms[-1] * q**(n - 1) / n)

    def f(r):
        return mp.polyval(terms[::-1], -r)
    out, r, step = [], unit / 2, 1 + eps**(mp.mpf(2) / 3) / 4
    last = f(r)
    while len(out) < count:
        assert r < top, "range too short"
        new = r * step
        value = f(new)
        if last * value < 0:
            out.append(mp.findroot(f, (r, new), solver="anderson", tol=mp.mpf(10)**(-digits), verify=False))
        r, last = new, value
    return out


def check_identity():
    for q in (Fraction(1, 3), Fraction(4, 5)):
        p = power_sums(q, 7)
        assert p[1] == 1
        for n in range(2, 8):
            tree = sum(int(c) * q**m for m, c in enumerate(tree_polynomial(n))) if n > 2 else 1
            assert factorial(n - 1) * p[n] == (1 - q)**(n - 1) * tree
    return "exact root sums agree with listed trees for n <= 7"


def check_zeros(item):
    eps, digits = item
    out = []
    roots = zeros(eps, 6, digits)
    e = mp.mpf(eps)
    q = mp.exp(-e)
    for n in (8, 12):                                  # floating roots against the exact power sum
        exact = power_sums(q, n)[n]
        share = sum(r**-n for r in roots) / exact
        out.append(f"  eps {eps}: six zeros carry {float(share):.8f} of the sum for n = {n}")
        assert 0 < share < 1 + mp.mpf(10)**-20
    for k, r in enumerate(roots[:3]):
        value = (mp.e * e * r * mp.exp(e / 2) - 1 - mp.mpf(2)**(-mp.mpf(1) / 3) * ALPHA[k] * e**(mp.mpf(2) / 3)) / e
        rest = (value + mp.mpf(1) / 6) / e**(mp.mpf(1) / 3)
        out.append(f"  eps {eps}, zero {k + 1}: linear coefficient {float(value):9.5f}, remainder / eps^(1/3) {float(rest):8.4f}")
    return "\n".join(out)


def check_first_zero():
    out = []
    for eps in ("3", "1", "0.3", "0.1", "0.03"):
        r = zeros(eps, 1, 50)[0]
        q = mp.exp(-mp.mpf(eps))
        value = r * mp.e * (1 - q)
        assert value > 1
        out.append(f"  q {float(q):.4f}: e (1 - q) r_1 = {float(value):.5f}")
    for eps in ("0.01", "0.003"):
        e = mp.mpf(eps)
        for k, r in enumerate(zeros(eps, 3, 200), 1):
            bessel = mp.besseljzero(1 / e, k) * e
            out.append(f"  eps {eps}, zero {k}: (Bessel - e eps r) / eps = {float((bessel - mp.e * e * r) / e):.4f}")
    return "\n".join(out)


def check_rate(tau):
    out, rest = [], []
    for n in (32, 128, 512, 2048):
        ratio = transform(n, tau) / psi(tau)
        rest.append(n * (ratio - 1 - 7 * sqrt(tau / n) / 3))
        out.append(f"  tau {tau:4}, n {n:5}: scaled {sqrt(n) * (ratio - 1) / sqrt(tau):8.5f}, n * remainder {rest[-1]:8.4f}")
    assert abs(rest[-1] / rest[-2] - 1) < 0.1
    return "\n".join(out)


if __name__ == "__main__":
    with ProcessPoolExecutor(6) as pool:
        first = pool.submit(check_identity)
        second = [pool.submit(check_zeros, item) for item in (("0.03", 60), ("0.01", 90), ("0.003", 200))]
        bound = pool.submit(check_first_zero)
        third = [pool.submit(check_rate, tau) for tau in (0.1, 1, 4)]
        print(first.result(), flush=True)
        print("zeros, limit of the linear coefficient is -1/6")
        for job in second:
            print(job.result(), flush=True)
        print("first zero against 1/(e(1 - q)), and Bessel zeros of order 1/eps, limit of the last column 2/3")
        print(bound.result(), flush=True)
        print("rate, limit of the scaled value is 7/3")
        for job in third:
            print(job.result(), flush=True)
    print("PASS")

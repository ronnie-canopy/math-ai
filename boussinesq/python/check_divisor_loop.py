"""Part V.2.7. An exchange of real solutions in the genus-four inverse problem.

Use exact real-root counts for a transverse collision of nonreal zeros. The
tracking calculation illustrates the loop separately: it is not a certificate
between mesh points. Keep labels by continuation, never by sorting roots again.
"""
from itertools import product

import numpy as np
import sympy as sp


def family():
    a, t, lam, u = sp.symbols("a t lam u")
    # Substitute eta=C/lam - a*lam - t into the characteristic polynomial.
    c = sp.Rational(1920996, 625)
    g, h = sp.Rational(124, 25), sp.Rational(24, 25)
    v = c-a*lam**2-t*lam
    p = sp.Poly(v**3-(44*g*lam**2+3136*g*h)*lam**2*v
                + lam**8+208*h*lam**6+(3136*g**3+12544*h**2)*lam**4, lam)
    assert p.LC() == 1 and p.nth(0) == c**3
    q = sp.Poly(sum(p.nth(2*i).subs(t, 0)*u**i for i in range(5)), u)
    assert q.as_expr().subs(u, lam**2).expand() == p.as_expr().subs(t, 0).expand()
    assert (p.as_expr().diff(a)-lam*p.as_expr().diff(t)).expand() == 0
    lo, hi = sp.Integer(4), sp.Rational(201, 50)
    for x, negative in [(lo, 2), (hi, 0)]:
        r = sp.Poly(q.as_expr().subs(a, x), u)
        assert r.count_roots(-sp.oo, 0) == negative and r.count_roots(0, sp.oo) == 0

    disc = sp.Poly(q.discriminant(), a)
    assert disc.eval(lo)*disc.eval(hi) < 0 and disc.count_roots(lo, hi) == 1
    assert sp.gcd(disc, disc.diff()).count_roots(lo, hi) == 0
    for _ in range(50):
        mid = (lo+hi)/2
        if disc.eval(lo)*disc.eval(mid) < 0:
            hi = mid
        else:
            lo = mid
    print(f"simple discriminant root a* = {float(lo):.12f} (bracket width {float(hi-lo):.2g})")
    return float(lo), sp.lambdify((a, t), p.all_coeffs(), "numpy")


def track(center, poly, steps):
    worst, gap = 0., np.inf
    for j in range(steps+1):
        phase = 2*np.pi*j/steps
        a, t = center+.001*np.cos(phase), .027*np.sin(phase)
        values = np.roots(poly(a, t))
        upper = values[values.imag > 0]
        assert len(upper) == 4
        distances = abs(upper[:, None]-upper[None, :])
        gap = min(gap, np.min(distances+1e4*np.eye(4)))
        if j == 0:
            start = prev = upper[np.argsort(upper.imag)]
        else:
            indices = abs(prev[:, None]-upper[None, :]).argmin(axis=1)
            assert len(set(indices)) == 4
            new = upper[indices]
            worst = max(worst, np.max(abs(new-prev)))
            prev = new
    assert worst < gap/10
    perm = abs(prev[:, None]-start[None, :]).argmin(axis=1)
    assert np.max(abs(prev-start[perm])) < 1e-8
    assert sorted(perm) == list(range(4)) and sum(perm != np.arange(4)) == 2
    moved = sum(any(bits[i] != bits[j] for i, j in enumerate(perm))
                for bits in product((0, 1), repeat=4))
    assert moved == 8
    print(f"{steps} steps, max jump {worst:.5g}, min sampled gap {gap:.5g}, permutation {perm}")
    return tuple(perm)


def main():
    center, poly = family()
    assert track(center, poly, 128) == track(center, poly, 512)
    print("ALL PASS: two negative roots lost, one upper transposition, 8 of 16 choices moved")


if __name__ == "__main__":
    main()

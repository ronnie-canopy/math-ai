"""IV, Theorem 5.1, the inequality with two budgets Q = |q_1|_1, P = |p|_1.

A  constants of the high range |E| >= 1 and of the common final bound, with rational bounds
B  exact: the dilation, the switch at |E|^(1/3) = P/Q, the budgets spent by the blocks of the converse
C  the sum min(|E|^(1/3)/Q, |E|^(1/2)/sqrt(QP)) on explicit families, against 17000. The largest values show how
   far the constant is from optimal
The joining of infinitely many blocks is not tested.
"""
from fractions import Fraction as F

import numpy as np
import sympy as sp


def constants():
    pi, g = F(355, 113), F(42, 10)
    assert F(16, 15)*(2+8*pi+F(3, 16)) < F(292, 10) and F(16, 15) < F(107, 100)
    # e/4 against 10.1 + 0.101 e + 1.61 n with n <= g/8
    assert pi**2*F(70711, 100000)+F(3, 32)*F(292, 10)+F(3, 32)*pi < F(101, 10)
    assert F(3, 32)*F(107, 100) < F(101, 1000) and F(3, 2)+F(3, 32)*F(107, 100) < F(161, 100)

    def gap(v):
        return v**3*(F(1, 4)-F(101, 1000))-F(101, 10)-F(161, 100)*v/8
    slope = 3*g**2*(F(1, 4)-F(101, 1000))-F(161, 800)
    assert gap(g) > 0 and slope > 0
    assert 9*g <= 45 and 4*2*g/7 <= F(40, 7)
    assert (45+F(40, 7)*F(15, 2))*96 < 8500
    print("A constants, gap at 4.2:", float(gap(g)))


def algebra():
    q, p, k, s = sp.symbols("Q P kappa s", positive=True)
    at = {s: p/q}
    f = p/q**2
    assert sp.simplify((k/s).subs(at)*f-k/q) == 0
    r32 = sp.Rational(3, 2)
    assert sp.simplify(((k/s)**r32).subs(at)*f-k**r32/sp.sqrt(q*p)) == 0
    assert sp.simplify((q/s+p/s**2).subs(at)*f-2) == 0
    # the two entries agree at the switch
    assert sp.simplify((k/q-k**r32/sp.sqrt(q*p)).subs(k, p/q)) == 0
    # low blocks: norms r and r at scale one become these after dilation by s
    r = (k/s)**r32
    assert sp.simplify(s*r-k**r32/sp.sqrt(s)) == 0 and sp.simplify(s**2*r-k**r32*sp.sqrt(s)) == 0
    assert sp.simplify(sp.sqrt(q*p)/sp.sqrt(s.subs(at))-q) == 0
    assert sp.simplify(sp.sqrt(q*p)*sp.sqrt(s.subs(at))-p) == 0
    print("B dilation, switch and budgets")


def total(levels, q, p):
    k = np.abs(np.asarray(levels, float))**(1/3)
    second = k**1.5/np.sqrt(q*p) if p > 0 else np.inf*k
    return float(np.sum(np.minimum(k/q, second)))


def families():
    out = {}
    # p = 0: N-solitons, Q = 3 sqrt(3) sum |E|^(1/3), and two equal point masses for one pair
    out["solitons, p = 0"] = total([1, -1, .3, -.3], 3*np.sqrt(3)*(2+2*.3**(1/3)), 0)
    out["two masses, p = 0"] = total([1, -1], 7.4459143, 0)
    # u = sech(bx)^(a/b) exp(-ix/2), E = 1, see check_mixed_cost.py
    a, best = np.sqrt(3)/2, 0.
    for b in np.geomspace(.02, 200, 400):
        q, p = (2/b)*(.75+2*a*b), (2/b)*(.75+a*b/2)
        best = max(best, total([1], q, p))
    out["one level, sech"] = best
    # one small level with norms (4 w, 4/w) sqrt|E|, w > 0, IX.3.1
    out["one small level"] = max(total([1e-6], 4*w*1e-3, 4/w*1e-3) for w in np.geomspace(.2, 5, 41))
    for name, v in out.items():
        assert 0 < v < 17000
        print(f"C {name}: {v:.4f}")
    assert abs(out["one small level"]-.25) < 1e-12
    # doubling Q and P separately relaxes the constraint
    assert total([1], 8, 2) < total([1], 4, 2) and total([1e-6], 1, 2) < total([1e-6], 1, 1)


if __name__ == "__main__":
    constants()
    algebra()
    families()
    print("ALL PASS")

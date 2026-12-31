"""Sharpness of V.2.8 on curves with several exceptional fibres.

Use x=lambda/sqrt(2) before translation, y=eta/(sigma*2^(k/2)).
These rational coefficients allow exact Sturm checks on the new curves.
Track the chosen root in the upper half-plane as a numerical diagnostic.
Propagate divisors by the Abel equations to test the delayed coefficient
differences independently. A tiny enclosure of zero tests consistency only.
"""
from itertools import product
from math import factorial

import numpy as np
import sympy as sp
from check_divisor_slopes import roots
from flint import acb, acb_mat, acb_series, ctx

x, y = sp.symbols("x y")
Q = sp.Rational
# (a/sqrt(2), R, d) with R^3 - 3R = 2*x^2 and d=2c*sqrt(1+rho^2).
DATA = [(Q(3), Q(3), 4), (Q(329, 32), Q(49, 8), 11), (Q(99), Q(27), 47)]


def curve(k, mode):
    data = DATA[:k]
    p = sp.prod(x-a for a, _, _ in data).expand()
    s, t = -3*p**2, 2*x**2*p**3
    eps = Q(1, 100)
    center = 3*sum(a for a, _, _ in data)/(3*k+2)
    target = 2*(x-center)**2+1 if mode == "sample" else sp.Integer(1)
    weights = []
    for a, r, d in data:
        c4 = 3*r*r-12
        assert r**3-3*r == 2*a**2 and 0 < c4 < d*d < 5*c4/4
        h = sp.div(p, x-a, x)[0]
        value = target.subs(x, a)/h.subs(x, a)
        weights.append(value)
    scale = eps/max(map(abs, weights))
    for (a, r, d), weight in zip(data, weights, strict=True):
        delta = abs(weight)*scale
        h = sp.div(p, x-a, x)[0]
        add = delta**2*h**2-d*delta*p*h
        s += add
        t += add*r*p
    s, t = s.expand(), t.expand()
    disc = sp.Poly(-4*s**3-27*t**2, x)
    assert disc.degree() == 6*k+4 and disc.sqf_part().degree() == disc.degree()
    assert disc.count_roots(-sp.oo, sp.oo) == 2*k+2
    assert disc.count_roots(-2, 2) == 2 and disc.eval(0) > 0
    for a, _, _ in data:
        assert disc.eval(a) < 0 and disc.count_roots(a, a+1) == 2
    # On the sloping factor y=-p the prescribed vertical factors are simple.
    h = sp.Poly(-p**3-s*p+t, x)
    rem = h.exquo(sp.Poly(p, x))
    assert rem.degree() == 2*k+2 and rem.sqf_part().degree() == 2*k+2
    assert rem.count_roots(-sp.oo, sp.oo) == 0
    assert sp.Poly(t.subs(x, x+center), x).nth(3*k+1) == 0
    terms = sum(w*sp.div(p, x-a, x)[0] for (a, _, _), w in zip(data, weights, strict=True))
    assert (terms-target).expand() == 0
    print(f"k={k} {mode}, smooth, {2*k+2} real branch values, {2*k+2} nonreal line zeros")
    return s, t, p, rem, [scale*w for w in weights], center


def ball(q):
    return acb(int(q.p))/int(q.q)


def evaluate(poly, var):
    out = 0
    for c in poly:
        out = out*var+c
    return out


def coeffs(f):
    return [ball(c) for c in sp.Poly(f, x).all_coeffs()]


def basis(u, v, k):
    # First column is that of x^(2k). Last k are x^(k-1)*y down to y.
    return [u**j for j in range(2*k, -1, -1)]+[v*u**j for j in range(k-1, -1, -1)]


def solve_step(m, b, j, old):
    def degree(n):
        return acb_mat([[value[n] for value in row] for row in m])
    rhs = acb_mat([[value[j]] for value in b])
    for r in range(j):
        rhs -= degree(j-r)*old[r]
    base = degree(0)
    assert not base.det().contains(0)
    old.append(base.solve(rhs))
    return [acb_series([column[k, 0] for column in old]) for k in range(len(m))]


def derivatives(k, pts, s, t, order):
    u = [acb_series([a]) for a, b in pts]
    v = [acb_series([b]) for a, b in pts]
    rate_cols, coeff_cols = [], []
    target = [acb_series([-1j/acb(2).sqrt()])]+[acb_series([0])]*(3*k)
    sc, sx, tx = map(coeffs, (s, s.diff(x), t.diff(x)))
    for j in range(order+1):
        mat = [basis(a, b, k) for a, b in zip(u, v, strict=True)]
        rhs = [-a**k*b for a, b in zip(u, v, strict=True)]
        result = solve_step(mat, rhs, j, coeff_cols)
        if j == order:
            break
        rate = solve_step(list(zip(*mat, strict=True)), target, j, rate_cols)
        for i, (a, b, r) in enumerate(zip(u, v, rate, strict=True)):
            fu = evaluate(sx, a)*b+evaluate(tx, a)
            fv = 3*b*b+evaluate(sc, a)
            a[j+1], b[j+1] = (r*fv)[j]/(j+1), (-r*fu)[j]/(j+1)
    return [[factorial(j)*series[j] for series in result] for j in range(order+1)]


def small(v):
    assert v.contains(0) and abs(v) < 1e-30, v


def track(data, weights):
    """Continue from high in C+ down to one energy in each real band.

    Work with y/p, avoiding cancellation in the expanded polynomial near
    a cluster. This finite sampling does not check between mesh points.
    """
    params = [(float(a), float(r), d, abs(float(weight)))
              for (a, r, d), weight in zip(data, weights, strict=True)]
    jump = 0.
    for base in [0.]+[a+2*delta/d for a, _, d, delta in params]:
        previous = None
        for h in [*np.geomspace(10000., 1e-13, 700), 0.]:
            arg = base+1j*h
            u, v = -3, 2*arg**2
            for a, r, d, delta in params:
                q = delta/(arg-a)
                u += q*(q-d)
                v += r*q*(q-d)
            options = np.roots([1, 0, u, v])
            idx = np.argmax(options.real) if previous is None else np.argmin(abs(options-previous))
            value = options[idx]
            if previous is not None:
                jump = max(jump, abs(value-previous)/min(abs(np.delete(options, idx)-value)))
            previous = value
        assert np.max(abs(options.imag)) < 1e-7 and idx == np.argmax(options.real)
        # theta = (w+1) dx / H_w, with a positive constant omitted.
        density = ((options+1)/(3*options**2+u)).real
        assert density[idx] > 0 and np.max(np.delete(density, idx)) < 0
    assert jump < 0.15
    print(f"  tracked all {len(data)+1} band centres, max step/separation {jump:.4g}")


def compare(k, s, t, p, rem, weights, center, mode):
    track(DATA[:k], weights)
    ps = coeffs(p)
    common = [(z, -evaluate(ps, z)) for z in roots(rem.as_expr(), x) if z.imag > 0]
    assert len(common) == k+1
    vertical = []
    for (a, _, _), weight in zip(DATA[:k], weights, strict=True):
        common.append((ball(a), acb(0)))
        b = 1j*ball(weight*p.diff(x).subs(x, a))
        vertical.append((ball(a), b))
    for u, v in common+vertical:
        small(v**3+evaluate(coeffs(s), u)*v+evaluate(coeffs(t), u))
    order = 3*k if mode == "moment" else 3
    rows = {}
    for signs in product([1, -1], repeat=k):
        choice = common+[(u, sign*v) for sign, (u, v) in zip(signs, vertical, strict=True)]
        rows[signs] = derivatives(k, choice, s, t, order if len(set(signs)) == 1 else 3)
    first, last = rows[(1,)*k], rows[(-1,)*k]
    for signs, item in rows.items():
        for j in range(3):
            for a, b in zip(item[j], first[j], strict=True):
                small(a-b)
        expected = -36*acb(2).sqrt()*sum(ball(w) for w, sign in zip(weights, signs, strict=True) if sign < 0)
        small(3*(first[3][0]-item[3][0])-expected)
    if mode == "moment":
        pivot = 3*k-int(k % 2 == 0)
        for j in range(1, pivot):
            small(first[j][0]-last[j][0])
            small(first[j][2*k+1]-last[j][2*k+1])
        i = 0 if k % 2 else 2*k+1
        factor = 3 if k % 2 else -3*acb(2).sqrt()/2
        gap = abs(factor*(first[pivot][i]-last[pivot][i]))
        assert gap > 1e-15
        print(f"  {len(rows)} choices, first coefficient difference at {pivot}, magnitude {float(gap):.9g}")
    else:
        # At lambda=i the difference of N_xxx vanishes as a polynomial in y.
        arg = ball(center)+1j/acb(2).sqrt()
        diff = [u-v for u, v in zip(first[3], last[3], strict=True)]
        assert abs(diff[0]) > 1e-12
        small(evaluate(diff[:2*k+1], arg))
        small(evaluate(diff[2*k+1:], arg))
        print(f"  {len(rows)} choices, N_xxx difference nonzero but vanishes on the fibre over i")


def main():
    ctx.prec, ctx.cap = 800, 10
    for k, mode in [(1, "moment"), (2, "moment"), (3, "moment"), (3, "sample")]:
        compare(k, *curve(k, mode), mode)
    print("ALL PASS: exceptional energies, cancellation and a missed complex sample")


if __name__ == "__main__":
    main()

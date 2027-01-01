"""Integer values of the Dirichlet zeta function of the unit ball, exactly. See notes/ball-zeta.md.

Z_d(s) = sum over nu = l+d/2-1 of m_d(nu) sigma_s(nu), sigma_s(nu) = sum_k j_{nu,k}^(-2s) (Rayleigh),
  a rational function of nu:
  sigma_1 = 1/(4(nu+1)),  (nu+n) sigma_n = sum_{k<n} sigma_k sigma_{n-k}.
Partial fractions in nu turn the sum into rational combinations of 1, zeta(2), ..., zeta(s). Exact rational arithmetic;
floating point only compares with the zeros themselves.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial

# A function with poles at -1..-s is stored as {k: [c1, c2, ...]}, meaning sum c_i/(nu+k)^i,
# plus a polynomial part (none here).


def mul(a, b):
    """Product of two proper partial fraction sums."""
    out = {}

    def add(k, i, c):
        row = out.setdefault(k, [])
        row.extend([F(0)]*(i-len(row)))
        row[i-1] += c
    for k, ra in a.items():
        for l, rb in b.items():
            for i, x in enumerate(ra, 1):
                for j, y in enumerate(rb, 1):
                    if not x or not y:
                        continue
                    if k == l:
                        add(k, i+j, x*y)
                        continue
                    # 1/((nu+k)^i (nu+l)^j): expand 1/(nu+l)^j at nu = -k and the other way round
                    for t in range(i):
                        add(k, i-t, x*y*(-1)**t*comb(j+t-1, t)*F(1, (l-k)**1)**(j+t))
                    for t in range(j):
                        add(l, j-t, x*y*(-1)**t*comb(i+t-1, t)*F(1, (k-l)**1)**(i+t))
    return out


@lru_cache(None)
def sigma(n):
    if n == 1:
        return {1: [F(1, 4)]}
    total = {}
    for k in range(1, n):
        for q, row in mul(sigma(k), sigma(n-k)).items():
            r = total.setdefault(q, [])
            r.extend([F(0)]*(len(row)-len(r)))
            for i, c in enumerate(row):
                r[i] += c
    return mul(total, {n: [F(1)]})


def mult_poly(d):
    """Multiplicity as a polynomial in nu, low degree first; for d = 2 it is 2 (and 1 at nu = 0)."""
    if d == 2:
        return [F(2)]
    p = [F(0), F(2, factorial(d-2))]
    for i in range(d-3):                         # factors l+1, ..., l+d-3 with l = nu-(d/2-1)
        c = F(i+1)-F(d-2, 2)
        q = [F(0)]*(len(p)+1)
        for j, x in enumerate(p):
            q[j] += c*x
            q[j+1] += x
        p = q
    return p


def times_nu(a):
    """nu * a, dropping the constant part, which must cancel in the end; returned separately."""
    out, const = {}, F(0)
    for k, row in a.items():
        r = [F(0)]*len(row)
        for i, c in enumerate(row, 1):
            r[i-1] -= k*c
            if i == 1:
                const += c
            else:
                r[i-2] += c
        out[k] = r
    return out, const


def value(d, s):
    """Coefficients {0: rational, j: coefficient of zeta(j)} of Z_d(s) for the unit ball, integer s > d/2."""
    assert 2*s > d
    a, total = sigma(s), {}
    for i, c in enumerate(mult_poly(d)):
        if i:
            a, const = times_nu(a)
            assert const == 0 or 2*s-1 < i+1      # sigma_s = O(nu^(1-2s))
            assert const == 0
        for k, row in a.items():
            r = total.setdefault(k, [])
            r.extend([F(0)]*(len(row)-len(r)))
            for j, x in enumerate(row):
                r[j] += c*x
    assert sum((r[0] for r in total.values()), F(0)) == 0
    out = {0: F(0)}
    start = F(d, 2)-1
    # sum_{nu >= start} 1/(nu+k)^j: integers -> zeta(j), half-integers -> (2^j-1) zeta(j), minus the missing first terms
    base = F(1) if d % 2 == 0 else F(1, 2)
    for k, row in total.items():
        gone, x = [], base
        while x < start+k:
            gone.append(x)
            x += 1
        for j, c in enumerate(row, 1):
            out[0] -= c*sum((1/x**j for x in gone), F(0))
            if j > 1:
                out[j] = out.get(j, F(0))+c*(1 if d % 2 == 0 else 2**j-1)
    if d == 2:                                     # nu = 0 is simple
        out[0] -= sum(c/F(k)**j for k, row in sigma(s).items() for j, c in enumerate(row, 1))
    return {j: c for j, c in out.items() if c}


def show(v):
    return " + ".join(f"({c})" + (f" zeta({j})" if j else "") for j, c in sorted(v.items(), reverse=True))


def solve(d, n):
    """zeta(n) as a rational combination of 1, Z_d(2), ..., Z_d(n), for d = 2, 3. Keys: 0 and s."""
    v = value(d, n)
    top = v[n]
    out = {n: 1/top, 0: -v.get(0, F(0))/top}
    for j in range(2, n):
        if v.get(j):
            for s, c in solve(d, j).items():
                out[s] = out.get(s, F(0))-v[j]/top*c
    return out


if __name__ == "__main__":
    import mpmath as mp
    import numpy as np
    from scipy.optimize import brentq
    from scipy.special import jv
    mp.mp.dps = 400

    def num(v):
        return mp.fsum(mp.mpf(c.numerator)/c.denominator*(mp.zeta(j) if j else 1) for j, c in v.items())
    for d in range(2, 9):
        for s in range(d//2+1, d//2+4):
            print(f"d={d} s={s}: {show(value(d, s))} = {mp.nstr(num(value(d, s)), 15)}")

    # 1. against the Bessel zeros below X, with the Weyl term for the rest
    for d, s, X in ((2, 2, 100), (2, 3, 100), (3, 3, 80), (4, 4, 60), (5, 5, 50), (6, 5, 50), (7, 6, 50), (8, 7, 50)):
        total, l = 0., 0
        while l+d/2-1 < X:
            nu = l+d/2-1
            x = np.arange(max(nu, .5), X, .04)
            y = jv(nu, x)
            z = np.array([brentq(lambda t: jv(nu, t), x[i], x[i+1], xtol=1e-13)
                          for i in np.nonzero(y[:-1]*y[1:] < 0)[0]])
            m = (2 if l else 1) if d == 2 else float(sum(c*F(2*l+d-2, 2)**k for k, c in enumerate(mult_poly(d))))
            total += m*(z**(-2.*s)).sum()
            l += 1
        v = float(num(value(d, s)))
        tail = float(d*mp.mpf(X)**(d-2*s)/((2*s-d)*4**(mp.mpf(d)/2)*mp.gamma(1+mp.mpf(d)/2)**2))
        # the boundary term is negative, relative size O(d/X)
        assert -2*d/X*tail-1e-11*v < v-total-tail < 1e-11*v, (d, s, total, tail, v)
    print("Bessel zeros: ok")

    # 2. leading coefficients
    for d in range(2, 14):
        q = mult_poly(d)
        m = sum(c*F(-1)**i for i, c in enumerate(q))
        dm = sum(i*c*F(-1)**(i-1) for i, c in enumerate(q) if i)
        for s in range(d//2+1, d//2+6):
            v = value(d, s)
            if d % 2:
                assert m and v[s] == (2**s-1)*m/F(4)**s
            elif d < 5:
                assert m and v[s] == m/F(4)**s
            else:
                assert m == 0 != dm and s not in v and v[s-1] == dm/F(4)**s
    print("leading coefficients: ok")

    # 3. Riemann zeta values from the disc and the three-dimensional ball
    for d in (2, 3):
        for n in (2, 3, 5):
            w = solve(d, n)
            assert abs(sum(mp.mpf(c.numerator)/c.denominator*(num(value(d, s)) if s else 1) for s, c in w.items())
                       - mp.zeta(n)) < mp.mpf(10)**-300
            print(f"zeta({n}) = "
                  + " + ".join(f"({c})" + (f" Z_{d}({s})" if s else "") for s, c in sorted(w.items(), reverse=True)))

    # 4. disc, square and equilateral triangle of area pi at s = 3
    L4, L3 = mp.pi**3/32, 4*mp.pi**3/(81*mp.sqrt(3))
    tri = (4*mp.pi/(3*mp.sqrt(3)))**3
    square, triangle = (mp.zeta(3)*L4-mp.zeta(6))/mp.pi**3, (mp.zeta(3)*L3-mp.zeta(6))/tri
    grid = np.arange(1, 1500.)[:, None]
    g2 = grid.T
    assert abs(float(square)-((grid**2+g2**2)**-3.).sum()/np.pi**3) < 1e-9
    assert abs(float(triangle)-((grid**2+grid*g2+g2**2)**-3.).sum()/float(tri)) < 1e-9
    disc = num(value(2, 3))
    assert abs(disc-square-(mp.mpf(35)/768-mp.pi**2/128+mp.pi**3/945)) < mp.mpf(10)**-300
    print("s=3, area pi: disc", mp.nstr(disc, 10), "square", mp.nstr(square, 10), "triangle", mp.nstr(triangle, 10))

    # 5. first integer above d/2 in high dimension, limits from notes/critical-zeta.md
    for limit, dims in ((.325982946431279, (3, 9, 31, 71)), (.151839504945065, (2, 8, 30, 70))):
        gaps = []
        for d in dims:
            s = d//2+1
            p = mp.mpf(d)/2
            a = s-p
            R2 = mp.gamma(1+p)**(1/p)/mp.pi
            r = float(4**p*mp.gamma(1+p)*(mp.pi*mp.e*d/6*R2)**a*mp.gamma(s)/mp.gamma(a)*num(value(d, s)))
            gaps.append((r-limit)*d/(float(a)*limit*float(mp.log(mp.pi*d))))
            print(f"d={d} s={s}: normalised value {r:.8f}, (value-limit)/(a limit log(pi d)/d) = {gaps[-1]:.4f}")
        assert 0 < gaps[-2] < gaps[-1] < 1            # tends to 1 slowly
    print("PASS")

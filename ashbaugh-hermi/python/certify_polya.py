"""Certified ranges for Section 6 via the heat trace criterion of polya-low-eigenvalues.tex, in ball arithmetic.
Needs python-flint, numpy and scipy.

For each dimension this proves (4 pi t)^{d/2} Z_B(t) < psi_d(t P_k) for a suitable t and every integer k in the range.
Floating point only suggests t and approximate zeros. Every inequality that is used is decided by arb.

Bessel zeros. For order nu >= 1 the function J_nu has no zero in (0,nu] and consecutive zeros are more than pi apart.
Certified signs on a grid from nu with steps below pi therefore count the zeros exactly, one per change of sign.
Tail. Kac's inequality gives sum over levels above L of exp(-t x) <= exp(-(t-s)L) (4 pi s)^{-d/2} for 0 < s < t.
The default checks just the upper endpoint in each dimension. Section 7 transfers this to all smaller indices.
Optional --scan reproduces the earlier block search. In that search phi_d is nonincreasing,
so k1 phi_d(t P_{k2}) > Z_B(t) excludes a violation at every k with k1 <= k <= k2.
"""
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from flint import arb, ctx, fmpq
from scipy.optimize import brentq
from scipy.special import gammaincc, gammaln, jv

if not __debug__:
    raise RuntimeError("Run this certificate without -O or PYTHONOPTIMIZE")

ctx.prec = 90


def half(n):
    return arb(fmpq(n, 2))


def upper(x):
    return x.mid()+x.rad()


def lower(x):
    return x.mid()-x.rad()


def sign(nu2, x):
    """Certified sign of J_{nu2/2}(x), or 0 if still undecided at 1500 bits."""
    for bits in (90, 250, 600, 1500):
        with ctx.workprec(bits):
            v = arb(x).bessel_j(half(nu2))
            if v > 0:
                return 1
            if v < 0:
                return -1
    return 0


def zeros_from_below(args):
    """Certified lower bounds, exact floats, for all zeros of J_{nu2/2} below cut (and possibly a few above)."""
    nu2, cut = args
    nu, x, s, out = nu2/2, nu2/2, 1, []       # J_nu > 0 on (0,nu]
    assert nu >= 1
    while x < cut:
        for step in (3.0, 2.9, 2.8, 2.7, 2.6):
            y = x+step
            r = sign(nu2, y)
            if r:
                break
        assert r and arb(y) > arb(x) and arb(y)-arb(x) < arb.pi()
        if r != s:
            z = brentq(lambda v: jv(nu, v), x, y, xtol=1e-13) if jv(nu, x)*jv(nu, y) < 0 else (x+y)/2
            lo = max(x, z-1e-9*(1+z/100))
            if sign(nu2, lo) != s:             # fall back on certified bisection
                lo, hi = x, y
                while hi-lo > 1e-9:
                    mid = (lo+hi)/2
                    q = sign(nu2, mid)
                    if q == s:
                        lo = mid
                    elif q == -s:
                        hi = mid
                    else:
                        break
            assert arb(x) <= arb(lo) <= arb(y)
            assert sign(nu2, lo) == s
            out.append(lo)
        x, s = y, r
    return out


def psi(w, d):
    """Ball enclosure of psi_d(w)."""
    c, q = arb(fmpq(4, d)), 3+half(d)
    v = (1+c)*w
    first = 2*(-w).exp()*(1-(-c*w).exp()*(1+c*w+(c*w)**2/2))
    second = (c*w)**2*v**(-2-half(d))*v.gamma_upper(q)
    return (first+second)/2*w**half(d)/(1+half(d)).gamma()


def log_psi_float(w, d):
    c, q = 4/d, 3+d/2
    first = math.log(2)-w+np.log1p(-np.exp(-c*w)*(1+c*w+(c*w)**2/2))
    second = 2*np.log(c*w)-(2+d/2)*np.log(w*(1+c))+gammaln(q)+np.log(np.maximum(gammaincc(q, w*(1+c)), 1e-300))
    return np.logaddexp(first, second)-math.log(2)+d/2*np.log(w)-gammaln(1+d/2)


def trace_bounds(d, ts, top, pool):
    """Certified upper bounds, as floats, for (4 pi t)^{d/2} Z_B(t)."""
    gam = (1+half(d)).gamma()
    r2 = gam**arb(fmpq(2, d))/arb.pi()           # squared radius of the unit-volume ball
    cut = float(upper((arb(top)*r2).sqrt()))*(1+1e-12)+1e-9
    count = max(0, math.ceil(cut-d/2+1))+1
    assert arb(cut)**2 > arb(top)*r2
    assert arb(count)+half(d)-1 >= arb(cut)
    zs = list(pool.map(zeros_from_below, [(2*l+d-2, cut) for l in range(count)], chunksize=4))
    rows = [(math.comb(d+l-1, l)-(math.comb(d+l-3, l-2) if l > 1 else 0), z) for l, z in enumerate(zs)]
    jobs = [(d, t, top, rows) for t in ts]
    return list(pool.map(one_trace, jobs, chunksize=max(1, len(jobs)//16))), sum(map(len, zs))


def one_trace(job):
    d, t, top, rows = job
    r2 = (1+half(d)).gamma()**arb(fmpq(2, d))/arb.pi()
    b, total = arb(t)/r2, arb(0)
    for mult, z in rows:
        part = arb(0)
        for x in z:
            part += (-b*arb(x)**2).exp()
        total += mult*part
    s = t*min(.9, d/2/(t*top))
    assert arb(t) > arb(s) and arb(s) > 0
    total += (-(arb(t)-arb(s))*top).exp()/(4*arb.pi()*arb(s))**half(d)
    total *= (4*arb.pi()*arb(t))**half(d)
    bound = float(upper(total))*(1+1e-13)
    assert arb(bound) > total             # the returned float is a certified upper bound
    return bound


def certify(d, goal, pool):
    """Largest certified K <= goal such that every integer 1 <= k <= K satisfies the criterion."""
    start = time.time()
    base = 4*math.pi*math.exp(2/d*gammaln(1+d/2))
    weyl = 4*arb.pi()*(1+half(d)).gamma()**arb(fmpq(2, d))

    def pk(k):
        return base*math.exp(2/d*math.log(k))
    small = .72*d/2/pk(goal)
    ts = np.unique(np.concatenate([np.geomspace(small, 2.2*small, 90), np.geomspace(2.2*small, 2*(d/2+2)/base, 40)]))
    top = (d/2+45+3*math.sqrt(d))/small
    tr, nz = trace_bounds(d, [float(t) for t in ts], top, pool)
    ltr = np.log(tr)
    k, last, blocks, tight = 1, 0, 0, 1e9
    while k <= goal:
        done = False
        for width in ([0] if k < 5000 else [.02, .005, .001, 1e-4]+([0] if k < 10**6 else [1e-5])):
            k2 = min(goal, k+int(k*width))
            i = int(np.argmax(log_psi_float(ts*pk(k2), d)-ltr))
            w = arb(float(ts[i]))*weyl*arb(k2)**arb(fmpq(2, d))
            # k phi_d(w) (4 pi t)^{d/2} = (k/k2) psi_d(w)
            left = arb(k)/arb(k2)*psi(w, d)
            if left > arb(tr[i]):
                tight = min(tight, float(lower(left/arb(tr[i])))-1)
                done = True
                break
        if not done:
            break
        last, k, blocks = k2, k2+1, blocks+1
    print(f'd={d}: certified for 1 <= k <= {last}{"" if last < goal else " (goal reached)"}; '
          f'{nz} zeros, {blocks} blocks, least relative margin {tight:.1e}, {time.time()-start:.1f}s', flush=True)
    return last


GOALS = {4: 20, 5: 60, 6: 220, 7: 900, 8: 4200, 9: 21000, 10: 110000, 15: 10**9, 20: 3*10**13,
         30: 18*10**22, 50: 17*10**44, 100: 57*10**106}
EXPECTED = {4: 14, 5: 50, 6: 196, 7: 847, 8: 3969, 9: 20017, 10: 107836}


# Proposals from --scan. Each binary floating-point value is verified as supplied.
TIMES = {
    4: 0.038133624341603375,
    5: 0.029570989327434006,
    6: 0.024401968902127102,
    7: 0.02066542434925439,
    8: 0.01801027868852041,
    9: 0.015837512045476735,
    10: 0.014073471114115978,
    15: 0.009141575460259385,
    20: 0.006604512753219212,
    30: 0.004265402236327056,
    50: 0.00245039249214166,
    100: 0.0011749660821227053,
}


def endpoint(d, pool):
    k, t = EXPECTED.get(d, GOALS[d]), TIMES[d]
    top = (d/2 + 45 + 3*math.sqrt(d))/t
    (bound,), nz = trace_bounds(d, [t], top, pool)
    weyl = 4*arb.pi() * ((1+half(d)).gamma()*k)**arb(fmpq(2, d))
    rhs = psi(arb(t)*weyl, d)
    assert rhs > arb(bound), (d, k, rhs, bound)
    print(f"d={d} K={k}: {nz} zeros, relative margin {float(rhs/arb(bound)-1):.2g}", flush=True)


if __name__ == '__main__':
    dims = [int(x) for x in sys.argv[1:] if x != "--scan"] or list(GOALS)
    with ProcessPoolExecutor(5) as pool:
        for d in dims:
            if "--scan" in sys.argv:
                assert certify(d, GOALS[d], pool) == EXPECTED.get(d, GOALS[d])
            else:
                endpoint(d, pool)
    print('ALL PASS')

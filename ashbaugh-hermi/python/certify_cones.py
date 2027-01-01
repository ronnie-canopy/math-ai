"""Ball arithmetic check of the cone average criterion in Section 9 of polya-low-eigenvalues.tex. Needs python-flint,
numpy and scipy.

For each (d, k) this proves that no open set of volume one in R^d has lambda_k < P_k.
  A. If lambda_k < P_k then lambda_1 > rho. Otherwise the monotone second Riesz mean puts the heat trace
     above that of the ball at time t, against Luttinger's inequality.
  B. kappa(psi) <= a + c cos(psi)^2 for the profile g(s) = (s - s0)_+ (h + s). kappa is nonincreasing, so values
     on a grid decide this for every angle.
  C. rho + (P_k - rho) Lam / k < c0 (a + c/k)^(-2/d), which contradicts the averaged Faber-Krahn inequality.
Floating point only proposes parameters. Every inequality that is used is decided by arb.
Usage: certify_cones.py            all cases, one process each
       certify_cones.py D K        one case
"""
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor

from certify_polya import half, lower, upper, zeros_from_below
from flint import acb, arb, ctx, fmpq

if not __debug__:
    raise RuntimeError("Run this certificate without -O or PYTHONOPTIMIZE")
ctx.prec = 90
CASES = [(3, 5), (3, 6), (4, 15), (4, 16), (5, 51), (5, 52)]
# starting value of t, then s0 and h in the profile
START = {(3, 5): (.0485, .6, .4), (3, 6): (.0438, .574, .4), (4, 15): (.036, .505, 0), (4, 16): (.0355, .471, 0),
         (5, 51): (.0302, .355, 0), (5, 52): (.0299, .338, 0)}


def rat(x, n=10**6):
    """Decimal rational next to the float x."""
    return fmpq(round(x * n), n)


def ball_levels(d, top):
    """Multiplicities and certified lower bounds for all zeros of the ball with level below top."""
    r2 = (1 + half(d)).gamma() ** arb(fmpq(2, d)) / arb.pi()
    cut = float(upper((arb(top) * r2).sqrt())) * (1 + 1e-12) + 1e-9
    assert arb(cut) ** 2 > arb(top) * r2
    rows = []
    for l in range(math.ceil(cut - d / 2 + 1) + 1):
        mult = math.comb(d + l - 1, l) - (math.comb(d + l - 3, l - 2) if l > 1 else 0)
        if 2 * l + d - 2 == 1:                       # order 1/2, zeros are the multiples of pi
            z = [math.pi * m * (1 - 1e-14) for m in range(1, int(cut / math.pi) + 2)]
            assert all(arb(x) < m * arb.pi() for m, x in enumerate(z, 1))
            assert (len(z) + 1) * arb.pi() > arb(cut)
        else:
            z = zeros_from_below((2 * l + d - 2, cut))
        rows.append((mult, z))
    return r2, rows


def ball_trace(d, t, top, r2, rows):
    """Upper bound for the heat trace of the unit-volume ball at time t."""
    total = arb(0)
    for mult, z in rows:
        for x in z:
            total += mult * (-t * arb(x) ** 2 / r2).exp()
    s = t * arb(rat(min(.9, d / 2 / (float(t.mid()) * top))))
    assert t > s and s > 0
    return total + (-(t - s) * top).exp() / (4 * arb.pi() * s) ** half(d)


def omega_trace(d, k, t, rho, mu, z1):
    """Lower bound for the trace if lambda_1 <= rho and lambda_k <= mu, with the Riesz mean frozen beyond z1."""
    assert z1 > mu and mu > rho
    p, total = half(d), arb(0)
    for x, n in ((rho, 1), (mu, k - 1)):
        y = t * (z1 - x)
        total += n * (-t * x).exp() * (1 - (-y).exp() * (1 + y + y * y / 2))
    level = ((z1 - rho) ** 2 + (k - 1) * (z1 - mu) ** 2) / z1 ** (2 + p)
    return total + level / 2 * t ** (-p) * (t * z1).gamma_upper(3 + p)


def integral(f, lo, hi):
    return acb.integral(lambda z, _: f(z), acb(lo), acb(hi), rel_tol=arb(2) ** -50, abs_tol=arb(2) ** -70).real


def cap(q, s0, h, nth, nps):
    """Lam, and upper bounds for kappa at psi_i = i pi / (2 nps), i = 0..nps."""
    al = s0.acos()
    # masses of g^2 on the cells, as differences of tails and hence with a certified total

    def g2(z):
        return ((z.cos() + h) * (z.cos() - s0)) ** 2 * z.sin() ** (q - 2)
    cuts = [al * j / nth for j in range(nth + 1)]
    mass = [integral(g2, cuts[j], cuts[j + 1]) for j in range(nth)]
    G = sum(mass, arb(0))
    assert G > 0
    lam = integral(lambda z: (2 * z.cos() + h - s0) ** 2 * z.sin() ** q, arb(0), al) / G
    # P(v > c) for the first coordinate v on S^(q-2), bounded above on a grid in c
    nc = 4000
    prob = [arb(1)]
    for j in range(1, 2 * nc):
        c = arb(fmpq(j - nc, nc))
        b = (1 - c * c).beta_lower(half(q - 2), half(1), regularized=True) / 2
        prob.append(1 - b if j < nc else b)
    exact, prob = prob, [min(1.0, float(upper(x)) * (1 + 1e-15)) for x in prob]
    assert prob[0] == 1 and all(f == 1 or arb(f) >= x for f, x in zip(prob, exact))   # a probability is at most 1
    prob.append(0.0)
    co, si = [x.cos() for x in cuts], [x.sin() for x in cuts]
    wt = [m / G for m in mass]
    kap = [arb(1)]
    for i in range(1, nps + 1):
        psi = arb.pi() * i / (2 * nps)
        cp, sp, total = psi.cos(), psi.sin(), arb(0)
        if i == nps:
            cp = arb(0)
        for j in range(nth):
            num = s0 - co[j] * cp                    # smallest value of the numerator on the cell
            if num > 0:
                c = num / (si[j + 1] * sp)
            elif j:
                c = num / (si[j] * sp)
            else:
                total += wt[j]
                continue
            lo = float(lower(c)) - 1e-14
            if lo >= 1:
                continue
            m = 0 if lo <= -1 else max(0, math.floor((lo + 1) * nc - 1e-9))
            assert m == 0 or arb(fmpq(m - nc, nc)) <= c
            if prob[m]:
                total += wt[j] * arb(prob[m])
        kap.append(arb(upper(total)))
    return lam, kap


def majorant(kap, k):
    """Float proposal for (a, c) with a + c cos(psi_{i+1})^2 >= kappa(psi_i)."""
    import numpy as np
    from scipy.optimize import linprog
    n = len(kap) - 1
    x = np.array([math.cos(math.pi * min(i + 1, n) / (2 * n)) ** 2 for i in range(n + 1)])
    x[n] = 0
    r = linprog([1, 1 / k], A_ub=-np.c_[np.ones(n + 1), x], b_ub=-np.array([float(v.mid()) for v in kap]),
                bounds=[(0, None)] * 2, method="highs")
    return rat(r.x[0] + 2e-6), rat(r.x[1] + 2e-6)


def run(case):
    d, k = case
    start = time.time()
    t0, s, h = START[case]
    mu = 4 * arb.pi() * ((1 + half(d)).gamma() * k) ** arb(fmpq(2, d))
    m = float(mu.mid())
    top = round((d / 2 + 45 + 3 * math.sqrt(d)) / t0)
    r2, rows = ball_levels(d, top)
    first = min(x for _, z in rows for x in z)
    c0 = arb(lower(arb(first) ** 2 / r2))            # certified lower bound for the first level of the ball
    # A. scan t and z1 in floats, then decide in balls
    best = None
    for i in range(-3, 9):
        t = arb(rat(t0 * (1 + .02 * i)))
        Z = ball_trace(d, t, top, r2, rows)
        for j in range(16):
            z1 = arb(rat(m * (1.6 + .15 * j), 1000))
            lo, hi = float(c0.mid()), m - 1e-3
            if not omega_trace(d, k, t, arb(rat(lo, 1000)), mu, z1) > Z:
                continue
            for _ in range(24):
                mid = (lo + hi) / 2
                if omega_trace(d, k, t, arb(rat(mid, 1000)), mu, z1) > Z:
                    lo = mid
                else:
                    hi = mid
            if best is None or lo > best[0]:
                best = (lo, t, z1, Z)
    rho = arb(rat(best[0] - .002, 1000))
    assert rho >= c0 and omega_trace(d, k, best[1], rho, mu, best[2]) > best[3]
    # B. majorant of kappa
    nps, nth = (900, 3000) if case == (3, 6) else (400, 1200)
    lam, kap = cap(k, arb(rat(s)), arb(rat(h)), nth, nps)
    a, c = majorant(kap, k)
    aa, cc = arb(a), arb(c)
    assert aa >= 0 and cc >= 0 and aa >= kap[nps]    # the last inequality covers psi >= pi/2
    for i in range(nps):
        x = arb(0) if i + 1 == nps else (arb.pi() * (i + 1) / (2 * nps)).cos()
        assert aa + cc * x * x >= kap[i], (case, i)
    # C. conclusion
    assert lam > k
    left = rho + (mu - rho) * lam / k
    right = c0 * (aa + cc / k) ** (-arb(fmpq(2, d)))
    assert left < right, f"{case}: rho {float(rho.mid())} t {float(best[1].mid())} {float(left.mid())} not below {float(right.mid())}"
    return (f"d={d} k={k}: rho={float(rho.mid()):.3f} P_k={m:.3f} t={float(best[1].mid()):.5f} z1={float(best[2].mid()):.2f} s0={s} h={h} "
            f"Lam={float(lam.mid()):.3f} a={a} c={c}  {float(left.mid()):.4f} < {float(right.mid()):.4f}  "
            f"ratio {float((left / right).mid()):.4f}  {time.time() - start:.0f}s")


if __name__ == "__main__":
    if len(sys.argv) == 3:
        print(run((int(sys.argv[1]), int(sys.argv[2]))))
    else:
        with ProcessPoolExecutor(max_workers=5) as pool:
            for line in pool.map(run, CASES):
                print(line, flush=True)
    print("PASS")

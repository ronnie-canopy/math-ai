"""Ball arithmetic check of the cone average criterion, Section 9 of polya-low-eigenvalues.tex, for d = 5,...,10.
Needs python-flint, numpy and scipy.

Profile g(s) = (s - s0)_+ (s + h + B(s - s0)^2), with -s0 < h < 0.
B is 129 for (8, 3974), 510 for (9, 20023) and zero elsewhere. The function g is
nonnegative, nondecreasing and Lipschitz, which is all the proof uses. The grids are scaled by k^(-1/2).
Floating point only proposes parameters. Every inequality that is used is decided by arb.
Usage: certify_cones_more.py            all cases, five processes
       certify_cones_more.py D K        one case
"""
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from certify_cones import ball_levels, ball_trace, half, integral, lower, omega_trace, rat, upper
from flint import arb, ctx, fmpq
from scipy.optimize import linprog

if not __debug__:
    raise RuntimeError("Run this certificate without -O or PYTHONOPTIMIZE")
ctx.prec = 90
TIME = {5: 2.8969, 6: 3.2424, 7: 3.6029, 8: 3.9639, 9: 4.3250, 10: 4.6871}      # proposal for t P_k
CONE = {(5, 53): (.33282, -.25806),                                             # s0 and h
        (6, 197): (.24311, -.20563), (6, 198): (.21930, -.19196), (6, 199): (.21134, -.18516),
        (6, 200): (.20957, -.18482),
        (7, 848): (.12930, -.11928), (7, 849): (.12203, -.11332), (7, 850): (.11888, -.11024),
        (7, 851): (.11696, -.10843),
        (8, 3970): (.06630, -.06290), (8, 3971): (.06329, -.06038), (8, 3972): (.06195, -.05907),
        (8, 3973): (.06117, -.05830),
        (8, 3974): (.06087, -.04501),
        (9, 20018): (.03377, -.03208), (9, 20019): (.03134, -.03035), (9, 20020): (.03062, -.02967),
        (9, 20021): (.03023, -.02925),
        (9, 20022): (.02997, -.02904), (9, 20023): (.02989, -.02107),
        (10, 107837): (.01584, -.01535), (10, 107838): (.01584, -.01535), (10, 107839): (.01584, -.01535),
        (10, 107840): (.01584, -.01535), (10, 107841): (.01456, -.01422), (10, 107842): (.01434, -.01398),
        (10, 107843): (.01413, -.01381), (10, 107844): (.01408, -.01375), (10, 107845): (.01397, -.01363)}


def majorant(kap, k):
    """Float proposal for (a, c) with a + c cos(psi_{i+1})^2 >= kappa(psi_i), rounded up on the scale 1/k."""
    n = len(kap) - 1
    x = np.array([math.cos(math.pi * min(i + 1, n) / (2 * n)) ** 2 for i in range(n + 1)])
    x[n] = 0
    v = np.array([float(u.mid()) for u in kap])
    # value of k a + c
    r = linprog([k, 1], A_ub=-np.c_[np.ones(n + 1), x], b_ub=-v, bounds=[(0, None)] * 2, method="highs-ds")
    c = r.x[1] + 1e-4
    a = max(0.0, float((v - c * x).max())) + 1e-5 / k
    return rat(a, 10**14), rat(c)


def cap(q, s0, h, nth, nps, nc=6000, B=0):
    """Lam, and upper bounds for kappa at psi_i = i pi / (2 nps), i = 0..nps."""
    assert 0 < s0 and s0 < 1 and h > -s0 and B >= 0
    root = math.sqrt(q)
    al, norm = s0.acos(), (1 - s0 * s0).sqrt()
    # cells in s = cos(theta), from the largest s down to s0. The first cell holds everything above the grid.
    width = min(9 / root, .999 * (1 - float(s0.mid())))
    cuts = [arb(0)] + [(s0 + rat(width, 10**9) * (nth - j) / nth).acos() for j in range(nth)] + [al]

    def g2(z):
        return ((z.cos() + h + B * (z.cos() - s0)**2) * (z.cos() - s0)) ** 2 * (z.sin() / norm) ** (q - 2)

    def dg(z):
        return (2 * z.cos() + h - s0 + 3 * B * (z.cos() - s0)**2) ** 2 * z.sin() ** 2 * (z.sin() / norm) ** (q - 2)
    mass = [integral(g2, cuts[j], cuts[j + 1]) for j in range(nth + 1)]
    G = sum(mass, arb(0))
    assert G > 0
    lam = (integral(dg, cuts[0], cuts[1]) + integral(dg, cuts[1], al)) / G
    # P(v > c) for the first coordinate v on S^(q-2), bounded above on the grid c_j = (j - nc) step
    step = fmpq(round(10**12 * min(9 / root, .9999) / nc), 10**12)
    fstep, prob = float(step.p) / float(step.q), []
    for j in range(2 * nc + 1):
        c = arb((j - nc) * step)
        assert c > -1 and c < 1
        b = (1 - c * c).beta_lower(half(q - 2), half(1), regularized=True) / 2
        x = 1 - b if j < nc else b
        f = min(1.0, float(upper(x)) * (1 + 1e-15) + 1e-300)
        assert f == 1 or arb(f) >= x                       # a probability is at most 1
        prob.append(f)
    co, si = [x.cos() for x in cuts], [x.sin() for x in cuts]
    wt = [m / G for m in mass]
    kap = [arb(1)]
    for i in range(1, nps + 1):
        psi = arb.pi() * i / (2 * nps)
        cp, sp, total = (psi.cos() if i < nps else arb(0)), psi.sin(), arb(0)
        for j in range(nth + 1):
            num = s0 - co[j] * cp                          # smallest value of the numerator on the cell
            if num > 0:
                c = num / (si[j + 1] * sp)
            elif j:
                c = num / (si[j] * sp)
            else:
                total += wt[j]
                continue
            m = math.floor(float(lower(c)) / fstep - 1e-6) + nc
            if m < 0:                                      # below the grid use P <= 1
                total += wt[j]
                continue
            m = min(m, 2 * nc)
            assert arb((m - nc) * step) <= c
            total += wt[j] * arb(prob[m])
        kap.append(arb(upper(total)))
    return lam, kap


def run(case):
    d, k = case
    start = time.time()
    s, h = CONE[case]
    mu = 4 * arb.pi() * ((1 + half(d)).gamma() * k) ** arb(fmpq(2, d))
    m = float(mu.mid())
    t0 = TIME[d] / m
    top = round((d / 2 + 45 + 3 * math.sqrt(d)) / t0)
    r2, rows = ball_levels(d, top)
    # certified lower bound for the first level of the ball
    c0 = arb(lower(arb(min(x for _, z in rows for x in z)) ** 2 / r2))
    # A. scan t and z1, bisect for rho, then decide once more
    best = None
    for i in range(-3, 4):
        t = arb(rat(t0 * (1 + .0005 * i), 10**9))
        Z = ball_trace(d, t, top, r2, rows)
        for j in range(-2, 9):                            # the quotient peaks at mu (1 + 4/d) or a little later
            z1 = arb(rat(m * (1 + 4 / d) * (1 + .002 * j), 1000))
            lo = best[0] if best else float(c0.mid()) + .01
            hi = m - 1e-3
            if not omega_trace(d, k, t, arb(rat(lo, 1000)), mu, z1) > Z:
                continue
            while hi - lo > 5e-4:
                mid = (lo + hi) / 2
                if omega_trace(d, k, t, arb(rat(mid, 10**5)), mu, z1) > Z:
                    lo = mid
                else:
                    hi = mid
            if best is None or lo > best[0]:
                best = (lo, t, z1, Z)
    assert best, case
    rho = arb(rat(best[0] - .002, 1000))
    assert rho >= c0 and omega_trace(d, k, best[1], rho, mu, best[2]) > best[3]
    # B. majorant of kappa
    nps, nth = 500, 1000
    B = {(8, 3974): 129, (9, 20023): 510}.get(case, 0)
    lam, kap = cap(k, arb(rat(s)), arb(rat(h)), nth, nps, B=B)
    a, c = majorant(kap, k)
    aa, cc = arb(a), arb(c)
    assert aa >= 0 and cc >= 0 and aa >= kap[nps]          # the last inequality covers psi >= pi/2
    for i in range(nps):
        x = arb(0) if i + 1 == nps else (arb.pi() * (i + 1) / (2 * nps)).cos()
        assert aa + cc * x * x >= kap[i], (case, i)
    # C. conclusion
    assert lam > k
    left = rho + (mu - rho) * lam / k
    right = c0 * (aa + cc / k) ** (-arb(fmpq(2, d)))
    text = (f"d={d} k={k}: rho={float(rho.mid()):.3f} P_k={m:.3f} t={float(best[1].mid()):.5f} z1={float(best[2].mid()):.2f} s0={s} h={h} "
            f"Lam={float(lam.mid()):.2f} a={float(a.p) / float(a.q):.4g} c={float(c.p) / float(c.q):.6f}  {float(left.mid()):.4f} < {float(right.mid()):.4f}  "
            f"ratio {float((left / right).mid()):.4f}  {time.time() - start:.0f}s")
    assert left < right, text
    return text


if __name__ == "__main__":
    if len(sys.argv) == 3:
        print(run((int(sys.argv[1]), int(sys.argv[2]))))
    else:
        with ProcessPoolExecutor(max_workers=5) as pool:
            for line in pool.map(run, CONE):
                print(line, flush=True)
    print("PASS")

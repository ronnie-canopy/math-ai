"""Certificate for the pairs (C, D) in polya.tex: Polya's inequality for all k <= (C d)^{d/2} and all d >= D.
Needs python-flint, numpy and scipy. It uses U_d from certify_power.py.

With K = (C d)^{d/2}, w = om d/2 and t = w/P_K one has beta = om e^2/(2 C G_d^2). For a block d1 <= d <= d2 the trace is
at most U_{d1}(beta) with eta = 1-(d1-2)^{-2}, and beta lies between the values given by
(pi d2)^{1/d2} < G_d < (pi d1)^{1/d1} exp(1/(3 d1^2)). The last block has d2 = infinity and lower bound 1 for G_d.
On the other side psi_d(w) >= 2 e^{-2} (1-delta(3+d1/2)) with the monotone gamma tail bound
P(Gamma_q <= om q) <= delta(q) = exp(-q (om-1-log om))/(sqrt(2 pi q) (1-om-1/q)), valid when 1/q < 1-om.
A block of one dimension uses G_d and psi_d themselves. Floating point only proposes om and the blocks.
"""
import math
import time
from flint import arb, fmpq
from certify_power import EE, PI, bound, geometry
from certify_polya import half, lower, psi

if not __debug__:
    raise RuntimeError("Run this certificate without -O or PYTHONOPTIMIZE")

PAIRS = [(fmpq(5, 4), 125), (fmpq(3, 2), 275), (fmpq(7, 4), 1000), (fmpq(19, 10), 5100), (fmpq(2), 140000)]


def omegas(d):
    out = []
    for x in (18, 24, 27, 30, 34, 38, 42, 46, 50):
        om = fmpq(round(10**6*(1-x/10/math.sqrt(d))), 10**6)
        if om > fmpq(1, 2):
            out.append(om)
    return out


def ratio(C, d1, d2):
    """Certified lower bound for right/left on the block, or 0."""
    best = 0
    for q0 in omegas(d1):
        om, c = arb(q0), arb(q0)*EE**2/(2*arb(C))
        if d2 == d1:
            beta, right = c/geometry(d1)[0]**2, psi(om*half(d1), d1)
        else:
            high = (PI*d1).root(d1)*(arb(1)/(3*d1**2)).exp()
            low = arb(1) if d2 is None else (PI*d2).root(d2)
            beta, q = (c/high**2).union(c/low**2), 3+half(d1)
            if not 1/q < 1-om:
                continue
            delta = (-q*(om-1-om.log())).exp()/((2*PI*q).sqrt()*(1-om-1/q))
            if not delta < 1:
                continue
            right = 2*arb(-2).exp()*(1-delta)
        left = bound(d1, beta)
        if left < right:
            best = max(best, float(lower(right/left)))
            if best > 1.0005:
                break
    return best


def certify(C, D):
    start, d, blocks, least = time.time(), D, 0, 1e9
    while True:
        r = ratio(C, d, None) if d > 4*D else 0
        if r:
            print(f'C = {C}: all d >= {D}, {blocks} blocks, then one for d >= {d}; '
                  f'least ratio {min(least, r):.6f}, {time.time()-start:.1f}s', flush=True)
            return True
        for width in (d//5, d//20, d//100, d//500, d//3000, 0):
            r = ratio(C, d, d+width)
            if r:
                break
        if not r:
            print(f'C = {C}: fails at d = {d}')
            return False
        least, d, blocks = min(least, r), d+width+1, blocks+1


if __name__ == '__main__':
    for pair in PAIRS:
        if not certify(*pair):
            raise RuntimeError(f"Failed certificate for {pair}")
    print('ALL PASS')

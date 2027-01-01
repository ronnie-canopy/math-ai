"""Supplement for Lotfi Hermi. Run next to check_planar_shift.py with assertions."""
from functools import lru_cache
from math import sqrt

from check_planar_shift import F, arb, disk, pi, trace

if not __debug__:
    raise RuntimeError("Assertions required")


def high(k):
    z = 4*k+F(k).sqrt()
    t = 13/(36*z)
    return z*z/(8*k)*(F(1, 5)/(9+48*z).sqrt()+F(9, 5)*(t/pi).sqrt()*(1-t/2))-F(1, 8)


def multiplier():
    y = F(13, 9)
    assert F(9, 10)*((-y).exp()-1+y) > F(3, 10)*F(4, 3)**2
    grid = [F(4, 3)]+[F(i, 10) for i in [23, 30, 35, 38, 41, 43, 45, 48, 52, 60]]
    for a, b in zip(grid, grid[1:]):
        assert a/(10*(1+a/4))+F(9, 10)*b*(-13*b/12).exp() > F(2, 9)+F(8, 135)/a
    a = grid[-1]
    assert a/(10*(1+a/4)) > F(2, 9)+F(8, 135)/a
    assert high(33) > F(37832, 10000) and high(29) > F(355, 100)
    print("High bounds", float(high(33)), float(high(29)))


def variance(k, M, x, terms):
    y = 3*x
    e = (-y).exp()
    base = (-x).exp()+e*(F(1, 3)+4/(9*x))
    slope = e*(1+y+y*y/2+y**3/6)/(9*x)+(e-(-x).exp()*(1-2*x))/4-e*x*x/2
    assert slope > 0
    return (trace(x/M, terms)/k-base)/slope


Z = F(235, 100)
H = F(801, 1000)


@lru_cache(None)
def integral(percent):
    # The floats only select a trial c. Its cost and slope are bounded in Arb.
    b = (1-F(percent, 400)).sqrt()
    B = float(b)
    N = 4096
    total = arb(0)
    for i in range(N):
        s = Z*i/N
        r = s.sqrt()
        R = float(r)
        weight = (Z-s-Z/(2*N))*Z/N
        if R <= B:
            total += weight
            continue
        c = max(0, (percent/400)/(R-B)-B)
        rem = float(Z-s)
        if rem*(1+c/B) > .800*(1+2*B*c+c*c):
            u = rem/(.800*B)
            c = max(0, u/2-B+sqrt(max(0, (u/2-B)**2+u*B-1)))
        C = F(round(c*10**8), 10**8)
        assert C >= 0 and (Z-s)*(1+C/b) < H*(1+2*b*C+C*C)
        total += weight*(1+2*b*C+C*C)/(r+C)**2
    return total


def exclude(k, M, V, x):
    assert 0 < V < F(1, 16)
    least = 1-((k-1)*V).sqrt()
    margins = []
    for j in range(0, 241):
        if j < 240 and F(j+1, 400) <= least:
            continue
        W = V
        if j < 240:
            L = F(399-j, 400)
            e = (-3*x).exp()
            c = (e-(-x).exp()*(1-2*x))/4
            slope = e*(1+3*x+9*x*x/2+27*x**3/6)/(9*x)+c-e*x*x/2
            W = V-((-x).exp()*((x*L).exp()-1-x*L)-c*L*L)/(k*slope)
            if W < L*L/(k-1):
                continue
            for _ in range(5):
                T = (k*W-L*L).sqrt()
                C = (-x).exp()*((-x*T).exp()-1+x*T)/(T*T)
                assert T < 2 and C > c
                W = (slope*V-((-x).exp()*((x*L).exp()-1-x*L)-C*L*L)/k)/(slope+C-c)
                if W < L*L/(k-1):
                    break
            if W < L*L/(k-1):
                continue
        excess = W.sqrt()/2
        if j < 240:
            L = F(399-j, 400)
            assert k*W > L*L
            split = (F(400-j, 400)+((k-1)*(k*W-L*L)).sqrt())/(2*k)
            if split < excess:
                excess = split
        gap = (Z-1-H*excess/(1+H*excess/Z))*4*k/M-integral(j)
        margins.append((float(gap), j))
        assert gap > 0, (k, j, str(gap))
    print(k, "minimum diagnostic margin and bin", min(margins))


def run():
    multiplier()
    terms = disk()
    for k in range(22, 33):
        M = 2*k+(F(37832, 10000) if k <= 25 or k >= 29 else F(355, 100))
        x = F(780 if k <= 23 else 775 if k == 24 else 760 if k <= 28 else 740, 1000)
        V = variance(k, M, x, terms)
        print(k, "variance upper", float(V), flush=True)
        if k <= 28:
            exclude(k, M, V, x)
        assert variance(k, 2*k+F(37832, 10000), x, terms) < F(56, 1000)


if __name__ == "__main__":
    run()

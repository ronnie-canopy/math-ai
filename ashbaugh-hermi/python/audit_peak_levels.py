"""Codex audit of check_ball_heat_peak.py. Only the proposed intervals come from Arb."""
from fractions import Fraction as F
from math import factorial, isqrt

from check_ball_heat_peak import Ball

if not __debug__:
    raise SystemExit("Run with assertions enabled")


def sign(z, h):
    """Sign of normalized J_(h/2)(sqrt(z)), via two rational partial sums."""
    a = total = F(1)
    for j in range(1, 52):
        a *= -F(z, 2*j*(h+2*j))
        total += a
    assert 0 <= z <= 196 and h >= 0  # ratios below one from term 51 onwards
    assert total > 0 or total-a < 0
    return 1 if total > 0 else -1


def levels(d, cutoff):
    ball = Ball(d, cutoff)
    unmatched = list(ball.levels)
    for ell in range(cutoff+2):
        h = d-2+2*ell
        if h*h-1 >= 4*cutoff**2:
            break
        mult = (h*factorial(ell+d-3))//(factorial(ell)*factorial(d-2))
        prev = 1
        for j in range(1, cutoff+1):
            curr = sign(j*j, h)
            if curr != prev:
                # Sturm comparison gives at most one root per unit interval.
                found = [(z, m) for z, m in unmatched
                         if m == mult and (j-1)**2 < z < j*j]
                assert len(found) == 1
                z, m = found[0]
                lo, hi = (F(str(v.fmpq())) for v in (z.lower(), z.upper()))
                assert sign(lo, h) == prev and sign(hi, h) == curr
                unmatched.remove((z, m))
            prev = curr
    assert not unmatched
    print(d, len(ball.levels), "levels certified by rational series")


def exp_bound(x):
    assert 0 <= x <= 5
    lower = sum((-x/4)**i/factorial(i) for i in range(8))
    assert lower > 0
    return lower**4


def root(x, upper=False):
    return F(isqrt(int(x*10**12))+int(upper), 10**6)


def planar(k):
    x = F(7, 5) if k == 3 else F(11, 10)
    t = x/(2*k+F(379, 100))
    y = F(1156, 979)
    leading = (exp_bound(x*(3-2*y))+2*exp_bound(x*y)
               if k == 3 else k*exp_bound(x))
    lower = leading+k*exp_bound(3*x)*(F(1, 3)+4/(9*x))
    upper = (1/(4*t)-root(F(314159, 100000)/t)/4+F(1, 6)
             + 3*root(F(314160, 100000)*t, True)/64+t/40)
    gap = lower-upper
    print(k, "planar gap >", int(10**6*gap), "millionths")
    assert gap > F({3: 40, 4: 15, 11: 60}[k], 1000)


if __name__ == "__main__":
    assert sign(F(578, 100), 0) == 1 and sign(F(579, 100), 0) == -1
    for k in (3, 4, 11):
        planar(k)
    for d in range(3, 7):
        levels(d, 13 if d <= 4 else 14)

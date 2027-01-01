"""Separate floating point check of notes/sector-refinement.md (Claude). Not a proof.
Radial problem on (a,1): -f'' + ((m pi/b)^2-1/4)/r^2 f = lambda f, solved by Chebyshev collocation after scaling by h^2,
h = 1-a."""
from fractions import Fraction as F

import numpy as np
from certify_sector_refined import below
from scipy.integrate import quad

n = 48
t = np.cos(np.pi*np.arange(n+1)/n)
c = np.r_[2, np.ones(n-1), 2]*(-1.)**np.arange(n+1)
D = np.outer(c, 1/c)/(t[:, None]-t[None]+np.eye(n+1))
D -= np.diag(D.sum(1))
D2 = 4*(D@D)[1:-1, 1:-1]
s = ((1+t)/2)[1:-1]


def ev(a, X, m):                       # scaled radial energies
    return np.sort(np.linalg.eigvals(-D2+np.diag((m*m*X*X-(1-a)**2/4)/(a+(1-a)*s)**2)).real)


# the fifth trial
def p(s):
    return s*(1-s)*(1+s*(1-s))


def q(s):
    return (1-2*s)*(1+2*s*(1-s))


def I(f, a, b):
    return quad(f, a, b, epsabs=1e-14)[0]


n2 = I(lambda s: p(s)**2, 0, 1)
assert abs(I(lambda s: q(s)**2, 0, 1)/n2-306/31) < 1e-10
for i, w in enumerate((196043, 2037866, 3658646, 2037866, 196043)):
    def hat(s):
        return max(0, 1-abs(4*s-i))*p(s)**2/n2
    assert abs(sum(I(hat, j/4, (j+1)/4) for j in range(4))-w/8126464) < 1e-10

# smallest shift found, and the comparison count against true eigenvalues
rng = np.random.default_rng(1)
best = (9,)
A = np.r_[np.linspace(.02, .98, 49)]
for a in A:
    for X in np.unique(np.r_[(1-a)/2, np.geomspace(max((1-a)/2, .02), 54, 70)]):
        e = np.sort(np.concatenate([ev(a, X, m)[:3] for m in (1, 2, 3)]))
        best = min(best, ((e[2]-24*X/(1+a))/e[0], a, X))
print("smallest (lambda_3 - 12 pi/A)/lambda_1 on the sample: %.4f at a=%.3f X=%.3f, opening %.3f pi"
      % (best+((1-best[1])/best[2],)))
assert best[0] > .55
for _ in range(150):
    a, m = rng.uniform(.05, .95), int(rng.integers(1, 4))
    X = float(np.exp(rng.uniform(np.log((1-a)/2), np.log(40))))
    T = rng.uniform(8, 300)
    fa, fX = F(a).limit_denominator(1000), F(X).limit_denominator(1000)
    if fX < (1-fa)/2:
        continue
    true = int((ev(float(fa), float(fX), m)[:20] < T-1e-6).sum())
    got = below(fa, fa, fX, m, F(T).limit_denominator(1000), 64)
    assert true <= got
print("PASS")

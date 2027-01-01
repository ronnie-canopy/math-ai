"""Alternative verification of Claude's (6) for Lotfi Hermi. Run beside the planar scripts."""
import gzip
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import audit_planar

FILE = Path(__file__).with_name("planar_witnesses.json.gz")
GENERATE = "--generate" in sys.argv
if GENERATE:
    import certify_planar_combined as proposals
else:
    with gzip.open(FILE, "rt") as stream:
        saved = json.load(stream)
from flint import arb as A
from flint import ctx
from flint import fmpq as Q

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 160
Z = Q(53, 25)
J = Q(9, 10)
x = A(Q(4, 5))
exp0 = (-x).exp()
P = exp0+(-3*x).exp()*(A(1)/3+4/(9*x))
K = (-3*x).exp()*(1/(9*x)+A(1)/3+x/2)
angles = (None, Q(3), Q(6, 5), Q(1, 2), Q(0))


def loss(m):
    def lower(t):
        return 2*(t/A.pi()).sqrt()*(1-t/4-3*t*t/8)
    return -A(7)/10000+A(1494)/1000*lower(1/(10*m))+A(2575)/10000*lower(1/(5*m))


def qr(v):
    return Q(*float(v).as_integer_ratio())


def verify(k, j, budget, D, M, store):
    a = Q(j, 100)
    U = 1-a
    L = U-Q(1, 50) if j < 60 else Q(0)
    if K*A(L)**2+exp0*((x*L).exp()-1-x*L) > budget:
        return None
    key = f"{k},{j}"
    if GENERATE:
        T = proposals.mesh(U, L)
        S, h = proposals.snodes()
        lam, sigma, mu, N = proposals.propose(k, j/100, T, float(A(L)), S, h, float(D), float(budget))

        def asq(x):
            return str(qr(x))
        data = store[key] = [list(map(str, T)), list(map(str, S)), h, asq(lam), asq(sigma),
                         list(map(asq, mu)), [list(map(asq, row)) for row in N]]
    else:
        data = saved[key]
    ts, ss, h, lam, sigma, mu, N = data
    T, S = list(map(Q, ts)), list(map(Q, ss))
    assert T[0] == -U and -L in T and T[-1] == 2 and all(i < r for i, r in zip(T, T[1:]))
    assert S[0] == 0 and S[-1] == 7 and Z in S and S[h-1] == S[h] == J
    assert all(S[i] < S[i+1] for i in range(len(S)-1) if i != h-1)
    lam, sigma = Q(lam), Q(sigma)
    mu = list(map(Q, mu))
    assert lam >= 0 and len(mu) == len(T) and all(m <= -lam for m in mu)
    assert len(N) == 5 and all(len(row) == len(S) for row in N)
    Ns = [[A(Q(v)) for v in row] for row in N]
    assert all(row[-1] == 0 and all(w >= 0 for w in row) for row in Ns)
    assert Ns[-1][0] == Ns[-1][1] == 0
    cost = lam*(A(Z*J-J*J/2+(Z-J)**2/5)-D)
    assert cost >= 0
    qs = []
    b = A(U).sqrt()
    for c, row in zip(angles, Ns):
        if c is None:
            qs.append(A(0))
            F = [A(1)]*len(S)
        else:
            B = 1+2*b*c+c*c
            qs.append((1+c/b)/B)
            F = [B/(A(s).sqrt()+c)**2 if s != 0 or c != 0 else A(0) for s in S]
        for i in range(len(S)-1):
            cost += (S[i+1]-S[i])*(row[i]*F[i]+(row[i]+row[i+1])*(F[i]+F[i+1])+row[i+1]*F[i+1])/6
    assert all(1-q*U > 0 for q in qs)
    W = [A(lam*(Z-s)*(Q(2, 5) if i >= h and s < Z else 1)) for i, s in enumerate(S)]
    nodes = [(W[i], A(s-1), [(j, Ns[j][i]) for j in range(5) if Ns[j][i] > 0]) for i, s in enumerate(S)]
    minima = [None, None]
    for i in range(len(T)-1):
        left = A(T[i])
        width = A(T[i+1]-T[i])
        slope = A(mu[i+1]-mu[i])/width
        quad = K+slope
        for frac in (Q(1, 4), Q(3, 4)):
            t = left+frac*width
            radius = width/4
            m = A(mu[i])+slope*width*frac
            E = (-x*(1+t)).exp()
            g = K*t*t+E+exp0*(x*t-1)+sigma*t
            gp = 2*K*t-x*E+x*exp0+sigma
            r = [1/(1+q*t) for q in qs]
            rp = [-q*u*u for q, u in zip(qs, r)]
            for w, s, active in nodes:
                C = g+w-m*(s-t)+sum(v*r[l] for l, v in active)
                B = gp+m-slope*(s-t)+sum(v*rp[l] for l, v in active)
                # Convex nonlinear terms above midpoint tangents. Bound
                # the remaining quadratic by its Bernstein coefficients.
                val = (C+quad*radius**2-abs(B)*radius).union(C-quad*radius**2).lower()
                for idx in ((0, 1) if T[i+1] <= -L else (1,)):
                    if minima[idx] is None or val < minima[idx]:
                        minima[idx] = val
    gap = minima[0]+(k-1)*minima[1]-budget-M*cost/4
    assert gap > 0, (k, j, str(gap))
    return float(gap)


def check(k):
    store = {}
    roots = audit_planar.roots = audit_planar.disk_roots()
    assert roots[0][0] > Q(578, 100)
    M = A(2*k)+A(37832)/10000
    assert M*Q(8, 100) < Q(578, 100)
    budget = audit_planar.disk(x/M)-k*P
    D = loss(M)
    vals = [verify(k, j, budget, D, M, store) for j in range(8, 61, 2)]
    return k, vals.count(None), min((v for v in vals if v is not None), default=None), store


if __name__ == "__main__":
    certificates = {}
    with ProcessPoolExecutor(5) as pool:
        for res in pool.map(check, range(22, 34)):
            print(res[:3], flush=True)
            certificates.update(res[3])
    if GENERATE:
        FILE.write_bytes(gzip.compress(json.dumps(certificates).encode(), mtime=0))
    print("PASS")

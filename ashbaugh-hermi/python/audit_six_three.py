"""Alternate checks for the six- and three-dimensional sharp shift arguments.
Shares certify_three's rational grids, weights, ratio cutoffs, heat and loss bounds.
Replaces cap integration and the final dual minimization. No LP solver.
"""
import gzip
import json
from functools import lru_cache
from math import comb

import certify_three as c
from flint import arb as A
from flint import arb_mat, ctx
from flint import fmpq as Q

if not __debug__:
    raise RuntimeError('Enable assertions')
ctx.prec = 170


def six():
    # Tangent bounds in b^2 replace the eta grid.
    rho, B, f = A(899)/1000, A(10322)/10000, A(81925)/100000
    v = A(15)/100
    q = A(18)/100
    r = (1-q*q).sqrt()
    C = 3*v/(1-v)**3
    X = C*(1-v*v/3)**2*(q.acos()-q*r)/(2*A.pi())
    Y = C*v*v*(r-q*q.acos())/(q*A.pi())
    L = (1+v/2)/(1-v)
    H = rho+L*((4-rho)/3-rho)
    J = 3*(B-A(904)/1000)*(L-1)
    a = 3*((3+v)/2)**2
    V = 36/(5*(1-v))-a
    D = 3*(4-rho-3*B)/(4*B)*((A(1)/5).sqrt()+(A(2000)/135).sqrt())
    P = (f/H)**3-A(1)/2+2*X/3-13*Y/12-D*V.sqrt()
    T = 3*(f/H)**3*J/H-D*a/(2*V.sqrt())
    assert P > A(54)/10000 and T > A(78)/1000 and Y < A(214)/10000
    print('d6 tangent bound', float(P), float(T), float(Y), float(P-Y*Y/(4*T)), flush=True)


@lru_cache(None)
def integrals():
    weights = []
    for z in c.CS:
        w = [A(0)]*c.NS
        for i, (s, t) in enumerate(zip(c.SA, c.SA[1:])):
            a, b = s.sqrt(), t.sqrt()

            def moment(n):
                # integral of 3 r^n/(r+z)^2, or 3 r^n for the constant cap
                if z is None:
                    return 3*(b**(n+1)-a**(n+1))/(n+1)
                if z == 0:
                    return 3*(b**(n-1)-a**(n-1))/(n-1)
                x, y = a+z, b+z
                return 3*sum(comb(n, j)*(-z)**(n-j)*(
                    (y/x).log() if j == 1 else (y**(j-1)-x**(j-1))/(j-1))
                    for j in range(n+1))
            l, h = moment(2), moment(4)
            w[i] += (t*l-h)/(t-s)
            w[i+1] += (h-s*l)/(t-s)
        assert all(v > 0 for v in w)
        weights.append(w)
    return weights


def dot(x, y):
    assert len(x) == len(y)
    return sum((a*b for a, b in zip(x, y)), A(0))


def read(x):
    assert type(x) is int
    return A(x)/1000000


def replay(w, psi, heat):
    a, width = Q(*w['a']), Q(*w['w'])
    U, L, bounds = c.geometry(a, width)
    grid = c.mesh(U, L, bounds)
    assert grid[0] == -U and grid[-1] == Q(4, 3)
    assert all(t in grid for t in bounds+[-L])
    lam = list(map(read, w['lam']))
    N = [list(map(read, row)) for row in w['N']]
    mu = list(map(read, w['mu']))
    sig, nu = read(w['sig']), read(w['nu'])
    assert len(lam) == 3 and len(mu) == len(grid) and len(N) == 8
    assert nu >= 0 and all(x >= 0 for x in lam)
    assert all(row[-1] == 0 and all(x >= 0 for x in row) for row in N)
    b = A(U).sqrt()
    costs = integrals()
    q = []
    cap = A(0)
    for row, z, I in zip(N, c.CS, costs):
        scale = A(1) if z is None else 1+2*b*z+z*z
        q.append(A(0) if z is None else (1+z/b)/scale)
        cap += scale*dot(row, I)
    assert all(1-A(U)*v > 0 for v in q)
    alpha = [dot(lam, col) for col in zip(*c.SHAPES)]
    beta = [sum(lam)*max(s-c.Z, A(0)) for s in c.SA]
    base = cap+dot(alpha, costs[0])
    x = c.X
    K, P = c.heat_constants(x)
    # Tangents at cell midpoints for exp and reciprocal. The rest is quadratic.
    T = list(map(A, grid))
    mid = [(l+r)/2 for l, r in zip(T, T[1:])]
    inv = [[1/(1+t*v) for t in mid] for v in q]
    NM = arb_mat(list(map(list, zip(*N))))
    values = NM*arb_mat(inv)
    slopes = NM*arb_mat([[-v*r*r for r in row] for v, row in zip(q, inv)])
    assert all(u+sum(lam)*(c.H0+c.H1*t)**2 <= 0 for u, t in zip(mu, T))
    cells = []
    for i, t in enumerate(mid):
        half = (T[i+1]-T[i])/2
        u = (mu[i+1]+mu[i])/2
        du = (mu[i+1]-mu[i])/(2*half)
        h = c.H0+c.H1*t
        exp = (-x*(1+t)).exp()
        g = K*t*t+exp+(-x).exp()*(x*t-1)+sig*t
        dg = 2*K*t-x*exp+(-x).exp()*x+sig
        minima = [None]*3
        for j, s in enumerate(c.SA):
            ab = alpha[j]+beta[j]
            v = g+2*h*alpha[j]-h*h*ab+values[j, i]+u*(1+t-s)
            d = half*(dg+2*c.H1*(alpha[j]-h*ab)+slopes[j, i]+u+du*(1+t-s))
            z = half*half*(K+du-ab*c.H1**2)
            # y in [-1,1], v+d*y+z*y^2 has these Bernstein coefficients.
            for l, val in enumerate([v-d+z, v-z, v+d+z]):
                lo = val.lower()
                if minima[l] is None or lo < minima[l]:
                    minima[l] = lo
        cells.append((T[i], t, T[i+1], minima))

    def minimum(stop, slope):
        return min((y+slope*t).lower() for i, (l, m, r, vals) in enumerate(cells)
                   if grid[i+1] <= stop for y, t in zip(vals, (l, m, r)))
    single = minimum(-L, -nu*(7+1/A(c.R2)))
    other = sum(minimum(t, nu*v) for t, v in zip(bounds, [1+1/A(c.R2), 1, 1]+[0]*len(bounds)))
    free = minimum(Q(4, 3), 0)
    answers = []
    for k in range(w['k'][0], w['k'][1]+1):
        assert k >= 1+len(bounds)
        M = c.target(k)
        scale = 2*M*M.sqrt()/(9*A.pi())
        rhs = heat[k]+scale*(base-dot(lam, [c.loss(M, p) for p in psi]))
        answer = single+other+(k-1-len(bounds))*free-4*nu-rhs
        assert answer > 0, (k, a, answer)
        answers.append((float(answer), k, float(a)))
    return min(answers)


def three():
    data = json.load(gzip.open(c.FILE))
    psi = data['psi']
    assert len(psi) == 3
    envelopes(psi)
    for p in psi:
        for key, grid in [('g', c.GAU), ('b', c.BAL), ('y', c.YUK)]:
            assert len(p[key]) == len(grid) and all(read(x) >= 0 for x in p[key])
    ev = c.roots(68)
    K, P = c.heat_constants(c.X)
    heat = {k: c.trace(c.X/c.target(k), ev, 68)-k*P for k in range(150, 317)}
    index = {(tuple(w['k']), Q(*w['a'])): w for w in data['bins']}
    results = []
    simple = 0
    for group in c.GROUPS:
        l, r = group
        for a, width in c.bins(r):
            z = A(max(Q(0), 1-a-width))
            if all(K*z*z+(-c.X).exp()*((c.X*z).exp()-1-c.X*z) > heat[k] for k in range(l, r+1)):
                simple += 1
                continue
            w = index[group, a]
            assert Q(*w['w']) == width
            results.append(replay(w, psi, heat))
        print('group', l, r, 'minimum so far', min(results, default=None), flush=True)
    print('d3 heat', simple, 'dual', len(results), 'least', min(results))


def envelopes(psi):
    # Certified examples showing that the far-frequency comparison functions
    # are not monotone. The original checker uses a separate envelope for the far range.
    def value(p, x):
        return read(p['C0'])-sum(read(v)*(-x*x*A(t)).exp() for v, t in zip(p['g'], c.GAU))-sum(
            read(v)/(1+(x/A(t))**2) for v, t in zip(p['y'], c.YUK))-sum(
            read(v)*c.ball_hat(x*A(t)) for v, t in zip(p['b'], c.BAL))
    for p, start in zip(psi, [8000, 8000, 8365]):
        v = value(p, A(start)/1000)
        diff = v-value(p, A(start+5)/1000)
        assert diff > 0 and value(p, A(1000)) > v
        print('psi decrease', start, float(diff))
    # sinc decreases up to 4.4 since sin x - x cos x is positive there.
    z = A(22)/5
    assert z.sin()-z*z.cos() > 0


def second_caps():
    # Alternative incomplete-beta tails and integration, shared with earlier cone project.
    from certify_cones import cap
    ctx.prec = 170
    for k, (a, b) in enumerate([(16000, 1154000), (11695, 1133571), (7058, 1100407),
                              (4408, 1077237), (2820, 1060588)], 4):
        u, h = (A(3)/5, A(2)/5) if k == 4 else (A(58)/100, A(1)/10)
        lam, ks = cap(k, u, h, 540, 900)
        gaps = []
        for i, v in enumerate(ks[:-1]):
            t = (A.pi()*(i+1)/1800).cos()
            gaps.append(((a+b*t*t)/1000000-v).lower())
        gap = min(gaps)
        # At pi/2 the cosine is zero.
        assert gap > 0 and ks[-1] < A(a)/1000000
        print('cap', k, float(lam), float(gap), flush=True)


def threshold():
    """Check the first two shells independently using Bessel series with no zero finder."""
    ctx.prec = 440

    @lru_cache(None)
    def root(nu2):
        # Normalized J_nu, truncate after terms 200 and 201. The omitted terms
        # alternate and decrease by the explicit ratio test.
        nu = A(nu2)/2
        coeff = [A(1)]
        for i in range(1, 202):
            coeff.append(-coeff[-1]/(4*i*(nu+i)))

        def positive(x):
            y = x*x
            assert y < 4*202*(nu+202)
            hi = coeff[200]
            for a in reversed(coeff[:200]):
                hi = hi*y+a
            lo = hi+coeff[201]*y**201
            assert lo > 0 or hi < 0
            return lo > 0
        a = A(max(nu2, 4))/2
        assert positive(a)
        while positive(a+2):
            a += 2
        b = a+2
        for _ in range(30):
            m = (a+b)/2
            if positive(m):
                a = m
            else:
                b = m
        return a.union(b)**2
    gaps = {}
    for d in range(2, 151):
        # Gamma(p+1) by half-integer recursion.
        ga = A.pi().sqrt() if d % 2 else A(1)
        for j in range(d, 0, -2):
            ga *= A(j)/2
        p = A(d)/2
        gaps[d] = d*(root(d)-root(d-2))/(d+1)-4*p/(p+1)*ga**(2/p)*(A(d+1)**(1/p)-1)
        if d <= 35:
            assert gaps[d] > 0
        else:
            assert gaps[d] < 0
    assert 10*A(85)/(9*75) < 2*(-A(2)).exp()*75/76*A(151).log()
    print('shell test', gaps[35].str(8), gaps[36].str(8), flush=True)


if __name__ == '__main__':
    six()
    second_caps()
    three()
    threshold()

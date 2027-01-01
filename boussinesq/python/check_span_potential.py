"""The critical value behind Theorem 9.2 of discrete_3 (notes/span-potential.md).

The limiting system (9.5) of discrete_3 is the critical point equation of
    J(P) = nu(Psi(P)) - eps [z^(N-1)] P_1,   Psi(P) = [x^(r+1)] P log P,  P = 1 + sum P_i(z) x^i,
with deg P_i < k_(r+1-i), k_i = ceil(iN/r), and an additional fixed term sigma z^(k_e) in P_(r+1-e), e = r/gcd(N,r).

A. Exact (sympy): dPsi/dP_i = [x^(r+1-i)] log P for r = 2..7.
B. Exact: for all 2 <= N, r <= 60 the edge degree k_e = N/h is at most N-1 and (r+1)/(r+1-e) lies strictly between 1 and
2.
C. Numerical: every solution of (9.5) for (N, r) = (3,3), (4,3), (4,4), (5,4) from random Newton starts;
   the number is the product of binomials, theta = [z^(N-1)] P_1 is distinct on all of them, J = -(r/(r+1)) eps theta,
   and dJ/dnu_k = [z^k] Psi by central differences. For (3,3) and (4,4) also sigma != 0, all edge values together.
D. Numerical: for (3,6) exactly 9 of the 225 solutions have theta = 0, and these are the ones even in x.
   So theta alone does not separate the limiting system when r is a proper multiple of N,
   and the irreducibility step of the proof is needed.
The search gives a lower bound for the number of solutions, Bezout the upper bound.
check_span_potential_balls.py certifies the roots of part C by interval arithmetic.
"""

import sys
from concurrent.futures import ProcessPoolExecutor
from math import comb, gcd

import numpy as np
import sympy as sp


def ks(n, r):
    return [0]+[-(-i*n//r) for i in range(1, r+1)]


def part_a():
    x = sp.symbols("x")
    for r in range(2, 8):
        p = sp.symbols(f"p1:{r+1}")
        full = 1+sum(p[i]*x**(i+1) for i in range(r))
        logs = [sp.Integer(0)]
        for i in range(1, r+2):                  # i l_i = i p_i - sum j l_j p_(i-j)
            a = p[i-1] if i <= r else 0
            logs.append(sp.expand(a-sum(j*logs[j]*p[i-j-1] for j in range(1, i))/i))
        psi = sp.expand(logs[r+1]+sum(p[i-1]*logs[r+1-i] for i in range(1, r+1)))
        for i in range(1, r+1):
            assert sp.expand(sp.diff(psi, p[i-1])-logs[r+1-i]) == 0
        assert full.subs(x, 0) == 1
    print("A: dPsi/dP_i = [x^(r+1-i)] log P exactly, r = 2..7")


def part_b():
    count = 0
    for n in range(2, 61):
        for r in range(2, 61):
            k, h = ks(n, r), gcd(n, r)
            if h > 1:
                e = r//h
                assert k[e] == n//h <= n-1 and 0 < 2*e < r+1
                count += 1
    print(f"B: edge degree and exponent for {count} pairs with a common factor, N, r <= 60")


class System:
    def __init__(self, n, r):
        self.n, self.r, self.k = n, r, ks(n, r)
        self.h = gcd(n, r)
        self.e = r//self.h
        self.width = (r+1)*(n-1)+n+1
        self.off = np.cumsum([0]+[self.k[r+1-i] for i in range(1, r+1)])
        self.dim = self.off[-1]
        self.want = 1
        for j in range(1, n):
            self.want *= comb(r, j*r//n)

    def series(self, v, sigma):
        """P_i, L_i = [x^i] log P and K_i = [x^i] 1/P for a batch v, as coefficient arrays in z."""
        m, w, r = len(v), self.width, self.r
        pol = np.zeros((r+2, m, w), complex)
        pol[0, :, 0] = 1
        for i in range(1, r+1):
            pol[i, :, :self.k[r+1-i]] = v[:, self.off[i-1]:self.off[i]]
        if self.h > 1:
            pol[r+1-self.e, :, self.k[self.e]] += sigma
        size = 2*w
        f = np.fft.fft(pol, size, axis=2)
        lo, inv = np.zeros_like(f), np.zeros_like(f)
        inv[0] = 1
        for i in range(1, r+2):
            lo[i] = f[i]-sum(j*lo[j]*f[i-j] for j in range(1, i))/i
            inv[i] = -sum(f[j]*inv[i-j] for j in range(1, i+1))
        psi = lo[r+1]+sum(f[i]*lo[r+1-i] for i in range(1, r+1))
        back = [np.fft.ifft(a, axis=-1)[..., :w] for a in (lo, inv, psi)]
        return back

    def newton(self, v, nu, eps, sigma, steps=4):
        r, k, w = self.r, self.k, self.width
        big = np.concatenate((nu, np.zeros(2*self.n)))
        shift = np.array([big[j:j+w] for j in range(2*self.n)]).T
        for _ in range(steps):
            lo, inv, _ = self.series(v, sigma)
            g = np.concatenate([lo[r+1-i]@shift[:, :k[r+1-i]] for i in range(1, r+1)], axis=1)
            g[:, self.n-1] -= eps                # row i = 1 pairs with L_r, j = N-1
            jac = np.zeros((len(v), self.dim, self.dim), complex)
            for a in range(1, r+1):
                for b in range(1, r+2-a):
                    vals = inv[r+1-a-b]@shift
                    ja, jb = np.arange(k[r+1-a]), np.arange(k[r+1-b])
                    jac[:, self.off[a-1]:self.off[a], self.off[b-1]:self.off[b]] = vals[:, ja[:, None]+jb[None, :]]
            d = np.linalg.solve(jac, g[:, :, None])[:, :, 0]
            v = v-d
        return v, np.max(abs(d), axis=1)/(1+np.max(abs(v), axis=1))


def enumerate_solutions(args):
    n, r = args
    s = System(n, r)
    rng = np.random.default_rng(10*n+r)

    def params():
        nodes = np.exp(2j*np.pi*rng.random(2*n+2))*(0.7+0.5*rng.random(2*n+2))
        mass = rng.normal(size=2*n+2)+1j*rng.normal(size=2*n+2)
        nu = np.array([np.sum(mass*nodes**j) for j in range(s.width)])
        return nu, np.exp(2j*np.pi*rng.random())

    base = params()

    def merge(old, new):
        out = list(old)
        for q in new:
            if not out or min(np.max(abs(q-o)) for o in out) > 1e-6*(1+np.max(abs(q))):
                out.append(q)
        return np.array(out)

    v = np.zeros((0, s.dim), complex)
    loops, batch = 0, 400 if s.want < 200 else 1000
    while len(v) < s.want and loops < 60:        # Newton iterations from random starts
        start = (rng.normal(size=(batch, s.dim))+1j*rng.normal(size=(batch, s.dim)))*rng.uniform(0.2, 1.2, (batch, 1))
        with np.errstate(all="ignore"):
            for _ in range(8):
                start, err = s.newton(start, *base, 0.0, steps=6)
                start = start[np.isfinite(err)]
            start, err = s.newton(start, *base, 0.0, steps=2)
        v = merge(v, start[np.isfinite(err) & (err < 1e-12)])
        loops += 1
    assert len(v) == s.want, (n, r, len(v), s.want)
    theta = v[:, n-1]
    if r > n and r % n == 0:
        zero = abs(theta) < 1e-9
        odd = np.concatenate([np.arange(s.off[i-1], s.off[i]) for i in range(1, r+1, 2)])
        even = np.max(abs(v[:, odd]), axis=1) < 1e-9
        assert np.sum(zero) == 9 and np.all(zero == even) and min(abs(theta[~zero])) > 1e-3
        return f"D: (N,r)=({n},{r}): {len(v)} solutions, theta = 0 on {np.sum(zero)}, exactly those even in x"
    gap = min(abs(theta[i]-theta[j]) for i in range(len(v)) for j in range(i))
    nu, eps = base
    psi = s.series(v, 0.0)[2]
    crit = psi@nu-eps*theta
    err_scale = np.max(abs(crit+r/(r+1)*eps*theta))
    err_env, dh = 0.0, 1e-5
    for kk in (0, 1, n, 2*n-1):
        bump = np.zeros_like(nu)
        bump[kk] = dh
        vals = []
        for sgn in (1, -1):
            q, _ = s.newton(v, nu+sgn*bump, eps, 0.0, steps=6)
            vals.append(s.series(q, 0.0)[2]@(nu+sgn*bump)-eps*q[:, n-1])
        err_env = max(err_env, np.max(abs((vals[0]-vals[1])/(2*dh)-psi[:, kk])/(1+abs(psi[:, kk]))))
    assert gap > 1e-7 and err_scale < 1e-8 and err_env < 1e-5, (gap, err_scale, err_env)
    line = f"C: (N,r)=({n},{r}): {len(v)} solutions from {batch*loops} starts, min |theta - theta'| {gap:.1e}, " \
           f"J + r eps theta/(r+1) {err_scale:.0e}, dJ/dnu {err_env:.0e}"
    if s.h > 1:
        th = []
        for z in range(s.h):
            q = v
            for t in np.linspace(0, 1, 41)[1:]:
                q, err = s.newton(q, nu, eps, 0.2*t*np.exp(2j*np.pi*z/s.h), steps=4)
            assert np.max(err) < 1e-9
            th.append(q[:, n-1])
        th = np.concatenate(th)
        order = np.sort_complex(th)
        g2 = min(np.min(abs(np.delete(th, i)-th[i])) for i in range(len(th)))
        assert g2 > 1e-7 and len(order) == s.h*s.want
        line += f"; sigma != 0: {len(th)} values, min gap {g2:.1e}"
    return line


def main():
    cases = [(3, 3), (4, 3), (4, 4), (5, 4), (3, 6)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        jobs = [pool.submit(f) for f in (part_a,)]+[pool.submit(enumerate_solutions, c) for c in cases]
        part_b()
        for job in jobs:
            out = job.result()
            if out:
                print(out)
                sys.stdout.flush()
    print("ALL PASS")


if __name__ == "__main__":
    main()

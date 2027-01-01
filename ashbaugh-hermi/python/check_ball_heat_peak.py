"""Shorter heat-trace step for the sharp mean shifts in dimensions two to six.

Peak bound for the unit ball B in R^d and every t > 0:
    Z_B(t) <= omega_d (4 pi t)^(-d/2) E (1-y)_+^d,   y = m + rho^2/2,
where s is uniform on [0,1] and, given s, m^2 = 2 t s(1-s) chi^2_3 and rho^2 = 2 t s(1-s) chi^2_{d-1}
are independent. The height m and the time s of the peak are NOT independent.
For d >= 3 it is combined with the first few exact eigenvalues of the ball. See
notes/claude-mean-shifts-short-proof.md. Floating point only selects parameters.
Every asserted inequality uses Arb balls.
"""
import sys
from math import comb, exp, factorial

from flint import arb, ctx

if not __debug__:
    raise SystemExit("Run with assertions enabled")
ctx.prec = 128
PI = arb.pi()


def Q(a, b=1):
    return arb(a)/arb(b)


def gam(twice):
    """Gamma(twice/2)."""
    return Q(twice, 2).gamma()


class Ball:
    def __init__(self, d, cutoff):
        self.d = d
        self.p = Q(d, 2)
        self.volume = PI**self.p/gam(d+2)
        self.P1 = 4*gam(d+2)**(2/self.p)
        assert abs(self.P1-(2*PI)**2/self.volume**(2/self.p)) < 1e-25
        # Terms (e, c) of E(1-y)^d = sum c t^(e/2). With v = 2ts(1-s) and h = i/2+j,
        # E m^i (rho^2/2)^j = E v^h * E chi_3^i * E (chi^2_{d-1}/2)^j.
        self.c = []
        for i in range(d+1):
            for j in range(d+1-i):
                e = i+2*j
                multi = factorial(d)//(factorial(i)*factorial(j)*factorial(d-i-j))
                time = arb(2)**Q(e, 2)*gam(e+2)**2/gam(2*e+4)
                peak = arb(2)**Q(i, 2)*gam(i+3)/gam(3)
                side = gam(d-1+2*j)/gam(d-1)
                self.c.append((e, (-1)**(i+j)*multi*time*peak*side))
        self.levels = self.find_levels(cutoff) if cutoff else []
        self.A = (self.levels[0][0] if cutoff else self.first())-self.p/(self.p+1)*self.P1
        # Known values, a guard against a wrong normalization.
        assert abs(self.A-[3.7832, 6.3616, 9.3486, 12.7229, 16.4688][d-2]) < 1e-4

    def first(self):
        return self.zero(Q(self.d, 2)-1, arb(2), Q(3))**2

    @staticmethod
    def zero(nu, a, b):
        fa = a.bessel_j(nu) > 0
        for _ in range(90):
            m = ((a+b)/2).mid()
            v = m.bessel_j(nu)
            if v > 0 or v < 0:
                if (v > 0) == fa:
                    a = m
                else:
                    b = m
            else:
                break
        return a.union(b)

    def find_levels(self, cutoff):
        """All eigenvalues below cutoff^2. Zeros of J_nu are at least pi apart for nu >= 1/2,
        and none lies below sqrt(nu^2-1/4), so a sign grid of step one finds each of them."""
        d, out, ell = self.d, [], 0
        while True:
            nu = Q(d-2, 2)+ell
            low = max(0.25, float(nu)-0.5)
            if (float(nu)**2-0.25)**0.5 >= cutoff:
                break
            low = max(0.25, (float(nu)**2-0.25)**0.5)
            grid = [Q(low)]
            while grid[-1] < cutoff:
                grid.append(grid[-1]+1)
            grid[-1] = Q(cutoff)
            signs = [(g.bessel_j(nu) > 0, g.bessel_j(nu) < 0) for g in grid]
            assert all(x or y for x, y in signs) and signs[0][0]
            mult = comb(ell+d-1, d-1)-(comb(ell+d-3, d-1) if ell >= 2 else 0)
            for g, h, x, y in zip(grid, grid[1:], signs, signs[1:]):
                if x[0] != y[0]:
                    out.append((self.zero(nu, g, h)**2, mult))
            ell += 1
        out.sort(key=lambda z: float(z[0]))
        assert all(a[0] < b[0] for a, b in zip(out, out[1:]))
        return out

    def peak(self, t, num=arb):
        root = t.sqrt() if num is arb else t**0.5
        total = sum((c if num is arb else float(c))*root**e for e, c in self.c)
        if self.d % 2:                 # (1-y)_+^d = (1-y)^d+(y-1)_+^d for odd d
            # x_+^d <= d! t^d exp(x/t). Given s, v <= t/2, so E exp(rho^2/2t) <= 2^((d-1)/2) and
            # E exp(m/t) <= 2(1+a^2)exp(a^2/2) with a^2 = 1/(2t), from the density of chi_3.
            if num is arb:
                tail = factorial(self.d)*t**self.d*(-1/t).exp()*2*(1+1/(2*t))*(1/(4*t)).exp()*2**((self.d-1)//2)
            else:
                tail = factorial(self.d)*t**self.d*exp(-1/t)*2*(1+1/(2*t))*exp(1/(4*t))*2**((self.d-1)//2)
            total += tail
        if num is arb:
            return self.volume*(4*PI*t)**(-self.p)*total
        return float(self.volume)*(4*3.141592653589793*t)**(-self.d/2)*total

    def upper(self, t, n, t0):
        """First n levels exactly, the rest from the peak bound at t0 <= t."""
        if n == 0:
            return self.peak(t)
        assert t0 <= t

        def known(s):
            return sum(m*(-s*l).exp() for l, m in self.levels[:n])
        return known(t)+(self.peak(t0)-known(t0))*(-(t-t0)*self.levels[n][0]).exp()

    def mstar(self, k):
        return self.p/(self.p+1)*self.P1*arb(k)**(1/self.p)+self.A

    def F(self, x):
        p, s, u = self.p, 1+2/self.p, 2/self.p
        return ((-x).exp()-(-s*x).exp()*(1+x*u+(x*u)**2/2)
                + u*u*(s*x).gamma_upper(p+3)/(2*x**p*s**(p+2)))

    def lower(self, k, x, first=None, gain=False):
        """Lemma 'lower' with the list first, y, ..., y of mean one."""
        value = k*self.F(x)
        if first is not None:
            y = (k-first)/(k-1)
            value += (-x*first).exp()+(k-1)*(-x*y).exp()-k*(-x).exp()
            if gain:                    # e(v) is constant for v >= s
                s = 1+2/self.p
                assert y < s
                e = (1-first)**2+(k-1)*(y-1)**2
                value += e*x**3/2*((s*x).gamma_upper(self.p+3)/(s**(self.p+2)*x**(self.p+3))-(-s*x).exp()/x)
        return value

    def certify(self, k, first=None, gain=False, xs=None):
        """Select x, the number of levels and t0 in floating point, then prove the inequality."""
        M = float(self.mstar(k))
        lev = [(float(l), m) for l, m in self.levels[:10]]
        best = None
        for x in xs or [0.8*1.035**i for i in range(60)]:
            t = x/M
            f = float(self.lower(k, Q(round(1000*x), 1000), first, gain))
            tries = [(0, t, self.peakf(t))]
            for n in range(1, min(9, len(lev))):
                for t0 in (.035, .04, .045, .05, .055, .06, .065, .07, .075, .08, .09, .1):
                    if t0 < t:
                        def kn(s):
                            return sum(m*exp(-s*l) for l, m in lev[:n])
                        tries.append((n, t0, kn(t)+(self.peakf(t0)-kn(t0))*exp(-(t-t0)*lev[n][0])))
            for n, t0, z in tries:
                score = f/z-1-1e-4*n    # prefer few levels
                if best is None or score > best[0]:
                    best = (score, x, n, t0)
        _, x, n, t0 = best
        x = Q(round(1000*x), 1000)
        gap = self.lower(k, x, first, gain)-self.upper(x/self.mstar(k), n, Q(round(1000*t0), 1000))
        assert gap > 0, (self.d, k, x, n, t0, gap)
        return float(gap.lower()), float(x), n

    def best_upper(self, t):
        """Certified upper bound for Z_B(t), with parameters chosen in floating point."""
        lev, tf = [(float(l), m) for l, m in self.levels[:10]], float(t)
        tries = [(self.peakf(tf), 0, tf)]
        for n in range(1, min(9, len(lev))):
            def known(s):
                return sum(m*exp(-s*l) for l, m in lev[:n])
            for i in range(30, 101, 2):
                t0 = i/1000
                if t0 < tf:
                    tries.append((known(tf)+(self.peakf(t0)-known(t0))*exp(-(tf-t0)*lev[n][0]), n, t0))
        _, n, t0 = min(tries)
        return self.upper(t, n, Q(round(1000*t0), 1000))

    def interval(self, k0, k1, x):
        """All k0 <= k <= k1 at one x. Returns the number of evaluations.

        Interpolates in t = x/M(k). The paper uses fixed t instead (peak_hand.py), so this is a second route.
        If both endpoint gaps of D(t) = log(kF(x)) - log Z_B(t) exceed (p/8)(t1/t0-1)^2 then D > 0 between them,
        since log Z_B is convex and (log k)'' <= p/t^2. See notes/claude-mean-shifts-short-proof.md."""
        count = [0]
        logF = self.F(x).log()

        def delta(t):
            count[0] += 1
            k = ((x/t-self.A)*(self.p+1)/(self.p*self.P1))**self.p
            return k.log()+logF-self.best_upper(t).log()

        def cover(t0, d0, t1, d1, depth=0):
            slack = self.p/8*(t1/t0-1)**2
            if d0 > slack and d1 > slack:
                return
            assert depth < 12 and d0 > 0 and d1 > 0, (self.d, k0, k1, float(t0), float(t1), d0, d1)
            m = ((t0+t1)/2).mid()
            dm = delta(m)
            cover(t0, d0, m, dm, depth+1)
            cover(m, dm, t1, d1, depth+1)

        # exact points slightly outside the interval of t = x/M*(k)
        a = (x/self.mstar(k1)).mid()*(1-Q(1, 10**9))
        c = (x/self.mstar(k0)).mid()*(1+Q(1, 10**9))
        a, c = a.mid(), c.mid()
        assert a < x/self.mstar(k1) and c > x/self.mstar(k0)
        cover(a, delta(a), c, delta(c))
        return count[0]

    def peakf(self, t):
        key = round(t*1e9)
        cache = self.__dict__.setdefault("cache", {})
        if key not in cache:
            cache[key] = self.peak(t, float)
        return cache[key]


def plane():
    """Dimension two. One elementary function, no Bessel zeros beyond the first."""
    b = Ball(2, 0)

    def U(t):
        return 1/(4*t)-(PI/t).sqrt()/4+Q(1, 6)+3*(PI*t).sqrt()/64+t/40
    for t in (Q(1, 50), Q(1, 10), Q(1, 5)):
        assert abs(U(t)-b.peak(t)) < 1e-25
    A = Q(379, 100)
    assert b.A < A and b.A+2 > Q(578, 100)

    def F(x):
        return (-x).exp()+(-3*x).exp()*(Q(1, 3)+4/(9*x))
    assert abs(F(Q(11, 10))-b.F(Q(11, 10))) < 1e-25
    y, x = 2*Q(578, 100)/(6+A), Q(7, 5)
    g3 = 3*F(x)+(-x*(3-2*y)).exp()+2*(-x*y).exp()-3*(-x).exp()-U(x/(6+A))
    x = Q(11, 10)
    g4, g11 = (k*F(x)-U(x/(2*k+A)) for k in (4, 11))
    assert g3 > Q(4, 100) and g4 > Q(15, 1000) and g11 > Q(6, 100)
    print("d=2: k=3 gap", float(g3), " k=4 gap", float(g4), " k=11 gap", float(g11))


# d: list of (first k, last k, x). Larger k follow from the remainder in Berezin's inequality.
RANGES = {
    3: [(4, 12, "2.2"), (12, 40, "1.6")],
    4: [(5, 30, "3"), (30, 155, "2")],
    5: [(6, 40, "4"), (40, 200, "2.7"), (200, 630, "2.3")],
    6: [(9, 60, "4.8"), (60, 500, "3.2"), (500, 2700, "2.7")],
}


def higher(d, every_index=False):
    b = Ball(d, {3: 13, 4: 13, 5: 14, 6: 14}[d])
    print(f"d={d}: {len(b.levels)} levels isolated, at most 9 used")
    for k in {3: [3], 4: [4], 5: [4], 6: []}[d]:   # list from the second eigenvalue
        y = 2**(1/b.p)*b.levels[0][0]/b.mstar(k)
        assert y > 1
        print("   second eigenvalue list, k =", k, b.certify(k, k-(k-1)*y))
    for k0, k1, x in RANGES[d]:
        print(f"   {k0} <= k <= {k1}, x = {x}:", b.interval(k0, k1, arb(x)), "evaluations")
    lemma = {5: {4: 900, 5: 900}, 6: {4: 899, 5: 895, 6: 890, 7: 900, 8: 920}}.get(d, {})
    xs = {4: 5.92, 5: 5.56, 6: 5.28, 7: 5.08, 8: 4.90}
    for k, r in lemma.items():
        print("   first eigenvalue bound, k =", k,
              b.certify(k, Q(r, 1000), gain=d == 6, xs=[xs[k]] if d == 6 else None))
    if every_index:                 # slower second check without interpolation
        for k in range(RANGES[d][0][0], RANGES[d][-1][1]+1):
            b.certify(k)
        print("   every index checked separately")


if __name__ == "__main__":
    every = "--every" in sys.argv
    which = [int(a) for a in sys.argv[1:] if a.isdigit()] or [2, 3, 4, 5, 6]
    for d in which:
        plane() if d == 2 else higher(d, every)
    print("PASS")

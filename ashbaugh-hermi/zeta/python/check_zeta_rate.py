"""Test of the expansion in notes/zeta-rate.md against the exact ball values of check_ball_zeta.py. Not a proof."""
import mpmath as mp
from check_ball_zeta import value

mp.mp.dps = 40
AIRY = [-mp.airyaizero(k) for k in range(1, 61)]
K = [mp.mpf(-1)/2, mp.mpf(1)/8]                                   # excursion area moments, Janson (6)-(7)
for k in range(2, 130):
    K.append((3*k-4)/mp.mpf(4)*K[k-1]+mp.fsum(K[j]*K[k-j] for j in range(1, k)))
C = [(-1)**k*K[k]*4*mp.sqrt(mp.pi)*mp.mpf(2)**(-mp.mpf(k)/2)/mp.gamma(mp.mpf(3*k-1)/2) for k in range(130)]


def psi(y):                                                       # E exp(-y A)
    if y < 3:
        return mp.polyval(C[::-1], y)
    x = y**(mp.mpf(2)/3)*mp.mpf(2)**(-mp.mpf(1)/3)
    return mp.sqrt(2*mp.pi)*y*mp.fsum(mp.exp(-a*x) for a in AIRY if a*x < 110)


memo = {}


def F(a):                                                         # E U^a
    a = mp.mpf(a)
    if a not in memo:
        with mp.workdps(40):
            memo[a] = mp.quad(lambda y: 2*(y*y/24)**a/y*mp.exp(-y*y/24)*psi(y),
                              [0, 1, 2, 3, 5, 8, 12, 18, 26, 36, 46])/mp.gamma(a)
    return memo[a]


P = {1: (lambda a: -8*a*(2*a+1)/5, lambda a: 12*(a+2)/5),
     2: (lambda a: 2*a*(2*a+1)*(672*a**2+739*a+85)/525, lambda a: -12*(112*a**3+363*a**2+303*a
                                                                       + 56)/175, lambda a: 72*(a+3)*(7*a+8)/175),
     3: (lambda a: -8*a*(2*a+1)*(2*a+3)*(448*a**3+582*a**2+152*a
                                         - 15)/2625, lambda a: 8*(2*a+3)*(672*a**4+2407*a**3+2514*a**2+863*a+40)/875,
         lambda a: -48*(168*a**4+1029*a**3+2046*a**2+1527*a+320)/875, lambda a: 288*(a+1)*(a+4)*(7*a+10)/875)}


def coeff(n, a):
    return F(a) if n == 0 else mp.fsum(p(a)*mp.rf(a, i)*F(a+i) for i, p in enumerate(P[n]) if mp.rf(a, i))


def G(d, s):
    with mp.workdps(200):
        z = mp.fsum(mp.mpf(c.numerator)/c.denominator*(mp.zeta(j) if j else 1) for j, c in value(d, s).items())
        p = mp.mpf(d)/2
        a = s-p
        return 4**p*mp.gamma(1+p)*mp.gamma(s)/mp.gamma(a)*(mp.mpf(d)**2/12)**a*z


if __name__ == "__main__":
    for off in (1, 2, 3, 4):                                      # a = off/2
        a = mp.mpf(off)/2
        ds = list(range(9, 46, 4)) if off % 2 else list(range(8, 45, 4))
        n = len(ds)
        with mp.workdps(100):
            x = mp.lu_solve(mp.matrix(n, n)+mp.matrix([[mp.mpf(d)**-j for j in range(n)] for d in ds]),
                            mp.matrix([G(d, (d+off)//2) for d in ds]))
        print("a =", mp.nstr(a, 2))
        for k, tol in enumerate((1e-8, 1e-6, 1e-4, 1e-2)):
            f = coeff(k, a)
            assert abs(x[k]-f) < tol*max(1, abs(f)), (a, k, x[k], f)
            print(f"  order {k}: formula {mp.nstr(f, 12)}, fitted to exact values {mp.nstr(x[k], 12)}")
    print("small dimensions: exact, then partial sums of order 0 to 3")
    for d in (2, 3, 4, 5, 10, 11):
        s = d//2+1
        a = s-mp.mpf(d)/2
        t = [coeff(k, a)*mp.mpf(d)**-k for k in range(4)]
        print(f"  d={d} a={mp.nstr(a, 2)}:", mp.nstr(G(d, s), 8), "|", *[mp.nstr(sum(t[:k+1]), 8) for k in range(4)])
    # finite part at the pole: derivative at a = 0, against the disc, where it is 2 gamma - 2 - 2 log 2 - log 3
    h = mp.mpf(10)**-10
    logU = mp.mpf("-2.951146091607813")
    d1 = [logU]+[mp.fsum((p(h)*mp.rf(h, i)*(F(i) if i else 1))/h for i, p in enumerate(P[k])) for k in (1, 2, 3)]
    exact = 2*mp.euler-2-2*mp.log(2)-mp.log(3)
    print("finite part, disc: exact", mp.nstr(exact, 8), "| partial sums",
          *[mp.nstr(sum(d1[j]/2**j for j in range(k+1)), 8) for k in range(4)])
    assert abs(sum(d1[j]/mp.mpf(2)**j for j in range(4))-exact) < .01
    print("PASS")

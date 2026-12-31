"""Numerical diagnostic for the order collision. No interval continuation claimed."""

from math import comb

import mpmath as mp
from check_zeta_inverse import pole, table

mp.mp.dps = 42


def F(v, w):
    return mp.hyper([], [v + 1], -w) * mp.rgamma(v + 1)


def geometry():
    a, b = mp.findroot(
        lambda v, t: (F(v, t), mp.diff(lambda x: F(x, t), v)),
        (-2.7 - 0.05j, -0.58 + 0.81j),
    )
    u = mp.findroot(lambda x: F(x - 1, b), -0.18 + 0.91j)
    Xp = -mp.diff(lambda x: F(x - 1, b), u) / mp.diff(lambda t: F(u - 1, t), b)
    lam = mp.sqrt(
        2 * u * Xp * mp.diff(lambda t: F(a, t), b) / mp.diff(lambda x: F(x, b), a, 2)
    )
    v = [-k + 1e-8j for k in (1, 2, 3)]
    for t in [mp.mpf(i) / 100 for i in range(1, 100)] + [
        1 - mp.mpf(10) ** (-j) for j in range(3, 10)
    ]:
        v = [
            mp.findroot(lambda x, t=t: F(x, t * b), r, solver="newton", maxsteps=25)
            for r in v
        ]
    assert abs(v[0] + 1 - u) < 1e-7 and max(abs(r - a) for r in v[1:]) < 1e-4
    est = (v[1] - a) / mp.sqrt(1 - (v[0] + 1) / u)
    if abs(est - lam) > abs(est + lam):
        lam = -lam
    assert abs(lam - est) < 1e-4
    print("a,b,u,lambda", *[mp.nstr(x, 16) for x in (a, b, u, lam)])
    print("radius, angle/pi", mp.nstr(abs(u), 15), mp.nstr(mp.arg(u) / mp.pi, 15))
    return a, u, lam


def diagnostic(N):
    a, u, lam = geometry()
    roots = [pole(k, N) for k in range(1, N // 2 + 1)]
    for d in [2, 3, 4]:
        s = 2 if d < 4 else 3
        h = d - 2
        B = table(d, N, roots)
        p = {n: mp.mpf(int(B[n][s].p)) / int(B[n][s].q) for n in B}

        def amp(K, p=p, h=h, s=s):
            jump = sum(
                p[n] * ((a + 2) ** (n - 1) - (a + 3) ** (n - 1))
                for n in range(s, K + 1)
            )
            return lam / 2 * (-a) ** h * jump

        A = amp(40)
        print(d, "amplitude", mp.nstr(A, 10), "change", mp.nstr(abs(A - amp(60)), 5))
        for end in [60, 80, 100, 120]:
            if end > N:
                break
            err = []
            for n in range(end - 11, end + 1):
                val = sum((-1) ** i * comb(h, i) * p[n - i] for i in range(h + 1))
                coef = mp.mpf(comb(2 * n, n)) / 4**n
                pred = 2 * mp.re(A * u ** (-n)) * coef
                err.append(abs(val - pred) / (2 * abs(A) * abs(u) ** (-n) * coef))
            print(end, mp.nstr(max(err), 6), flush=True)


if __name__ == "__main__":
    diagnostic(100)

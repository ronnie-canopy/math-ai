"""Singularities of the lowest inverse column at z = 1 and z = -1.

See notes/zeta-column-poles.md. Numerical (midpoint arithmetic), not a certificate.
Requires python-flint and mpmath. About 30 s.
"""

import mpmath as mp
from check_zeta_inverse import pole as exact_pole
from check_zeta_inverse import table
from flint import arb, ctx
from flint import arb_series as S

N = 150
FIRST = {2: 2, 3: 2, 4: 3}
MULT = {2: lambda v: 2 + 0 * v, 3: lambda v: 2 * v, 4: lambda v: v * v}


def pole(k):
    """Root series E_k(w) as in check_zeta_inverse.pole, in arb midpoints."""
    e, order = S([]), k
    while order <= N:
        ctx.cap = min(N + 1, 2 * order)
        e, w = S(e.coeffs()), S([0, 1])
        f, g = S([1]), S([])
        for i in range(ctx.cap - 1, k, -1):
            a = w / i / (e + i - k)
            g = a * (f / (e + i - k) - g)
            f = 1 - a * f
        p, dp = S([1]), S([])
        for i in range(k - 1, -1, -1):
            dp = dp * (e + i + 1 - k) + p
            p = p * (e + i + 1 - k)
            f = p - w * f / (i + 1)
            g = dp - w * g / (i + 1)
        e = S([c.mid() for c in (e - f / g).coeffs()])
        order *= 2
    ctx.cap = N + 1
    return S(e.coeffs())


def column(d, roots):
    """q_n with Q = sum q_n z^n = P/z, solving identity (1) triangularly."""
    cols = [[arb(0)] * (N + 1) for _ in range(N + 1)]
    for k, e in enumerate(roots, 1):
        col, n = S(e.derivative().coeffs()) * MULT[d](e - k), 0
        while k * n <= N:
            c = [x.mid() for x in col.coeffs()] + [arb(0)] * (N + 1)
            for i in range(N + 1):
                cols[n][i] += c[i]
            col, n = col * e, n + 1
    q = []
    for i in range(N + 1):
        rhs = arb(int(i == FIRST[d] - 1)) - sum((cols[n][i] * q[n] for n in range(i)), arb(0))
        q.append((rhs / cols[i][i]).mid())
    return [mp.mpf(x.str(60, radius=False)) for x in q]


def F(v, w):
    t, tot, j = mp.mpf(1), 0, 0
    while True:
        tot += t * mp.rgamma(v + j + 1)
        if j > 10 and abs(t) < mp.mpf(10) ** (-mp.mp.dps - 5):
            return tot
        j += 1
        t = t * (-w) / j


def Fv(v, w):
    return mp.diff(lambda x: F(x, w), v)


def rhs(d, q, z):
    """Right side of m(z-1)Q(z) = X^{s-1}X' - sum_{k>=2} e_k' m(e_k-k) Q(e_k) on the real axis."""
    def Qf(x):
        return mp.fsum(c * x**n for n, c in enumerate(q))
    w = mp.findroot(lambda x: F(z - 1, x), (mp.besseljzero(0, 1) / 2) ** 2 * z)
    Xp = Fv(z - 1, w) / F(z, w)  # X' = -F_v/F_w and F_w(v, w) = -F(v+1, w)
    tot = w ** (FIRST[d] - 1) * Xp
    for k in range(2, 12):
        g = w**k / (mp.factorial(k) * mp.factorial(k - 1))
        v = mp.findroot(lambda x: F(x, w), -k + min(g, mp.mpf("0.5")))
        assert 0 < v + k < 1
        tot -= F(v + 1, w) / Fv(v, w) * Xp * MULT[d](v) * Qf(v + k)
    return tot


def main():
    ctx.prec = 500
    mp.mp.dps = 40
    roots = [pole(k) for k in range(1, N // 2 + 2)]
    qs = {d: column(d, roots) for d in (2, 3, 4)}

    # 1. Agreement with the exact rational inverse.
    ex = [exact_pole(k, 40) for k in range(1, 21)]
    for d in (2, 3, 4):
        B = table(d, 40, ex)
        s = FIRST[d]
        assert all(abs(float(B[n][s]) - float(qs[d][n - 1])) <= 1e-25 * abs(float(B[n][s])) for n in range(s, 41))

    # 2. Collision data, refined; jump read off the Taylor series (|a+2| = .70 < r).
    a, b, u = mp.findroot(
        lambda a, b, u: [F(a, b), Fv(a, b), F(u - 1, b)],
        (mp.mpc("-2.6992282738703", "-0.0541772659825"),
         mp.mpc("-0.5810024023070", "0.8099128141052"),
         mp.mpc("-0.1777546927432", "0.9107360057592")),
    )
    assert abs(abs(u) - mp.mpf("0.92792068787062")) < 1e-13
    t = mp.mpf("1e-14")
    w = mp.findroot(lambda x: F(u * (1 - t) - 1, x), b)
    dv = 3 * mp.sqrt(t)
    v2, v3 = (mp.findroot(lambda v: F(v, w), a + sg * dv) for sg in (1, -1))
    gamma = mp.sqrt((v2 - v3) ** 2 / t) / 2
    jump_box = {2: (0.15, 0.17), 3: (-0.23, -0.17), 4: (0.23, 0.37)}
    amp = {}
    for d in (2, 3, 4):
        def Qf(x):
            return mp.fsum(c * x**n for n, c in enumerate(qs[d]))
        J = Qf(a + 2) - Qf(a + 3)
        lo, hi = jump_box[d]
        assert lo < J.imag < hi, (d, J)
        amp[d] = gamma * MULT[d](a) * J / (2 * MULT[d](u - 1))
        print(f"d={d} jump {mp.nstr(J, 8)}  A formula {mp.nstr(amp[d], 6)}")

    # 3. The poles at z = 1 and z = -1 and the three-term model.
    first_change = {2: (31, 4), 3: (67, 56), 4: (135, 128)}
    for d in (2, 3, 4):
        q, s = qs[d], FIRST[d]
        R = rhs(d, q, mp.mpf(1))
        h = mp.mpf("1e-6")
        Rp = (rhs(d, q, 1 + h) - rhs(d, q, 1 - h)) / (2 * h)

        def c(n):
            return mp.binomial(2 * n, n) / 4**n

        def pair(n):
            return 2 * (amp[d] * u**-n).real * c(n)
        if d == 2:
            def at1(n):
                return 0

            def atm1(n):
                return -R / 2 / mp.sqrt(2) * (-1) ** n * c(n)
        elif d == 3:
            def at1(n):
                return -R / 2

            def atm1(n):
                return R / 8 * (-1) ** n
        else:
            def at1(n):
                return R * (n + 1) - (R + Rp)

            def atm1(n):
                return -R / 2 ** mp.mpf(3.5) * (-1) ** n * mp.binomial(n + mp.mpf(1) / 2, n)

        def model(n):
            return pair(n) + at1(n) + atm1(n)
        # Fit the pair amplitude from the last two coefficients with the z = 1, -1 terms removed.
        n = N - 1
        M = mp.matrix([[u**-n, mp.conj(u) ** -n], [u ** -(n + 1), mp.conj(u) ** -(n + 1)]])
        y = [(q[m - 1] - at1(m) - atm1(m)) / c(m) for m in (n, n + 1)]
        fit = mp.lu_solve(M, mp.matrix(y))[0]
        assert abs(fit - amp[d]) < (0.03 if d < 4 else 0.1) * abs(amp[d]), (d, fit)

        def env(n):
            return 2 * abs(amp[d]) * abs(u) ** -n * c(n)
        err = max(abs(q[n - 1] - model(n)) / env(n) for n in range(100, N))
        lead = mp.sign(q[s - 1])
        actual = tuple(next(n for n in range(s, N) if n % 2 == p and mp.sign(q[n - 1]) != lead) for p in (1, 0))
        modeled = tuple(next(n for n in range(s + 2, N) if n % 2 == p and mp.sign(model(n)) != lead) for p in (1, 0))
        print(f"d={d} A fit(n={n}) {mp.nstr(fit, 6)} RHS(1)={mp.nstr(R, 8)} RHS'(1)={mp.nstr(Rp, 8)}  max|B-model|/envelope on [100,{N}) {mp.nstr(err, 3)}"
              f"  first sign change (odd, even): actual {actual}, model {modeled}")
        assert R > 1 and err < (0.07 if d < 4 else 0.15) and actual == first_change[d]
        if d != 3:
            assert modeled == actual
    print("PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    main()

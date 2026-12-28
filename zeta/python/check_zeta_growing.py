"""Growing Legendre differences at zeta(5). See Sections 5–7 of zeta3-legendre-modes.tex."""

from math import comb, lcm

from flint import arb, ctx, fmpz


def make(n, q):
    N = n + q
    c = []
    for j in range(N + 1):
        v, r = divmod(
            (-1) ** (j + q) * comb(n + j, n) * comb(2 * j, q) * comb(N, j), comb(N, n)
        )
        assert r == 0
        c.append(fmpz(v))
    d = fmpz(lcm(*range(1, N + 1)))
    h = [fmpz(0)]
    g = [fmpz(0)]
    for i in range(1, N + 1):
        h.append(h[-1] + (d // i) ** 5)
        g.append(g[-1] + (d // i) ** 4)
    a = 4 * sum(v * v for v in c)
    b = -4 * sum(v * v * h[i] for i, v in enumerate(c))
    for j in range(N + 1):
        b += 2 * c[j] * sum(c[i] * (g[j] - g[i]) * (d // (j - i)) for i in range(j))
    scale = d**5
    common = (a * scale).gcd(b)
    ctx.prec = 12 * N + 120
    val = a * arb(5).zeta() + arb(b) / scale
    assert abs(val) > 0
    assert common.gcd(scale) == scale.gcd(b)
    # Denominator of the rational constant and simultaneous primitive scaling
    denom = scale // scale.gcd(b)
    form = val * scale / common
    ratio = val * (n * comb(N + 1, n)) ** 2
    assert (a * scale // common).gcd(b // common) == 1
    return (
        ratio,
        abs(val).log() / N,
        arb(denom).log() / N,
        arb(common).log() / N,
        abs(form).log() / N,
    )


def critical():
    # U=4X(1-X), E U^k = a, E[-U^k log U]=a*d
    ctx.prec = 128
    a = arb(1)
    d = 2 - arb(4).log()
    C = arb(0)
    M = 10000
    for k in range(M):
        C += 2 * a * a * d
        a *= (k + 1) / arb(k + 1.5)
        d -= arb(".5") / (k + 1) / (k + 1.5)
    # a <= sqrt(pi)/(2 sqrt(k)), d <= 1/k
    C += arb(0).union(arb.pi() / (2 * (M - 1)))
    assert arb("1.818") < C < arb("1.819")
    print("critical mean", C)
    lam = 2 + 2 * arb(2).sqrt()
    for tau in ["-1.43", "-1.42"]:
        limit = C - arb.pi() ** 3 / 12 * (
            1 + (arb(tau) / (lam * (1 + lam)).sqrt()).erf()
        )
        assert limit > 0 if tau == "-1.43" else limit < 0
        print(tau, limit)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    critical()
    print("n q normalized integral, log rates (raw, denominator, gcd, primitive)")
    for n in [8, 16, 32, 64, 128, 256]:
        for q in (n // 2, n, 2 * n):
            values = make(n, q)
            assert values[0] > 0 and values[-1] > 2
            print(n, q, *[x.str(7) for x in values])
    for n in [40, 80, 120]:
        center = round((2 + 2 * 2**0.5) * n)
        step = round(5 * n**0.5)
        for q in (center - step, center, center + step):
            values = make(n, q)
            assert values[0] > 0 if q < center else values[0] < 0
            print(n, q, values[0].str(7))

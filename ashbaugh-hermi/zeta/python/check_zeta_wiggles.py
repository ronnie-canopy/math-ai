"""Interval tests for odd affine formulas in dimensions two and three."""

from check_zeta_exclusion import traces
from check_zeta_inverse import pole, table
from flint import arb, ctx


def moments(d, N):
    t = traces(d)
    # Sum nine angular sectors. Bound the omitted tail by angular energy.
    h = {s: arb(0) for s in range(11, N + 1)}
    for l in range(9):
        nu = arb(l) + (d - 2) / 2
        r = [arb(0), 1 / (4 * (nu + 1))]
        for s in range(2, N + 1):
            r.append(sum(r[i] * r[s - i] for i in range(1, s)) / (nu + s))
            if s > 10:
                h[s] += (2 * l + 1 if d == 3 else 2 if l else 1) * r[s]
    for s, value in h.items():
        t[s] = value + arb(0).union(t[10] / arb(81) ** (s - 10))
    return t


def test(d, N, roots):
    T = moments(d, N)
    B = table(d, N, roots)
    for n in range(3, N + 1, 2):
        a = {s: (1 if d == 2 else -1) * 4**s * v * T[s] for s, v in B[n].items()}
        assert all(v < 0 or v >= 0 for v in a.values())
        if d == 2 and n >= 31 and n not in (113, 117):
            mu = 1 / arb("5.7832")
            for l2 in (True, False):
                gain = arb(0)
                for s, v in a.items():
                    if v < 0:
                        gain += (
                            s * v * (1 - arb(7) / 384 / T[2] if l2 and s == 2 else 1)
                        )
                    else:
                        bound = mu**s * arb(".63" if l2 else ".72") - s / (
                            24 * arb("11.56") ** (s - 2)
                        )
                        if bound > 0:
                            gain += s * v / T[s] * bound
                print("local", n, l2, gain.str(6), flush=True)
                assert gain > 0

        D = sum(s * v for s, v in a.items())
        dust = sum(a.values())
        suff = arb(0)
        safe = True
        for s in range(n, 1, -1):
            suff += a[s]
            safe &= bool(suff > 0)

        def split(k, a=a):
            return sum(v * (1 - arb(k) ** (1 - 2 * arb(s) / d)) for s, v in a.items())

        win = next((k for k in range(2, 7) if split(k) < 0), 0)
        print(d, n, safe, win, dust.str(4), D.str(4), flush=True)
        planar = {
            63: 5,
            67: 3,
            **dict.fromkeys([77, 81, 85, 91, 95, 99, 103, 109, 113, 117, 121, 123], 2),
        }
        space = dict.fromkeys(
            [
                67,
                71,
                81,
                85,
                89,
                95,
                99,
                103,
                107,
                113,
                117,
                121,
                125,
                127,
                131,
                135,
                139,
            ],
            2,
        )
        negative = (n in (113, 117)) if d == 2 else (n in space)
        assert D < 0 if negative else D > 0
        if d == 2 and n < 31:
            assert all(v > 0 for v in a.values())
        assert win == (planar if d == 2 else space).get(n, 0)
        assert safe or (win and dust < 0 and all(split(k) > 0 for k in range(2, win)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ctx.prec = 192
    assert arb("5.78").sqrt().bessel_j(0) > 0
    assert arb("5.7832").sqrt().bessel_j(0) < 0
    roots = [pole(k, 139) for k in range(1, 70)]
    test(2, 125, roots)
    test(3, 139, roots)

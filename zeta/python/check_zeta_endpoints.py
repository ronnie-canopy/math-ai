"""Real endpoint certificate, accompanying Section 16."""

from check_zeta_collision import jet
from check_zeta_inverse import pole, table
from flint import acb, arb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 180
ctx.cap = 3


def bracket(f, a, b, steps):
    x = f(a)
    assert x * f(b) < 0
    for _ in range(steps):
        m = (a + b) / 2
        h = x * f(m)
        if h < 0:
            b = m
        elif h > 0:
            a = m
        else:
            break
    assert b - a < arb("1e-12")
    return a.union(b)


def endpoint(z, top):
    w = bracket(
        lambda t: (2 * t.sqrt()).bessel_j(z - 1),
        arb(1) if top else arb(".125"),
        arb("1.5") if top else arb(".5"),
        90 if top else 54,
    )
    assert w < (arb("1.45") if top else arb(".41"))

    def slope(v):
        _, p, _, q, _ = jet(acb(v), acb(w))
        return (-q / p).real

    roots = []
    for k in range(2, 6 if top else 4):
        e = bracket(
            lambda h, k=k: (2 * w.sqrt()).bessel_j(h - k),
            arb(0),
            arb(1),
            68 if top else 43,
        )
        roots.append((k, e, slope(e - k)))
    print(z, w, roots)
    return w, slope(z - 1), roots


top = endpoint(arb(1), True)
sub = endpoint(top[2][0][1], False)
N = 60
roots = [pole(k, N) for k in range(1, N // 2 + 1)]
for d in (2, 3, 4):
    B = table(d, N, roots)
    s = 2 if d < 4 else 3

    def m(v, d=d):
        return (2, 2 * v, v * v)[d - 2]

    def evaluate(data, second=None, B=B, m=m, s=s):
        w, slope, items = data
        result = w ** (s - 1)
        for k, e, v in items:
            if k == 2 and second is not None:
                y = second
            else:
                assert abs(e) < arb(".09")
                y = sum(B[n][s] * e ** (n - 1) for n in range(s, N + 1)) + arb(
                    0, (10 * abs(e)) ** N / (1 - 10 * abs(e))
                )
            result -= v * m(e - k) * y
        result += arb(0, arb(".002" if second is not None else ".003"))
        return result / slope

    R = evaluate(top, evaluate(sub) / m(top[2][0][1] - 1))
    print(d, R)
    assert R > 1
    lo, hi = {2: ("2.36", "2.38"), 3: ("1.88", "1.92"), 4: ("3.07", "3.13")}[d]
    assert arb(lo) < R < arb(hi)

"""Exact checks for the sharp box shift. Only the Python standard library."""

from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Run without -O")
D = 10**13


def atan(n):
    s = sum(Q((-1) ** i, (2 * i + 1) * n ** (2 * i + 1)) for i in range(12))
    return s, s + Q(1, 25 * n**25)


a, b = atan(5)
c, e = atan(239)
PI = Q("3.14159265358979")
assert PI < 16 * a - 4 * e < 16 * b - 4 * c < PI + Q(1, 10**14)
HI = PI + Q(1, 10**14)


def gamma2(d, pi):
    # Gamma(1+d/2)^2
    if d % 2 == 0:
        return Q(factorial(d // 2) ** 2)
    n = (d + 1) // 2
    return pi * Q(factorial(2 * n), 4**n * factorial(n)) ** 2


@lru_cache(None)
def bpower(d, upper):
    return (4 / (d * (PI if upper else HI))) ** d * gamma2(d, HI if upper else PI)


@lru_cache(None)
def complement(d, k, upper):
    target = bpower(d, upper)
    l, r = 0, D
    while r - l > 1:
        m = (l + r) // 2
        z = Q(m, D)
        val = z ** (d - 1) * (1 - (1 - z) / (k * k) if k else 1)
        if val < target:
            l = m
        else:
            r = m
    return Q(r if upper else l, D)


def root(t):
    return isqrt(t.numerator * D**2 // t.denominator)


H = [
    Q(n, 10**10)
    for n in [
        0,
        0,
        4100000000,
        3000000000,
        2650000000,
        2550000000,
        2550000000,
        2550000000,
        2550000000,
        2550000000,
        2550000000,
        2550000000,
        2550000000,
        2538013007,
        2529441516,
        2522187698,
        2515791564,
        2510061532,
        2504884412,
        2500180237,
        2495887201,
        2491955246,
        2488342742,
        2485014496,
        2481940416,
        2479094560,
        2476454408,
        2474000303,
        2471715003,
        2469583319,
        2467591824,
        2465728610,
        2463983095,
        2462345870,
        2460808585,
        2459363896,
        2458005582,
        2456730289,
        2455530017,
        2454395141,
        2453317535,
        2452290316,
        2451307632,
        2450364489,
        2449456614,
        2448586803,
        2447752714,
        2446950997,
        2446178715,
        2445433287,
        2444712440,
        2444014164,
        2443336678,
        2442678399,
        2442037919,
        2441413978,
        2440805449,
        2440211320,
        2439630682,
        2439062714,
        2438506673,
        2437961888,
        2437427747,
        2436903695,
        2436389225,
        2435883873,
        2435387214,
        2434898858,
        2434418446,
        2433945647,
        2433480155,
        2433021686,
        2432569978,
        2432124785,
        2431685881,
        2431253052,
        2430826100,
        2430404838,
        2429989092,
        2429578698,
        2429173500,
        2428773353,
        2428378119,
        2427987668,
        2427601875,
        2427220624,
        2426843803,
        2426471305,
        2426103029,
        2425738879,
        2425378762,
        2425022590,
        2424670278,
        2424321745,
        2423976913,
        2423635707,
        2423298055,
        2422963888,
        2422633139,
        2422305743,
        2421981638,
        2421660764,
        2421343062,
        2421028476,
        2420716951,
        2420408435,
        2420102876,
        2419800224,
        2419500431,
        2419203450,
        2418909236,
        2418617743,
        2418328929,
        2418042751,
        2417759169,
        2417478142,
        2417199632,
        2416923600,
        2416650009,
        2416378823,
        2416110007,
        2415843526,
        2415579347,
        2415317436,
        2415057761,
        2414800291,
        2414544995,
        2414291842,
        2414040803,
        2413791849,
        2413544951,
        2413300082,
        2413057215,
        2412816323,
        2412577380,
        2412340360,
        2412105238,
        2411871989,
        2411640589,
        2411411015,
        2411183243,
        2410957250,
        2410733014,
        2410510513,
        2410289726,
        2410070631,
        2409853207,
        2409637433,
        2409423290,
        2409210758,
        2408999817,
        2408790448,
        2408582633,
        2408376353,
        2408173144,
        2407980521,
        2407789098,
        2407598867,
        2407409819,
        2407221944,
        2407035234,
        2406849679,
        2406665270,
        2406481999,
        2406299857,
        2406118834,
        2405938922,
        2405760112,
        2405582395,
        2405405763,
        2405230206,
        2405055716,
        2404882285,
        2404709903,
        2404538562,
        2404368254,
        2404198970,
        2404030703,
        2403863442,
        2403697181,
        2403531912,
        2403367625,
        2403204313,
        2403041967,
        2402880581,
        2402720146,
        2402560653,
        2402402096,
        2402244467,
        2402087757,
        2401931960,
        2401777067,
        2401623072,
        2401469967,
        2401317744,
        2401166396,
        2401015916,
        2400866298,
        2400717533,
        2400569614,
        2400422536,
        2400276290,
        2400130870,
        2399986270,
        2399842482,
        2399699500,
        2399557317,
        2399415926,
        2399275322,
        2399135498,
        2398996447,
        2398858164,
        2398720641,
    ]
]


# H is just a list of proposed rational coefficients. No trust in its generation is required.
def check(d):
    m = d - 1
    g = H[d]
    assert g ** (d - 1) < bpower(d, False)
    h = H[m]
    b = complement(m, 1, True)
    assert g <= h <= b and 1 - g + (b - g) * m < 2
    assert complement(d, 0, True) < complement(m, 0, False)
    if m > 2:
        assert h < complement(m, 0, False)
    else:
        assert (Q(3, 2) + Q(37, 100)) ** 2 * bpower(2, False) > Q(37, 100) * (
            Q(3, 2) + h
        ) ** 2 and complement(3, 0, True) < Q(37, 100)
    if d < 31:
        return verify(d, 3, m, 1)
    assert (g + Q(3, d)) ** d > bpower(d, True) * (d + 1) ** 2
    b2 = complement(m, 2, True)
    low = complement(m, 1, False)
    X = Q(17, 20) * m
    assert ((2 + b2 * X) / (2 + low * X)) ** m < Q(19, 20) ** 2
    assert (b * m / (b * m + Q(1, 10))) ** m < Q(19, 20) ** 2
    return verify(d, 3, X, 1) + verify(d, 5, m, 1) + verify(d, 3, m, Q(19, 20))


def verify(d, z0, limit, scale):
    """Bound the slice sum for z>=z0, X<=limit. scale multiplies only layer two."""
    m = d - 1
    g, h, b = H[d], H[m], complement(m, 1, True)
    S = 1024 * m // 2
    L2 = PI * gamma2(m, PI) / (4 * gamma2(d, HI))

    @lru_cache(None)
    def upper(w):
        X = min(limit, (1 / w - z0 - g) / g)
        A = 1 + w * (1 - g + (b - g) * X)
        total = 0
        for i in range(1, isqrt(A // w) + 1):
            f = 1 + w * (1 - i * i - g + ((h if i == 1 else b) - g) * X)
            if f > 0:
                total += (scale if i == 2 else 1) * (root(f**m) + 1)
        return total

    start = Q(1, S)
    mid = 1 / (z0 + (limit + 1) * g)
    end = 1 / (z0 + g)
    assert start < mid < end
    todo = [(start, mid, 0), (mid, end, 0)]
    cells = 0
    while todo:
        l, r, depth = todo.pop()
        u = (l + r) / 2
        # Compare convex sum with the tangent to L/sqrt(w).
        if all(Q(upper(w), D) < Q(root(L2 / u), D) * (3 - w / u) / 2 for w in (l, r)):
            cells += 1
        else:
            if depth > 40:
                raise ArithmeticError((d, float(u), float(upper(u) / root(L2 / u))))
            todo.extend([(l, u, depth + 1), (u, r, depth + 1)])
    return cells


def high_dimensions():
    # Rational bounds on exp(20/51) and exp(1).
    def exp_upper(x):
        return sum(x**j / factorial(j) for j in range(10)) + 2 * x**10 / factorial(10)

    assert Q(31, 51) * exp_upper(Q(20, 51)) < Q(19, 20) ** 2
    assert exp_upper(Q(1)) < Q("2.719")
    assert 3 * HI * Q("2.719") / 4 < Q(13, 2) and Q("2.719") ** 13 < 701**2
    assert Q(1, 1) + Q(2, 5) + Q(2, 5) ** 2 / 2 > Q(10, 7)
    for d in range(213, 700):
        k = d + 1
        # A float proposes a separating rational. Both signs are exact.
        from math import exp, lgamma, pi

        approx = (4 / pi * exp(2 * lgamma(1 + d / 2) / d) / d) ** (d / (d - 1))
        u = Q(round(D * approx * (1 + 1 / ((d - 1) * (k * k - 1)))), D)
        assert u ** (d - 1) * (1 - (1 - u) / (k * k)) > bpower(d, True)
        assert (Q(3, d) + u) ** d < bpower(d, False) * k * k, d


if __name__ == "__main__":
    high_dimensions()
    print("Cube check passed", flush=True)
    total = 0
    for d in range(3, 213):
        n = check(d)
        total += n
        if d % 10 == 0 or d == 212:
            print(d, n, total, flush=True)
    print("PASS")

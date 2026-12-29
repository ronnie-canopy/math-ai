"""Check three large transition powers from the spectral sum and phase bounds.

Codex, 29 December 2026. Requires python-flint. The hand proof in
notes/codex-count-constant.md and the ordering result are separate.
"""
from flint import arb, ctx


def difference(j, m, v, h):
    """Bounds for (2m/j) Delta_m at y = v j/(2m), from (5.1)."""
    b = m / j
    y = v / (2*b)
    H = h / (j*j)
    if not (1000 <= j <= 100000 and b > 1000 and b >= j and H < arb('.01')
            and arb('1e-9') < y < 1 and arb('.125') < v < 2):
        raise ValueError("Sample outside the proved range")

    def moment(k):
        a = (arb(k)-arb('.5'))/m
        return H**k * y**a * (1-a).gamma()

    total = moment(0)
    c, rem = arb(1), arb(1)
    for k in range(1, 13):
        c = c * abs(2*k-3) / (2*k)
        total -= c * moment(k)
        rem -= c
    # The omitted spectral terms and the upper series error together
    # cost less than 1e-80 in the unscaled difference.
    gap = j*(total-1) - (-y).expm1()
    err = arb("1e-80")
    return 2*b*(gap - j*rem*moment(13) - err), 2*b*(gap + err)


def predict(j, h):
    """Enclose the asymptotic expression only, without its remainder."""
    gamma = arb.const_euler()
    a = arb(10)
    for _ in range(48):
        a = (2*j*a/h).log()+1-gamma
    # Check the endpoints of a bracket for the unique root above 1.
    left, right = a-arb('1e-36'), a+arb('1e-36')

    def residual(x):
        return x - (2*j*x/h).log() - 1 + gamma

    if not (left > 1 and residual(left) < 0 < residual(right)):
        raise ArithmeticError("leading equation")
    a = left.union(right)
    main = j*j*a/h
    corrected = main - j/(4*(a-1)) + (a-1)/2 + (arb.pi()**2/6-1)/(4*(a-1))
    return main, corrected


def contact(j, lo, hi, center, h):
    left, right, v = map(arb, (lo, hi, center))
    step = arb("1e-10")
    low, high = difference(j, left, v, h)
    outer = [difference(j, left, u, h) for u in (v-step, v+step)]
    witness = difference(j, right, v, h)[1]
    if not (left < right and witness < 0 and
            all(bottom > high and 2*low > top for bottom, top in outer)):
        raise ArithmeticError((j, low, high, outer, witness))
    main, corrected = predict(j, h)
    print(f"j={j}   {lo} < m_j < {hi}")
    print("  leading", main.str(22), "corrected", corrected.str(22),
          "difference", (left.union(right)-corrected).str(8))


if __name__ == "__main__":
    ctx.prec = 224
    shift = arb(1).exp()/(6*arb.pi())
    print("constant", (2/shift).log()+2-2*arb.const_euler())
    contact(1000, "86573289.022777", "86573289.022778", "1.00000591393893", shift)
    contact(10000, "10379858207.878102", "10379858207.878103", "1.00000048309642", shift)
    contact(100000, "1208184371330.818116", "1208184371330.818117", "1.00000004139842", shift)
    print("PASS")

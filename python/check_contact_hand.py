"""Repeat the elementary table in notes/codex-contact-hand.md with Arb.

No input from the high-precision contact enclosures. The inequalities
between the table entries and the band minima are proved in the note.
"""
from flint import arb, ctx

ROWS = (
    # j, left, right, time, rounded log moment, lower and upper cutoffs in millionths
    (1, "33", "34", ".0175", "3.468339", 500, -1000),
    (2, "152.8", "153", ".0068", "4.413617", 19, -1),
    (3, "372", "373", ".0041", "4.919553", 22, -26),
    (4, "698", "699", ".00289", "5.269283", 13, -6),
    (5, "1136", "1136.4", ".002217", "5.534385", 2, -1),
)


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def evaluate(j, m, y, q, h):
    r = 1 / (2*m)
    if j > 1:
        require(m/j > 75 and j/(16*m) < y < j/m, (j, "band"))
    u = (q/m).exp()
    s = (u-h/(j*j)).sqrt()
    c = j*r*u/s
    f = j*(s-1) + 1 - (-y).exp()
    return 10**6*f, (-y).exp()-c/y, 10**6*(f+arb(".84")*r*c)


def check_roots(j, lo, hi, tol, left, right, h):
    def residual(m):
        return h*m/(j*j) - (2*m/j).log() - 1 + arb.const_euler()

    require(j*j/h < lo < hi and residual(lo) < 0 < residual(hi), (j, "root"))
    # Both enclosing brackets are strict, even with a shared endpoint at 1136.
    require((1-tol)*right < lo and hi <= left, (j, "relative error"))


def main():
    ctx.prec = 128
    h = arb(1).exp() / (6*arb.pi())
    rounded_h = arb(".14420933", "1e-8")
    require(abs(h-arb(".14420933")) < arb("1e-8"), "shift")
    require(arb(".145").log()/2 < arb(".145")-1, "log tangent")
    require(arb.pi()**2/(12-arb.pi()**2/66**2) < arb(".84"), "moment")
    for j, a, b, time, center, low, high in ROWS:
        left, right, y = map(arb, (a, b, time))
        require(abs(-y.log()-arb.const_euler()-arb(center)) < arb("1e-6"), (j, "log"))
        q = arb(center, "1e-6")
        f, slope, _ = evaluate(j, left, y, q, rounded_h)
        _, _, upper = evaluate(j, right, y, q, rounded_h)
        require(f > low and upper < high, (j, f, upper))
        require(abs(slope) < arb(".005" if j == 1 else ".003"), (j, slope))
        if j == 2:
            check_roots(j, arb("150.86"), arb(152), arb(".014"), left, right, h)
        if j == 5:
            check_roots(j, arb(1133), arb(1136), arb(".003"), left, right, h)
        print(j, f.str(6), slope.str(6), upper.str(6))
    print("PASS")


if __name__ == "__main__":
    main()

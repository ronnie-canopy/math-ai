"""Claude. A lower threshold for the analytic part of the sharp Berezin shift.

Checks notes/three-goals-review.md, Goal 1. For d >= d0 the proof in Section 4 of
berezin-volume-shift.tex is evaluated at finitely many points, in ball arithmetic.
u = kappa d t, U = u / sqrt(d). Usage: python audit_berezin_threshold.py [d0]
"""
import sys

from flint import arb, ctx

ctx.prec = 120
D0 = int(sys.argv[1]) if len(sys.argv) > 1 else 120
A = arb("2.338107410459767")          # lower bound for the first Airy zero
AUP = arb("2.338107410459768")
pi = arb.pi()
third = arb(1) / 3


def eps1(d):                          # 1 + epsilon in R^2 <= (1+eps) d/(2 kappa)
    return ((pi * d).log() / d + arb(1) / (3 * d * d)).exp()


# Step 1. One endpoint u1: 12(1+eps)(1+u/(6n)) sinh^2(u/12) <= u, and sinh^2(v)/v increases.
def step1(d, u):
    return u - 12 * eps1(d) * (1 + u / (6 * (arb(d) / 2 + 1))) * (u / 12).sinh() ** 2


def right(d, b):                      # needed gain, with 1/(12m) at dimension d
    m = arb(d) / 2 + 2
    c = 1 - arb(2).log() + (2 * pi).log() / 2 + arb(1) / 2 - arb("1.5").log() + 1 / (12 * m)
    return c + ((b + (b * b + 4).sqrt()) / 2).log()


def first(d, u):
    f = ((1 - arb(1) / d) ** 2 / eps1(d)) ** third
    return f * A * (2 * u) ** third - arb("1.3").log() - (8 * pi * u).log() / 2


def losses(d, u):
    N = arb(d - 1) / 2
    s = 2 * AUP / 3 * (2 * u) ** third
    lam = [(u / 6) ** 2 / (2 * N), s * s / (2 * (N - s)) + s / (N - s)]
    return u * (arb("9.01") + (pi * d).log()) / (6 * d) + max(lam, key=lambda v: float(v)) + arb("1.2") * u.sqrt() / d


if __name__ == "__main__":
    d, root = D0, arb(D0).sqrt()
    # inputs that used d >= 1000
    for k in list(range(d, 3000)) + [10**4, 10**6]:
        q = arb((k - 2) * (k - 3) * (k - 4)) / (arb(k - 1) * k * k) / eps1(k)
        assert k * (1 - q) <= arb("9.01") + (pi * k).log(), k
    y = arb(3) / 2 + arb(3) / d
    c3 = arb("0.05") - arb("0.0225") - (1 + arb("0.3") * y) ** 2 / 180
    u1 = next(arb(k) / 4 for k in range(60, 8, -1) if step1(d, arb(k) / 4) > 0)
    w = ((1 - arb(1) / d) ** 2 / eps1(d) * 2 * u1) ** third
    assert w >= arb("1.9")
    print("d0 =", d, " Step 1 holds up to u =", float(u1), " w there", round(float(w), 3))
    # Step 3 start
    U3 = next(arb(k) / 4 for k in range(20, 80) if c3 * (arb(k) / 4) ** 2 > right(d, arb(2).sqrt() * k / 24))
    print("Step 3 from U =", float(U3), " coefficient", round(float(c3), 5))
    # Step 4: greedy ranges, all evaluated at d0. The first left end is the constant u1.
    left, table = u1, []
    while float(left) < float(U3 * root):
        best = None
        for k in range(1, 400):
            r = min(float(left) + k * float(root) / 20, float(U3 * root))
            U = arb(round(r / float(root) * 20)) / 20
            u = U * root
            need, loss, have = right(d, arb(2).sqrt() * U / 6), losses(d, u), first(d, left)
            g = arb(d - 1) / 2 - arb(1) / 2 - 2 * AUP / 3 * (2 * u) ** third
            if u > left and have > need + loss and g > 4:
                best = (U, have, loss, need)
            elif u > left:
                break
        if best is None:
            print("Step 4 stops at u =", float(left))
            sys.exit("NOT PROVED at this d0")
        table.append((float(left / root),) + tuple(round(float(v), 3) for v in best))
        left = best[0] * root
    for row in table:
        print("U from %.3f to %.2f: first part %.3f, losses %.3f, needed %.3f" % row)
    print("PASS")

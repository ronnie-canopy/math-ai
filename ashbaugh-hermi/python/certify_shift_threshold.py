"""The second shell of the ball against the k = 1 constant. Prepared for Lotfi Hermi · Claude.

For the unit ball in dimension d put e_k = mean of the first k Dirichlet eigenvalues
minus p/(p+1) P_k, p = d/2. Decides the sign of e_{d+1} - e_1 in ball arithmetic for
2 <= d <= 150 and checks the inequality used by hand for d >= 150. It says nothing
about other k or other domains.
"""
from flint import arb, ctx, fmpq

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 160


def half(n):
    return arb(fmpq(n, 2))


pi = arb.pi()


def first_zeros(nu2, top):
    """Squares of the zeros of J_nu below top, nu = nu2/2 >= 0, as balls.

    Zeros of J_nu are more than 3 apart for nu >= 0 and the first exceeds nu
    (and 2), so unit steps from there see every sign change."""
    nu, out, s = half(nu2), [], 1
    x = fmpq(max(nu2, 4), 2)
    assert arb(x).bessel_j(nu) > 0
    while x < top:
        y = x+1
        v = s*arb(y).bessel_j(nu)
        if v < 0:
            a, b = x, y
            for _ in range(60):
                c = (a+b)/2
                w = s*arb(c).bessel_j(nu)
                assert w > 0 or w < 0
                a, b = (c, b) if w > 0 else (a, c)
            z = arb(a).union(arb(b))
            out.append(z*z)
            s = -s
        else:
            assert v > 0
        x = y
    return out


def weyl1(d):                       # p/(p+1) P_1 = 4 p/(p+1) Gamma(p+1)^(2/p)
    p = half(d)
    return 4*p/(p+1)*((p+1).lgamma()*2/p).exp()


def difference(d):
    p = half(d)
    top = fmpq(d, 2)+2*int(d**(1/3)+1)+6
    l1, l2 = first_zeros(d-2, top)[0], first_zeros(d, top)[0]
    return d*(l2-l1)/(d+1)-weyl1(d)*(arb(d+1)**(1/p)-1)


signs = {}
for d in range(2, 151):
    v = difference(d)
    assert v > 0 or v < 0
    signs[d] = float(v)
last = max(d for d in signs if signs[d] > 0)
assert all((signs[d] > 0) == (d <= last) for d in signs)
print("e_{d+1} > e_1 for 2 <= d <= %d, e_{d+1} < e_1 for %d <= d <= 150" % (last, last+1))
print("differences:", {d: round(signs[d], 4) for d in (last-1, last, last+1, last+2, 100, 150)})

# d >= 150: (2/e^2) p/(p+1) log(2p+1) > 10(p+10)/(9p) >= (j/p)^2; monotone in p
p = arb(75)
left = 2*(-arb(2)).exp()*p/(p+1)*(2*p+1).log()
right = 10*(p+10)/(9*p)
assert left > right
print("by hand from d = 150: %.4f > %.4f" % (float(left), float(right)))
print("PASS")

"""Codex. Six-row Berezin proof, notes/analytic-middle.md. No dimension scan."""
from flint import arb as A
from flint import ctx

if not __debug__:
    raise RuntimeError("Assertions required")
ctx.prec = 150
pi, kappa, c, B = A.pi(), A.pi()*A(1).exp(), A("1.855"), A("1.424")


def radius(d):
    return ((pi*d).log()/d+1/(3*d*d)).exp()/(2*kappa)


def support(d, S, h):
    R = radius(d)
    x = d*(A(".5")+h)-1
    y = x+c*x.root(3)
    slope = 2*y*(1+c/(3*x.root(3)**2))/(d*R)
    return y*y/(d*d*R)-S*h-R*(slope-S)**2/4


assert c*A(2).root(3) < A("2.338")
assert 2*kappa*radius(A(11)) < A("1.39")
assert 4*c/9*A(11).root(3)/A("1.55").root(3)**2*A(".75") > 1
assert (3*c/4)**3/27 < A(".25")
L = A("1.55")-A(1)/11
assert (2*L+8*c/3*L.root(3)/A(44).root(3)**2)/radius(A(11)) > 40
assert pi*(2*(A("5.37")/radius(A(11))).sqrt()+pi/(44*radius(A(11)))) > 53
for a, b, minimum, z in [(11, 18, "5.7", "6"), (19, 44, "5.37", "5.5")]:
    for d in (A(a), A(b)):
        v = d/2-1
        assert (v+c*v.root(3))**2/(d*d*radius(d)) > A(minimum)
    assert (A(b)/2+1)*A(minimum) > A(b)/2*A(z)+B
for d, z, margin in [(14, "10", ".0023"), (23, "14", ".0018"), (32, "18", ".0013"), (44, "23.5", ".0024")]:
    d, z = A(d), A(z)
    slack = 2/(1+(1+48*z*radius(d)/(d+2)).sqrt())+(1-B/z)**(d/2+1)-1
    print("exterior", int(float(d)), float(slack))
    assert slack > A(margin)
rows = [
"11 18 6 10 .070 26 5.29 .17",
"19 44 5.5 10 .072 26 4.75 .19",
"15 23 10 14 .042 32 3.52 .37",
"24 44 10 14 .042 32 3.05 .37",
"24 44 14 18 .030 36 1.31 .50",
"33 44 18 23.5 .023 40 -.93 .62"]
limits = [
"5.393 5.294 .122 .166 .074 .041",
"5.269 4.765 .075 .119 .130 .101",
"3.741 3.538 .088 .109 .128 .118",
"3.511 3.065 .068 .088 .449 .447",
"1.787 1.321 .058 .070 .191 .197",
"-.677 -.916 .049 .059 .379 .406"]
for row, bounds in zip(rows, limits, strict=True):
    a, b, l, u, t, S, D, h = map(A, row.split())
    q = (-t*S).exp()
    H = t*D+(1-q).log()-(4*pi*t).log()/2
    C = ((1-q*q)/(1-(-53*t).exp())).log()
    r = t*u*b/(b/2+1)
    assert t*l*b/(b/2+1) < 1 < r
    I = r-1-r.log()
    W = (2*pi).log()/2-A(2).log()+1/(12*(a/2+2))+(1-1/r)*(b/2+2).sqrt()/2
    slopes = [H+(1-B/l).log()/2, H+((1-B/u).log()-I)/2]
    margins = [H*a-C-1+(a/2+1)*(1-B/l).log(),
             H*a-C-1+(a/2+1)*(1-B/u).log()-W-(a/2+2)*I]
    supports = [support(d, S, h) for d in (a, b)]
    assert all(x > A(y) for x, y in zip(supports+slopes+margins, bounds.split(), strict=True))
    assert all(s > D for s in supports)
    assert all(s > A(".04") for s in slopes+margins)
    print(row, *(round(float(s), 6) for s in supports+slopes+margins))
assert support(A(44), A(40), A(".62")) < A("-.9")
print("PASS")

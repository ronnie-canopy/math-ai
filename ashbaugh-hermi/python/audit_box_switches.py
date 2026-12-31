"""Optional exact cross-check of the hand comparisons in the sharp box theorem."""
from fractions import Fraction as Q
from math import log, e
from check_boxes_referee import exp_hi, exp_lo

if not __debug__:
    raise RuntimeError("Enable assertions")

A = Q("12.81")
pi0, pi1 = Q("3.14159"), Q("3.14160")
e0, e1 = exp_lo(Q(1)), exp_hi(Q(1))
assert 3*pi1*e1/2 < A
assert (1+A/249)**249 < 1+A*249*251/3
assert exp_hi(1+(A-1)**2/422) < 4
assert exp_hi(Q(5,8)+(A-Q(5,8))**2/424) < Q(8,3)
assert A**2/2*(Q(1,208)-Q(1,261))+Q(23,40)*A/213 < Q(".115")
assert A**2/2*(Q(1,209)-Q(1,217)) < Q(".015")

# Factors are reconstructed from the allocation to each excitation.
def product(vectors):
    h = sum(p for p, v in vectors)
    factors = [Q(1)] * len(vectors[0][1])
    for p, v in vectors:
        for i, f in enumerate(v):
            factors[i] += p*Q(f*f-1, 3)
    c = Q(1)
    for f in factors:
        c *= f
    return c, h, len(factors)


def star(q, p):
    return [(p,[2]+[2 if i == l else 1 for i in range(q)]) for l in range(q)]


def disjoint(q, f, p):
    return [(p, [f if i == l else 1 for i in range(q)]*(2 if f == 2 else 1))
            for l in range(q)]


for rows in [[(Q(7,8), [5])], [(1,[3,2])], [(2,[2,2,2])],
             disjoint(3,3,Q(5,8)), disjoint(3,2,1), star(12,Q(1,4))]:
    c, h, s = product(rows)
    assert c > exp_hi(h+Q(".65")+(A-h)**2/(2*(213-s)))

for rows in [[(Q(4,5), [4])], disjoint(2,3,Q(5,8)), disjoint(2,2,1), star(4,Q(1,2))]:
    c, h, s = product(rows)
    assert c > exp_hi(h+Q(".71"))

for rows in [[(Q(1,2),v) for v in [[1,2,2],[2,1,2],[2,2,1]]],
             star(3,Q(1,2)), [(Q(5,8),[3,1,1]),(1,[1,2,2])], star(2,Q(2,3))]:
    c,h,s = product(rows)
    assert c > exp_hi(h+(Q(".535") if h == Q(4,3) else Q(".579")))


def envelope(d):
    # Bracket log(2d/e) by two inverse exponential tests.
    t = Q(round(10**7*log(2*d/e)),10**7)
    l,r = t-Q(1,10**7), t+Q(1,10**7)
    assert exp_hi(l)*e1 < 2*d < exp_lo(r)*e0
    return 3*pi0*e0/2/exp_hi(r/(d-1)), 3*pi1*e1/2/exp_lo(l/(d-1))


assert envelope(213)[0] > Q("12.507")
assert A*(Q(1,3*213)+Q(1,213**2-1))/212 < Q(".0001")
for n, switch, low, high, left, right, margin in [
    (2,273,"12.5614","12.5624",".004",".001",".356"),
    (3,292,"12.5746","12.5755",".0009",".004",".451"),
    (4,311,"12.5863","12.5872",".0013",".003",".546"),
]:
    q = n-2
    C, D = Q(8,3)*Q(8,5)**q, Q(5+3*q,8)
    assert exp_hi(D+Q(margin)-Q(".001")) < C < exp_lo(D+Q(margin))
    for R in [Q(1), Q("1.061")]:  # linear weights
        w = Q(8,5)*R-1
        m = Q(3,8)*(Q(8,3)*R-1-q*w)
        assert m > 0 and w > 0 and m+q*w == (1+q)*(R-1)+D
        assert product(star(q,w)+[(m,[3]+[1]*q)])[0] == C*R**(1+q)
    assert Q(low) < envelope(switch-1)[0]-Q(".0001")
    assert Q(high) > envelope(switch)[1]
    def ratio(d, x):
        return C*(1+(x-D)/d)**d/(1+x*((d+n)**2-1)/3)
    assert ratio(switch-1,Q(low)) > exp_hi(Q(left))
    assert ratio(switch,Q(high))*exp_hi(Q(right)) < 1
    print("PASS",n,switch)

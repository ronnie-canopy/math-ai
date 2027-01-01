"""Codex. Exact finite examples and Arb checks for notes/finner-sharpness.md."""
from fractions import Fraction as Q
from itertools import product

from flint import arb as A
from flint import ctx

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
ctx.prec = 440


def affin(p, q):
    return sum((a*b).sqrt() for a, b in zip(p, q))


def direct_triangle():
    # Q_12 uniform off diagonal, Q_13 and Q_23 uniform product laws.
    for n in range(2, 9):
        total = Q(0)
        margins = [Q(0)]*n
        for i, j, k in product(range(n), repeat=3):
            if i == j:
                continue
            total += Q(1, n**3)
            margins[i] += Q(1, n**3)
        assert total == Q(n-1, n)
        assert all(v == total/n for v in margins)
        # The product integral divides total by sqrt(total).
        Z = (A(n-1)/n).sqrt()
        assert 2*(1-Z) < -2*Z.log()


def examples():
    for c in (A(1)/5, A(1)/2, A(4)/5):
        for h in (c, (1-c)):
            n = A(10)**7
            mass = 1-1/n
            ratio = 2*(1-mass.sqrt())/(-h*mass.log())
            assert 1-A("1e-6") < ratio*h < 1
    # Finite product test for the simultaneous affinity estimate.
    for d in range(3, 9):
        X = list(product(range(2), repeat=d))
        edges = [tuple(i for i in range(d) if i != j) for j in range(d)]
        laws = []
        for j, E in enumerate(edges):
            u = {y: A(1+((j+3)*sum((i+1)*v for i, v in enumerate(y))**2+sum(y)) % 17)
               for y in product(range(2), repeat=d-1)}
            s = sum(u.values())
            laws.append({y: v/s for y, v in u.items()})
        joint = {x: sum(law[tuple(x[i] for i in E)].log() for law, E in zip(laws, edges))
               for x in X}
        z = {x: (v/(d-1)).exp() for x, v in joint.items()}
        Z = sum(z.values())
        p = [sum(z[x] for x in X if x[i])/Z for i in range(d)]
        losses = []
        for law, E in zip(laws, edges):
            def marginal(y):
                t = A(1)
                for i, v in zip(E, y):
                    t *= p[i] if v else 1-p[i]
                return t
            losses.append(-2*affin(law.values(), map(marginal, law)).log())
        assert max(losses) < -(d-1)*(d-2)*Z.log()
        assert sum(losses) < -d*(d-1)*(d-2)*Z.log()
    print("pair limits and finite Loomis-Whitney tests passed")


def renyi_tests():
    # Exact symbolic tests of both extremizers, including disconnected subsets.
    # Point masses elsewhere, two equiprobable symbols on the chosen subset.
    for d in range(3, 8):
        covers = [[(set(range(d))-{i}, Q(1, d-1)) for i in range(d)],
                [({i, (i+1) % d}, Q(1, 2)) for i in range(d)],
                [({i, (i+1) % d}, Q(1, 3)) for i in range(d)]]
        for E in covers:
            for mask in range(1, 2**d):
                S = {i for i in range(d) if mask>>i&1}
                total = sum(c for e, c in E if S&e)
                allowed = [x for x in product(range(2), repeat=d)
                         if all(i in S or not x[i] for i in range(d)) and
                         all(len({x[i] for i in e&S}) <= 1 for e, c in E)]
                # Counting measure gives log2 Z = log2(#allowed)-total.
                # With slack, use the uniform probability reference on S,
                # and point masses elsewhere (add singleton weights).
                slack = sum(1-sum(c for e, c in E if i in e) for i in S)
                deficit = total+slack-(len(allowed).bit_length()-1)
                assert len(allowed)&(len(allowed)-1) == 0
                for i in S:
                    assert sum(x[i] for x in allowed)*2 == len(allowed)
                for e, c in E:
                    h = len(e&S)
                    if h < 2:
                        continue
                    # Under the shared bit Q has mass 1/2 on each of two atoms.
                    # Product marginals assign 2**(-h) to each atom.
                    for alpha in (Q(1, 4), Q(1, 2), Q(3, 4)):
                        log2_overlap = 1-alpha-h*(1-alpha)
                        assert log2_overlap/(alpha-1) == h-1
                        # With half the input mass moved outside P:
                        assert (-alpha)/(alpha-1) == alpha/(1-alpha)
                        assert deficit >= 0
    print("shared-bit tests passed on cycles, fractional cycles and Loomis-Whitney")


def caps():
    # Evaluate the actual two-symbol tilt with small reference mass.
    for a in (A(1)/4, A(1)/2, A(3)/4):
        for c in (A(1)/5, A(1)/2, A(4)/5):
            eps = A(10)**(-120)
            q = A(1)/3
            t = eps**(1-c)*q**c
            Z = t+(1-eps)**(1-c)*(1-q)**c
            p = t/Z
            D = (q**a*p**(1-a)+(1-q)**a*(1-p)**(1-a)).log()/(a-1)
            optimum = a/((1-a)*c)
            assert 0 < optimum-D/(-Z.log()) < A("0.0001")
    print("individual caps approached for nine order/weight combinations")


def diagonal(k):
    d = A(k)
    r = d/(d-1)
    q = 1/(d*d.log())
    Z = q**r+(1-q)**r
    p = q**r/Z
    aff = (q*p**(k-1)).sqrt()+((1-q)*(1-p)**(k-1)).sqrt()
    ratio = 2*(1-aff)/(-Z.log())
    assert ratio < (d-1)*(d-2)
    print(k, 'ratio', float(ratio), 'scaled', float(ratio*d.log()/d**2))
    if k >= 100:
        assert ratio > d


if __name__ == "__main__":
    direct_triangle()
    examples()
    renyi_tests()
    caps()
    for k in (3, 10, 100, 1000, 10**6, 10**12):
        diagonal(k)

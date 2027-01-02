"""#389. Necessary oval counts from the last two orders of contact.

Exhaust the distributions of the remaining zeros subject to conjugation,
parity on each circle and the Euler characteristic of a double. The exclusion
of a regular compact leaf in the paper is analytic. Check both patterns on
genus-zero dispersions and compare the count with the two-oval elliptic
example of Dispersion 4.1, where the deficit is two and the restriction stops.
"""
import sympy as sp


def distributions(g, n, deficit, require_pole_oval=True):
    total = 2*g+n-1
    out = set()
    for handles in range(g//2+1):
        # chi(double) = 2 chi(half)
        count = g+1-2*handles
        for marked in range(count):
            for extra in range(count) if deficit else [None]:
                zeros = [0]*count
                zeros[marked] += total-deficit
                if extra is not None:
                    zeros[extra] += 1
                if any(z % 2 for z in zeros):
                    continue
                if all(zeros[1:]) and (zeros[0] or not require_pole_oval):  # oval zero contains infinity
                    out.add((count, marked, extra))
    return out


def polynomials():
    k = sp.Symbol('k')
    for n in (3, 5, 7, 9, 11):
        for deficit in (0, 1):
            e = k**n+2*k+deficit*k**(n-1)
            roots = sp.roots(e.diff(k)-2, k)
            assert roots.pop(0) == n-1-deficit
            assert roots == ({-sp.Rational(n-1, n): 1} if deficit else {})
            assert sp.limit(e.diff(k), k, sp.oo) == sp.limit(e.diff(k), k, -sp.oo) == sp.oo


def elliptic():
    # In the square Lamé case y in [0,1] parametrizes half of the
    # compact oval. For v0=0 each of its two arcs has one simple zero
    # of the numerator of v. The denominator y+c is positive there.
    y = sp.Symbol('y')
    f = 3*y**2-1
    assert sp.count_roots(f, 0, 1) == 1 and sp.gcd(f, f.diff(y)) == 1
    assert sp.count_roots(f, -sp.oo, -1) == 0
    # The points y=0,1 are simple branches of y, so at a stationary
    # velocity there contact is at least three, below the two top orders.
    assert all((4*y**3-4*y).diff(y).subs(y, j) != 0 for j in (0, 1))
    assert 2*1+3-3 == 2


def main():
    for g in range(31):
        for n in range(3, 16, 2):
            assert distributions(g, n, 0) == (set() if g % 2 else {(1, 0, None)})
            assert distributions(g, n, 1) == (set() if g % 2 else {(1, 0, 0)})
            # Negative control: the compact-oval argument alone leaves
            # a second oval carrying every zero in odd genus.
            if g % 2:
                assert distributions(g, n, 0, False) == {(2, 1, None)}
                assert distributions(g, n, 1, False) == {(2, 1, 1)}
    polynomials()
    elliptic()
    print('ALL PASS oval distributions, polynomial and elliptic checks')


if __name__ == '__main__':
    main()

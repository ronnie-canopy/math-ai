"""Period-two collision proof. Extract the two homogeneous quadratics over Q
with symbolic last trace coefficients. Test moment pivots by finite differences.
No quotient-algebra or root computations enter these checks.
"""
from random import Random

from flint import fmpq, fmpq_mpoly_ctx

R = fmpq_mpoly_ctx.get(("a", "b"))
A, B = R.gens()
ZERO = R.constant(0)


def trace(h, m, order):
    # D'/D via the reciprocal series. Coefficients in z are sparse dictionaries.
    # Only log coefficients up to the current order are needed.
    v = [ZERO+1]
    s = [ZERO]
    inv = [{0: ZERO+1}]
    for i in range(1, order+1):
        row, reciprocal = {}, {}
        for j in range(1, i+1):
            shifts = [(0, v[j])] if j < i else []
            if j < len(h):
                shifts.append((1, h[j]))
            if j == 1:
                shifts.append((2, -1))
            for power, c in shifts:
                for l, coeff in inv[i-j].items():
                    k = power+l
                    term = c*coeff
                    row[k] = row.get(k, ZERO)+j*term
                    reciprocal[k] = reciprocal.get(k, ZERO)-term
        v.append(-sum(c*m[k] for k, c in row.items())/i)
        reciprocal[0] = reciprocal.get(0, ZERO)-v[-1]
        inv.append(reciprocal)
        s.append(-sum(c*m[k+1] for k, c in row.items())/i)
    return v, s


def top(poly):
    assert poly.total_degree() <= 2
    return R.from_dict({ij: v for ij, v in poly.to_dict().items() if sum(ij) == 2})


def even(p, gap):
    rng = Random(p)
    end = 2*p+1
    h = [0, 3]+[rng.randint(-5, 5) for _ in range(p-1)]+[A]
    k = [0, 3-gap]+[rng.randint(-5, 5) for _ in range(p-1)]+[B]
    m = [1, 0, 1]+[rng.randint(-5, 5) for _ in range(2*p-1)]+[0]*(2*p+2)
    for i in range(p+1, end):
        u, w = (trace(t, m, i)[1][-1] for t in (h, k))
        m[2*i] = (u-w)/gap
        m[2*i+1] = i*(h[1]*m[2*i]-u)
        assert all(m[j].total_degree() <= 1 for j in (2*i, 2*i+1))
        assert all(not trace(t, m, i)[1][-1] for t in (h, k))
    assert (m[2*p+2]+(A-B)/gap).is_constant()

    def closure(t):
        v, s = trace(t, m, end)
        ad = p*(s[p]-t[-1])
        return v[-1]+ad*(t[-1]-ad), s[-1]

    m[2*end] = -end*closure(h)[0]
    u, v = closure(h)
    w, z = closure(k)
    assert not u
    assert top(w) == p*(p+1)*(A*A-B*B)
    assert top(v-z) == (A-B)**2/gap-end*p*(p+1)*gap*A*A


def pivots(p):
    rng = Random(p+29)
    end = 2*p+2
    m = [1, 0, 1]+[rng.randint(-7, 7) for _ in range(2*end-1)]
    h = [0]+[rng.randint(-5, 5) for _ in range(p+1)]
    for j in range(1, p+2):
        k = h[:j]+[h[j]-3]+[rng.randint(-5, 5) for _ in range(p+1-j)]

        def diff(ms, other=k):
            return trace(h, ms, end)[1][-1]-trace(other, ms, end)[1][-1]

        limit = 2*(end+1-j)
        alt = m[:limit+1]+[x+11 for x in m[limit+1:]]
        value = diff(m)
        assert diff(alt) == value
        alt[limit] += 7
        assert diff(alt) == value-21


def leading_parts():
    # Drop -xz^2 in the top weight. Direct powers of v(u)-1+uz
    # give a second check, independent of the reciprocal recursion.
    m = [1, 0, 1]
    v = [ZERO+1]
    for i in range(1, 13):
        terms = {(0, 0): ZERO+1}
        row = [ZERO]*(i+1)
        for k in range(1, i+1):
            nxt = {}
            for (a, b), value in terms.items():
                if a < i:
                    nxt[a+1, b+1] = nxt.get((a+1, b+1), ZERO)+value
                for j in range(1, min(len(v), i-a+1)):
                    nxt[a+j, b] = nxt.get((a+j, b), ZERO)+value*v[j]
            terms = nxt
            for j in range(i+1):
                row[j] += terms.get((i, j), ZERO)*fmpq((-1)**(k+1), k)
        v.append(-sum(c*m[j] for j, c in enumerate(row)))
        row[0] += v[-1]
        s = -sum(c*value for c, value in zip(row, [*m[1:i+1], A], strict=True))
        slope = fmpq((-1)**i, i)
        assert s.derivative(0) == slope
        prescribed = (slope-s.subs({0: 0}))/slope
        if i == 1:
            assert prescribed == 1
        else:
            m.append(prescribed)
        assert s.compose(prescribed, B) == slope


def even_weight(p):
    # A records the dilation. B is the unscaled last coefficient.
    h = [0]+[(i+2)*A**i for i in range(1, p+1)]+[B*A**(p+1)]
    m = [1, 0, 1]+list(range(3, 4*p+4))
    v, s = trace(h, m, 2*p+1)
    ad = p*(s[p]-h[-1])
    e = v[-1]+ad*(h[-1]-ad)
    assert (e+p*(p+1)*h[-1]**2).degrees()[0] < 2*p+2


def main():
    leading_parts()
    for p in range(1, 9):
        even(p, fmpq(3, 2))
        pivots(p)
        even_weight(p)
    print("Checked the logarithm prescription through 12 and even leading terms through span 16")
    print("Verified both quadratic forms and 44 first-difference pivots")
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""Continuous cosine, unit period. See notes/cosine-switch.md for tail proofs."""
import sys

from flint import acb, arb, ctx

if not __debug__:
    raise RuntimeError("Assertions required")
ctx.prec = int(sys.argv[1]) if len(sys.argv) > 1 else 96
N, M = 512, 10
pi = arb.pi()
# Spatial multiplication by x-1/2. Each temporal step changes frequency by one.
X = {(i, j): -8*i*j/(pi**2*(i*i-j*j)**2)
     for i in range(1, N+1) for j in range(1, N+1) if (i+j) % 2}


def coefficients(alpha, n, harmonic):
    def resolvent(j, k):
        return 1/acb(alpha*(n*n-j*j), -2*pi*k*harmonic) if j != n or k else acb(0)
    odd = range(1+n % 2, N+1, 2)
    even = range(2-n % 2, N+1, 2)
    g = {j: X[j, n]*resolvent(j, 1) for j in odd}
    a = 2*sum(X[j, n]*g[j].real for j in odd)
    normalization = 2*sum((v*v).real for v in g.values())
    b = -a*normalization
    for i in even:
        h = sum(X[i, j]*v for j, v in g.items())
        b += (2*h.real)**2*resolvent(i, 0).real + 2*(h*h*resolvent(i, 2)).real
    eps = n/(arb(N)**4*arb(N).sqrt())
    middle = 2*(2*(n*n+2))**2/arb(N)**6
    return a+arb(0, eps), b+arb(0, 5*eps+middle)


def fourth(side, harmonic=1):
    assert isinstance(harmonic, int) and harmonic >= 1
    alpha = (pi/side)**2
    assert alpha > arb(3)/5
    tail = 2*(-alpha*((M+1)**2-1)).exp()
    z = a = b = aa = arb(0)
    for n in range(1, M+1):
        w = (-alpha*(n*n-1)).exp()
        u, v = coefficients(alpha, n, harmonic)
        z += w
        a += w*u
        b += w*v
        aa += w*u**2
    err = arb(0, tail)
    z += err
    return ((pi*harmonic)**2*side)**4*((b+2*err)/z-((aa+err)/z-((a+err)/z)**2)/2)


if __name__ == '__main__':
    for d, lo, hi in [('3.2973', 2, 11), ('3.2974', -22, -14), ('4', -102000, -101000)]:
        result = fourth(arb(d))
        print(d, result.lower(), result.upper(), flush=True)
        assert lo < 10**6*result < hi
    for k, left, right in [(2, '2.690', '2.691'), (3, '2.330', '2.335')]:
        for side, sign in [(left, 1), (right, -1)]:
            value = fourth(arb(side), k)
            print(k, side, value.lower(), value.upper())
            assert sign*value > arb('0.00005')

"""Enclose the sixth and eighth coefficients near three quartic zeros."""
import sys

from flint import acb, arb, arb_mat, ctx

if not __debug__:
    raise RuntimeError("Assertions required")
ctx.prec = int(sys.argv[1]) if len(sys.argv) > 1 else 96
pi = arb.pi()
N = 512
indices = [list(range(2, N+1, 2)), list(range(1, N+1, 2))]
x = arb_mat([[-8*i*j/(pi**2*(i*i-j*j)**2) for j in indices[1]] for i in indices[0]])
matrix = [x, x.transpose()]


def branch(alpha, n, k, *, levels=False):
    # Store nonnegative temporal frequencies. Reflection conjugates the coefficients.
    u = [{0: [acb(int(j == n)) for j in indices[n % 2]]}]
    e = [arb(0)]*9
    for m in range(1, 9):
        parity = (n+m) % 2
        prev = u[-1]
        if m % 2 == 0:
            e[m] = 2*sum(matrix[parity][(n-1)//2, j]*v.real
                         for j, v in enumerate(prev[1]))
        if m == 8:
            break
        freqs = list(range(m % 2, min(m, 8-m)+1, 2))

        def shift(j, l):
            v = prev[abs(l-1)][j]
            if l == 0:
                v = v.conjugate()
            if l+1 in prev:
                v += prev[l+1][j]
            return v
        y = matrix[parity]*arb_mat([[part for l in freqs for v in [shift(j, l)]
                                     for part in (v.real, v.imag)] for j in range(N//2)])
        now = {}
        for col, l in enumerate(freqs):
            vec = []
            for j, i in enumerate(indices[parity]):
                val = acb(y[j, 2*col], y[j, 2*col+1])
                for p in range(2, m, 2):
                    if l in u[m-p]:
                        val -= e[p]*u[m-p][l][j]
                vec.append(val/acb(alpha*(n*n-i*i), -2*pi*k*l) if i != n or l else acb(0))
            now[l] = vec
        u.append(now)
    # In normalized units the third argument encodes w/(2 pi), not
    # the number of periods. Use the fixed Cauchy circle of radius two.
    if levels:
        assert alpha == 1 and k > arb('1.7') and n <= 8
    radius = 2 if levels else k+1
    for m in range(2, 9, 2):
        e[m] += arb(0, 13*arb(n*n+5)**2/(N**7*radius**(m-2)))
    if levels:
        return e[::2]
    z = [arb(1)]
    for m in range(1, 5):
        z.append(-sum(p*e[2*p]*z[m-p] for p in range(1, m+1))/m)
    return z


def cost(side, k):
    alpha = (pi/side)**2
    assert alpha > arb('0.45')*(k+1)
    z = [arb(0)]*5
    for n in range(1, 9):
        w = (-alpha*(n*n-1)).exp()
        z = [a+w*b for a, b in zip(z, branch(alpha, n, k))]
    tail = 2*((k+1)-80*alpha).exp()
    z = [a+arb(0, tail/(k+1)**(2*m)) for m, a in enumerate(z)]
    c = [arb(0)]
    for m in range(1, 5):
        c.append(-(z[m]+sum(p*c[p]*z[m-p] for p in range(1, m))/m)/z[0])
    return c


if __name__ == '__main__':
    for k, d in enumerate(['3.29732709869', '2.69070681294', '2.33263238994'], 1):
        side = arb(d)
        radius = arb('1e-8')
        left, right = cost(side-radius, k), cost(side+radius, k)
        interval = cost(side+arb(0, radius), k)
        print(k, left[2], right[2], interval[3], interval[4], flush=True)
        assert left[2] > 0 and right[2] < 0
        assert interval[3] > 0 and interval[4] < 0

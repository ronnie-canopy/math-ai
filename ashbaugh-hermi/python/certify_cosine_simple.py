"""Derivative and wide-interval tests. See notes/cosine-simple.md."""
from certify_cosine_switch import M, X, fourth, pi
from flint import acb, arb

N = 256


def branch(alpha, n, k):
    # Pair each value with alpha times its alpha derivative.
    def reduced(j, step):
        if j == n and not step:
            return acb(0), acb(0)
        x = alpha*(n*n-j*j)
        r = 1/acb(x, -2*pi*k*step)
        return r, -x*r*r

    opposite = range(1+n % 2, N+1, 2)
    same = range(2-n % 2, N+1, 2)
    g = {}
    a = da = c = dc = arb(0)
    for j in opposite:
        x = X[j, n]
        r, dr = reduced(j, 1)
        v, dv = x*r, x*dr
        g[j] = v, dv
        a += 2*x*v.real
        da += 2*x*dv.real
        c += 2*(v*v).real
        dc += 4*(v*dv).real
    b, db = -a*c, -da*c-a*dc
    for i in same:
        h = dh = acb(0)
        for j, (v, dv) in g.items():
            h += X[i, j]*v
            dh += X[i, j]*dv
        r, dr = reduced(i, 0)
        t, dt = reduced(i, 2)
        b += 4*h.real**2*r.real + 2*(h*h*t).real
        db += 8*h.real*dh.real*r.real + 4*h.real**2*dr.real
        db += 2*(2*h*dh*t+h*h*dt).real
    eps = arb(0, n/(arb(N)**4*arb(N).sqrt()))
    error = 5*eps+arb(0, 8*arb(n*n+2)**2/N**6)
    return a+eps, da+eps, b+error, db+3*error


def slope(side, k):
    alpha = (pi/side)**2
    assert alpha > arb('0.6')
    z = dz = s = ds = t = dt = arb(0)
    for n in range(1, M+1):
        y = alpha*(n*n-1)
        w = (-y).exp()
        a, da, b, db = branch(alpha, n, k)
        u = b-a*a/2
        z += w
        dz -= y*w
        s += w*a
        ds += w*(da-y*a)
        t += w*u
        dt += w*(db-a*da-y*u)
    tail = arb(0, 2*(-120*alpha).exp())
    dy = 120*alpha*tail
    z += tail
    dz += dy
    s += tail
    ds += tail+dy
    t += 3*tail
    dt += 7*tail+3*dy
    return ((pi*k)**2*side)**4*((dt-t*dz/z)/z+s*(ds-s*dz/z)/z**2)


if __name__ == '__main__':
    for k, left, right in [(1, '3.2973', '3.2974'), (2, '2.690', '2.691'), (3, '2.330', '2.335')]:
        wide = fourth(arb(4), k)
        print(k, 'wide', wide, flush=True)
        assert wide < -arb('0.015')*k**4
        count = 10 if k == 3 else 1
        nodes = [arb(left)+(arb(right)-arb(left))*j/count for j in range(count+1)]
        for a, b in zip(nodes, nodes[1:]):
            v = slope(a.union(b), k)
            print(k, 'scaled slope', v.lower(), v.upper(), flush=True)
            assert v > arb({1: '0.40', 2: '1.14', 3: '2.36'}[k])

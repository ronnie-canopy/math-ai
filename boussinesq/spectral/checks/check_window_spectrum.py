"""Proposition prop:smallwindow of Paper VIII, parts (ii), (iii): eigenvalues of 1_I E_H(J) 1_I for H = i d^3.

The operator is K K^* for the kernel sqrt(h/2 pi) exp(i h x u) on I x [-1,1]. mpmath SVD of the Gauss discretization with
high precision, so that eigenvalues far below machine precision are resolved.
"""
import mpmath as mp

mp.mp.dps = 90


def nodes(n):
    out = []
    for k in range(n):
        x = mp.cos(mp.pi*(k+mp.mpf(3)/4)/(n+mp.mpf(1)/2))
        for _ in range(12):
            p0, p1 = mp.mpf(1), x
            for j in range(2, n+1):
                p0, p1 = p1, ((2*j-1)*x*p1-(j-1)*p0)/j
            d = n*(x*p1-p0)/(x*x-1)
            x -= p1/d
        out.append((x, 2/((1-x*x)*d*d)))
    return out


RULE = nodes(26)


def eigenvalues(h, r):
    """By parity the kernel exp(i c x u), c = h R/2, splits into real even and odd parts."""
    c = h*r/2
    a = mp.matrix(26, 26)
    for i, (x, w) in enumerate(RULE):
        for j, (u, v) in enumerate(RULE):
            a[i, j] = mp.sqrt(w*v)*(mp.cos(c*x*u)+mp.sin(c*x*u))
    s = mp.svd_r(a, compute_uv=False)
    return [h*r/(4*mp.pi)*t*t for t in s]


def leading(h, r, k):
    return h**(2*k+1)/(2*mp.pi*mp.factorial(k)**2)*(2*r)**(2*k+1)/((2*k+1)**2*mp.binomial(2*k, k)**4)


r = mp.mpf(3)
for h in (mp.mpf('0.1'), mp.mpf('0.01')):
    lam = eigenvalues(h, r)
    err = [abs(lam[k]/leading(h, r, k)-1) for k in range(7)]
    print(f'h = {float(h)}: relative errors of the leading terms, l = 0..6:', *(f'{float(e):.1e}' for e in err))
    assert max(err) < 3*h*h*r*r
lam = eigenvalues(mp.mpf(1), r)
rate = [float((mp.log(lam[n-1])+2*n*mp.log(n))/n) for n in range(4, 17)]
print('h = 1: (log lambda_n + 2 n log n)/n for n = 4..16:', *(f'{v:.2f}' for v in rate))
assert max(rate)-min(rate) < 2 and abs(rate[-1]-rate[-2]) < .2
print('PASS')

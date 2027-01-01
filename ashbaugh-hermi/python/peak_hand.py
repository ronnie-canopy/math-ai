"""Codex. Fixed-time checks for Paper 3b using only integer and rational arithmetic."""
from fractions import Fraction as F
from math import factorial

if not __debug__:
    raise SystemExit("Run with assertions enabled")

rows = {
    3: [(4, 7, 131), (8, 16, 73), (17, 40, 37)],
    4: [(5, 10, 133), (11, 27, 81), (28, 65, 48), (66, 155, 28)],
    5: [(6, 9, 145), (10, 31, 98), (32, 112, 56), (113, 630, 27)],
    6: [(9, 14, 129), (15, 45, 96), (46, 135, 64), (136, 610, 38), (611, 2700, 21)]}
# First nine squared roots, rounded down. Angular indices repeat at the second radial zero.
levels = {
    3: [986960, 2019072, 3321746, 3947841, 4883119, 5967951, 6695431, 8271923, 8753122],
    4: [1468197, 2637461, 4070646, 4921845, 5758294, 7084999, 7693892, 9527757, 9872627],
    5: [2019072, 3321746, 4883119, 5967951, 6695431, 8271923, 8753122, 10851635, 11051970],
    6: [2637461, 4070646, 5758294, 7084999, 7693892, 9527757, 9872627, 12242779, 12290760]}
separators = {3: ['.58', '2.06', '7.52'], 4: ['.313', '1.39', '5.7', '21'],
              5: ['.10805', '.512', '3.735', '35.15'], 6: ['.07962', '.327', '1.95', '14.9', '124']}
orders = [0, 1, 2, 0, 3, 1, 4, 2, 5]
pi = F('3.14159265')
eps = F(1, 10**8)


def root(x, n=2, up=False):
    a = int(x*10**(8*n))
    lo, hi = 0, 10**11
    assert a < hi**n
    while hi-lo > 1:
        mid = (hi+lo)//2
        if mid**n <= a:
            lo = mid
        else:
            hi = mid
    return (hi if up else lo)*eps


def E(x, up=False):
    assert 0 <= x <= 32
    y = sum((-x/32)**i/factorial(i) for i in range(10+int(up)))
    for _ in range(5):
        y = F(int(y*y*10**12)+int(up), 10**12)
    return y


def bsign(z, h):
    term = total = F(1)
    for j in range(1, 26):
        term *= -z/(2*j*(2*j+h))
        total += term
    assert z < 125 and (total > 0 or total-term < 0)
    return 1 if total > 0 else -1


def spectrum(d):
    out = []
    for i, (l, v) in enumerate(zip(orders, levels[d])):
        z = F(v, 100000)
        h = 2*l+d-2
        sign = (-1)**orders[:i].count(l)
        assert bsign(z, h) == sign and bsign(z+F(1, 100000), h) == -sign
        mult = h*factorial(l+d-3)//(factorial(l)*factorial(d-2))
        out.append((z, mult))
    # A third zero is beyond the cutoff. Order 3 and up have no second
    # root below it, by spacing and monotonicity in the order.
    top = out[-1][0]+F(1, 100000)
    assert root(out[3][0])+pi > root(top, up=True)
    assert root(out[4][0])+pi > root(top, up=True)
    for i in [0, 1, 2, 4, 6, 8]:
        nu = F(d-2, 2)+orders[i]
        assert root(nu*nu-F(1, 4))+2*pi > root(out[i][0]+F(1, 100000), up=True)
    return out


def gamma2(n, up=False):
    if n == 1:
        return root(pi+up*eps, up=up)
    if n == 2:
        return F(1)
    return F(n-2, 2)*gamma2(n-2, up)


def peak(d, t):
    value = F(0)
    for i in range(d+1):
        for j in range(d+1-i):
            e = i+2*j
            plus = (i+j) % 2 == 0
            a = F((-1)**(i+j)*factorial(d)*2**(i+j),
                  factorial(i)*factorial(j)*factorial(d-i-j))
            a *= gamma2(e+2, plus)**2/gamma2(2*e+4, not plus)
            a *= gamma2(i+3, plus)/gamma2(3, not plus)
            a *= gamma2(d-1+2*j, plus)/gamma2(d-1, not plus)
            value += a*t**(e//2)*(root(t, up=plus) if e % 2 else 1)
    if d % 2:
        value += 2**((d+1)//2)*factorial(d)*t**d*(1+1/(2*t))*E(3/(4*t), True)
    return value/(2**d*gamma2(d+2)*t**(d//2)*(root(t) if d % 2 else 1))


def upper(d, t, lev):
    u = F(45, 1000)
    if t <= u:
        return peak(d, t)
    known = sum(m*E(t*z, True) for z, m in lev[:8])
    old = sum(m*E(u*z) for z, m in lev[:8])
    common = F({3: '5.23211', 4: '6.61726', 5: '7.58004', 6: '8.00442'}[d])
    assert peak(d, u) < common
    tail = common-old
    assert tail > 0
    return known+E((t-u)*lev[8][0], True)*tail


def R(n, z):
    # Lower bound on exp(z) z^(1-n/2) Gamma(n/2,z)
    if n == 1:
        return root(z/(z+1))
    if n == 2:
        return F(1)
    return 1+F(n-2, 2)/z*R(n-2, z)


def mean(d, k, lev):
    c = F(4*d, d+2)*root(gamma2(d+2, True)**4, d, True)
    return lev[0][0]+F(1, 100000)+c*(root(F(k*k), d, True)-1)


def lower(d, k, x, l=F(1)):
    p = F(d, 2)
    z = (1+2/p)*x
    y = (k-l)/(k-1)
    assert 0 < l <= 1 <= y < 1+2/p
    val = E(x*l)+(k-1)*E(x*y)+k*E(z)*(p/(p+2)*(1+2*(p+1)/z*R(d, z)))
    if d == 6:
        val += x*x/2*k*(1-l)**2/(k-1)*E(z)*(R(d+6, z)-1)
    return val


for d, table in rows.items():
    lev = spectrum(d)
    assert len(table) == len(separators[d])
    previous = {3: 3, 4: 4, 5: 5, 6: 8}[d]
    for (a, b, j), sep in zip(table, separators[d]):
        assert a == previous+1
        previous = b
        t = F(j, 1000)
        low = min(lower(d, k, t*mean(d, k, lev)) for k in (a, b))
        high = upper(d, t, lev)
        assert high < F(sep) < low
        print(d, a, b, j, sep)
    assert previous == {3: 40, 4: 155, 5: 630, 6: 2700}[d]
    special = {3: [(3, 4171, 0)], 4: [(4, 3393, 0)], 5: [(4, 4624, 0), (5, 4317, 900)],
               6: [(k, x, r) for k, x, r in zip(range(4, 9), [5920, 5560, 5280, 5080, 4900],
                                                [899, 895, 890, 900, 920])]}
    for k, q, r in special[d]:
        x = F(q, 1000)
        N = mean(d, k, lev)
        l = F(r, 1000) if r else k-(k-1)*root(F(4), d)*lev[0][0]/N
        gap = lower(d, k, x, l)-upper(d, x/N, lev)
        bound = {3: '.013', 4: '.0034', 5: '.0004' if k == 4 else '.0007', 6: '.0000013'}[d]
        assert gap > F(bound)
        print('small', d, k, bound)
print('PASS')

"""Exact alternative to the two-angle cap grids in Paper 3b, Section 4.
Prepared for Lotfi Hermi by Codex. Derivation in notes/codex-peak-review.md.
Only the Python standard library is used. Run with assertions enabled.
"""
from fractions import Fraction as Q
from math import comb, isqrt

# k, 10^6 a, 10^6 b, upper bounds for C and L, 10^5 P (ascending).
ROWS = [
    (4, 16000, 1154000, "22.5741", "3.50037", [111383, -172289, 24528, 57170, -15340]),
    (5, 11695, 1133571, "109.668", "3.55858", [101813, -130415, -49456, 109614, -27198]),
    (6, 7058, 1100407, "296.761", "3.81958", [135565, -204645, -18688, 138920, -46937]),
    (7, 4408, 1077237, "717.593", "4.07958", [181620, -320069, 63094, 140320, -60848]),
    (8, 2820, 1060588, "1606.27", "4.33878", [244540, -494979, 223310, 95660, -64483]),
]


def product(p, q):
    out = [0]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] += a*b
    return out


def power(p, n):
    y = [1]
    for _ in range(n):
        y = product(y, p)
    return y


def integral(p, exponent):
    """Integral of v^exponent times p(v) on [0,1]."""
    return sum(Q(a)/(exponent+i+1) for i, a in enumerate(p))


def sqrt_series(x, degree):
    """Taylor polynomial for sqrt(1-x), with x itself a polynomial."""
    p, coeff = [1], Q(1)
    for j in range(1, degree+1):
        coeff *= (j-Q(3, 2))/j
        term = power(x, j)
        p.extend([0]*(len(term)-len(p)))
        for i, a in enumerate(term):
            p[i] += coeff*a
    return p


def weights(k, c, d, C, L):
    # v=1-e*r, 1-v^2=2*e*r*(1-e*r/2). Cancel (2*e)^alpha.
    e, alpha = 1-c, Q(k-3, 2)
    base = [1, -e/2]
    lo = hi = power(base, int(alpha))
    if alpha.denominator == 2:
        upper = sqrt_series([0, e/2], 6)
        lower = upper + [-(e/2)**7/(1-e/2)]
        lo, hi = product(lo, lower), product(hi, upper)
    g = product([e, -e], [d+e, -e])
    gp = [d+2*e, -2*e]

    def mass(w):
        return e*integral(product(w, power(g, 2)), alpha)

    def energy(w):
        return 2*e*e*integral(product(product(w, base), power(gp, 2)), alpha+1)
    assert energy(lo) > (k-1)*mass(hi)
    assert energy(hi) < L*(k-1)*mass(lo)
    pi = Q("3.14159")
    Z = [2, pi/2, Q(4, 3), 3*pi/8, Q(16, 15)][k-4]
    assert (2*c)**2*(1-c*c)**(k-1)*2**(k-4) < (C*Z*mass(lo))**2*(2*e)**(k-3)


def moments(k):
    # Upper polynomial for (1-x/2)^((k-4)/2).
    m = Q(k-4, 2)
    p = power([1, Q(-1, 2)], int(m))
    if k % 2:
        # sqrt(1-x/2) = sqrt(3/4)*sqrt(1-(2*x-1)/3).
        s = Q("0.866026")
        assert s*s > Q(3, 4)
        p = product(p, [s*t for t in sqrt_series([Q(-1, 3), Q(2, 3)], 5)])
    p = product([1, -1], p)
    return [[a*integral(power([1, -1], j), m+i) for i, a in enumerate(p)] for j in (2, 3, 4)]


def value(p, x):
    return sum(a*x**i for i, a in enumerate(p))


def bernstein(f, n):
    """Exact rational interpolation of a polynomial of degree at most n."""
    # Newton expansion in the basis binom(n*x, j), then power to Bernstein.
    row = [f(Q(i, n)) for i in range(n+1)]
    coeff = [0]*(n+1)
    term = [Q(1)]
    for j in range(n+1):
        for i, a in enumerate(term):
            coeff[i] += a*row[0]
        row = [b-a for a, b in zip(row, row[1:])]
        term = product(term, [Q(-j, j+1), Q(n, j+1)])
    assert value(coeff, Q(1, n+1)) == f(Q(1, n+1))
    return [sum(coeff[i]*comb(j, i)/comb(n, i) for i in range(j+1)) for j in range(n+1)]


def verify(f, n, cuts):
    """Bound every Bernstein coefficient on the listed intervals."""
    points = [Q(i, 100) for i in [0, *cuts, 100]]
    coeff = [w for l, r in zip(points, points[1:])
             for w in bernstein(lambda x: f(l+(r-l)*x), n)]
    assert min(coeff) > Q(1, 10**8)
    return len(coeff), min(coeff)


def downstream(k, a, b, L):
    # Paper 3b, Section 6 supplies lambda_B > 26.37461.
    root = Q([15874011, 17099760, 18171206, 19129312, 20000000][k-4], 10**7)
    p1 = Q("13.207710")
    assert root**3 >= k and p1**3 > 4**3*6**2
    first = Q("26.37461")
    f = first/(first+3*p1*(root-1)/4)
    rho = Q([899, 895, 890, 900, 920][k-4], 1000)
    if k > 4:
        assert f**3 > (a+b/k)*(rho+L*(1-rho)+Q(".0045"))**3
        return
    B, R, fk = Q("1.0322"), Q(".91292"), Q(".81925")
    assert f > fk and 2*f**3 > B**3
    assert fk**3 > (a+b/k)*(R+L*(1-R))**3
    assert (B-R)/(B-rho) > Q(".946")**2
    overlap = Q(".44")-Q("1.78")*(1+Q("1.13")**2-2*Q("1.13")*Q(".946"))
    mass = Q(".009")
    assert overlap > 0 and overlap**2 > 4*mass

    def roots(x):
        scale = 10**6
        i = isqrt(int(x*scale**2))
        return Q(i, scale), Q(i+1, scale)
    # The final tangent argument in Section 4, rounded outwards.
    c, q = Q(".15"), Q(".18")
    pi_lo, pi_hi = Q("3.14159"), Q("3.14160")
    lo, hi = Q(".18098"), Q(".18100")
    assert lo-lo**3/6+lo**5/120 < q < hi-hi**3/6
    angle = pi_lo/2-hi
    sine = roots(1-q*q)[1]
    C = 3*c/(1-c)**3
    Xlo = C*(1-c*c/3)**2*(angle-q*sine)/(2*pi_hi)
    Yhi = C*c*c/q*(sine-q*angle)/pi_lo
    L3 = (1+c/2)/(1-c)
    a1 = 3*((3+c)/2)**2
    vl, vh = roots(36/(5*(1-c))-a1)
    H = rho+L3*((4-rho)/3-rho)
    J = 3*(B-Q(".904"))*(L3-1)
    D = 3*(4-rho-3*B)/(4*B)*(roots(Q(1, 5))[1]+roots(2/(15*mass))[1])
    P = (fk/H)**3-Q(1, 2)+2*Xlo/3-13*Yhi/12-D*vh
    T = 3*(fk/H)**3*J/H-D*a1/(2*vl)
    assert P > Q(".0054") and T > Q(".078") and Yhi < Q(".0214")
    assert P-Yhi**2/(4*T) > Q(".0039")


def audit(k, aa, bb, cmax, lmax, poly):
    a, b, C, L = Q(aa, 10**6), Q(bb, 10**6), Q(cmax), Q(lmax)
    c, d = (Q(".6"), Q(1)) if k == 4 else (Q(".58"), Q(".68"))
    weights(k, c, d, C, L)
    p = [Q(x, 10**5) for x in poly]
    dp = [i*x for i, x in enumerate(p)][1:]
    m = Q(k-4, 2)
    J = moments(k)

    def gaps(u):
        h = 1-u
        B = c*c+(1-c*c)*h*h
        N = 2*c*(1-c*c)*h
        U = value(p, u)
        D = ((m+4)*U+u*value(dp, u))*B+6*(1-c*c)*h*u*U
        j2, j3, j4 = (value(row, u) for row in J)
        rhs = C*N*N*((d*B)**2*j2 + 2*d*B*N*u*j3 + (N*u)**2*j4)
        cap = B*(a*B*B+b*(2*c*c-B)**2)
        barrier = cap**2-u**(k+4)*U**2 if k % 2 else cap-u**(4+int(m))*U
        return B*D-rhs, barrier
    cuts = [[42, 74], [35, 74], [32, 55, 78, 85], [31, 81, 91], [30, 41, 83, 86]][k-4]
    n = max(8, 5+len(J[0]))
    r = k+12 if k % 2 else 8+int(m)
    count1, margin1 = verify(lambda u: gaps(u)[0], n, [68])
    count2, margin2 = verify(lambda u: gaps(u)[1], r, cuts)
    assert margin1 > Q([3000, 330, 63, 190, 41][k-4], 10**6)
    assert margin2 > Q([58000, 99, 560, 41, 900][k-4], 10**9)
    downstream(k, a, b, L)
    print("PASS k=%d, degrees %d and %d, %d intervals, %d coefficients, "
          "minimum coefficients %.5g and %.5g" %
          (k, n, r, len(cuts)+3, count1+count2, float(margin1), float(margin2)))
    return len(cuts)+3, count1+count2


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    counts = [audit(*row) for row in ROWS]
    assert tuple(map(sum, zip(*counts))) == (30, 376)
    print("PASS: 30 intervals, 376 rational coefficients and downstream bounds")

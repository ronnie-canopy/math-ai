"""Two-pole pairs with a rhombic lattice: genus two with contact 3, 4, 5 and 7 (notes/rhombic-contact.md, issue 381).

Periods 1 and 1/2 + i h, one real zero e of C, kappa < e. Notation and the sextic F from check_two_pole_contact.py.
Use a6 = L and a5 equal to the two leading coefficients of F in y^2 divided by 768 and 384 respectively.
Contact at the point w ~ -2 y^3 is 3 + 2 j if F has degree 6 - j.
A. Exact: resultant of the two conditions a6 = a5 = 0 after elimination of c.
B. Interval arithmetic: a unique zero of (a6, a5) in a small box (Krawczyk), with kappa < e and A = kappa - 2 c < 0.
Contact seven.
C. Interval arithmetic at h = 1/2 (g3 = 0, c = 2 pi): L changes sign, contact five. At h = 4/5: T > 0 for one kappa,
   T < 0 somewhere for another, L > 0 between, so T touches zero at some kappa between: contact four.
D. The differential operator with p = 0 at the point of B:
   Taylor coefficients of the band at zero by a Fourier matrix in 40 digits.
   The control has another h. These digits are not certified."""
import mpmath as mp
import sympy as sp
from check_two_pole_contact import G2, G3, K, c, exact_curve, y
from flint import arb, arb_mat, ctx

ctx.dps = 50
mp.mp.dps = 40
H0, K0 = '0.5629562922385735042829703', '-16.88442452946779446958642'


def eisenstein(h):
    """E2, E4, E6 at tau = 1/2 + i h as balls."""
    q = -(-2*arb.pi()*h).exp()
    e2, e4, e6, p = arb(0), arb(0), arb(0), arb(1)
    terms = 120
    for k in range(1, terms):
        p = p*q
        la = p/(1-p)
        e2, e4, e6 = e2+k*la, e4+k**3*la, e6+k**5*la
    # tail: |q| < 1/10, so the terms from k = 120 on sum to less than 10^-100
    assert abs(q) < arb(0.1)
    tail = arb(0, arb(10)**-60)
    return 1-24*(e2+tail), 1+240*(e4+tail), 1-504*(e6+tail)


def invariants(h):
    e2, e4, e6 = eisenstein(h)
    pi = arb.pi()
    return 4*pi**4/3*e4, 8*pi**6/27*e6, pi**2/3*e2


def derivatives(h):
    """d/dh of g2, g3, c by Ramanujan's equations, d/dh = -2 pi q d/dq."""
    e2, e4, e6 = eisenstein(h)
    pi = arb.pi()
    return (-2*pi*4*pi**4/3*(e2*e4-e6)/3, -2*pi*8*pi**6/27*(e2*e6-e4**2)/2, -2*pi*pi**2/3*(e2**2-e4)/12)


def functions(f):
    a6, a5 = f.coeff_monomial(y**12)/768, f.coeff_monomial(y**10)/384
    assert sp.expand(a6-(3*K**4+6*G2*K**2-12*G3*K-G2**2-24*c*(K**3-G3))) == 0
    args = (K, G2, G3, c)
    val = sp.lambdify(args, [a6, a5], 'math')
    grad = sp.lambdify(args, [[sp.diff(g, v) for v in args] for g in (a6, a5)], 'math')
    return a6, a5, val, grad


def elimination(a6, a5):
    phi = sp.solve(a6, c)[0]
    num = sp.factor(sp.numer(sp.together(a5.subs(c, phi))))
    want = (G2-3*K**2)*(G2**3-G2**2*K**2-8*G2*G3*K-13*G2*K**4-16*G3**2+56*G3*K**3+5*K**6)
    quot = sp.cancel(num/want)
    assert sp.simplify(quot/(G3-K**3)).is_number
    # on the first factor c = kappa/2, so A = 0
    assert sp.simplify(phi.subs(G2, 3*K**2)-K/2) == 0
    print('A. elimination of c exact')


def krawczyk(val, grad):
    h, k = arb(H0), arb(K0)
    rad = arb(10)**-18
    box = (h+arb(0, 1)*rad, k+arb(0, 1)*rad)

    def jac(x, z):
        g2, g3, cc = invariants(x)
        d2, d3, dc = derivatives(x)
        rows = grad(z, g2, g3, cc)
        return arb_mat([[r[1]*d2+r[2]*d3+r[3]*dc, r[0]] for r in rows])
    g2, g3, cc = invariants(h)
    mid = arb_mat([[v] for v in val(k, g2, g3, cc)])
    inv = jac(h, k).inv()
    inv = arb_mat([[inv[i, j].mid() for j in range(2)] for i in range(2)])
    one = arb_mat([[1, 0], [0, 1]])
    delta = arb_mat([[arb(0, 1)*rad], [arb(0, 1)*rad]])
    new = -(inv*mid)+(one-inv*jac(*box))*delta
    assert all(abs(new[i, 0]) < rad for i in range(2))
    g2, g3, cc = invariants(box[0])
    a = box[1]-2*cc
    disc = g2**3-27*g3**2
    assert disc < 0
    assert a < 0
    assert 4*box[1]**3-g2*box[1]-g3 < 0          # one real zero of C and C(kappa) < 0, hence kappa < e
    print('B. unique zero in the box of radius 1e-18 about h =', H0, ', kappa =', K0, '; A =', a.str(8))


def four_and_five(val, q0, r):
    g2, g3, cc = invariants(arb(1)/2)
    assert abs(g3) < arb(10)**-40
    assert abs(cc-2*arb.pi()) < arb(10)**-40
    low, high = val(arb(-60), g2, g3, cc)[0], val(arb(-1), g2, g3, cc)[0]
    assert low > 0 > high
    lo, hi = arb(-60), arb(-1)
    for _ in range(60):
        mid = ((lo+hi)/2).mid()
        if val(mid, g2, g3, cc)[0] > 0:
            lo = mid
        else:
            assert val(mid, g2, g3, cc)[0] < 0
            hi = mid
    five = val(lo.union(hi), g2, g3, cc)[1]
    assert not five.contains(0)
    print('C. h = 1/2: L changes sign at kappa =', lo.str(12, radius=False), 'where a5 is not zero')
    h = arb(4)/5
    g2, g3, cc = invariants(h)
    fq, fr = sp.lambdify((y, K, G2, G3, c), q0, 'math'), sp.lambdify((y, K, G2, G3, c), r, 'math')

    def tee(yy, k):
        t = k-yy*yy
        return fq(yy, k, g2, g3, cc)+8*yy*(-(4*t**3-g2*t-g3)).sqrt()*fr(yy, k, g2, g3, cc)
    k1, k2 = arb(3), arb(-60)
    # L > 0 on [k2, k1]
    steps = 400
    for i in range(steps):
        a, b = k2+(k1-k2)*i/steps, k2+(k1-k2)*(i+1)/steps
        assert val(a.union(b), g2, g3, cc)[0] > 0
    grid = [arb(i)/50 for i in range(-1000, 1001)]
    sgn = 1 if tee(arb(50), k2) > 0 else -1
    neg = [g for g in grid if sgn*tee(g, k1) < 0]
    assert neg
    return sgn, neg[0], neg[-1], g2, g3, cc


def positive_sextic(f, g2, g3, cc, k):
    """F > 0 for y^2 >= 0 at this kappa: all coefficients in Y after a subdivision, or by Sturm bounds with balls."""
    co = [sp.lambdify((K, G2, G3, c), f.coeff_monomial(y**(2*i)), 'math')(k, g2, g3, cc) for i in range(7)]
    todo, count = [(arb(0), arb(1))], 0
    # F(Y) for Y = S u/(1-u), homogenized: sum co_i (S u)^i (1-u)^(6-i) on [0, 1]
    scale = abs(k)
    while todo:
        a, b = todo.pop()
        u = a.union(b)
        m, d = (a+b)/2, (b-a)/2
        # mean value form

        def g(x):
            return sum(co[i]*(scale*x)**i*(1-x)**(6-i) for i in range(7))

        def dg(x):
            return sum(co[i]*scale**i*((i*x**(i-1)*(1-x)**(6-i) if i else 0)-((6-i)*x**i*(1-x)**(5-i) if i < 6 else 0))
                       for i in range(7))
        val = g(m)+dg(u)*d*arb(0, 1)
        count += 1
        assert count < 20000
        if not val > 0:
            todo += [(a, m), (m, b)]
    return count


def wp_mp(x, h):
    """Weierstrass function with periods 1 and 1/2 + i h."""
    tau = mp.mpc(.5, h)
    q = mp.exp(2j*mp.pi*tau)
    e2 = 1-24*sum(n*q**n/(1-q**n) for n in range(1, 60))
    tot = mp.mpc(0)
    for n in range(-30, 31):
        tot += (mp.pi/mp.sin(mp.pi*(x+n*tau)))**2
    return tot-mp.pi**2/3*e2


def fourier_coeffs(h, s, size):
    """Coefficients of wp(x - i s) + wp(x + i s) and of the difference, by the partial fraction series, 0 < s < h.
    (pi/sin(pi x))^2 = -4 pi^2 sum_{m > 0} m e^{2 pi i m x} for Im x > 0."""
    q = -mp.exp(-2*mp.pi*h)
    e2 = 1-24*sum(n*q**n/(1-q**n) for n in range(1, 80))
    up, dn = {}, {}
    for m in range(1, size+1):
        # sum over the lattice rows above and below: x = real + i s
        a = mp.exp(-2*mp.pi*m*s)
        r = q**m
        up[m] = -4*mp.pi**2*m*(a+a*r/(1-r))
        dn[m] = -4*mp.pi**2*m*(r/a)/(1-r)
    const = -mp.pi**2/3*e2
    return up, dn, const


def eigenvalue(mat, guess):
    """Rayleigh iteration for a real symmetric matrix from the constant mode, 50 digits, no certificate."""
    n = mat.nrows()
    vec, val = arb_mat([[1 if i == n//2 else 0] for i in range(n)]), guess
    for step in range(6):
        shifted = arb_mat([[mat[i, j]-(val if i == j else 0) for j in range(n)] for i in range(n)])
        new = shifted.solve(vec, algorithm='approx')
        size = max(abs(float(new[i, 0])) for i in range(n))
        vec = arb_mat([[(new[i, 0]/size).mid()] for i in range(n)])
        old, val = val, ((vec.transpose()*(mat*vec))[0, 0]/(vec.transpose()*vec)[0, 0]).mid()
        if step > 2 and abs(float(val-old)) < 1e-38:
            break
    return mp.mpf(val.str(45, radius=False))


def conv(x):
    return arb(mp.nstr(x, 48))


def energy(k, h, s, kappa, size):
    """Band through zero of H with p = 0, q1 = 3 (kappa - wp(x + i s) - wp(x - i s))."""
    up, dn, const = fourier_coeffs(h, s, 2*size)
    q1 = {m: conv(-3*(up[abs(m)]+dn[abs(m)])) for m in range(-2*size, 2*size+1) if m}
    q1[0] = conv(3*(kappa-2*const))
    n = 2*size+1
    t = [conv(2*mp.pi*(j-size)+k) for j in range(n)]
    # i (d^3 + q1 d + q1'/2) has the symbol xi^3 - q1 xi
    mat = arb_mat([[-q1[i-j]*(t[i]+t[j])/2+(t[i]**3 if i == j else 0) for j in range(n)] for i in range(n)])
    return eigenvalue(mat, conv(k*K_V))


K_V = mp.mpf(0)


def zero_p(h, kappa):
    """s with wp(2 i s) = kappa, 0 < 2 s < h."""
    lo, hi = mp.mpf('.05'), h
    for _ in range(120):
        mid = (lo+hi)/2
        if mp.re(wp_mp(mp.mpc(0, mid), h)) < kappa:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/4


def band_at_zero():
    global K_V
    out = []
    for name, h, k in (('contact 7', mp.mpf(H0), mp.mpf(K0)), ('control', mp.mpf('.62'), mp.mpf(K0))):
        s = zero_p(h, k)
        up, dn, const = fourier_coeffs(h, s, 90)
        x = mp.mpf('.173')
        tot = const+sum(up[m]*mp.expjpi(2*m*x)+dn[m]*mp.expjpi(-2*m*x) for m in up)
        assert abs(tot-wp_mp(mp.mpc(x, s), h)) < 1e-20
        # slope at zero from a small momentum, used as a starting value
        K_V = mp.mpf(0)
        small = mp.mpf('1e-6')
        K_V = energy(small, h, s, k, 45)/small
        ks = [mp.mpf(i)/5 for i in range(1, 8)]
        vals = [energy(kk, h, s, k, 45) for kk in ks]
        n = len(ks)
        co = mp.lu_solve(mp.matrix([[kk**(2*j+1) for j in range(n)] for kk in ks]), mp.matrix(vals))
        print(f'D. {name}: p = 0, h = {mp.nstr(h, 6)}, s = {mp.nstr(s, 10)}, coefficients of k, k^3, k^5, k^7:',
              [mp.nstr(co[i], 8) for i in range(4)])
        out.append(co)
    good, ctrl = out
    assert abs(good[1]) < 1e-3*abs(good[3])
    assert abs(good[2]) < 1e-3*abs(good[3])
    assert abs(ctrl[1]) > 1e2*abs(good[1])


def main():
    q0, r, f = exact_curve()
    a6, a5, val, grad = functions(f)
    elimination(a6, a5)
    krawczyk(val, grad)
    _, n0, n1, g2, g3, cc = four_and_five(val, q0, r)
    cnt = positive_sextic(f, g2, g3, cc, arb(-60))
    print(f'   h = 4/5: L > 0 on [-60, 3], F > 0 at kappa = -60 ({cnt} boxes), T of the other sign at kappa = 3 for y in [{float(n0)}, {float(n1)}]')
    band_at_zero()
    print('PASS')


if __name__ == '__main__':
    main()

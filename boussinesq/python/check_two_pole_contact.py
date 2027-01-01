"""Every band of the two-pole pairs of Proposition II.4.6 has contact at most three (notes/two-pole-contact.md, issue
379).

Curve w^2 = -C(kappa - y^2), lambda = 4 y^3 - 6 kappa y + 2 w, k_y = (w - 2 y z)/w, z = kappa - y^2 - mu,
mu = -2 zeta(1/2).
A. Exact: velocity formula, lambda_kk = T/(w - 2 y z)^3 with T = Q + 8 y w R, norm T T' = F(y^2) of degree six in y^2.
B. Exact, case (a): with kappa = e1 + H, y^2 = kappa - e3 + X, e2 - e3 = p, e1 - e2 = q,
   c = phi(e1) - eta all coefficients of F are > 0. phi(e1) = (p^2 + 16 p q + 16 q^2)/(24 (p + 2 q)).
C. Exact: E/K < (4 - m)(4 - 3 m)/(8 (2 - m)) by the Riccati equation, equivalent to c < phi(e1).
D. Exact, case (b): signs of the pole polynomial 4 A z^2 - 12 s z + r0 at the ends of the oval, and of the numerators.
E. Fourier matrices of H for (a) and (b): bands against the curve, velocities,
and the number and place of the inflections."""
import mpmath as mp
import numpy as np
import sympy as sp

y, w, z, K, G2, G3, c = sp.symbols('y w z kappa g2 g3 c')


def cub(t):
    return 4*t**3-G2*t-G3


def exact_curve():
    t = K-y**2
    rel = sp.Poly(w**2+cub(t), w)

    def diff(f):
        return sp.diff(f, y)+sp.diff(f, w)*y*(12*t**2-G2)/w       # 2 w w_y = 2 y C'(t)

    def red(f):
        return sp.expand(sp.rem(sp.Poly(sp.expand(f), w), rel).as_expr())
    lam, zz = 4*y**3-6*K*y+2*w, t+c
    ly, ky = diff(lam), 1-2*y*zz/w
    # velocity: v q = -6 (z - c) q + 6 y (y (r0 - 4 s z) - 2 w (A z - 2 s)), q = 4 y^2 z^2 - w^2
    m, s = -c, G2/12-c**2
    r0, a = cub(m), K+2*m
    q = 4*a*zz**2-12*s*zz+r0
    assert red(4*y**2*zz**2-w**2-q) == 0
    v = -6*(zz+m)*q+6*y*(y*(r0-4*s*zz)-2*w*(a*zz-2*s))
    assert red(sp.expand(sp.cancel(ly*w))*q-(w-2*y*zz)*v) == 0
    num = red(sp.cancel(sp.together((diff(ly)*ky-ly*diff(ky))*w**4)))       # = w (Q + 8 y w R)
    p0, q0 = sp.Poly(num, w).coeff_monomial(1), sp.Poly(num, w).coeff_monomial(w)
    r = sp.cancel(p0/(-8*y*cub(t)))
    assert sp.denom(sp.together(r)) == 1
    f = sp.Poly(sp.expand(q0**2+64*y**2*cub(t)*r**2), y)
    assert f.degree() == 12 and all(i % 2 == 0 for (i,) in f.monoms())
    # lambda_kk = N/k_y^3, N = (Q + 8 y w R)/w^3
    print('A. velocity, second derivative and the sextic in y^2: exact')
    return sp.expand(q0), sp.expand(r), f


def positive(f):
    x, h, p, q, eta = sp.symbols('X H p q eta')
    e3 = -(2*p+q)/3
    e2, e1 = e3+p, e3+p+q
    g2, g3 = sp.expand(-4*(e1*e2+e1*e3+e2*e3)), sp.expand(4*e1*e2*e3)
    k = sp.Symbol('kappa')
    lead = sp.Poly(f.coeff_monomial(y**12), c)
    phi = sp.factor(sp.solve(lead.as_expr(), c)[0].subs({k: e1, G2: g2, G3: g3}, simultaneous=True))
    num, den = p**2+16*p*q+16*q**2, 24*(p+2*q)
    assert sp.simplify(phi-num/den) == 0
    top = num-eta*den
    out = 0
    for i in range(7):
        co = sp.Poly(f.coeff_monomial(y**(2*i)), c)
        assert co.degree() <= 2
        hom = sum(co.coeff_monomial(c**j)*top**j*den**(2-j) for j in range(3))
        out += hom.subs({k: e1+h, G2: g2, G3: g3}, simultaneous=True)*(e1+h-e3+x)**i
    poly = sp.Poly(sp.expand(out), x, h, p, q, eta)
    assert len(poly.coeffs()) == 526 and all(a > 0 for a in poly.coeffs())
    pure = [mon for mon in poly.monoms() if mon[4] == 0 and mon[0] in (0, 6)]
    # strict positivity: at X = 0 and for the leading coefficient there is a term in H, p, q alone
    assert {mon[0] for mon in pure} == {0, 6}
    # the pole polynomial has A = kappa - 2 c > e1 - 2 phi(e1) = p^2/(4 (p + 2 q))
    assert sp.simplify(e1-2*num/den-p**2/(4*(p+2*q))) == 0
    print(f'B. case (a): {len(poly.coeffs())} coefficients, all positive')


def ratio(t):
    return mp.ellipe(t)/mp.ellipk(t)


def riccati():
    m = sp.Symbol("m")
    r = (4-m)*(4-3*m)/(8*(2-m))
    s = sp.factor(sp.diff(r, m)+(r**2-2*(1-m)*r+1-m)/(2*m*(1-m)))
    print('C. defect of the bound in the Riccati equation:', s)
    assert sp.simplify(s-9*m**3/(128*(1-m)*(2-m)**2)) == 0
    # equation itself, and c = D (E/K - (2 - m)/3), phi(e1) = D (16 - 16 m + m^2)/(24 (2 - m))
    assert sp.simplify(r-(2-m)/3-(16-16*m+m**2)/(24*(2-m))) == 0
    for x in (.1, .5, .9):
        val = ratio(x)
        assert abs(mp.diff(ratio, x)+(val**2-2*(1-x)*val+1-x)/(2*x*(1-x))) < 1e-10
        assert val < float(r.subs(m, x))


def case_b():
    a, b, d, h = sp.symbols('a b d h', positive=True)
    s, r0, big = (a*d+b*d-a*b)/3, 4*a*b*d, -(a+b)-h

    def q(x):
        return 4*big*x**2-12*s*x+r0
    assert sp.expand(q(-d)+4*h*d**2) == 0
    assert sp.expand(q(b)+4*b**2*(b+d)+4*h*b**2) == 0
    assert sp.expand(r0-4*s*b-sp.Rational(4, 3)*b*(2*a*d-b*d+a*b)) == 0
    print('D. case (b): the two poles lie on the oval between e3 and e2, both numerators are positive')


def lattice(size):
    ks = np.arange(1, 200)
    p = np.exp(-2*np.pi*size*ks)
    la = p/(1-p)
    g2 = 4*np.pi**4/3*(1+240*(ks**3*la).sum())
    g3 = 8*np.pi**6/27*(1-504*(ks**5*la).sum())
    return g2, g3, np.pi**2/3*(1-24*(ks*la).sum()), np.sort(np.roots([4, 0, -g2, -g3]).real)[::-1]


def wp(x, size):
    """Weierstrass function with periods 1 and i size."""
    tot = np.zeros_like(x, dtype=complex)
    for n in range(-30, 31):
        tot += (np.pi/np.sin(np.pi*(x+1j*n*size)))**2
    ns = np.arange(1, 60)
    return tot-np.pi**2/3+2*np.sum((np.pi/np.sinh(np.pi*ns*size))**2)


def fourier(case, size, kappa, s, q0, r):
    g2, g3, cc, e = lattice(size)
    num, x = 96, np.arange(96)/96
    cen = 1j*size/2 if case == 'a' else 0
    if case == 'b':
        s = 1j*s
    pole = wp(np.array([2*s]), size)[0].real
    assert (kappa > max(pole, e[0])) if case == 'a' else (kappa < min(pole, e[2]))
    u, v = wp(x+cen-s, size), wp(x+cen+s, size)
    b = np.sqrt(9*(wp(np.array([2*s]), size)[0]-kappa)+0j)
    q1, p = 3*(kappa-u-v), -1j*b*(u-v)
    assert max(abs(q1.imag).max(), abs(p.imag).max()) < 1e-7*(1+abs(q1).max())
    size_f = 24
    idx = np.arange(-size_f, size_f+1)
    f1, fp = np.fft.fft(q1.real)/num, np.fft.fft(p.real)/num
    m1, mp_ = f1[(idx[:, None]-idx) % num], fp[(idx[:, None]-idx) % num]

    def bands(k):
        # H = i (d^3 + q1 d/2 + d q1/2) + i q0, q0 = i p
        t = 2*np.pi*idx+k
        h = np.diag(t**3)-m1*(t[:, None]+t)/2-mp_
        return np.linalg.eigvalsh(h)
    ks = np.linspace(-np.pi, np.pi, 801)+1e-3
    lam = np.array([bands(k) for k in ks])
    fq, fr = sp.lambdify(y, q0.subs({K: kappa, G2: g2, G3: g3,
                                     c: cc})), sp.lambdify(y, r.subs({K: kappa, G2: g2, G3: g3, c: cc}))
    comps = []
    if case == 'a':
        lo, hi = np.sqrt(kappa-e[0]), np.sqrt(kappa-e[1])
        th = np.linspace(0, 2*np.pi, 4001)
        yy = (lo+hi)/2+(hi-lo)/2*np.cos(th)
        comps.append(('oval', yy, np.where(np.sin(th) >= 0, 1, -1)))
        yy = np.sqrt(kappa-e[2])*np.cosh(np.linspace(-3, 3, 4001))
        comps.append(('unbounded', yy, np.where(np.linspace(-3, 3, 4001) >= 0, 1, -1)))
    else:
        yy = np.sinh(np.linspace(-5, 5, 4001))
        comps.append(('unbounded', yy, np.ones(4001, int)))
    found = {}
    worst, count = 0, 0
    for name, yy, sg in comps:
        cv = 4*(kappa-yy**2)**3-g2*(kappa-yy**2)-g3
        ww = sg*np.sqrt(np.maximum(-cv, 0))
        val = fq(yy)+8*yy*ww*fr(yy)
        found[name] = int(np.sum(np.sign(val[1:-1])[1:] != np.sign(val[1:-1])[:-1]))
        la = 4*yy**3-6*kappa*yy+2*ww
        zz, a, ss, r0 = kappa-yy**2+cc, kappa-2*cc, g2/12-cc**2, -4*cc**3+g2*cc-g3
        q = 4*a*zz**2-12*ss*zz+r0
        vel = -6*(zz-cc)+6*yy*(yy*(r0-4*ss*zz)-2*ww*(a*zz-2*ss))/q
        # near a band edge two crossings fall into one step of the grid, so small velocities are left out
        ok = np.where((abs(la) < 3000) & (abs(ww) > 1e-3) & (abs(vel) > 5))[0]
        ok = ok[::max(1, len(ok)//25)]
        for i in ok:
            # every quasi-momentum of the grid with this energy, refined by bisection.
            # One of them has the slope of the curve
            count += 1
            j = np.argwhere((lam[1:]-la[i])*(lam[:-1]-la[i]) <= 0)
            best = np.inf
            for g, n in j:
                lo, hi = ks[g], ks[g+1]
                flo = bands(lo)[n]-la[i]
                for _ in range(40):
                    mid = (lo+hi)/2
                    if (bands(mid)[n]-la[i])*flo > 0:
                        lo = mid
                    else:
                        hi = mid
                h = 1e-4
                num_v = (bands(lo+h)[n]-bands(lo-h)[n])/(2*h)
                best = min(best, abs(abs(num_v)-abs(vel[i]))/(1+abs(vel[i])))
            worst = max(worst, best)
    print(f'E. case ({case}), tau = {size}i, kappa = {kappa}: velocity on the curve against Fourier {worst:.1e} at {count} points, sign changes {found}')
    assert worst < 2e-4
    assert count >= 25
    assert found == ({'oval': 2, 'unbounded': 0} if case == 'a' else {'unbounded': 0})


def main():
    q0, r, f = exact_curve()
    positive(f)
    riccati()
    case_b()
    fourier('a', 1.1, 14.7, .23, q0, r)
    fourier('a', 1.1, 7., .25, q0, r)
    fourier('b', 1.1, -6.8, .25, q0, r)
    fourier('b', 1.1, -10.9, .25, q0, r)
    print('PASS')


if __name__ == '__main__':
    main()

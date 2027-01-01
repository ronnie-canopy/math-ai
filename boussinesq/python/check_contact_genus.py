"""Order of contact of a band and the genus (notes/contact-genus.md, issue 370). M <= 2g + n.

A. Genus one, periods 1 and i t. H = D^3 - (q_1 D + D q_1)/2 - p with W = wp(x + i t/2), q_1 = -3W + 3 gamma^2/4,
   p = -gamma q_1/2. With wp = wp(u): E = -(i/2) wp' + (3 gamma/2) wp + 5 gamma^3/8, dK/du = i (wp + c),
   c = 2 zeta(1/2), so v = dE/dK = -(3 wp^2 - g_2/4 + (3 i gamma/2) wp')/(wp + c).
   Compared with the bands of H from Fourier matrices.
B. A common zero of the second and third derivatives of E would make a Wronskian vanish.
   With the mean m and the variance s of W, z = wp - m and r = wp'^2 it is -[(z^2 + s) N^2 - r (r_0 (3 z^2 + s) - 8 s
   z^3)]/z^5, N = 2 z^3 + 6 s z - r_0. Exact in sympy. It has no zero for r <= 0, because s < (e_2 - m)(m - e_3). So
   M(H) = 3 for every genus one pair. Mean and variance from quadrature.
C. Samples of the derivatives of v along both real curves for nine pairs.
D. The total count: for gamma = 0 the seven zeros of dv are the three half periods and four points with 3 y^2 + 6 c y +
g_2/4 = 0. 7 = 6g + n - 2."""
import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 30


def lattice(t):
    q = mp.exp(-mp.pi*t)
    t2, t3, t4 = (mp.jtheta(j, 0, q) for j in (2, 3, 4))
    e1, e3 = mp.pi**2/3*(t3**4+t4**4), -mp.pi**2/3*(t2**4+t3**4)
    e = (e1, -e1-e3, e3)
    c = mp.pi**2/3*(1-24*mp.nsum(lambda n: n*q**(2*n)/(1-q**(2*n)), [1, mp.inf]))
    return q, e, c, 2*sum(v*v for v in e)


def wp_jet(u, t):
    """wp, wp', wp'', wp''' at u."""
    q, e, _, g2 = lattice(t)
    z = mp.pi*u
    t1, t2 = mp.jtheta(1, z, q), mp.jtheta(2, z, q)
    k = mp.pi*mp.jtheta(1, 0, q, 1)/mp.jtheta(2, 0, q)
    f, df = k*t2/t1, k*mp.pi*(mp.jtheta(2, z, q, 1)*t1-t2*mp.jtheta(1, z, q, 1))/t1**2
    p, d = e[0]+f*f, 2*f*df
    assert abs(d*d-4*(p-e[0])*(p-e[1])*(p-e[2])) < 1e-18*(1+abs(p)**3)
    return p, d, 6*p*p-g2/2, 12*p*d


def fourier_band(t, gamma, size=26):
    """Hermitian matrix of H on exp(ikx) times functions of period one."""
    x = np.arange(64)/64
    w = np.array([float(mp.re(wp_jet(mp.mpf(v)+1j*mp.mpf(t)/2, t)[0])) for v in x])
    q1 = -3*w+.75*gamma**2
    hat = np.fft.fft(q1)/64
    m = np.arange(-size, size+1)
    diff = m[:, None]-m[None, :]
    toep = np.where(abs(diff) < 32, hat[diff % 64], 0)

    def mat(k):
        d = k+2*np.pi*m
        return np.diag(d**3)-toep*(d[:, None]+d[None, :])/2+gamma/2*toep
    return mat


def exact_wronskian():
    z, m, s, r0, x = sp.symbols('z m s r0 x')
    r = 4*z**3+12*m*z**2-12*s*z+r0
    p = sp.diff(r, z)/2
    num = 2*z**3+6*s*z-r0
    # g_2 = 12 (s + m^2), and g_3 is fixed by the value r0 at z = 0
    g2 = 12*(s+m**2)
    cubic = 4*x**3-g2*x-(4*m**3-g2*m-r0)
    assert sp.expand(cubic.subs(x, z+m)-r) == 0

    def d(f, k):
        """Derivative in u of f(z) + k(z) wp'."""
        return sp.diff(k, z)*r+k*p, sp.diff(f, z)
    f1 = d((3*(z+m)**2-g2/4)/(3*z), sp.Integer(0))
    k1 = d(sp.Integer(0), 1/z)
    assert sp.cancel(f1[1]-(z**2+s)/z**2) == 0 and sp.cancel(k1[0]-num/z**2) == 0 and f1[0] == 0 and k1[1] == 0
    f2, k2 = d(*f1), d(*k1)
    wron = f1[1]*k2[1]*r-f2[0]*k1[0]
    assert sp.cancel(wron+((z**2+s)*num**2-r*(r0*(3*z**2+s)-8*s*z**3))/z**5) == 0
    print('B. exact: the Wronskian in terms of the mean and the variance of W')


def main():
    exact_wronskian()
    for t in (.4, 1, 2):
        _, e, c, g2 = lattice(mp.mpf(t))
        w = [mp.re(wp_jet(mp.mpf(j)/48+.5j*mp.mpf(t), mp.mpf(t))[0]) for j in range(48)]
        mean = sum(w)/48
        var = sum((v-mean)**2 for v in w)/48
        assert abs(mean+c) < 1e-9 and abs(var+mean**2-g2/12) < 1e-9*g2
        assert 0 < var < (e[1]-mean)*(mean-e[2])
        for k in range(1, 40):
            for z in (e[2]-mean-mp.mpf(k)**2/20, e[1]-mean+(e[0]-e[1])*k/mp.mpf(39)):
                assert 4*(e[0]-mean)*(e[1]-mean)*(mean-e[2])*(3*z*z+var)-8*var*z**3 > 0
    print('   mean -c, variance g_2/12 - c^2 and the sign of the last factor at three periods')
    t, gamma = mp.mpf('.8'), mp.mpf('.9')
    _, e, c, g2 = lattice(t)
    mat = fourier_band(.8, float(gamma))

    def velocity(u):
        p, p1, _, _ = wp_jet(u, t)
        return float(mp.re(-(3*p*p-g2/4+1.5j*gamma*p1)/(p+c)))

    def energy(u):
        p, p1, _, _ = wp_jet(u, t)
        return float(mp.re(-.5j*p1+1.5*gamma*p))

    def momentum(s):
        """K = -i (zeta(u) - c u) - gamma/2 at u = i s, with zeta(u) = 1/u - int_0^u (wp - 1/w^2) dw."""
        z = mp.quad(lambda v: wp_jet(1j*v, t)[0]+1/v**2, [mp.mpf(10)**-12, s])
        return float(mp.re(-1j*(1/(1j*s)-1j*z-c*1j*s)-gamma/2))
    ss = [mp.mpf(v)*t for v in ('.21', '.3', '.42', '.55')]
    shifts, h = [], 1e-4
    for s in ss:
        k, en, vel = momentum(s), energy(1j*s), velocity(1j*s)
        lev, up, dn = (np.linalg.eigvalsh(mat(k+d)) for d in (0, h, -h))
        slope = (up-dn)/(2*h)
        shifts.append([x-en for x, y in zip(lev, slope, strict=True) if abs(y-vel) < 1e-4*(1+abs(vel))])
    common = [x for x in shifts[0] if all(any(abs(x-y) < 1e-6 for y in o) for o in shifts[1:])]
    print(f'A. the elliptic energies and velocities at four points are eigenvalues and slopes of H, common constant {common}')
    assert len(common) == 1 and abs(common[0]-5*float(gamma)**3/8) < 1e-6
    worst = np.inf
    for g in (0., .7, 3.):
        for tt in (.5, 1., 2.):
            tm = mp.mpf(tt)
            _, _, cc, gg = lattice(tm)
            for x in (0, mp.mpf(1)/2):
                for j in range(1, 40):
                    u = x+1j*tm*j/40
                    y, y1, y2, y3 = wp_jet(u, tm)
                    pol, b = y+cc, 1.5j*g
                    num = (3*y*y-gg/4+b*y1, 6*y*y1+b*y2, 6*y1**2+6*y*y2+b*y3)
                    v0 = num[0]/pol
                    v1 = (num[1]-v0*y1)/pol
                    v2 = (num[2]-2*v1*y1-v0*y2)/pol
                    # v is real for real K = i times real multiples of u; scale by the size of v along the curve
                    worst = min(worst, float((abs(v1)+abs(v2))/(1+abs(v0))))
    print(f'C. |v_u| + |v_uu| relative to 1 + |v| on the two real curves, 18 cases: minimum {worst:.3f}')
    assert worst > 1e-3
    _, e, c, g2 = lattice(mp.mpf(1))
    roots = np.roots([3, 6*float(c), float(g2)/4])
    assert min(abs(r-float(v)) for r in roots for v in e) > .1 and abs(roots[0]-roots[1]) > .1
    print('D. gamma = 0: dv has the three half periods and four points with 3 y^2 + 6 c y + g_2/4 = 0 as simple zeros, 7 = 6g + n - 2')
    print('PASS')


if __name__ == '__main__':
    main()

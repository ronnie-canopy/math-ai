"""Part IV, Theorem 5.5: the weights in Theorem 5.3(ii) cannot be lowered.

A fixed pair of compact support near 0 plus N copies r^2 Q(r x - X_m) of a bump at distances X_{m+1} - X_m = d.
In the variable s = k/r the transmission factor tends to const * T_Q(s)^N as r -> 0 and d -> infinity.
A. Error of this limit, for a nonresonant pair and for a resonant one (three real parameters of a bump pair adjusted by
Newton's method).
B. The weighted norm of the copies, with weight |x|^(1 - eps), tends to zero with r while N is fixed.
C. T_Q is not exp(i(a s + b)): size of (arg T_Q)'' on [0.8, 1.6],
and arg T_Q against the first term (int Q)/(3 s) for large s.
D. The multiplier T_Q^N on two packets: growth N^|1/p - 1/2|."""
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline

W = np.exp(2j*np.pi/3)


def bump(x, m, w):
    s = (x-m)/w
    if abs(s) >= 1:
        return 0., 0.
    f = np.exp(1-1/(1-s*s))
    return f, -2*s/(1-s*s)**2*f/w


def transfer(lam, q, p):
    """Canonical jets (u, u', u'' + q u/2) from -1 to 1."""
    def rhs(x, y):
        a, b = q(x), p(x)
        m = np.array([[0, 1, 0], [-a/2, 0, 1], [-1j*lam-1j*b, -a/2, 0]])
        return (m@y.reshape(3, 3)).ravel()
    return solve_ivp(rhs, (-1, 1), np.eye(3, dtype=complex).ravel(), method='DOP853', rtol=1e-12,
                     atol=1e-13).y[:, -1].reshape(3, 3)


def zero(x):
    return 0.


def well(x):
    return -3*bump(x, 0, 1)[0]                   # q_1 <= 0: no eigenvalues, simple spectrum


def potential(x):
    return 3*bump(x, 0, 1)[0]


def basis(s):
    z = s*np.exp(-1j*np.pi/6)
    th = z*np.array([1, W, W*W])
    return th, np.vander(th, 3, increasing=True).T


def through(m, s):
    """Transfer in the coefficients of exp(theta_j x), phases taken at the center."""
    th, v = basis(s)
    return np.exp(-th)[:, None]*np.linalg.solve(v, m@v)*np.exp(-th)[None, :]


def pair(par):
    return (lambda x: par[0]*bump(x, .1, .8)[0]), (lambda x: par[1]*bump(x, -.35, .6)[0]+par[2]*bump(x, .4, .55)[0])


def resonant():
    """psi_0 constant on the right: two complex conditions on the first column of the transfer at zero energy,
    three parameters."""
    par = np.array([12., 20., -20.])

    def f(v):
        c = transfer(0., *pair(v))[:, 0]
        return np.array([c[1].real, c[1].imag, c[2].real, c[2].imag])
    for _ in range(60):
        r = f(par)
        if abs(r).max() < 1e-11:
            break
        jac = np.column_stack([(f(par+1e-5*e)-f(par-1e-5*e))/2e-5 for e in np.eye(3)])
        step = np.linalg.lstsq(jac, -r, rcond=None)[0]
        par = par+step*min(1, 3/abs(step).max())
    return par, abs(f(par)).max()


def composite(par, r, d, n, s, mq):
    """D of the whole pair in the scaled variable."""
    scale = r**np.arange(3)
    m = transfer((r*s)**3, *pair(par))*scale[None, :]/scale[:, None]
    th, v = basis(s)
    c = np.exp(-th*r)*np.linalg.solve(v, m@v[:, 0])*np.exp(-th[0]*r)
    g = through(mq, s)
    for _ in range(n):
        c = g@(np.exp((th-th[0])*d)*c)          # the factor exp(theta_1 d) is removed at every step
        c = c*np.ones(3)
    return c[0]


def main():
    ss = np.linspace(.8, 1.6, 9)
    mq = [transfer(s**3, well, zero) for s in ss]
    dq = np.array([through(m, s)[0, 0] for m, s in zip(mq, ss, strict=True)])
    tq = dq.conj()/dq
    par, defect = resonant()
    print(f'   resonant parameters {np.round(par, 4)}, defect {defect:.0e}')
    assert defect < 1e-8 and abs(par).max() > 1
    for name, pr in (('nonresonant', np.array([1.4, 1., -2.])), ('resonant', par)):
        errs = []
        for r, d in ((.1, 6.), (.01, 12.), (.001, 24.)):
            t = np.array([composite(pr, r, d, 5, s, m) for s, m in zip(ss, mq, strict=True)])
            ratio = t.conj()/t/tq**5
            errs.append(abs(ratio-ratio.mean()).max())
        print(f'A. {name}: spread of T/T_Q^5 over s for (r, d) = (.1, 6), (.01, 12), (.001, 24):',
              *(f'{e:.1e}' for e in errs))
        assert errs[-1] < .02 and errs[-1] < errs[0]/5
    n, d, eps = 50, 24., .1
    mass = quad(well, -1, 1)[0]

    def weight(x):
        return (1+abs(x))**(1-eps)
    cost = [[sum(quad(lambda y, r=r, m=m, j=j: r**(1+j)*weight(((m+1)*d+y)/r)**(1+j)*abs(well(y)), -1, 1)[0]
                 for m in range(n))
             for r in (1e-6, 1e-20, 1e-40)] for j in (0, 1)]
    print('B. weighted norms of 50 copies for r = 1e-6, 1e-20, 1e-40: weight |x|^0.9 on q_1',
          *(f'{c:.1e}' for c in cost[0]),
          ', weight |x|^1.8 on p', *(f'{c:.1e}' for c in cost[1]))
    for c in cost:
        assert c[2] < .5*c[1] < .25*c[0]
    grid = np.linspace(.75, 1.65, 91)
    dd = np.array([through(transfer(s**3, well, zero), s)[0, 0] for s in grid])
    arg = CubicSpline(grid, np.unwrap(-2*np.angle(dd)))
    curv = arg(ss, 2)
    s = 60.
    far = through(transfer(s**3, well, zero), s)[0, 0]
    print(f'C. (arg T_Q)\'\' on [0.8, 1.6]: {curv.min():.3f} to {curv.max():.3f}; at s = 60 arg T_Q = {-2*np.angle(far):.5f}, '
          f'first term {mass/(3*s):.5f}')
    assert abs(-2*np.angle(far)*3*s/mass-1) < .05
    p_only = through(transfer(s**3, zero, potential), s)[0, 0]
    print(f'   p alone: arg T = {-2*np.angle(p_only):.3e}, first term {-mass/(3*s*s):.3e}')
    assert abs(-2*np.angle(p_only)*3*s*s/(-mass)-1) < .05
    a, b = .8, 1.6
    assert abs(curv).min() > .05
    k = np.linspace(a, b, 6001)
    chi = np.sin(np.pi*(k-a)/(b-a))**4*(k[1]-k[0])
    rows = []
    for n in (400, 800, 1600):
        reach = n*abs(arg(k, 1)).max()*1.5+200
        x = np.arange(-reach, reach, .7)

        def field(amp, x=x):
            return np.concatenate([np.exp(1j*np.outer(y, k))@amp for y in np.array_split(x, 1+len(x)//500)])
        plain, turned, back = field(chi), field(chi*np.exp(1j*n*arg(k))), field(chi*np.exp(-1j*n*arg(k)))
        rows.append((abs(turned).sum()/abs(plain).sum(), (abs(plain)**4).sum()**.25/(abs(back)**4).sum()**.25,
                     abs(plain).max()/abs(back).max()))
    slope = np.log2(np.array(rows[-1])/np.array(rows[-2]))
    print('D. growth exponents for p = 1, 4, infinity (1/2, 1/4, 1/2 predicted):', np.round(slope, 3))
    assert abs(slope-[.5, .25, .5]).max() < .06
    print('PASS')


if __name__ == '__main__':
    main()

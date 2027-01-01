"""Part IV, Theorem 5.3: distorted waves, L^p bounds and time decay for coefficients that decay at infinity.

The bounded solution is phi = -conj(psi chi_x - psi_x chi)/(sqrt(3)|k| D), with psi, chi the solutions that decay at the two ends.
Both come from initial value problems, so alpha = exp(-ikx) phi is computed without a boundary value problem.
A. alpha -> 1 at the left end and -> conj(D)/D at the right end, |alpha| bounded.
B. Variation of alpha(x, .) over 2^-8 <= |k| <= 2^5 for |x| <= 300: bounded in x, with and without a resonance at zero.
C. No resonance: |phi| <= C min(1, |k|(1 + |x|)). Resonance: phi(x, 0) is a nonzero bounded solution.
D. Coefficients of order x^-2 with an eigenvalue at k = -2/sqrt(3): D vanishes there, alpha stays smooth.
E. Local decay without resonance: t |K_t(x, y)|/((1 + |x|)(1 + |y|)) bounded; with a resonance t^(1/3)|K_t(0, 0)| tends to a constant.
Not tested: the L^p norms, and suprema over all x, y."""
import numpy as np
from check_moment_delay import slow
from check_resonant_moments import model
from parallel import pmap
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline

RES = model()
XS = np.array([-300., -100, -30, -10, -3, -1, 0, .7, 3, 10, 30, 100, 300])
NU, B = 1/np.sqrt(3), 0.23


def embedded(x):
    """check_decay_l1.py: tails of order x^-2, eigenvalue -8 nu^3."""
    r = 1/(1+x*x)
    t = NU+B*r
    q = (1+6*NU*B)*r+3*B*B*r*r+2*r**1.5
    p = 8*NU**3-2*(1-r)*t-2*t**3-6*B*x*x*r**2.5+r**1.5*t+2*B*r*r-8*B*x*x*r**3
    return q, p


PAIRS = (slow, RES, embedded)


def scaled(pair, theta, start, xs):
    """(u, u_x, v_3) exp(-theta x) at the points xs, ordered away from start."""
    def rhs(x, w):
        q, p = pair(x)
        u, v, t = w
        return [v-theta*u, t-q*u/2-theta*v, (theta**3-1j*p)*u-q*v/2-theta*t]
    s = solve_ivp(rhs, (start, xs[-1]), [1.+0j, theta, theta**2], method='DOP853', rtol=1e-11, atol=1e-14, t_eval=xs)
    assert s.success
    return s.y


def wave(job):
    """D followed by alpha at XS, for k = sign r."""
    kind, k = job
    r, z = abs(k), abs(k)*np.exp(-1j*np.sign(k)*np.pi/6)
    length = max(400., 24/r)
    a = scaled(PAIRS[kind], z, -length, XS)
    b = scaled(PAIRS[kind], -np.conj(z), length, XS[::-1])[:, ::-1]
    form = a[2]*b[0].conj()-a[1]*b[1].conj()+a[0]*b[2].conj()
    if r > .05:                                     # constancy of the form is lost to rounding far from both ends for large r|x|
        assert np.ptp(abs(form[4:9])) < 1e-6*r*r
    d = form[6]/(3*z*z)
    return np.r_[d, -np.conj(a[0]*b[1]-a[1]*b[0])/(np.sqrt(3)*r)/d]


def spectrum(kind, ks, alpha, ts, i, j):
    """Kernel at XS[i], XS[j] with the cutoff exp(-(k/2)^8), from alpha on +-ks."""
    g, wt = np.polynomial.legendre.leggauss(40)
    edges = np.linspace(ks[0], 3., 1201)
    x = (edges[:-1, None]+edges[1:, None])/2+g*(edges[1]-edges[0])/2
    wt = np.tile(wt, 1200)*(edges[1]-edges[0])/2
    x = x.ravel()
    out = 0
    for s, row in zip((1, -1), alpha, strict=True):
        f = CubicSpline(np.log(ks), row[:, i]*row[:, j].conj())(np.log(x))*np.exp(1j*s*x*(XS[i]-XS[j])-(x/2)**8)
        first = f[0] if kind else 0                 # the piece below ks[0]
        out = out+(np.exp(-1j*s*ts[:, None]*x**3)*f*wt).sum(1)+first*ks[0]
    return out/(2*np.pi)


def main():
    ks = 2.**np.arange(-8, 5.01, .125)
    jobs = [(kind, s*r) for kind in (0, 1) for s in (1, -1) for r in ks]
    near = -2*NU*(1+np.linspace(-.02, .02, 9)+1e-9)
    val = pmap(wave, jobs+[(2, k) for k in near])
    tab = val[:len(jobs)].reshape(2, 2, len(ks), -1)
    d, alpha = tab[..., 0], tab[..., 1:]
    big = ks > .25
    ends = max(abs(alpha[:, :, big, 0]-1).max(), abs(alpha[:, :, big, -1]-(d.conj()/d)[:, :, big]).max())
    print(f'A. alpha at the two ends against 1 and conj(D)/D: {ends:.1e}, sup |alpha| = {abs(alpha).max():.2f}')
    assert ends < 1e-3 and abs(alpha).max() < 6
    for kind, name in enumerate(('no resonance', 'resonance')):
        var = abs(np.diff(alpha[kind], axis=1)).sum(1).max(0)
        print(f'B. {name}: variation of alpha(x, .), larger of the two half-axes:', *(f'{v:.2f}' for v in var))
        assert var.max() < 12
    ratio = abs(alpha[0])/np.minimum(1, ks[None, :, None]*(1+abs(XS)))
    small = abs(alpha[1][:, 0, 4:9])
    print(f'C. no resonance: sup |phi|/min(1, |k|(1+|x|)) = {ratio.max():.2f}; resonance: |phi(x, 0)| for |x| <= 3:',
          *(f'{v:.2f}' for v in small[0]))
    assert ratio.max() < 12 and small.min() > .2
    row = val[len(jobs):]
    bend = abs(np.diff(row[:, 1:], 2, axis=0)).max()
    print(f'D. eigenvalue: |D| = {abs(row[4, 0]):.1e} at k = -2/sqrt 3, {abs(row[0, 0]):.1e} at distance 2%; '
          f'second differences of alpha {bend:.1e}, sup {abs(row[:, 1:]).max():.2f}')
    assert abs(row[4, 0]) < 1e-6 and bend < .05
    ts = np.array([10., 40, 160, 640])
    best = np.zeros(4)
    for i in range(2, 11):
        for j in range(2, 11):
            best = np.maximum(best, ts*abs(spectrum(0, ks, alpha[0], ts, i, j))/(1+abs(XS[i]))/(1+abs(XS[j])))
    loc = ts**(4/3)*abs(spectrum(0, ks, alpha[0], ts, 6, 7))
    res = ts**(1/3)*abs(spectrum(1, ks, alpha[1], ts, 6, 6))
    print('E. t |K_t|/((1+|x|)(1+|y|)), sup for |x|, |y| <= 30:', *(f'{v:.4f}' for v in best))
    print('   t^(4/3) |K_t(0, 0.7)|:', *(f'{v:.4f}' for v in loc), '  resonance, t^(1/3) |K_t(0, 0)|:', *(f'{v:.4f}' for v in res))
    assert best.max() < 3*best[0] and abs(res[-1]/res[-2]-1) < .1
    print('PASS')


if __name__ == '__main__':
    main()

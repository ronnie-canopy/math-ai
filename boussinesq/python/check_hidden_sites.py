"""Part V. Check prescribed zeros and insertion by symbolic differentiation,
then compare the full Green matrices by solving both differential equations.
Use canonical jets and the source jump. Cancel removable quotients at nodes,
and integrate the rescaled tail backwards to avoid subtracting large masses.
Finite tail truncation and three sites only. The infinite case is analytic.
"""

import numpy as np
import sympy as sp
from lax3 import g0, lagrange_form
from scipy.integrate import solve_ivp


def symbolic():
    x, energy = sp.symbols('x E', real=True)
    u, k, tau = (sp.Function(name)(x) for name in ('u', 'k', 'tau'))
    a = u**2
    q = -4*u.diff(x, 2)/u + 3*k**2
    p = -energy-3*k*a.diff(x, 2)/a-3*k.diff(x)*a.diff(x)/a-k.diff(x, 2)+k**3-q*k

    def diff(v):
        return v.diff(x).subs(tau.diff(x), -a**2)

    def jet(v):
        return diff(v)+sp.I*k*v

    for v, q1, pot in [(a, q, p), (a/tau, q-3*diff(a**2/tau), p-3*diff(k*a**2/tau))]:
        residual = sp.I*(jet(jet(jet(v)))+q1*jet(v)+diff(q1)*v/2)-(pot+energy)*v
        assert sp.cancel(residual) == 0


SITES = np.array([-1.3, .27, 1.8])
END = 17.


def integrate(rhs, start, stop, v):
    sol = solve_ivp(rhs, (start, stop), v, method='DOP853', rtol=4e-12,
                    atol=1e-13, max_step=.12, dense_output=True)
    assert sol.success
    return sol.sol


def model(b):
    x = sp.Symbol('x')
    kappa = np.sqrt(3)*abs(b)
    energy = -8*b**3
    w = sp.prod(sp.tanh(x-t) for t in SITES)
    h = 0
    for t in SITES:
        rest = sp.prod(sp.tanh(x-s) for s in SITES if s != t)
        d = kappa/2-float((rest.diff(x)/rest).subs(x, t))
        h += d*(x-t)*sp.exp(-4*(x-t)**2)*(rest/rest.subs(x, t))**2
    jets = sp.lambdify(x, [w, w.diff(x), w.diff(x, 2), w.diff(x, 3),
                            h, h.diff(x), h.diff(x, 2)], 'numpy', cse=True)
    for t in SITES:
        w0, dw, ddw, _, _, dh, _ = jets(t)
        assert abs(w0)+abs(ddw+(2*dh-kappa)*dw) < 1e-12 and abs(dw) > .2

    def tail_rhs(x, v):
        w, _, _, _, h, _, _ = jets(x)
        return 2*kappa*v-np.exp(4*h)*w**4

    tail = integrate(tail_rhs, END, -END, [1/(2*kappa)])

    def potential(x, alpha):
        w, dw, ddw, dddw, h, dh, ddh = jets(x)
        dg = dh-kappa/2
        ratio = ((ddw+2*dg*dw)/w if abs(w) > 1e-8 else
                 (dddw+2*ddh*dw+2*dg*ddw)/dw)
        k, dk = b*w*w, 2*b*w*dw
        q = -4*(ddh+dg**2+ratio)+3*k**2
        p = (-energy-3*b*((2*ddh+4*dg**2)*w*w+8*dg*w*dw+2*(dw**2+w*ddw))
             - 12*b*(dg*w*dw+dw**2)-2*b*(dw**2+w*ddw)+k**3-q*k)
        if alpha is None:
            return q, p
        weight = np.exp(4*h)/(tail(x)[0]+alpha*np.exp(2*kappa*x))
        r = weight*w**4
        dr = 4*dg*r+4*weight*w**3*dw+r**2
        return q-3*dr, p-3*(dk*r+k*dr)

    return potential


def green(z, pair):
    def flow(start, stop, v, energy):
        def rhs(x, y):
            q, p = pair(x)
            return [y[1], y[2]-q*y[0]/2, -1j*(energy+p)*y[0]-q*y[1]/2]
        return integrate(rhs, start, stop, v)

    r = (-1j*z)**(1/3)
    s = -r.conjugate()
    left = flow(-END, SITES[-1], [1, r, r*r], z)(SITES)
    right = flow(END, SITES[0], [1, s, s*s], z.conjugate())(SITES)
    result = np.empty((len(SITES), len(SITES)), complex)
    for j, t in enumerate(SITES):
        v, u = left[:, j], right[:, j]
        c = 1j*u[0].conjugate()/lagrange_form(v, u, 0.)
        result[:j+1, j] = c*left[0, :j+1]
        if j+1 < len(SITES):
            after = c*v-np.array([0, 0, 1j])
            result[j+1:, j] = flow(t, SITES[-1], after, z)(SITES[j+1:])[0]
    return result


def main():
    symbolic()
    assert max(abs(green(2j, lambda x: (0., 0.)).diagonal()-g0(2j))) < 1e-11
    for b in (-.42, .42):
        potential = model(b)
        assert abs(potential(-.6, 1)[0]-potential(-.6, 2)[0]) > 1e-3
        for z in (2j, 1+.7j):
            base = green(z, lambda x, pair=potential: pair(x, None))
            for alpha in (1., 2.):
                other = green(z, lambda x, pair=potential, a=alpha: pair(x, a))
                err = np.max(abs(base-other))
                print(f'b={b}, z={z}, alpha={alpha}, maximum error {err:.2e}')
                assert err < 1e-7
    print('ALL PASS')


if __name__ == '__main__':
    main()

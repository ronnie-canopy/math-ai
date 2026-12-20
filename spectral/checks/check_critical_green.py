"""I.4.9. One-sided simple tails and the diagonal Green function.

Check the flux calculation symbolically. Compare with constant cubics,
periodic ordinary jets in lax3 and a nonperiodic product of modified-jet
transfers just above the critical corner. At a step the ordinary second
derivative need not be continuous. The switching test checks the ODE
only. Finite sampling cannot prove the uniform angle bound.
"""
import lax3
import numpy as np
import sympy as sp
from scipy.linalg import expm


def exact():
    c, q, e, s, t, w, x, y, z = sp.symbols('c q e s t w x y z', real=True)
    i = sp.I
    # A jet normalized to u=1. Differentiate BEFORE using nullity.
    u, v, a = 1, s+i*t, x+i*w
    dv, da = a-q/2, -i*e-q*v/2
    flux = -2*sp.im(sp.conjugate(v)*a)-3*c*c*t-2*c**3
    dflux = (-2*sp.im(sp.conjugate(dv)*a+sp.conjugate(v)*da)
             -3*c*c*sp.im(sp.conjugate(v)*v+dv)-4*c**3*s)
    assert sp.expand(dflux-2*(e-2*c**3)*s+(3*c**2-q)*w) == 0
    on_null = flux.subs(x, (s*s+t*t)/2)
    assert sp.expand(on_null-(t*s*s+(t-2*c)*(t+c)**2-2*s*w)) == 0
    assert sp.expand(on_null.subs({s: 1, t: -c, w: -c-1})-(c+2)) == 0
    # At a constant-modulus limit with v/u = -ic, the third row
    # gives e=cq-c^3 by comparing imaginary parts.
    assert sp.expand(sp.im((da+i*c*a).subs({v: -i*c, s: 0, t: -c, x: q/2-c*c}))
                     -(-e+c*q-c**3)) == 0
    b = ((s*s+t*t)/2+i*w)*u+(x*x+y*y)/2-i*z-(s+i*t)*(x-i*y)
    assert sp.expand(2*sp.re(b)-(s-x)**2-(t-y)**2) == 0
    assert sp.expand(sp.im(b)-(w-z-t*x+s*y)) == 0


def flux(jet, c):
    u, v, a = jet
    return (-2*(v.conjugate()*a).imag-3*c*c*(u.conjugate()*v).imag
            -2*c**3*abs(u)**2)


def constant_cases():
    worst = 0.
    for q, p in ((0., 0.), (3., 7.), (-6., 5.)):
        edge = 2*(max(0., q)/3)**1.5
        for sign in (1, -1):
            for offset in (1e-5, .02, 1.):
                e = sign*(edge+offset)-p
                k = np.roots([1, 0, -q, -e-p])
                real = k[np.argmin(abs(k.imag))].real
                g = lax3.green_monodromy(e, 0., lax3.constant(q, p), period=.65)
                assert sign*g.real < 0 < g.imag
                # The scalar density is 1/(2 pi) times the reciprocal speed.
                worst = max(worst, abs(2*g.imag*(3*real**2-q)-1))
    assert worst < 2e-6
    print('worst relative cubic density error', worst)
    return worst


def periodic():
    # q in [-9,3], p in [6,10] or [-10,-6]. The upper effective
    # tail can include NEGATIVE energies. The reflected case is asymmetric in x.
    twopi = 2*np.pi
    worst = 0.
    for sign in (1, -1):
        pot = (lambda x: -3+6*np.cos(twopi*x), lambda x: -6*twopi*np.sin(twopi*x),
               lambda x, sign=sign: sign*(8+2*np.sin(twopi*x)),
               lambda x, sign=sign: -2*sign*twopi**2*np.sin(twopi*x))
        for e in (-3.999999*sign, 0., 1.5*sign):
            for x in np.arange(8)/8:
                ev, v = lax3.floquet(e, x, pot)
                assert abs(ev[0]) > 1.01 and abs(ev[2]) < .99 and abs(abs(ev[1])-1) < 1e-9
                q = pot[0](x)
                a, b = v[:, 0]/v[0, 0], v[:, 2]/v[0, 2]
                assert a[1].real > 0 > b[1].real
                assert max(sign*a[1].imag, sign*b[1].imag, sign*a[2].imag, -sign*b[2].imag) < 0
                g = 1j/lax3.lagrange_form(a, b, q)
                f = v[:, 1]
                norm = -lax3.lagrange_form(f, f, q).real
                assert norm > 0 and sign*g.real < 0 < g.imag
                worst = max(worst, abs(g-lax3.green_monodromy(e, x, pot)),
                            abs(2*g.imag-abs(f[0])**2/norm))
    assert worst < 2e-9
    print('periodic Green and density error', worst)
    return worst


def switching():
    rng = np.random.default_rng(547)
    c = 1.
    jet = np.array([1., 1-1j, 1-2j])
    low = 1.
    for n in range(600):
        q, e = (3., 2.+1e-7) if n % 3 else (rng.uniform(-14, 3), rng.uniform(2.1, 20))
        m = np.array([[0., 1., 0.], [-q/2, 0., 1.], [-1j*e, -q/2, 0.]])
        old = flux(jet, c)
        jet = expm(rng.uniform(.03, .6)*m)@jet
        assert flux(jet, c) > old > 0
        jet /= jet[0]
        assert abs(2*jet[2].real-abs(jet[1])**2) < 1e-10
        assert jet[1].real > 0 and max(jet[1].imag, jet[2].imag) < 0
        low = min(low, jet[1].real)
    return low


def main():
    exact()
    a, b, d = constant_cases(), periodic(), switching()
    print(f'ALL PASS cubic {a:.3g}, periodic {b:.3g}, min real slope {d:.3g}')


if __name__ == '__main__':
    main()

"""Finite-gap Schroedinger operators H = -d^2/dx^2 + q (velocity note, Theorem 9.7).

F(z,x) = prod (z - mu_j(x)), R(z) = prod (z - E_i), M = X F_*(H) + L with
    L = Q(x,H) + F_{zx}(x,H)/2 - sum_j j f_j(x) (d/dx) H^(j-1),   Q_x = F - F_*,
coefficients to the left of the powers of H. Claims tested:
    i[H,M] = -2i (d/dx) F_*(H) + i[H,L] = 2 P,  P commutes with H,
so that V = 2 P / F_*(H) is the limiting velocity and K = L / F_*(H) is a bounded correction to position.

A. Exact (sympy), one and two gaps, q an arbitrary solution of the stationary equation:
   i[H,M] is the self-adjoint operator of order 2g+1 with the coefficients of the KdV Lax pair,
   and it commutes with H modulo the stationary equation.
B. Lame potentials g(g+1) k^2 sn^2(x), g = 1, 2, in Bloch fibres: A + i[H,K] = V with V from the band derivative, and
   the integrated identity for the averaged velocity at t = -17, 1, 200.
C. Two gaps, distinct winding numbers: angle flow on the gaps. The angles and the integral of 1/F stay within a bounded
   distance of linear functions, F_* has one zero in each open gap, and Q stays bounded.
D. The same potential on the line: the wave identity M phi = F_*(E)(-i v dphi/dE - c phi) with c independent of x.
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.special import ellipj, ellipk


def part_a():
    x = sp.symbols("x")
    q = sp.Function("q")(x)

    def add(*ops):
        n = max(map(len, ops))
        return [sum((o[i] for o in ops if i < len(o)), sp.Integer(0)) for i in range(n)]

    def mul(a, b):                               # sum a_i d^i composed with sum b_j d^j
        out = [sp.Integer(0)]*(len(a)+len(b)-1)
        for i, u in enumerate(a):
            for j, v in enumerate(b):
                for l in range(i+1):
                    out[i-l+j] += sp.binomial(i, l)*u*sp.diff(v, x, l)
        return [sp.expand(c) for c in out]

    def scale(c, a):
        return [c*u for u in a]

    def com(a, b):
        return [sp.expand(c) for c in add(mul(a, b), scale(-1, mul(b, a)))]

    h = [q, sp.Integer(0), sp.Integer(-1)]
    c1, c2, s1, s2 = sp.symbols("c1 c2 s1 s2")   # F = z^g + ..., F_* = z^g + s1 z^(g-1) + ...
    for g in (1, 2):
        f = [q/2+c1, sp.Integer(1)] if g == 1 else \
            [-sp.diff(q, x, 2)/8+sp.Rational(3, 8)*q**2+c1*q/2+c2, q/2+c1, sp.Integer(1)]
        star = [s1, sp.Integer(1)] if g == 1 else [s2, s1, sp.Integer(1)]
        powers = [[sp.Integer(1)]]
        for _ in range(g):
            powers.append(mul(powers[-1], h))
        prim = [sp.Function(f"Q{j}")(x) for j in range(g)]
        rule = {sp.diff(prim[j], x): f[j]-star[j] for j in range(g)}
        fstar = add(*[scale(star[j], powers[j]) for j in range(g+1)])
        el = add(*[mul([prim[j]], powers[j]) for j in range(g)],
                 *[mul([sp.Rational(j, 2)*sp.diff(f[j], x), -j*f[j]], powers[j-1]) for j in range(1, g+1)])
        two_p = scale(sp.I, com(h, add(mul([x], fstar), el)))
        for _ in range(3):
            two_p = [sp.expand(c.subs({sp.diff(p, x, n+1): sp.diff(rule[sp.diff(p, x)], x, n)
                                       for p in prim for n in range(4, -1, -1)}).doit()) for c in two_p]
        while two_p[-1] == 0:
            two_p.pop()
        assert len(two_p) == 2*g+2 and sp.simplify(two_p[-1]) == -2*sp.I*(-1)**g
        assert not any(c.has(*prim) for c in two_p)
        assert not any(c.has(s) for c in two_p for s in (s1, s2))
        # [H, 2P] is multiplication by a multiple of the stationary equation.
        bracket = com(h, two_p)
        assert all(sp.simplify(c) == 0 for c in bracket[1:])
        # Riccati form: F''' - 4(q-z)F' - 2q'F at order z^0 is the stationary equation.
        stat = sp.diff(f[0], x, 3)-4*q*sp.diff(f[0], x)-2*sp.diff(q, x)*f[0]
        ratio = sp.simplify(bracket[0]/stat)
        assert ratio.is_number and ratio != 0
        print(f"A: g = {g}: i[H,M] has order {2*g+1}, is free of F_* and Q, and commutes with H by the stationary equation")


def lame(g, k2, modes=40):
    per = 2*ellipk(k2)
    n = 256
    xs = per*np.arange(n)/n
    sn = ellipj(xs, k2)[0]
    q = g*(g+1)*k2*sn**2
    freq = 2*np.pi*np.fft.fftfreq(n, per/n)

    def dx(f, m=1):
        return np.real(np.fft.ifft((1j*freq)**m*np.fft.fft(f)))

    edges = [k2, 1, 1+k2] if g == 1 else None
    if g == 2:
        s = np.sqrt(1-k2+k2**2)
        edges = [2*(1+k2)-2*s, 1+k2, 1+4*k2, 4+k2, 2*(1+k2)+2*s]
    tot = sum(edges)
    if g == 1:
        coef = [q/2-tot/2]
    else:
        e2 = sum(edges[i]*edges[j] for i in range(5) for j in range(i))
        c1 = -tot/2
        c2 = (e2-c1**2)/2
        coef = [-dx(q, 2)/8+3*q**2/8+c1*q/2+c2, q/2+c1]
    star = [np.mean(c) for c in coef]

    def prim(f):
        h = np.fft.fft(f-np.mean(f))
        h[1:] /= 1j*freq[1:]
        h[0] = 0
        return np.real(np.fft.ifft(h))

    size = 2*modes+1

    def mat(f):
        h = np.fft.fft(f)/n
        i = np.arange(size)
        return h[(i[:, None]-i[None, :]) % n]

    return per, edges, coef, star, [prim(c) for c in coef], [dx(c) for c in coef], mat(q), mat, modes


def part_b():
    for g, k2 in ((1, 0.6), (2, 0.5)):
        per, edges, coef, star, prim, der, qm, mat, modes = lame(g, k2)
        roots = np.sort(np.roots([1.0]+star[::-1]).real)
        for j in range(g):
            assert sorted(edges)[2*j+1] < roots[j] < sorted(edges)[2*j+2]
        eye = np.eye(2*modes+1)
        worst, size = 0.0, 0.0
        for theta in (0.3, 1.1, 2.6):
            d = 1j*np.diag((theta+2*np.pi*np.arange(-modes, modes+1))/per)
            h = -d@d+qm
            fs = star[0]*eye+(h if g == 1 else star[1]*h+h@h)
            if g == 1:
                el = mat(prim[0])-d
            else:
                # L = Q + F_zx/2 - F_z d/dx with coefficients on the left, F_z = f_1 + 2 z
                el = mat(prim[0])+mat(prim[1])@h+mat(der[1])/2-mat(coef[1])@d-2*d@h
            kk = el@np.linalg.inv(fs)
            a = -2j*d
            e, u = np.linalg.eigh(h)
            v = u@np.diag(np.real(np.diag(u.conj().T@a@u)))@u.conj().T
            low = u[:, :9]
            res = a+1j*(h@kk-kk@h)-v
            worst = max(worst, np.linalg.norm(low.conj().T@res@low, 2))
            size = max(size, np.linalg.norm(low.conj().T@(a-v)@low, 2))
            for t in (-17.0, 1.0, 200.0):
                phase = np.exp(1j*t*e)
                diff = e[:, None]-e[None, :]
                with np.errstate(all="ignore"):
                    avg = np.where(abs(diff) > 1e-9, (np.exp(1j*t*diff)-1)/(1j*diff), t)
                left = avg*(u.conj().T@a@u)-t*u.conj().T@v@u
                ku = u.conj().T@kk@u
                right = -(phase[:, None]*ku*phase.conj()[None, :]-ku)
                worst = max(worst, np.max(abs((left-right)[:9, :9])))
        assert worst < 1e-8 < size, (g, worst, size)
        print(f"B: {g} gap(s), k^2 = {k2}: |A + i[H,K] - V| <= {worst:.1e} on nine bands, |A - V| = {size:.2f}")


EDGES = np.array([0.0, 1.0, 1.7, 3.1, 4.4])


def speed(m):
    """Angular velocities of the two gap zeros."""
    lo, hi = EDGES[1::2], EDGES[2::2]
    rest = [np.prod([abs(m[j]-e) for e in EDGES if e not in (lo[j], hi[j])], axis=0) for j in range(2)]
    return [2*np.sqrt(u)/abs(m[0]-m[1]) for u in rest]


def flow(length, alpha0, energies=()):
    lo, hi = EDGES[1::2], EDGES[2::2]

    def mus(al):
        return (lo+hi)/2+(hi-lo)/2*np.cos(al)

    def rhs(_, y):
        m = mus(y[:2])
        out = [*speed(m), m[0], m[1], m[0]*m[1]]
        out += [1/((e-m[0])*(e-m[1])) for e in energies]
        return out

    y0 = [*alpha0, 0, 0, 0]+[0]*len(energies)
    xs = np.linspace(0, length, 40*int(length)+1)
    return xs, solve_ivp(rhs, (0, length), y0, t_eval=xs, rtol=1e-11, atol=1e-11, method="DOP853").y, mus


def spread(xs, f, tail):
    """Slope from a smooth (Hann) average of the increments, then the largest deviation on each half."""
    w = np.sin(np.pi*(np.arange(len(xs)-1)+0.5)/(len(xs)-1))**4
    slope = np.sum(w*np.diff(f))/np.sum(w)/(xs[1]-xs[0])
    dev = f-slope*xs
    half = len(xs)//2
    return slope, np.ptp(dev[:half]), np.ptp(dev[half:]) if tail else None


def part_c():
    xs, y, _ = flow(600, (0.4, 2.0), (0.5, 2.4, 6.0))
    names = ["angle 1", "angle 2", "int mu1", "int mu2", "int mu1 mu2", "int 1/F(0.5)", "int 1/F(2.4)", "int 1/F(6)"]
    out = [spread(xs, f, True) for f in y]
    for name, (_, first, second) in zip(names, out, strict=True):
        assert second < 1.15*first and first < 20, (name, first, second)
    star = [1, -(out[2][0]+out[3][0]), out[4][0]]
    roots = np.sort(np.roots(star))
    assert EDGES[1] < roots[0] < EDGES[2] and EDGES[3] < roots[1] < EDGES[4]
    other = flow(600, (3.0, 5.5))[1]
    again = [spread(xs, f, False)[0] for f in other[:5]]
    drift = max(abs(a-o[0]) for a, o in zip(again, out[:5], strict=True))
    assert drift < 1e-6
    print(f"C: winding ratio {out[0][0]/out[1][0]:.6f}; deviations from linear on [0,300] and [300,600] at most "
          f"{max(o[1] for o in out):.3f} and {max(o[2] for o in out):.3f}; zeros of F_* {roots.round(4)}; "
          f"slopes for another divisor differ by {drift:.0e}")
    return star, out


def part_d(star, out):
    """Use w = +-sqrt(R) with the sign of F, so that F/(2w) > 0 on every band."""
    s1, s2 = star[1], star[2]
    length, h = 40.0, 3e-4
    al0 = (0.4, 2.0)
    for en in (0.5, 2.2, 7.0):
        steps = [en+k*h for k in (-2, -1, 0, 1, 2)]
        xs, y, mus = flow(length, al0, steps)
        m = np.array([mus(a) for a in y[:2].T]).T
        waves = []
        for e, prim in zip(steps, y[5:], strict=True):
            f = (e-m[0])*(e-m[1])
            w = np.sign(f[0])*np.sqrt(np.prod(e-EDGES))
            waves.append(np.sqrt(f/(2*w))*np.exp(1j*w*prim))
        dot = (waves[0]-8*waves[1]+8*waves[3]-waves[4])/(12*h)
        phi = waves[2]
        f = (en-m[0])*(en-m[1])
        w = np.sign(f[0])*np.sqrt(np.prod(en-EDGES))
        width = (EDGES[2::2]-EDGES[1::2])/2
        dm = -width[:, None]*np.sin(y[:2])*np.array(speed(m))
        fx = -dm[0]*(en-m[1])-dm[1]*(en-m[0])
        rho = (fx/2+1j*w)/f
        fz, fzx = 2*en-m[0]-m[1], -dm[0]-dm[1]
        fs = en**2+s1*en+s2
        q_prim = (-(y[2]+y[3])-s1*xs)*en+(y[4]-s2*xs)
        v = 2*w/fs
        assert v > 0
        c = (xs*fs+q_prim+fzx/2-fz*rho)/fs+1j*v*dot/phi
        err = np.max(abs(c-c[0]))
        plain = xs+1j*v*dot/phi                  # control: position without the correction
        control = np.max(abs(plain-plain[0]))
        assert err < 1e-6 and control > 0.1, (en, err, control)
        print(f"D: E = {en}: the scalar c(E) varies by {err:.1e} for 0 < x < {length:.0f} (without L: {control:.2f}; velocity {v:.4f})")


def main():
    part_a()
    part_b()
    part_d(*part_c())
    print("ALL PASS")


if __name__ == "__main__":
    main()

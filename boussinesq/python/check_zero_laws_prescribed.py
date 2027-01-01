"""Prescribed size of the density of states at zero energy (Theorem XII.6.2, #238).

p = 0, q_1 = -4(Psi''/Psi + V), Psi = exp(tent of height n over a block of length 2n),
V >= 0 a bump at the seams between the blocks, n independent with P(n >= k) = g(exp(-4(k-1)))/g(1). Claim:
nu((-h,h)) is comparable to g(h).

(A) symbolic: Psi^2 solves L_3 u = 0 for q_1 = -4 Psi''/Psi;
    the kernel (y1(x)y2(t)-y2(x)y1(t))^2/2 has the jet (0,0,1) on the diagonal and solves the equation,
    for y2 = Psi int Psi^-2.
(B) numerical, with idealized cells (tents with corners: the potential Psi''/Psi + V of -d^2 + ... is 1 with point
    masses
    -2 at the wells and 2 + s at the seams). h int Im G_H(x,x,ih) dx over a block with given n, neighbours random, from
    the two positive definite jet matrices; average over n with the exact weights.
    For g(h) = h^theta the fitted exponent is compared with theta,
    and the ratio to g stays bounded for g(h) = log^-2(e/h).
(C) Theorem XII.6.1(iii), constant coefficients, orders 3 to 9: with a real symbol P(k) and nu the image of dk/(2 pi),
    the integral of log(1 + (t-E)^-2)/2 against nu equals Re w(E+i) - Re w(E), Re w = sum of the positive parts of -Im k
    over P(k) = lambda. At E = 0 for i d^n this is a closed form.
"""
from itertools import pairwise

import numpy as np
import sympy as sp
from scipy.integrate import quad

S_SEAM = 1.0
STEP = 0.25


def symbolic():
    x = sp.Symbol('x')
    psi, y2 = sp.Function('psi')(x), sp.Function('y')(x)
    pot = sp.diff(psi, x, 2)/psi
    q1 = -4*pot

    def l3(u):
        return sp.diff(u, x, 3)+q1*sp.diff(u, x)+sp.diff(q1, x)*u/2
    ok = sp.simplify(l3(psi**2)) == 0
    # products of two solutions of y'' = pot y
    rep = {sp.diff(y2, x, 2): pot*y2}
    e = l3(psi*y2)
    e = e.subs(sp.diff(y2, x, 3), sp.diff(pot*y2, x)).subs(rep)
    ok &= sp.simplify(e) == 0
    w = sp.symbols('w', positive=True)
    a, b, c, d = sp.symbols('a b c d')      # y1, y1', y2, y2' at t with a*d-b*c = w

    def k(u, v):
        return (u*c-v*a)**2/(2*w**2)
    X = sp.symbols('X')
    y1s, y2s = a+b*X, c+d*X                  # first order in x - t suffices for the second derivative at the diagonal
    ker = sp.expand(k(y1s, y2s))
    ok &= sp.simplify(ker.coeff(X, 0)) == 0 and sp.simplify(ker.coeff(X, 1)) == 0
    ok &= sp.simplify((2*ker.coeff(X, 2)).subs(d, (w+b*c)/a)) == 1
    return bool(ok)


def sym(T):
    a, b, c, d = T.ravel()
    return np.array([[a*a, 2*a*b, b*b], [a*c, a*d+b*c, b*d], [c*c, 2*c*d, d*d]])


def barrier(h, x):
    """Transfer of (X11, X12, X22) for L_3 g = h g with q_1 = -4 over a length x."""
    A = np.array([[0, 2, 0], [1, 0, 1], [h/2, 2, 0]], float)
    w, V = np.linalg.eig(A)
    return (V @ np.diag(np.exp(w*x)) @ np.linalg.inv(V)).real


WELL = sym(np.array([[1, 0], [-2.0, 1]]))
SEAM = sym(np.array([[1, 0], [2.0+S_SEAM, 1]]))


def entrance(h, sample, rng, blocks=60):
    """Normalized jet matrix just after a seam, from the blocks on the left.
    By reflection the same law serves on the right."""
    X = np.array([1.0, 0, 1.0])
    B = {}
    for n in sample(rng, blocks):
        if n not in B:
            b = barrier(h, n)
            B[n] = SEAM @ b @ WELL @ b
        X = B[n] @ X
        X /= X[0]
    return X


def block_mass(h, n, XL, XR):
    """h int Im G over the block; trapezoid on a grid."""
    m = round(n/STEP)
    E = barrier(h, STEP)

    def half(X):
        out = [X/X[0]]
        for _ in range(m):
            X = E @ X
            X = X/X[0]
            out.append(X)
        return out
    L, R = half(XL), half(XR)
    XLw, XRw = WELL @ L[-1], WELL @ R[-1]
    L2, R2 = half(XLw), half(XRw)            # beyond the well, seen from each side
    tot = 0.0
    for near, far in ((L, R2[::-1]), (R, L2[::-1])):
        vals = []
        for p, q in zip(near, far, strict=True):
            det = p[0]*p[2]-p[1]**2+q[0]*q[2]-q[1]**2
            vals.append(h/(2*(p[1]+q[1])**2+2*max(det, 0)))   # the right matrix is reflected: X12 changes sign
        v = np.array(vals)
        tot += STEP*(v.sum()-0.5*(v[0]+v[-1]))
    return tot


def expected(h, tail, nmax, rng, reps=40):
    ks = np.arange(1, nmax+2)
    pr = -np.diff(np.append(tail(ks), 0.0))
    pr = pr/pr.sum()

    def sample(r, size):
        return r.choice(ks, size=size, p=pr)
    num = 0.0
    for n, p in zip(ks, pr, strict=True):
        if p == 0:
            continue
        vals = [block_mass(h, n, entrance(h, sample, rng), entrance(h, sample, rng)) for _ in range(reps)]
        num += p*np.mean(vals)
    return num/np.sum(pr*2*ks)


def constant_coefficients(rng):
    """Largest error of the integrated identity over random real symbols and energies."""
    worst, several = 0.0, 0
    for n in (3, 5, 7, 9):
        for trial in range(4):
            c = np.zeros(n+1)
            c[0] = 1
            if trial:
                c[2:] = rng.normal(size=n-1)*2          # no term k^(n-1)
            en = 0.0 if not trial else rng.normal()

            def rew(lam, c=c):
                d = c.astype(complex)
                d[-1] -= lam
                im = np.roots(d).imag
                return -im[im < -1e-9].sum() if lam.imag == 0 else -im[im < 0].sum()
            d = c.copy()
            d[-1] -= en
            rts = np.roots(d)
            real = np.sort(rts[np.abs(rts.imag) < 1e-9].real) if trial else np.array([0.0])
            several += len(real) > 1

            def f(k, d=d):
                return 0.5*np.log1p(1/max(np.polyval(d, k)**2, 1e-300))/(2*np.pi)
            big = 6.0
            pts = np.unique(np.concatenate([[-big], real, np.linspace(-big, big, 25), [big]]))
            total = sum(quad(f, a, b, limit=400, epsabs=1e-11)[0] for a, b in pairwise(pts))
            total += quad(f, big, np.inf, epsabs=1e-12)[0]+quad(f, -np.inf, -big, epsabs=1e-12)[0]
            worst = max(worst, abs(total-(rew(en+1j)-rew(complex(en)))))
    return worst, several


def main():
    rng = np.random.default_rng(7)
    ok = symbolic()
    print('symbolic identities:', ok)
    err, several = constant_coefficients(np.random.default_rng(11))
    ok &= err < 1e-7 and several > 0
    print(f'XII.6.1(iii), 16 constant symbols, {several} with several real branches: largest error {err:.1e}')
    hs = [1e-3, 1e-5, 1e-7, 1e-9]
    for th in (0.15, 0.4, 0.7):
        v = [expected(h, lambda k, th=th: np.exp(-4*th*(k-1)), 14, rng) for h in hs]
        s = np.polyfit(np.log(hs), np.log(v), 1)[0]
        good = abs(s-th) < 0.05
        ok &= good
        print(f'g = h^{th}: h E Im G =', ' '.join(f'{x:.3e}' for x in v), f' exponent {s:.3f}',
              'ok' if good else 'FAIL')
    v = [expected(h, lambda k: 1.0/(1+4*(k-1))**2, 30, rng, 20)*np.log(np.e/h)**2 for h in hs]
    good = max(v)/min(v) < 3
    ok &= good
    print('g = log^-2(e/h): ratio =', ' '.join(f'{x:.3f}' for x in v), 'ok' if good else 'FAIL')
    print('ALL PASS' if ok else 'FAIL')
    raise SystemExit(0 if ok else 1)


if __name__ == '__main__':
    main()

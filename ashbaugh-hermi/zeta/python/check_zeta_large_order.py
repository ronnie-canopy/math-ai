"""Large-order constant beta(a) of the full coefficients C_n(a), notes/zeta-large-order.md:
   C_n(a) ~ (n-1)! pi^(-n-1) Re[beta(a) i^(n-1)]  (Borel poles at +-i pi; odd orders converge slowly).
Prepared for Lotfi Hermi. Floating point test, not a proof.
  check_zeta_large_order.py            formula against notes/zeta-whole-values.tsv (a = 1/2, 1)
  check_zeta_large_order.py A N        own coefficients at offset A (rational) up to order N
  check_zeta_large_order.py zeros      scan of |beta| for zeros on 0 < a <= 6"""
import sys
from functools import lru_cache

import mpmath as mp
import numpy as np
from flint import acb, arb, arb_series, ctx, fmpq

CUT = mp.mpf(40)


@lru_cache(None)
def setup():
    """Coefficients of T(z)=e^-z psi(sqrt(24z)) in sqrt z (signs removed), Airy zeros, E on a grid."""
    with mp.workdps(60):
        M = 640
        K = [mp.mpf(-1)/2, mp.mpf(1)/8]
        for k in range(2, M+1):
            K.append((3*k-4)*K[-1]/4+mp.fsum(K[j]*K[k-j] for j in range(1, k)))
        c = [abs(K[k])*4*mp.sqrt(mp.pi)*mp.mpf(12)**(mp.mpf(k)/2)/abs(mp.gamma(mp.mpf(3*k-1)/2)) for k in range(M+1)]
    zero = [-mp.airyaizero(k) for k in range(1, 50)]
    weight = [1/mp.airyai(-x, derivative=1)**2 for x in zero]
    # D(z)=T_-(z)-E(z) on Gauss nodes in s, z=s^6
    g, w = np.polynomial.legendre.leggauss(44)
    top = float(CUT)**(1/6)
    nodes = [((mp.mpf(float(x))+1)/2*top, mp.mpf(float(q))*top/2) for x, q in zip(g, w)]
    D = []
    for s, _ in nodes:
        with mp.workdps(60):
            t = mp.exp(-s**6)*mp.fsum(c[k]*s**(3*k) for k in range(M+1))
        D.append(t-mp.conj(bounce(s**6)))   # E continued from argument 3 pi down to 2 pi
    return zero, weight, nodes, D


def bounce(z):
    """One-bounce function E continued from argument pi UP to 2 pi, by its Airy integral through the saddle."""
    Y = mp.cbrt(12*z)*mp.expj(mp.pi/3)
    x = Y*Y/4
    # saddle to infinity at 120 degrees, and saddle to 0 to infinity at -75 degrees (right of all Airy zeros).
    # Airy values from ball arithmetic
    g, w = np.polynomial.legendre.leggauss(20)
    edge = [0, .5, 1, 1.5, 2, 3, 4, 5.5, 7, 9, 12, 16, 22, 32]

    def ray(x, d, edge=edge):
        out = mp.mpc(0)
        for lo, hi in zip(edge, edge[1:]):
            for u, q in zip(g, w):
                t = lo+(hi-lo)*(float(u)+1)/2
                v = x+d*t
                ai = acb(arb(str(v.real)), arb(str(v.imag))).airy_ai()
                ai = mp.mpc(ai.real.mid().str(20, radius=False), ai.imag.mid().str(20, radius=False))
                out += float(q)*(hi-lo)/2*mp.exp(-v*Y+Y**3/12-2*mp.log(ai))*d/1j
        return out
    r = float(abs(x))
    n = max(1, int(r/.7)+1)
    v = ray(x, mp.expj(2*mp.pi/3))+ray(mp.mpc(0), x/abs(x),
                                       [r*i/n for i in range(n+1)])-ray(mp.mpc(0), mp.expj(-5*mp.pi/12))
    # The upper continuation has sqrt(Y^3/12) = +i sqrt(z) exactly.
    # Evaluating a principal square root on the cut can flip sign with precision.
    return -mp.j*mp.sqrt(z)*mp.sqrt(3)/mp.pi**mp.mpf('1.5')*v


def beta(a):
    """F + i h - e^{2 pi i a} (1/Gamma(a)) int z^(a-1) (T_- - E) dz."""
    a = mp.mpf(a)
    zero, weight, nodes, D = setup()

    def near(X):
        z = X**3/12
        e = [mp.exp(-x*X-z) for x in zero]
        return 3*z**a/X*(2*mp.sqrt(mp.pi*X**3)*mp.fsum(e)
                        + 2j*mp.sqrt(3*z/mp.pi)*X*mp.fsum(q*v for q, v in zip(weight, e)))
    # X<x0: T from its power series, W integrated directly (its sum converges there as well)
    first = mp.quad(near, [.6, 1, 2, 3, 5, 8])
    x0 = mp.mpf('.6')
    z0 = x0**3/12
    from_series = mp.fsum((-1)**k*COEF(k)*mp.gammainc(a+mp.mpf(k)/2, 0, z0) for k in range(60))

    def small(X):   # contour form of W, entire in X
        z = X**3/12
        v = mp.quad(lambda t: mp.re(mp.expj(t*X)/mp.airyai(1j*t)**2), [0, 3, 8, 20, 45], maxdegree=5)
        return 3*z**a/X*2*mp.sqrt(3*z)/mp.pi**mp.mpf('1.5')*mp.exp(-z)*v
    g, w = np.polynomial.legendre.leggauss(14)   # X=u^4 removes the end singularity
    U = x0**mp.mpf('.25')
    W0 = 0
    for x, q in zip(g, w):
        u = (mp.mpf(float(x))+1)/2*U
        W0 += mp.mpf(float(q))*U/2*4*u**3*small(u**4)
    I = mp.gamma(a)+mp.fsum(q*6*s**(6*a-1)*(v-mp.exp(-s**6)) for (s, q), v in zip(nodes, D))
    return (from_series+first+1j*W0-mp.expj(2*mp.pi*a)*I)/mp.gamma(a)


@lru_cache(None)
def COEF(k):
    with mp.workdps(60):
        K = [mp.mpf(-1)/2, mp.mpf(1)/8]
        for n in range(2, k+1):
            K.append((3*n-4)*K[-1]/4+mp.fsum(K[j]*K[n-j] for j in range(1, n)))
        return abs(K[k])*4*mp.sqrt(mp.pi)*mp.mpf(12)**(mp.mpf(k)/2)/abs(mp.gamma(mp.mpf(3*k-1)/2))


def measured(C):
    """beta from C_0..C_N: Pade form of the Borel transform, re-expanded near i pi, pole coefficient."""
    with mp.workdps(60):
        b = [mp.mpf(C[n+1])/mp.factorial(n) for n in range(len(C)-1)]
        t1 = mp.mpc('.8', '2.7')
        d = mp.mpc(0, mp.pi)-t1
        N = 30
        M = (len(b)-1)//2

        def shift(p):
            c = [mp.mpc(x) for x in p]
            out = []
            for k in range(N):
                for i in range(len(c)-2, k-1, -1):
                    c[i] += t1*c[i+1]
                out.append(c[k])
            return out
        p, q = mp.pade(b[:2*M+1], M, M)
        p = shift(p)
        q = shift(q)
        r = []
        for n in range(N):
            r.append((p[n]-mp.fsum(q[j]*r[n-j] for j in range(1, n+1)))/q[0])
        s = [-r[n]*d**(n+1) for n in range(N)]
        est = []
        for last in (25, 29):
            for size in (5, 6, 7):
                A = mp.matrix(size, size)
                v = mp.matrix(size, 1)
                for i in range(size):
                    for j in range(size):
                        A[i, j] = mp.mpf(last-i+1)**(-j)
                    v[i] = s[last-i]
                est.append(mp.conj(2j*mp.pi*mp.lu_solve(A, v)[0]))
        re = sorted(x.real for x in est)
        im = sorted(x.imag for x in est)
        return mp.mpc(re[3], im[3]), max(re[4]-re[1], im[4]-im[1])


def coefficients(a, N):
    """C_0..C_N at rational offset a: Codex's exact polynomials times moments by ball arithmetic."""
    from check_zeta_whole import logzeros, rows
    ctx.prec = 576
    ctx.cap = 200
    A = arb
    pi = A.pi()
    z0 = A(16)/3
    M = 450
    aa = A(a)
    K = [A(-1)/2, A(1)/8]
    for k in range(2, M+1):
        K.append((3*k-4)*K[-1]/4+sum(K[j]*K[k-j] for j in range(1, k)))
    c = [(-1)**k*K[k]*4*pi.sqrt()*A(12)**(A(k)/2)/((3*A(k)-1)/2).gamma() for k in range(M+1)]
    g = [z0.gamma_lower(aa+A(i)/2) for i in range(M+2*N+1)]
    out = [sum(c[k]*g[k+2*j] for k in range(M)) for j in range(N+1)]
    roots = [-A.airy_ai_zero(i) for i in range(1, 161)]
    h = A(1)/50
    w = [2*h**(i+1)/(i+1) for i in range(0, ctx.cap, 2)]
    for panel in range(100):
        s = arb_series([2+(2*panel+1)*h, 1])
        z = s**6/12
        air = arb_series([0])
        for r in roots:
            air += (-r*s**2).exp()
        t = 12*pi.sqrt()*s**2*(-z).exp()*air*(aa*z.log()).exp()
        for j in range(N+1):
            out[j] += sum(x*t[2*i] for i, x in enumerate(w))
            t = t*z
    F = [o/aa.gamma() for o in out]
    res = [F[0]]
    for row in rows(N, a, logzeros(N)):
        res.append(sum(A(x)*y for x, y in zip(row, F)))
    return [r.str(50, radius=False) for r in res]


def compare(a, C):
    m, spread = measured(C)
    t = beta(a)
    err = abs(m-t)
    print('a=%s orders<=%d measured %s theory %s difference %.1e (fit spread %.1e)' % (
        mp.nstr(mp.mpf(a), 5), len(C)-1, mp.nstr(m, 8), mp.nstr(t, 8), err, spread), flush=True)
    assert err < max(4e-3, 2.5*spread) and spread < .03*max(1, abs(t))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    arg = sys.argv[1:]
    if arg and arg[0] == 'zeros':
        assert abs(beta('.0005')) < 2e-2
        prev = None
        for i in range(1, 61):
            a = mp.mpf(i)/10
            v = beta(a)
            print(mp.nstr(a, 3), mp.nstr(v, 7), '|beta|/a', mp.nstr(abs(v)/a, 6), flush=True)
            assert abs(v) > a/2
    elif arg:
        num, den = (arg[0].split('/')+['1'])[:2]
        compare(mp.mpf(num)/int(den), coefficients(fmpq(int(num), int(den)), int(arg[1])))
    else:
        import pathlib
        rowsin = [l.split('\t') for l in (pathlib.Path(__file__).parent.parent/'notes/zeta-whole-values.tsv').read_text(
            ).splitlines()[1:] if l and l[0] != '#']
        for key, a in (('1/2', '.5'), ('1', '1')):
            v = beta(a)
            for n in (60, 61, 80, 81, 99, 100):
                C = mp.mpf([r for r in rowsin if r[0] == key and int(r[1]) == n][0][2])
                x = C*mp.pi**(n+1)/mp.factorial(n-1)
                law = mp.re(v*1j**(n-1))
                print(key, n, 'C_n pi^(n+1)/(n-1)! =', mp.nstr(x, 6), ' law Re[beta i^(n-1)] =', mp.nstr(law, 6))
                if n % 2 == 0:
                    assert abs(x-law) < .25*abs(law)
    print('PASS')

"""Definite conserved quantities of the Gelfand-Dickey hierarchies (notes/coercive-energies.md, issue 374).

L = d^n + sum_{j <= n-2} v_j d^j with real coefficients of period 2 pi, H_M = mean of res L^(M/n). With theta = pi a/n,
rho = xi/(2 sin theta), b_a(xi) = sum_j v_j^(xi) (-rho e^{i theta})^j, the quadratic part of H_M is
   -(M/(2 n^2)) sum_{xi != 0} sum_{a=1}^{n-1} (-rho)^(M-2n+1) sin(M theta)/sin(theta) |b_a|^2  (+ zero modes).
A. Exact: this against the residue at infinity, n <= 6, rational data.
B. H_M from the symbol calculus of L^(1/n) on a grid, second difference at zero, against the formula, n = 2, 3, 4, 5.
C. Exact: the signs of sin(pi M a/n), a = 1..n-1, agree exactly for M = +-1 mod 2n; all n <= 12, one period of M.
D. H_(2n-1) is stationary along flows L_t = [P_m, L], P_m = (L^(m/n))_+, n = 3, 4, 5, with scaling as control.
   No time stepping. The linear flow at zero has imaginary frequencies (n = 4, m = 2).
E. The averaged determinant (z and -z) is definite for n = 3 and indefinite for n = 5, 7 (quadrature).
F. Remainder of H_(2n-1) after its quadratic part, divided by the cube of the norm sum |v_j|_(H^j),
for frequencies up to K <= 10."""
from itertools import pairwise

import numpy as np
import sympy as sp

GRID = 64
FREQ = np.fft.fftfreq(GRID, 1/GRID)


def dx(f, j=1):
    return np.fft.ifft((1j*FREQ)**j*np.fft.fft(f)) if j else f


def gbinom(p, j):
    out = 1.
    for i in range(j):
        out *= (p-i)/(i+1)
    return out


def mul(a, b, keep):
    """Product of symbols {power: function}, keeping powers >= keep."""
    out = {}
    for p, f in a.items():
        for q, g in b.items():
            for j in range(p+q-keep+1):
                c = gbinom(p, j)
                if c:
                    out[p+q-j] = out.get(p+q-j, 0)+c*f*dx(g, j)
    return out


def power(a, m, keep):
    """a^m for a of leading term d^s: intermediate products need powers down to keep - (remaining factors) s."""
    s = max(a)
    out = {0: np.ones(GRID, complex)}
    for i in range(m):
        out = mul(out, a, keep-(m-1-i)*s)
    return out


def operator(n, v):
    out = {n: np.ones(GRID, complex)}
    out.update({j: f.astype(complex) for j, f in enumerate(v)})
    return out


def root(n, v, terms):
    """L^(1/n) = d + u_1 d^-1 + ..., powers down to 1 - terms."""
    ell = operator(n, v)
    r = {1: np.ones(GRID, complex)}
    for i in range(1, terms+1):
        r[1-i] = np.zeros(GRID, complex)
        diff = ell.get(n-i, np.zeros(GRID))-power(r, n, n-i)[n-i]
        r[1-i] = diff/n
    return r


def energy(n, v, m):
    r = root(n, v, m+1)
    return np.mean(power(r, m, -1)[-1])


def formula(n, v, m):
    hat = [np.fft.fft(f)/GRID for f in v]
    tot = 0
    for i, xi in enumerate(FREQ):
        if xi == 0 or abs(xi) == GRID/2:
            continue
        for a in range(1, n):
            th = np.pi*a/n
            rho = xi/(2*np.sin(th))
            b = sum(h[i]*(-rho*np.exp(1j*th))**j for j, h in enumerate(hat))
            tot -= m/(2*n*n)*(-rho)**(m-2*n+1)*np.sin(m*th)/np.sin(th)*abs(b)**2
    return tot


def exact_residue():
    x = sp.Symbol('X')
    for n in range(2, 7):
        for m in range(n+1, 3*n+2):
            if m % n == 0:
                continue
            xi, s = sp.Rational(3, 2), m-n
            y = x-sp.I*xi
            v = [sp.Rational(j+2, 2*j+3)+sp.I*sp.Rational(1, j+2) for j in range(n-1)]
            f = sum(c*y**j for j, c in enumerate(v))*sum(sp.conjugate(c)*x**j for j, c in enumerate(v))
            num, den = sp.Poly(sp.expand(f*(x**s-y**s)), x), sp.Poly(sp.expand(x**n-y**n), x)
            rem = sp.rem(num, den)
            val = complex(sp.N(rem.coeff_monomial(x**(n-2))/den.LC(), 30))
            want = 0
            for a in range(1, n):
                th = np.pi*a/n
                rho = 1.5/(2*np.sin(th))
                b = sum(complex(c)*(-rho*np.exp(1j*th))**j for j, c in enumerate(v))
                want -= (-rho)**(m-2*n+1)*np.sin(m*th)/(n*np.sin(th))*abs(b)**2
            assert abs(val-want) < 1e-9*(1+abs(want)), (n, m, val, want)
    print('A. residue at infinity = sum over the n - 1 modes, n = 2..6, all M from n + 1 to 3 n + 1')


def rand(n, rng, size=3):
    x = 2*np.pi*np.arange(GRID)/GRID
    out = []
    for _ in range(n-1):
        f = np.zeros(GRID)
        for k in range(1, size+1):
            f += (rng.normal()*np.cos(k*x)+rng.normal()*np.sin(k*x))/k**2
        out.append(f)
    return out


def symbol_calculus():
    rng = np.random.default_rng(5)
    for n, ms in ((2, (3, 5, 7)), (3, (4, 5, 7)), (4, (5, 7, 9)), (5, (7, 9, 11))):
        v = rand(n, rng)
        res = []
        for m in ms:
            h = 1e-3
            e = [energy(n, [s*h*f for f in v], m) for s in (1, -1, 2, -2)]
            quad = (16*(e[0]+e[1])-(e[2]+e[3]))/(24*h*h)
            want = formula(n, v, m)
            assert abs(quad-want) < 1e-5*(1+abs(want)), (n, m, quad, want)
            res.append((m, float(np.round(want, 6))))
        print(f'B. n = {n}: quadratic part of H_M from L^(1/n) equals the formula, (M, value) =', res)


def signs():
    for n in range(2, 13):
        good = []
        for m in range(1, 2*n):
            # sin(pi m a/n) has the sign of 1 - 2 floor(m a/n mod 2), and is zero if n divides m a
            s = {0 if m*a % n == 0 else (1 if (m*a//n) % 2 == 0 else -1) for a in range(1, n)}
            if s in ({1}, {-1}):
                good.append(m)
        assert good == sorted({1, 2*n-1} | ({1, 3} if n == 2 else set()))
    print('C. sin(pi M a/n) has one strict sign for a = 1..n-1 exactly if M = 1 or -1 mod 2n, n = 2..12')


def bracket(p, ell, n):
    """Coefficients 0..n-2 of [P, L]."""
    a, b = mul(p, ell, 0), mul(ell, p, 0)
    c = {j: a.get(j, 0)-b.get(j, 0) for j in set(a) | set(b)}
    assert max(np.max(np.abs(f)) for j, f in c.items() if j > n-2) < 1e-6
    return [np.real(c.get(j, np.zeros(GRID))) for j in range(n-1)]


def flow(n, v, m):
    p = power(root(n, v, m), m, 0)
    return bracket(p, operator(n, v), n)


def conservation():
    rng = np.random.default_rng(7)
    for n, m, em in ((3, 2, 5), (4, 2, 7), (4, 3, 7), (5, 2, 9)):
        v = [.05*f for f in rand(n, rng, 2)]
        d = flow(n, v, m)
        h = 1e-4
        up, dn = (energy(n, [f+s*h*g for f, g in zip(v, d, strict=True)], em) for s in (1, -1))
        size = abs(energy(n, v, em))
        rate = abs(up-dn)/(2*h)/size
        # control: the same quantity along the coefficients themselves
        up, dn = (energy(n, [f*(1+s*h) for f in v], em) for s in (1, -1))
        ctrl = abs(up-dn)/(2*h)/size
        print(f'D. n = {n}: relative rate of H_{em} along the flow m = {m}: {rate:.1e}; along scaling: {ctrl:.2f}')
        assert rate < 1e-6
        assert ctrl > 1e-1
    # n = 4, m = 2: linearization at zero, frequency by frequency
    n, m = 4, 2
    cut = abs(FREQ) <= 10
    lin = np.zeros((GRID, n-1, n-1), complex)
    for j in range(n-1):
        e = [np.zeros(GRID) for _ in range(n-1)]
        delta = np.zeros(GRID)
        delta[0] = GRID
        delta = np.real(np.fft.ifft(np.fft.fft(delta)*cut))
        e[j] = 1e-7*delta
        g = flow(n, e, m)
        for i in range(n-1):
            lin[:, i, j] = np.where(cut, np.fft.fft(g[i])/np.where(cut, np.fft.fft(e[j]), 1), 0)
    freq = np.array([np.linalg.eigvals(a) for a in lin])
    print(f'   linear flow n = 4, m = 2: largest real part of the frequencies {np.max(np.abs(freq.real)):.1e}')
    assert np.max(np.abs(freq.real)) < 1e-2


def norm(n, v):
    return sum(np.sum((1+FREQ**2)**j*np.abs(np.fft.fft(f)/GRID)**2) for j, f in enumerate(v))


def coercive_constants():
    for n in (3, 4, 5, 6):
        a = np.arange(1, n)
        th = np.pi*a/n
        nodes = -np.exp(1j*th)/(2*np.sin(th))
        van = np.vander(nodes, n-1, increasing=True)
        sv = np.linalg.svd(van, compute_uv=False)
        print(f'   n = {n}: sum |b_a|^2 lies between {sv[-1]**2:.3g} and {sv[0]**2:.3g} times sum xi^(2j) |v_j|^2')
        assert sv[-1] > 1e-3


def remainder():
    """Mean-zero data, so that the formula is the whole quadratic part."""
    rng = np.random.default_rng(11)
    x = 2*np.pi*np.arange(GRID)/GRID
    for n in (2, 3, 4):
        worst = []
        for top in (2, 4, 7, 10):
            seen = 0
            for _ in range(12):
                v = []
                for j in range(n-1):
                    f = sum(rng.normal()*np.cos(k*x+rng.uniform(0, 6.3))/k**j for k in range(1, top+1))
                    v.append(f)
                size = np.sqrt(norm(n, v))
                v = [.3*f/size for f in v]
                seen = max(seen, abs(energy(n, v, 2*n-1)-formula(n, v, 2*n-1))/.3**3)
            worst.append(seen)
        print(f'F. n = {n}: largest remainder/norm^3 for frequencies up to 2, 4, 7, 10:',
              np.array2string(np.array(worst), precision=4))
        assert max(worst) < 1


def averaged(n):
    from scipy.integrate import quad
    signs_seen = set()
    for xi in (.3, 1., 3.):
        for par in (0, 1):
            js = list(range(par, n-1, 2))
            mat = np.zeros((len(js), len(js)))

            def f(k, j, xi=xi):
                k1, k2 = k+xi/2, k-xi/2
                return (2*k)**j*(1-(k1*k2)**n)/((k1**(2*n)+1)*(k2**(2*n)+1))
            for i, p in enumerate(js):
                for q, r in enumerate(js):
                    ed = [0, xi/2, xi/2+1, xi+10]
                    val = sum(quad(f, u, w, args=(p+r,), limit=200, epsabs=1e-13)[0] for u, w in pairwise(ed))
                    mat[i, q] = val+quad(f, ed[-1], np.inf, args=(p+r,), limit=200)[0]
            ev = np.linalg.eigvalsh(mat)*(1 if par == 0 else -1)
            signs_seen |= set(np.sign(ev).astype(int).tolist())
    return signs_seen


def cubic_integrals():
    """int (k+l)^j/((k^3-i)(l^3-i)) dk/(2 pi), l = k + xi, j = 0, 1, 2."""
    from scipy.integrate import quad
    for xi in (.4, 1.7, 5.):
        den = xi**4+3*xi**2+9
        want = (-2/den, 2j*(xi**2+3)/(3*den), 2*xi**2/(3*den))
        for j, w in enumerate(want):
            def f(k, j=j, xi=xi):
                return (2*k+xi)**j/((k**3-1j)*((k+xi)**3-1j))/(2*np.pi)
            ed = [-np.inf, -xi-3, -xi, 0, 3, np.inf]
            val = sum(quad(lambda k, f=f: f(k).real, u, v, epsabs=1e-12)[0]
                      + 1j*quad(lambda k, f=f: f(k).imag, u, v, epsabs=1e-12)[0] for u, v in pairwise(ed))
            assert abs(val-w) < 1e-9, (xi, j, val, w)
    print('E. n = 3: closed forms of the three integrals over the line')


def main():
    exact_residue()
    symbol_calculus()
    signs()
    coercive_constants()
    conservation()
    remainder()
    cubic_integrals()
    seen = {n: averaged(n) for n in (3, 5, 7)}
    print('E. signs of the averaged determinant form for real coefficients:', seen)
    assert seen[3] == {1} and seen[5] == {1, -1} == seen[7]
    print('PASS')


if __name__ == '__main__':
    main()

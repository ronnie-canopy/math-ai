"""Separate note isospectral_1_free_operator. Self-adjoint H = i d^3 + i p d + i d p + q with the Floquet spectrum of i d^3.

(A) Exact: H_t = [B, H], B = i(d^2 + 4p/3), on p_t = q_x, q_t = (p_xx + 4p^2)_x/3, and the one-mode solution.
(B) For rough random mean-zero p0 solve the half-line integral equation by iteration and form q0. Every fibre must
    have the eigenvalues (2 pi m + theta)^3. The fibres are Hermitian Fourier matrices, which use neither the flow
    nor the monodromy. Refinement in time and in frequency must reduce the error. Controls: the linearized q0 and q = 0.
(C) Two modes of opposite time direction, from the four-term exponential sum (Hirota form): also free spectrum.
(D) Theorem 1.2: the linear system for f with six modes and random signs. Free spectrum, real p and q, separation of
    the nodes, and one dominant entry in each 2 x 2 Schur complement S_n. Control: one mode of q with the wrong sign.
(E) Theorem 1.3: solve S_00 S_nn = S_0n S_n0 for the coefficients from random starts, with the entries selected by the
    signs prescribed at n <= 3 and S_n = 0 off the diagonal for n > 3. This uses neither the flow nor (D). One solution
    each time, with free spectrum. Also the adjoint symmetry of S_n and the size of its diagonal for rough p, q.

The size bound is |p0'| < 3 sqrt(3) pi^2/8 in L^2. The conserved integral of 3q^2 - p_x^2 + 8p^3/3 must vanish.
Trap: the time kernel exp(-a|t-s|) has a up to 4 pi^2 N^2/sqrt 3. Integrate it exactly against a piecewise linear
source on a graded grid. A uniform rule on a uniform grid misses the boundary layer at t = 0.
Floating point, not a certificate. The theorem is proved in the note.
"""

import itertools

import numpy as np
import sympy as sp

W = 2*np.pi
S3 = np.sqrt(3)


def exact():
    x, t = sp.symbols("x t", real=True)
    k = sp.symbols("k", positive=True)
    f, p, q = sp.Function("f")(x), sp.Function("p")(x, t), sp.Function("q")(x, t)

    def h(g):
        return sp.I*(g.diff(x, 3)+p*g.diff(x)+(p*g).diff(x))+q*g

    def b(g):
        return sp.I*(g.diff(x, 2)+sp.Rational(4, 3)*p*g)

    pt, qt = q.diff(x), (p.diff(x, 2)+4*p**2).diff(x)/3
    ht = sp.I*(pt*f.diff(x)+(pt*f).diff(x))+qt*f
    assert sp.expand((ht-b(h(f))+h(b(f))).doit()) == 0
    # One mode. Use c = cos kx, s = sin kx, E = exp(-k^2 t/sqrt 3) as polynomial generators.
    c, s, e = sp.symbols("c s e")
    tau = 1+2*e*c+4*e**2

    def dx(g):
        return g.diff(c)*(-k*s)+g.diff(s)*k*c

    def dt(g):
        return g.diff(e)*(-k**2*e/sp.sqrt(3))

    a, b1 = dx(tau)/tau, dt(tau)/tau
    u, v = sp.Rational(3, 2)*dx(a), sp.Rational(3, 2)*dx(b1)
    assert sp.cancel(sp.together(dt(u)-dx(v))) == 0
    r = sp.numer(sp.together(dt(v)-dx(dx(dx(u))+4*u**2)/3))
    assert sp.rem(sp.expand(r), s**2+c**2-1, s) == 0


def fibre_error(ph, qh, theta, size=70, keep=5):
    """ph, qh: dict or array of Fourier coefficients, index n = -N..N."""
    n = (len(ph)-1)//2
    m = np.arange(-size, size+1)
    kap = W*m+theta
    i = m[:, None]-m[None, :]
    inside = abs(i) <= n
    j = np.clip(i+n, 0, 2*n)
    a = np.where(inside, -ph[j]*(kap[:, None]+kap[None, :])+qh[j], 0)+np.diag(kap**3)
    assert np.max(abs(a-a.conj().T)) < 1e-9*np.max(abs(a))
    ev = np.linalg.eigvalsh(a)
    s = slice(size-keep, size+keep+1)
    return np.max(abs(ev[s]-np.sort(kap**3)[s]))


def stable_q(p0, steps, tmax=0.9):
    """Iterate the integral equation. p0: Fourier coefficients -N..N, real function, zero mean."""
    big = (len(p0)-1)//2
    n = np.arange(-big, big+1)
    a = W**2*n**2/S3
    t = np.concatenate([[0], np.geomspace(1e-7, tmax, steps)])
    h = np.diff(t)[:, None]
    z = a[None, :]*h
    small = z < 1e-3
    zz = np.where(small, 1, z)
    e = np.exp(-z)
    # int_0^h exp(-a(h-s)) (1-s/h, s/h) ds
    w1 = np.where(small, h*(0.5-z/3+z*z/8), h*(1-e*(1+zz))/zz**2)
    w0 = np.where(small, h*(1-z/2+z*z/6), h*(1-e)/zz)-w1
    grid = 4*big+4
    idx = n % grid

    def square(p):
        full = np.zeros((len(p), grid), complex)
        full[:, idx] = p
        v = np.fft.ifft(full, axis=1)*grid
        out = (np.fft.fft(v*v, axis=1)/grid)[:, idx]
        out[:, big] = 0
        return out

    decay = np.exp(-a[None, :]*t[:, None])
    p = decay*p0
    for _ in range(60):
        f = square(p)
        left = np.zeros_like(f)
        right = np.zeros_like(f)
        for k in range(1, len(t)):
            left[k] = e[k-1]*left[k-1]+w1[k-1]*f[k-1]+w0[k-1]*f[k]
        for k in range(len(t)-2, -1, -1):
            right[k] = e[k]*right[k+1]+w1[k]*f[k+1]+w0[k]*f[k]
        new = decay*p0+2/S3*(left+right-decay*right[0])
        change = np.max(abs(new-p))
        p = new
        if change < 1e-14:
            break
    else:
        raise AssertionError("no convergence")
    q0 = 1j*W*n*(p0/S3-4/3*right[0])
    return q0


def rough(big, rate, size, seed=3):
    r = np.random.default_rng(seed)
    n = np.arange(1, big+1)
    c = n**(-rate)*np.exp(2j*np.pi*r.random(200)[:big])
    c *= size/np.sqrt(2*np.sum((W*n*abs(c))**2))        # size = norm of p0' in L^2
    return np.concatenate([c[::-1].conj(), [0], c])


def rough_test():
    n0 = 3*S3*np.pi**2/8
    for size in (0.5*n0, 0.98*n0, 4*n0):          # the last one is beyond the bound of the theorem
        errors = []
        for big, steps in ((6, 300), (12, 600), (24, 1200)):
            p0 = rough(24, 1.55, size)
            p0[abs(np.arange(-24, 25)) > big] = 0
            p0 = p0[24-big:24+big+1]
            # keep the harmonics generated by the square: pad the unknown, not the data
            pad = np.zeros(2*(big+24)+1, complex)
            pad[24:24+2*big+1] = p0
            q0 = stable_q(pad, steps)
            n = np.arange(-big-24, big+25)
            err = max(fibre_error(pad, q0, th) for th in (0., 0.9, np.pi))
            lin = max(fibre_error(pad, 1j*W*n*pad/S3, th) for th in (0., 0.9, np.pi))
            zero = max(fibre_error(pad, 0*pad, th) for th in (0., 0.9, np.pi))
            errors.append(err)
            y = W*n*pad
            cube = np.convolve(np.convolve(pad, pad), pad)[3*(big+24)].real
            terms = 3*np.sum(abs(q0)**2), np.sum(abs(y)**2), 8/3*cube
            assert abs(terms[0]-terms[1]+terms[2]) < 1e-5*terms[1]
            print(f"|p0'|={size:.3f} modes<={big:2d} steps={steps:4d}: eigenvalue error {err:.2e}"
                  f"   linearized q0 {lin:.2e}   q=0 {zero:.2e}")
            assert err < 1e-2*lin and err < 1e-2*zero
        assert errors[-1] < 1e-6


def two_modes(k1, k2, s1, s2, c1, c2, points=512):
    """p, q at t=0 from exponentials i k x + w t with w = -s k^2/sqrt3 and pair factors."""
    waves = [(W*k1, -s1*(W*k1)**2/S3, c1), (-W*k1, -s1*(W*k1)**2/S3, c1),
             (W*k2, -s2*(W*k2)**2/S3, c2), (-W*k2, -s2*(W*k2)**2/S3, c2)]
    x = np.arange(points)/points
    d = {ab: np.zeros(points, complex) for ab in ((0, 0), (1, 0), (2, 0), (0, 1), (1, 1))}
    for r in range(5):
        for sub in itertools.combinations(waves, r):
            c = 1.
            for u in sub:
                c *= u[2]
            for u, v in itertools.combinations(sub, 2):
                c *= -((u[1]-v[1])**2-(u[0]-v[0])**4/3)/((u[1]+v[1])**2-(u[0]+v[0])**4/3)
            k, w = sum(u[0] for u in sub), sum(u[1] for u in sub)
            for a, b in d:
                d[a, b] += c*(1j*k)**a*w**b*np.exp(1j*k*x)
    tau = d[0, 0].real
    assert np.max(abs(d[0, 0].imag)) < 1e-12 and np.min(tau) > 0.05
    p = 1.5*(d[2, 0]/tau-(d[1, 0]/tau)**2)
    q = 1.5*(d[1, 1]/tau-d[1, 0]*d[0, 1]/tau**2)
    big = 100
    j = np.arange(-big, big+1) % points
    return (np.fft.fft(p.real)/points)[j], (np.fft.fft(q.real)/points)[j]


def branch(c, sigma, big=90, points=512):
    """p, q (Fourier coefficients) from f = (1+K)^(-1) c e at t = 0, with c_{-n} = conj(c_n)."""
    om = np.exp(2j*np.pi/3)
    n = np.r_[np.arange(1, len(c)+1), -np.arange(1, len(c)+1)]
    k, amp, s = W*n, np.r_[c, np.conj(c)], np.r_[sigma, sigma]
    zeta = np.where(s > 0, -k*om**2, k*om)/S3
    eta = np.where(s > 0, -k*om, k*om**2)/S3
    g = zeta[:, None]-eta[None, :]
    assert np.min(abs(g)) > W/S3*(1-1e-12)
    g = 1/g
    w = -s*k**2/S3
    assert np.allclose(1j*(zeta**2-eta**2), w) and np.allclose(zeta-eta, 1j*k)
    u, ut = [], []
    for x in np.arange(points)/points:
        e = amp*np.exp(1j*k*x)
        a = np.eye(len(n))+e[:, None]*g
        f = np.linalg.solve(a, e)
        u.append(f.sum())
        ut.append(np.linalg.solve(a, w*e*(1-g@f)).sum())
    u, ut = np.array(u), np.array(ut)
    assert max(abs(u.imag)) < 1e-10*max(abs(u)) and max(abs(ut.imag)) < 1e-10*max(abs(ut))
    m = np.arange(-big, big+1)
    uh, q = np.fft.fft(u.real)[m]/points, 1.5*np.fft.fft(ut.real)[m]/points
    assert abs(uh[big]) < 1e-12 and abs(q[big]) < 1e-10
    return 1.5j*W*m*uh, q


def schur(p, q, n, size=70):
    """S_n: L = d^3+2p d+p'-iq with multiplier exp(eta), energy eta^3, on the modes 0 and n."""
    big = (len(p)-1)//2
    eta = W*n*np.exp(4j*np.pi/3)/S3
    j = np.arange(-size, size+1)
    mu = eta+1j*W*j
    i = j[:, None]-j[None, :]
    at = np.clip(i+big, 0, 2*big)
    v = np.where(abs(i) <= big, p[at]*(mu[:, None]+mu[None, :])-1j*q[at], 0)
    d = 1j*W*j*(3*eta**2+3j*eta*W*j-(W*j)**2)
    a = np.array([size, size+n])
    b = np.setdiff1d(np.arange(2*size+1), a)
    return v[np.ix_(a, a)]-v[np.ix_(a, b)]@np.linalg.solve(np.diag(d[b])+v[np.ix_(b, b)], v[np.ix_(b, a)])


def real_series(half):
    return np.r_[np.conj(half[::-1]), 0, half]


def branches_test(r):
    for _ in range(4):
        c = 0.45*np.exp(2j*np.pi*r.random(6))*np.arange(1, 7)**-2.5
        s = r.choice([1, -1], 6)
        p, q = branch(c, s)
        err = max(fibre_error(p, q, th, size=80) for th in (0., 0.9, np.pi))
        wrong = q.copy()
        wrong[[89, 91]] *= -1
        ctrl = fibre_error(p, wrong, 0.9, size=80)
        ratio = 0
        for n in range(1, 7):
            m = schur(p, q, n)
            main_entry, other = (m[0, 1], m[1, 0]) if s[n-1] > 0 else (m[1, 0], m[0, 1])
            ratio = max(ratio, max(abs(m[0, 0]), abs(m[1, 1]), abs(other))/abs(main_entry))
        assert abs(schur(p, q, 9)).max() < 1e-10
        print(f"signs {s}: eigenvalue error {err:.2e}   one wrong sign {ctrl:.2e}   minor/main entry {ratio:.3f}")
        assert err < 1e-6 and ctrl > 1e-3 and ratio < 0.3


def nilpotent_test(r, modes=16):
    k = W*np.arange(1, modes+1)
    for _ in range(3):
        s = r.choice([1, -1], 3)
        beta = 1.2*np.exp(2j*np.pi*r.random(3))*np.array([1, 0.8, 0.5])
        found = []
        for _ in range(3):
            ph, qh = np.zeros(modes, complex), np.zeros(modes, complex)
            small = beta*r.random(3)*np.exp(2j*np.pi*r.random(3))
            for it in range(60):
                m = [schur(real_series(ph), real_series(qh), n, size=40) for n in range(1, modes+1)]
                if it:
                    small = np.array([m[i][0, 0]*m[i][1, 1]/beta[i] for i in range(3)])
                low, up = np.zeros(modes, complex), np.zeros(modes, complex)
                low[:3], up[:3] = np.where(s > 0, small, beta), np.where(s > 0, beta, small)
                a = low-np.array([m[i][1, 0] for i in range(modes)])-(k/S3*ph+1j*qh)
                b = np.conj(up-np.array([m[i][0, 1] for i in range(modes)]))-(k/S3*ph-1j*qh)
                pn, qn = -(a+b)*S3/(2*k), (b-a)/2j
                step = max(abs(pn-ph).max(), abs(qn-qh).max())
                ph, qh = pn, qn
                if step < 1e-13:
                    break
            else:
                raise AssertionError("no convergence")
            found.append(np.r_[ph, qh])
        p, q = real_series(ph), real_series(qh)
        spread = max(abs(f-found[0]).max() for f in found)
        err = max(fibre_error(p, q, th) for th in (0., 0.9, np.pi))
        ctrl = fibre_error(p, 0*q, 0.9)
        print(f"nilpotent equations, signs {s}: spread {spread:.1e}   eigenvalue error {err:.2e}   q=0 {ctrl:.2e}")
        assert spread < 1e-12 and err < 1e-6 < 1e-3*ctrl
    n = np.arange(1, 121)
    p = real_series(0.3*n**-1.55*np.exp(2j*np.pi*r.random(120)))
    q = real_series(n**-0.55*np.exp(2j*np.pi*r.random(120)))
    swap = np.array([[0, 1], [1, 0]])
    for i in (1, 2, 5):
        assert np.allclose(schur(p, q, -i, 200), -swap@schur(p, q, i, 200).conj().T@swap, atol=1e-6)
    scaled = [i*abs(np.diag(schur(p, q, i, size=260))).max() for i in (2, 5, 10, 20, 40, 80)]
    print("n |diag S_n| for rough p, q, n = 2..80:", " ".join(f"{v:.4f}" for v in scaled))
    assert max(scaled) < 0.1


def main():
    exact()
    print("Lax equation and one-mode solution: exact")
    rough_test()
    for s in ((1, 1), (1, -1)):
        ph, qh = two_modes(1, 2, *s, 0.12, 0.09)
        err = max(fibre_error(ph, qh, th, size=90) for th in (0., 0.9, np.pi))
        ctrl = fibre_error(ph, 0*qh, 0.9, size=90)
        print(f"two modes, time directions {s}: eigenvalue error {err:.2e}   q=0 {ctrl:.2e}")
        assert err < 1e-6 < 1e-3*ctrl
    r = np.random.default_rng(7)
    branches_test(r)
    nilpotent_test(r)
    print("ALL PASS")


if __name__ == "__main__":
    main()

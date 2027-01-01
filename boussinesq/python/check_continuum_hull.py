"""Every-phase transport in the continuum, localized in energy (velocity note, Theorem 9.1 and Lemmas 9.3, 9.4).
The determinant in A and the test (C2) belong to the proof archived in notes/draft-history.md under #306.

A. Symbolic: with W(conj(phi), phi) = i the matrix B = 2 Im M(E+i0), M the Weyl-Titchmarsh matrix of
   (phi, phi') at one point, has determinant one, and M is given by m_+ and m_-.
B. Free operator, closed forms: phi = (4E)^(-1/4) exp(i sqrt(E) x). The integral over J of |int_0^L phi^2| / L
   tends to zero although the supremum over energies down to 0 does not.
C. V = 0.5 (cos 2 pi x + cos 2 pi (alpha x + s)), alpha = 8/13, transfer matrices from Magnus steps:
   (C1) m_- = -conj(m_+) in the bands and det B = 1; (C2) int_J |tr B_s' - tr B_s| dE -> 0 as s' -> s, while
   the supremum near band edges does not follow; (C3) the integrated means, the worst phase over a grid;
   (C4) M(E + i delta; s_j) at moving phase and height against M(E + i0; s), in measure.
D. The strong limit itself: || U_t^* X U_t f / t - V f || for f = F(H) g, F supported in (0.5, 6), eight phases,
   alpha = 233/377 on a twisted box of length 377, V from the Hellmann-Feynman speeds. No wrap-around for t <= 32.
   A control replaces v by the free speed 2 sqrt(E). part_d(610, 987, 2, (32.0, 64.0, 90.0), 12288) is a longer run.

Traps: a box eigenvector has no definite speed at twist 0 (degenerate pairs), so the twist is 0.3. The test
of (C2) must be an integral over energy: near an edge tr B is unbounded. Finite approximants do not prove
statements about infinitely many gaps.
"""

from concurrent.futures import ProcessPoolExecutor

import numpy as np
import sympy as sp


def part_a():
    a, eta = sp.symbols("a eta", positive=True)
    mp, mm = a+sp.I*eta, -(a-sp.I*eta)
    g = -1/(mp+mm)
    m = g*sp.Matrix([[1, (mp-mm)/2], [(mp-mm)/2, -mp*mm]])
    b = m.applyfunc(lambda e: sp.simplify(2*sp.im(sp.simplify(e))))
    assert sp.simplify(b.det()-1) == 0
    phi = sp.Matrix([1, mp])/sp.sqrt(2*eta)
    outer = (phi*phi.H).applyfunc(lambda e: sp.simplify(2*sp.re(sp.expand(e))))
    assert sp.simplify(b-outer) == sp.zeros(2, 2)
    z = sp.Matrix([2, b[0, 0]-b[1, 1], 2*b[0, 1]])
    assert sp.simplify(z.dot(z)-b.trace()**2) == 0
    print("A: det B = 1, B = 2 Re(phi phi^*), |z| = tr B: exact")


def part_b():
    k = (np.arange(400000)+0.5)*2/400000        # J = (0, 4), dE = 2k dk
    out = []
    for length in (8, 64, 512):
        val = np.mean(abs(np.sin(k*length))/k)*2/length
        sup = np.max(abs(np.sin(k*length))/(k*length))
        assert sup > 0.999
        out.append(val)
    print("B: free, integral / L at L = 8, 64, 512:", " ".join(f"{v:.5f}" for v in out))
    assert out[0] > 5*out[1] > 25*out[2]


P, Q = 8, 13                                     # alpha = 8/13, period 13
STEPS = 13*48


def pot(x, s):
    return 0.5*(np.cos(2*np.pi*x)+np.cos(2*np.pi*(P*x/Q+s)))


def transfers(e, s, record=True):
    """Fourth-order Magnus transfer matrices over one period, energies e (real or complex)."""
    h = Q/STEPS
    c = np.sqrt(3)/6
    t = np.broadcast_to(np.eye(2), (len(e), 2, 2)).astype(complex)
    path = [t]
    for n in range(STEPS):
        v1, v2 = pot((n+0.5-c)*h, s), pot((n+0.5+c)*h, s)
        d = np.sqrt(3)*h*h/12*(v1-v2)            # commutator term, diag(d, -d)
        w = h*((v1+v2)/2-e)
        r = np.sqrt(d*d+h*w+0j)
        sh = np.where(abs(r) < 1e-8, 1.0, np.sinh(r)/np.where(r == 0, 1, r))
        ch = np.cosh(r)
        m = np.empty_like(t)
        m[:, 0, 0], m[:, 0, 1] = ch+d*sh, h*sh
        m[:, 1, 0], m[:, 1, 1] = w*sh, ch-d*sh
        t = m@t
        if record:
            path.append(t)
    return t, np.array(path) if record else None


def weyl(t):
    """(m_+, m_-) from the monodromy: at real band energies the boundary values from above."""
    tr = (t[:, 0, 0]+t[:, 1, 1])/2
    root = np.sqrt(tr*tr-1+0j)
    out = []
    for sign in (1, -1):
        out.append((tr+sign*root-t[:, 0, 0])/t[:, 0, 1])
    lam = tr+root
    small = abs(lam) < 1
    plus = np.where(small, out[0], out[1])       # decaying to the right
    minus = np.where(small, out[1], out[0])
    return plus, -minus


def band_data(e, s):
    t, path = transfers(e, s)
    tr = (t[:, 0, 0]+t[:, 1, 1]).real/2
    band = abs(tr) < 1-1e-9
    root = 1j*np.sqrt(np.maximum(1-tr*tr, 0))
    m = (tr+root-t[:, 0, 0])/t[:, 0, 1]
    other = (tr-root-t[:, 0, 0])/t[:, 0, 1]
    m = np.where(m.imag > 0, m, other)
    lam = np.where(((tr+root-t[:, 0, 0])/t[:, 0, 1]).imag > 0, tr+root, tr-root)
    return band, m, lam, path


def part_c():
    e = np.linspace(0.0, 6.0, 6001)[:-1]+0.0005
    de = 0.001
    s0 = 0.21
    band, m, lam, path = band_data(e, s0)
    # C1: boundary values from the upper half-plane at small height
    mid = np.zeros_like(band)
    mid[2:-2] = band[:-4] & band[1:-3] & band[2:-2] & band[3:-1] & band[4:]
    tz, _ = transfers(e[mid][::40]+1e-7j, s0, record=False)
    mp, mm = weyl(tz)
    err = np.median(abs(mp-m[mid][::40])), np.median(abs(mm+m[mid][::40].conj()))
    print(f"C1: median |m_+ - Floquet| {err[0]:.1e}, |m_- + conj m_+| {err[1]:.1e}")
    assert max(err) < 1e-4

    def trace_b(band, m):
        return np.where(band, (1+abs(m)**2)/np.where(band, m.imag, 1), 0)

    base = trace_b(band, m)
    diffs, sups = [], []
    for ds in (0.1, 0.01, 0.001):
        b2, m2, _, _ = band_data(e, s0+ds)
        new = trace_b(b2, m2)
        diffs.append(np.sum(abs(new-base))*de)
        sups.append(np.max(abs(new-base)))
    print("C2: int |tr B' - tr B| dE, shifts 0.1, 0.01, 0.001:", " ".join(f"{d:.4f}" for d in diffs),
          "| sup:", " ".join(f"{d:.3f}" for d in sups))
    assert diffs[0] > 5*diffs[1] > 25*diffs[2]
    # C3: means over [0, L], worst phase
    worst = {q: 0.0 for q in (2, 8, 32)}
    dev = {q: 0.0 for q in worst}
    for s in np.arange(8)/8:
        band, m, lam, path = band_data(e, s)
        b = band
        phi = (path[:, b, 0, 0]+path[:, b, 0, 1]*m[b])/np.sqrt(2*m[b].imag)
        x = np.linspace(0, Q, STEPS+1)
        simpson = np.ones(STEPS+1)
        simpson[1:-1:2], simpson[2:-1:2] = 4, 2
        simpson *= (x[1]-x[0])/3
        sq, ab = simpson@phi**2, simpson@abs(phi)**2
        lam2 = lam[b]**2
        # m(E) = pi k'(E) = mean over the period; the hull mean equals it for each s here
        # because s runs over translates only mod 1/13; compare with Bloch: d theta/dE / Q
        for q, old in worst.items():
            geo = abs((lam2**q-1)/(lam2-1))
            worst[q] = max(old, np.sum(abs(sq)*geo)*de/(q*Q))
        # partial means of |phi|^2 over L = 13 q + 5
        n5 = 5*STEPS//Q
        part = ((abs(phi[:n5])**2).sum(0)+(abs(phi[1:n5+1])**2).sum(0))*(x[1]-x[0])/2
        for q, old in dev.items():
            dev[q] = max(old, np.sum(abs((q*ab+part)/(q*Q+5)-ab/Q))*de)
    print("C3: worst phase, int |int phi^2|/L at L = 26, 104, 416:", " ".join(f"{worst[q]:.5f}" for q in worst))
    print("    worst phase, int |mean |phi|^2 - m| at L = 31, 109, 421:", " ".join(f"{dev[q]:.5f}" for q in dev))
    assert worst[2] > 2*worst[8] > 4*worst[32]
    assert dev[2] > 2*dev[8] > 4*dev[32]
    # C4: moving phase and height
    band, m, _, _ = band_data(e, s0)
    use = np.flatnonzero(band)[::7]
    g0 = 1j/(2*m[use].imag)
    fr = []
    for j in (1, 2, 3):
        tz, _ = transfers(e[use]+1j*10.0**(-j-1), s0+10.0**(-j-1), record=False)
        mp, mm = weyl(tz)
        fr.append(np.mean(abs(-1/(mp+mm)-g0) > 0.05))
    print("C4: fraction of band energies with |G(E+i d; s+d) - G(E+i0; s)| > 0.05, d = 1e-2, 1e-3, 1e-4:",
          " ".join(f"{f:.4f}" for f in fr))
    assert fr[0] > fr[1] > fr[2] and fr[2] < 0.01


def part_d(p=233, q=377, phases=8, times=(4.0, 8.0, 16.0, 32.0), ng=4096):
    kmax, twist = 7.0, 0.3
    n = int(kmax*q/(2*np.pi))
    idx = np.arange(-n, n+1)
    k = (2*np.pi*idx+twist)/q
    size = len(k)
    x = (np.arange(ng)-ng//2)*q/ng
    waves = np.exp(1j*np.outer(x, k))/np.sqrt(q)
    g = np.exp(-x**2/(2*0.6**2)+0.9j*x)
    gk = waves.conj().T@g*(q/ng)
    res = np.zeros((phases, len(times)))
    control = np.zeros_like(res)
    second = np.zeros(phases)
    for i, s in enumerate(np.arange(phases)/phases):
        h = np.diag(k**2).astype(complex)
        for shift, amp in ((q, 0.25), (p, 0.25*np.exp(2j*np.pi*s))):
            d = np.full(size-shift, amp)
            h += np.diag(d, -shift)+np.diag(d.conj(), shift)
        ev, u = np.linalg.eigh(h)
        speed = 2*(abs(u)**2*k[:, None]).sum(0)
        y = np.clip((ev-0.5)/5.5, 0, 1)
        cut = (4*y*(1-y))**2                      # C^1, supported in [0.5, 6]
        c = cut*(u.conj().T@gk)
        second[i] = np.sum(abs(c*speed)**2)/np.sum(abs(c)**2)
        for l, t in enumerate(times):
            ct = np.exp(-1j*t*ev)*c
            psi, target = waves@(u@ct), waves@(u@(speed*ct))
            assert np.sum(abs(psi[abs(x) > 0.488*q])**2)/np.sum(abs(psi)**2) < 1e-6
            free = waves@(u@(np.sign(speed)*2*np.sqrt(np.maximum(ev, 0))*ct))
            size2 = np.sum(abs(target)**2)
            res[i, l] = np.sqrt(np.sum(abs(x*psi/t-target)**2)/size2)
            control[i, l] = np.sqrt(np.sum(abs(x*psi/t-free)**2)/size2)
    worst = res.max(0)
    print(f"D: box {q}, worst phase, relative ||X U_t f/t - U_t V f|| at t =", *times, ":",
          " ".join(f"{r:.4f}" for r in worst))
    print("   control, free speeds 2 sqrt(E) in place of v, best phase:", " ".join(f"{r:.4f}" for r in control.min(0)))
    print(f"   mean square speed over the phases: {second.min():.4f} to {second.max():.4f}")
    # No rate is claimed (Theorem 9.8 excludes 1/t for infinitely many gaps), so test the decrease, and that
    # the wrong speed is excluded at the last time.
    assert all(worst[i+1] < worst[i]*(times[i]/times[i+1])**0.4 for i in range(len(times)-1))
    assert control.min(0)[-1] > 1.5*worst[-1]


def main():
    with ProcessPoolExecutor(max_workers=3) as pool:
        jobs = [pool.submit(f) for f in (part_b, part_c, part_d)]
        part_a()
        for job in jobs:
            job.result()
    print("ALL PASS")


if __name__ == "__main__":
    main()

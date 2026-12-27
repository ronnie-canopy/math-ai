"""How far do completions of p with the free multipliers continue? (Question 2, isospectral_1_free_operator.)

1. Exact: <p q> and J8 = <3 q'^2 - p''^2 + 12 p p'^2 - 12 p q^2 - 16/3 p^4> are conserved by the flow (2).
2. For p = R cos(2 pi x)/||cos'|| solve the finite soliton system (6) for the amplitudes, starting at small R, up to
   R = 150, then continue by pseudo-arclength until R turns. Sizes M = 6, 8 and several sign sequences.
3. Independent test at R = 150: eigenvalues of the Fourier matrices of H against (2 pi m + theta)^3, control q = 0.
   Also the identities 3 <q^2> = <p'^2> - 8/3 <p^3>, <p q> = 0 and J8 = 0.
Floating point. A fold ends one branch; it does not exclude completions that are not connected to p = 0.
"""

import numpy as np
import sympy as sp
from check_free_isospectral import fibre_error

W, S3, OM = 2*np.pi, np.sqrt(3), np.exp(2j*np.pi/3)
N = 64


def exact():
    p, q = sp.symbols("p0:9"), sp.symbols("q0:9")

    def d(f, times=1):
        for _ in range(times):
            f = sp.expand(sum(sp.diff(f, v[i])*v[i+1] for v in (p, q) for i in range(8)))
        return f
    flow = {0: q[1], 1: sp.expand(d(p[2]+4*p[0]**2)/3)}
    good = 3*q[1]**2-p[2]**2+12*p[0]*p[1]**2-12*p[0]*q[0]**2-sp.Rational(16, 3)*p[0]**4
    for density, conserved in ((p[0]*q[0], True), (good, True), (good+p[0]**4, False)):
        rate = sp.expand(sum(sp.diff(density, v[i])*d(flow[j], i) for j, v in enumerate((p, q)) for i in range(4)))
        euler = [sp.expand(sum((-1)**i*d(sp.diff(rate, v[i]), i) for i in range(5))) for v in (p, q)]
        assert (euler == [0, 0]) == conserved


class Branch:
    def __init__(self, signs):
        self.m = m = len(signs)
        n = np.r_[np.arange(1, m+1), -np.arange(1, m+1)]
        k, s = W*n, np.r_[signs, signs]
        zeta = np.where(s > 0, -k*OM**2, k*OM)/S3
        eta = np.where(s > 0, -k*OM, k*OM**2)/S3
        self.g, self.w = 1/(zeta[:, None]-eta[None, :]), -s*k**2/S3
        self.e = np.exp(1j*np.outer(np.arange(N)/N, k))
        self.k = k[:m]

    def fields(self, y):
        c = y[:self.m]+1j*y[self.m:]
        a = self.e*np.r_[c, np.conj(c)]
        mat = np.eye(2*self.m)+a[:, :, None]*self.g
        f = np.linalg.solve(mat, a[:, :, None])[:, :, 0]
        ft = np.linalg.solve(mat, (self.w*a*(1-f@self.g.T))[:, :, None])[:, :, 0]
        u, ut = f.sum(1), ft.sum(1)
        assert max(abs(u.imag)) < 1e-7*(1+max(abs(u))) and max(abs(ut.imag)) < 1e-7*(1+max(abs(ut)))
        return 1.5*np.fft.ifft(1j*W*np.fft.fftfreq(N, 1/N)*np.fft.fft(u)).real, 1.5*ut.real

    def res(self, y):
        h = (np.fft.fft(self.fields(y)[0])/N)[1:self.m+1]*self.k
        return np.r_[h.real, h.imag]

    def jac(self, y):
        steps = 1e-6*np.maximum(1, abs(y))
        return np.array([(self.res(y+h*e)-self.res(y-h*e))/(2*h) for h, e in zip(steps, np.eye(len(y)))]).T

    def follow(self, fold=True):
        t = np.zeros(2*self.m)
        t[0] = 1/np.sqrt(2)                         # k*p_1 of the cosine with ||p'|| = 1
        r, y = 2.0, np.zeros(2*self.m)
        y[self.m] = -r*t[0]/(1.5*W*self.k[0])
        for _ in range(20):
            y = y-np.linalg.solve(self.jac(y), self.res(y)-r*t)
        for nxt in np.linspace(r, 150.0, 16)[1:]:
            y, r = y*nxt/r, nxt
            for _ in range(20):
                step = np.linalg.solve(self.jac(y), self.res(y)-r*t)
                y = y-step
                if max(abs(step)) < 1e-12*max(abs(y)):
                    break
        assert max(abs(self.res(y)-r*t)) < 1e-9*r
        if not fold:
            return self.fields(y)
        wt, old, h, top = np.r_[np.ones(2*self.m), 0.02], np.r_[np.zeros(2*self.m), 1.0], 0.05, r
        for _ in range(300):
            v = np.linalg.solve(np.r_[np.c_[self.jac(y), -t], [old*wt]], np.r_[t*0, 1])
            v /= np.sqrt(np.sum(wt*v*v))
            while True:
                z = np.r_[y, r]+h*v
                for _ in range(8):
                    rhs = np.r_[self.res(z[:-1])-z[-1]*t, np.sum(wt*v*(z-np.r_[y, r]))-h]
                    step = np.linalg.solve(np.r_[np.c_[self.jac(z[:-1]), -t], [v*wt]], rhs)
                    z = z-step
                    if max(abs(step)) < 1e-10*(1+max(abs(z))):
                        break
                else:
                    h /= 2
                    assert h > 1e-5
                    continue
                break
            if z[-1] < top:
                return top
            y, r, top, old, h = z[:-1], z[-1], z[-1], v, min(1.4*h, 0.05)
        raise AssertionError("no fold found")


def main():
    exact()
    dx = 1j*W*np.fft.fftfreq(N, 1/N)
    for signs in ([1]*8, [1, -1, 1, -1, -1, 1, 1, -1]):
        p, q = Branch(np.array(signs)).follow(fold=False)
        p1, p2, q1 = (np.fft.ifft(dx**j*np.fft.fft(f)).real for f, j in ((p, 1), (p, 2), (q, 1)))
        norm = np.sqrt(np.mean(p1**2))
        first = np.mean(3*q*q-p1**2+8/3*p**3)/norm**2
        second = np.mean(3*q1**2-p2**2+12*p*p1**2-12*p*q*q-16/3*p**4)/np.mean(p2**2)
        big = 24
        idx = np.arange(-big, big+1)
        ph, qh = np.fft.fft(p)[idx]/N, np.fft.fft(q)[idx]/N
        err = max(fibre_error(ph, qh, th, size=100) for th in (0.0, 0.9, np.pi))
        control = fibre_error(ph, 0*qh, 0.9, size=100)
        print(f"signs {signs}: ||p'|| = {norm:.6f}, invariants {first:.1e} {second:.1e} {np.mean(p*q)/norm:.1e}, "
              f"eigenvalue error {err:.1e}, q = 0: {control:.1e}")
        assert abs(norm-150) < 1e-6 and max(abs(first), abs(second), abs(np.mean(p*q)/norm)) < 1e-8
        assert err < 1e-5 < 1e-3*control
    for signs in ([1]*6, [1]*8, [1, 1, -1, 1, 1, 1], [1, -1, 1, -1, -1, 1]):
        fold = Branch(np.array(signs)).follow()
        print(f"signs {signs}: largest ||p'|| for the cosine {fold:.3f}")
        assert 162.9 < fold < 163.8
    print("ALL PASS")


if __name__ == "__main__":
    main()

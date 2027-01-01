"""Critical cubic threshold in notes/critical-density.md.

Integrate from two distant cuts in log(1+x), propagating the scaled
comparison equation backwards. The real boundary and imaginary axis
have different pairing formulas. Check the finite part as well as the
slow leading log, and verify the gauge independently by symbolic jets.
"""

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

C = 2/3
M = np.log(2)+C*np.log(1.5)
K = (np.log(2)-3*np.euler_gamma)/2
SHIFT = 2*M/C-np.log(C)+2*K+np.pi/2


def gauge():
    x = sp.Symbol("x")
    w = sp.Function("w")(x)
    t = sp.Function("t")(x)
    v = sp.Function("v")
    u = w**2*v(t)
    q = -4*w.diff(x, 2)/w
    lhs = u.diff(x, 3)+q*u.diff(x)+q.diff(x)*u/2
    assert sp.simplify(lhs.subs(t.diff(x), w**-2).doit()-v(t).diff(t, 3)/w**4) == 0


def right(e, phase, cut):
    # v, v_t, v_tt at t=sqrt(e)*T. Terminal physical u'/u=-k.
    x = cut/e**(1/3)
    k = e**(1/3)*np.exp(1j*np.angle(phase)/3)
    a = -x/(4*(1+x*x))
    da = (x*x-1)/(4*(1+x*x)**2)
    dt = np.sqrt(e)*(1+x*x)**.25
    h = -k-2*a
    init = np.array([1., h/dt, (h*h-2*da+2*a*h)/dt**2], dtype=complex)

    def rhs(r, y):
        x = np.expm1(r)
        dt = np.sqrt(e)*(1+x*x)**.25*(1+x)
        return [dt*y[1], dt*y[2], -phase*(1+x)/np.hypot(1, x)*y[0]]

    sol = solve_ivp(rhs, (np.log1p(x), 0.), init, method="DOP853",
                    rtol=2e-12, atol=1e-14, max_step=.15)
    assert sol.success
    return sol.y[1:, -1]/sol.y[0, -1]


def asymmetric():
    # Define w by Q(T)=(1+(T/c)^4)^(-1/4) and dx/dT=Q^(1/3).
    # The two jets of w agree at zero even with different c.
    delta = 1e-13
    phase = np.exp(.7j)

    def solve(c, cut):
        def rhs(r, y):
            t = delta*np.expm1(r)
            q = (delta**4+(t/c)**4)**(-.25)
            return (delta+t)*np.array([y[1], y[2], -phase*q*y[0]])

        k = (phase*c/cut)**(1/3)
        sol = solve_ivp(rhs, (np.log1p(cut/delta), 0.), [1., -k, k*k],
                        method="DOP853", rtol=2e-12, atol=1e-14, max_step=.12)
        assert sol.success
        return sol.y[1:, -1]/sol.y[0, -1]

    c = np.array([.5, 1.75])
    finite = c*((np.pi/2+3*np.log(2))/4-np.log(c))
    shift = (sum(finite+c*(K-.5*np.log(c)))+np.pi/2*np.sqrt(c.prod()))/c.mean()
    expected = np.log(delta**-2)+shift+np.log(phase)
    for cut in (180, 250):
        (r, z), (s, h) = [solve(j, cut) for j in c]
        actual = np.conj((z+h+r*s)/phase)/c.mean()
        print("unequal tails", cut, "denominator error", abs(actual-expected))
        assert abs(actual-expected) < 1e-7


def main():
    gauge()
    asymmetric()
    for phase in (1j, 1.):
        for n in (6, 12, 24, 48):
            e = 10.**(-n)
            r, z = right(e, phase, 32)
            assert max(abs(right(e, phase, 48)-[r, z])) < 1e-8
            log = np.log(1/e)
            slope = -np.sqrt(np.pi*C*phase/2)
            curvature = phase*(M+C*(log/2+K-np.log(C*phase)/2))
            # Reflection gives b/e = 2 conj(z) + conj(r)^2.
            b = np.conj(2*z+r*r)
            expected = C*np.conj(phase)*(log+SHIFT+np.log(phase))
            err = max(abs(r-slope), abs(z-curvature), abs(b-expected))
            if phase == 1j:
                assert abs(2*z.real-abs(r)**2) < 1e-8
                value = (1/b).real/np.pi
                ratio = value*2*C*log**2
            else:
                ratio = (1/b).real*C*log
            print("phase", phase, "10^-", n, "leading ratio", ratio, "error", err)
            if n >= 24:
                assert err < 1e-7
    print("ALL PASS")


if __name__ == "__main__":
    main()

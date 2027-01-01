"""Threshold alpha >= 5/2 in notes/threshold-saturation.md.

Compute the predicted constant from a real moment system and compare with
backward integration of the cubic. Use the exact null-line numerator since
taking the real part of a nearly imaginary reciprocal loses precision.
"""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import gamma

SHIFT = 8/3-2*np.log(8)-6*np.euler_gamma


def moment(alpha, end):
    # s=asinh x. Integrate scaled tail mass, first moment, and square.
    rate = 2*alpha-5
    m0 = 1/(4*alpha-1)
    f0 = m0/(2*alpha-2)

    def rhs(s, state):
        m, f, _ = state
        value = f*f/np.cosh(s)**rate if rate else f*f-f0*f0
        return [(4*alpha-1)*np.tanh(s)*m-1, (2*alpha-2)*np.tanh(s)*f-m, -value]

    sol = solve_ivp(rhs, (end, 0.), [m0, f0, 0.], method="DOP853",
                    rtol=2e-13, atol=1e-15, max_step=.12)
    assert sol.success
    m, _, integral = sol.y[:, -1]
    if rate:
        integral += f0*f0*2**rate*np.exp(-rate*end)/rate
    return 2*m, integral


def theory(alpha, e):
    mass, val = moment(alpha, 32.)
    assert abs(mass-np.sqrt(np.pi)*gamma(2*alpha-.5)/gamma(2*alpha)) < 1e-11
    assert abs(val-moment(alpha, 48.)[1]) < 1e-12
    if alpha == 2.5:
        c = 6**(-2.5)
        log_r = -2*np.log(c*e)
        val += (log_r+6*np.log(2)+np.log(6)+SHIFT)/(6*27**2)
    slope = 1.5*val
    primary = np.log(1/e)/1458 if alpha == 2.5 else slope
    leading = 2*primary**2/(np.pi*mass**2)
    if 2.5 < alpha < 5.5:
        a = 3/(1+2*alpha)
        c = (1+2*alpha)**(a-3)
        trig = np.pi/12 if alpha == 4 else gamma(-1/a)*np.cos(np.pi/(2*a))
        p = a**(-3/a)*trig/gamma(2/a)
        slope -= p*c**(1/a)*e**(1/a-2)
    return leading, 2*slope**2/(np.pi*mass**2)


def cubic(alpha, e, cut):
    # V=w^(-2)u, B=cosh(s)^(2alpha-2) V_T/e, C=cosh(s)^(4alpha-1) V_TT/e.
    x = cut/e**(1/3)
    g = np.hypot(1, x)
    k = e**(1/3)*np.exp(1j*np.pi/6)
    a = 2*alpha*x/g**2
    da = 2*alpha*(1-x*x)/g**4
    h = -k+a
    init = [1.+0j, h/(e*g*g), (h*h+da-a*h)/(e*g)]

    init.append(0.)

    def rhs(s, state):
        v, b, c, _ = state
        return [e*np.cosh(s)**3*b, (2*alpha-2)*np.tanh(s)*b+c,
                (4*alpha-1)*np.tanh(s)*c-1j*v,
                -abs(b)**2*np.cosh(s)**(5-2*alpha)]

    sol = solve_ivp(rhs, (np.arcsinh(x), 0.), init, method="DOP853",
                    rtol=1e-13, atol=1e-15, max_step=.07)
    assert sol.success
    b, c = sol.y[1:3, -1]/sol.y[0, -1]
    norm = 1.5*sol.y[3, -1].real/abs(sol.y[0, -1])**2
    assert abs(2*c.real-e*abs(b)**2) < 1e-9
    if e >= 1e-6:
        assert abs(-b.real/e-norm) < 1e-8
    return 2*norm**2/(np.pi*abs(2*c+e*b*b)**2)


def main():
    for alpha in (2.5, 2.75, 3., 4., 4.5, 5.5):
        for n in (3, 6, 9, 15):
            e = 10.**-n
            leading, refined = theory(alpha, e)
            value = cubic(alpha, e, 32)
            alt = cubic(alpha, e, 48)
            print(alpha, n, "D/E^2", value, "rel errors", abs(leading/value-1),
                  abs(refined/value-1), "cut spread", abs(alt/value-1))
            assert abs(alt/value-1) < 1e-8
            if n == 3 and alpha <= 4.5:
                assert abs(refined/value-1) < abs(leading/value-1)
            if n >= 6:
                assert abs(refined/value-1) < 1e-5
    print("ALL PASS")


if __name__ == "__main__":
    main()

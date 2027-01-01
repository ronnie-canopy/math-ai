"""Test the logarithmic hierarchy in notes/threshold-hierarchy.md.

Use Riccati equations in physical coordinates independently of the tail
integral proof. Propagate a divided remainder once E cosh(s)^3 reaches the matching value.
Direct subtraction at the observation point loses the tiny logarithms.
"""

from math import factorial

import numpy as np
from scipy.integrate import cumulative_simpson, solve_ivp
from scipy.special import gamma


def predicted(n):
    return 1/(3**(3*n-1)*factorial(n-1)*factorial(2*n-1))


def stationary(n):
    b, d = np.zeros((2, n))
    for j in range(n):
        d[j] = (b[:j]@d[:j][::-1]-(j == 0))/(3*(2*n-1-j))
        num = b[:j]@b[:j][::-1]-d[j]
        b[j] = num/(3*max(1, n-1-j))
    return b, d


def compute(n, log_e, cut, match=125.):
    alpha = (3*n-1)/2
    e = np.exp(-log_e)
    split = np.arccosh(np.exp(log_e/3)*match**(1/3))
    x = cut*np.exp(log_e/3)
    end = np.arcsinh(x)
    g = np.hypot(1, x)
    a = 2*alpha*x/g**2
    da = 2*alpha*(1-x*x)/g**4
    h = -e**(1/3)*np.exp(1j*np.pi/6)+a
    initial = [h/(-1j*e*g*g), (h*h+da-a*h)/(-1j*e*g)]
    m = n-1
    sb, sd = stationary(n)
    j = np.arange(n)
    lb, ld = 3*(m-j), 3*(2*n-1-j)

    def outer(s, state):
        b, d = state
        p = -1j*e*np.cosh(s)**3
        return [lb[0]*np.tanh(s)*b+d-p*b*b, ld[0]*np.tanh(s)*d+1-p*b*d]

    def inner(s, state, lower=False):
        b, d = state.reshape(2, n)*[sb, sd]
        p = -1j*e*np.cosh(s)**3
        bb, bd = np.convolve(b, b), np.convolve(b, d)
        db = lb*np.tanh(s)*b+d
        dd = ld*np.tanh(s)*d
        dd[0] += 1
        db[1:m] -= bb[:m-1]
        dd[1:m] -= bd[:m-1]
        if lower:
            db[m] = dd[m] = 0.
            return np.concatenate((db/sb, dd/sd))
        exps = p**np.arange(n+1)
        db[m] -= bb[m-1:]@exps
        dd[m] -= bd[m-1:]@exps
        return np.concatenate((db/sb, dd/sd))

    def solve(rhs, start, stop, init):
        sol = solve_ivp(rhs, (start, stop), init, method="DOP853",
                        rtol=3e-11, atol=1e-13, max_step=.1)
        assert sol.success
        return sol.y[:, -1]

    b, d = solve(outer, end, split, initial)
    # Lower coefficient equations are triangular and independent of
    # both remainder slots. Compute them separately from a remote cut.
    state = solve(lambda s, y: inner(s, y, True), split+12., split,
                  np.ones(2*n, dtype=complex)).reshape(2, n)
    p = -1j*match
    state[0, m] = (b-(sb[:m]*state[0, :m])@(p**j[:m]))/(p**m*sb[m])
    state[1, m] = (d-(sd[:m]*state[1, :m])@(p**j[:m]))/(p**m*sd[m])
    return solve(inner, split, 0., state.ravel())[m]


def finite(n, num=10001):
    s = np.linspace(0., 20., num)
    g = np.cosh(s)

    def head(y, rate):
        return cumulative_simpson(y*g**rate, x=s, initial=0)/g**rate

    def tail(y, rate):
        v = cumulative_simpson((y/g**rate)[::-1], x=-s[::-1], initial=0)[::-1]*g**rate
        return v + y[-1]*(g/g[-1])**rate/rate
    t = head(1., 3*n)
    h = np.ones_like(s)
    moments = []
    for j in range(1, n):
        m = tail(h, 6*n-3*j)
        f = tail(m, 3*n-3*j)
        moments.append((m[0], f[0]))
        h = head(f, 3*j)
    if n == 4 and num == 100001:
        (half, r1), (m1, r2), (m2, _) = moments
        assert abs(2*m1-r1**2) < 1e-11
        print("density factors", 2*r2**2/(np.pi*(2*half)**2),
              2*predicted(n)/r2, 2*(m2-r1*r2)/half)
    val = cumulative_simpson(t*h/predicted(n)-3, x=s)[-1]
    return val + 3*np.log(6)+2*sum(1/j for j in range(1, n))+1/n-3*np.euler_gamma


def mellin(a):
    # Compare the product of moment factors with the single gamma quotient.
    A = 1/a
    m = int(A)
    x = m+1-A
    prod = (-1j)**(m+1)
    for j in range(1, m+1):
        prod /= (1-j*a)*j*a*(1+j*a)
    coeff = (prod/a*(a**3/1j)**x*gamma(x)*gamma(A+x)*gamma(2*A+x)
             / (gamma(A)*gamma(2*A)))
    exact = gamma(-A)/gamma(2*A)*(1j/a**3)**A
    assert abs(coeff/exact-1) < 1e-11


def main():
    for A in (1.1, 1.9, 2.3, 3.01, 4.6, 5.99, 6.7):
        mellin(1/A)
    for n in range(2, 7):
        calc = stationary(n)[0][-1]
        assert abs(calc/predicted(n)-1) < 2e-13
        vals = [compute(n, t, 30.) for t in (36., 54.)]
        other = compute(n, 54., 40., match=216.)
        shift = finite(n, 100001)
        coarse = finite(n, 40001)
        rate = (vals[1]-vals[0])/18
        print(n, "shift", shift, "slope", rate, "phase", vals[1].imag,
              "error", vals[1].real-54-shift, "cut spread", abs(other-vals[1]))
        assert abs(coarse-shift) < 5e-10*shift
        assert abs(rate-1) < 1e-7
        assert abs(vals[1].imag+np.pi/2) < 1e-7
        assert abs(vals[1].real-54-shift) < 2e-10*shift
        assert abs(other-vals[1]) < 1e-6
    print("ALL PASS")


if __name__ == "__main__":
    main()

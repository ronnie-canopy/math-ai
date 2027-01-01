"""Global free-spectrum obstruction. Independent transfer matrices for rough data.

Use Taylor propagation for affine p and step q on thirds. No Riccati
iteration. Compare the log modulus (not the complex logarithm) at i*k^3.
The leading exponent k is large relative to its correction of order k^-5.
Check the explicit obstruction and the Schur cancellation symbolically.
"""

import mpmath as mp
import sympy as sp


def exact():
    t, u = sp.symbols("t u", real=True)
    p = t*(sp.cos(u)+sp.cos(2*u)/2)
    form = 8*p**3/3-(2*sp.pi*p.diff(u))**2
    assert sp.simplify(sp.integrate(form, (u, 0, 2*sp.pi))/(2*sp.pi)-t**2*(t-4*sp.pi**2)) == 0
    # The nominal order-one term in a pair of diagonal Schur summands.
    a, h = sp.symbols("a h")
    entry = (2*a+h)**2/((a+h)**3-a**3)
    pair = sp.cancel(entry+entry.subs(h, -h))
    assert sp.limit(a*pair, a, sp.oo) == 0


def transfer(k, left, right, q):
    # y''' = (k^3 - p' + i*q)y - 2p*y'. Coefficients in local x.
    slope = 3*(right-left)
    step = mp.mpf(1)/3
    m = mp.matrix(3)
    for j in range(3):
        c = [mp.mpf(j == i)/mp.factorial(i) for i in range(3)]
        for n in range(2*k+120):
            c.append(((k**3-(2*n+1)*slope+mp.j*q)*c[n]-2*left*(n+1)*c[n+1])
                     / ((n+3)*(n+2)*(n+1)))
        for i in range(3):
            m[i, j] = mp.polyval(c[::-1], step)
            c = [(n+1)*v for n, v in enumerate(c[1:])]
    return m


def measure(k, ps, qs):
    m = mp.eye(3)
    for i, q in enumerate(qs):
        m = transfer(k, ps[i], ps[(i+1) % 3], q)*m
    # Dominant eigenvalue by power iteration, avoiding the tiny eigenvalues.
    v = mp.matrix([1, k, k*k])
    for _ in range(6):
        w = m*v
        v = w/w[0]
    return 27*k**5*(mp.log(abs(w[0]))-k)


def main():
    exact()
    with mp.workdps(55):
        for ps, qs in [([0, 0, 0], [0, 0, 0]), ([0, 0, 0], [1, 1, -2]),
                       ([2, -1, -1], [1, 1, -2]), ([2, -1, -1], [0, 0, 0])]:
            u = sp.Symbol("u")
            target = 0
            for i, q in enumerate(qs):
                p = ps[i]+3*u*(ps[(i+1) % 3]-ps[i])
                target += sp.integrate(3*q**2-p.diff(u)**2+8*p**3/3, (u, 0, sp.Rational(1, 3)))
            values = [measure(k, ps, qs) for k in (60, 120, 240)]
            print(ps, qs, "target", target, "measured", [float(v) for v in values])
            errors = [abs(v-mp.mpf(str(target))) for v in values]
            if target:
                assert errors[2] < errors[1] < errors[0]
                assert errors[2] < abs(float(target))*0.025
            else:
                assert max(errors) < mp.mpf("1e-30")
    print("ALL PASS")


if __name__ == "__main__":
    main()

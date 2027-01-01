"""IX.3.3. Critical-scale counterexample to the additive law.

Arb encloses the limiting plus jet in physical coordinates. The two
offsets are conjugate only at zero auxiliary masses. Check the two
additional real directions before continuing to small widths. A separate
smooth shooting test below uses the actual left line, not the limiting e3.
"""
import numpy as np
from flint import acb, acb_mat, arb, ctx
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm
from scipy.optimize import root


def evaluate(t, m):
    i = acb(0, 1)
    e = (arb(23)/10)**3
    a = acb_mat([[0, 1, 0], [0, 0, 1], [-i*e, 0, 0]])
    x = acb_mat([[0, 0, 0], [1, 0, 0], [0, 1, 0]])
    y = acb_mat([[0, 0, 0], [0, 0, 0], [i, 0, 0]])
    pulse = (-x*(m/2)).exp()
    left = (a*t).exp()*acb_mat([[0], [0], [1]])
    right = (a*(1-t)).exp()
    jet = right*pulse*left
    u, v, w = [jet[j, 0] for j in range(3)]

    def column(p):
        du, dv, dw = [p[j, 0] for j in range(3)]
        return ((dv*u.conjugate()+v*du.conjugate()).real,
                (dw*u.conjugate()+w*du.conjugate()).imag)

    jac = list(zip(column(right*(pulse*a-a*pulse)*left),
                   column(-right*x*pulse*left/2), strict=True))
    side = column(-right*y*pulse*left)
    return [(v*u.conjugate()).real, (w*u.conjugate()).imag], jac, abs(u), side[0]


def certify():
    ctx.prec = 160
    t, m = arb("0.611422529393286"), arb("11.955951698254907")
    r = arb("1e-10")
    f, j, _, _ = evaluate(t, m)
    _, box, u, h = evaluate(t+arb(0, r), m+arb(0, r))
    assert u > arb("0.062") and h > arb("0.006")
    assert 4*(m+r) < arb("47.824")
    assert box[0][0]*box[1][1]-box[0][1]*box[1][0] < arb("-0.0029")
    det = j[0][0]*j[1][1]-j[0][1]*j[1][0]
    inverse = [[(j[1][1]/det).mid(), (-j[0][1]/det).mid()],
               [(-j[1][0]/det).mid(), (j[0][0]/det).mid()]]
    for k, row in enumerate(inverse):
        step = abs(sum(x*y for x, y in zip(row, f, strict=True)))
        lip = sum(abs(int(k == l)-sum(row[j]*box[j][l] for j in range(2))) for l in range(2))
        assert lip < arb("1e-6") and step+lip*r < arb("1e-12")
    return np.array([float(t), float(m), 0., 0.])


def bump(x):
    return np.exp(-1/(1-x*x)) if abs(x) < 1 else 0.


NORM = quad(bump, -1, 1, epsabs=1e-14)[0]
X = np.array([[0., 0, 0], [1, 0, 0], [0, 1, 0]])
Y = np.array([[0j, 0, 0], [0, 0, 0], [1j, 0, 0]])


def shoot(params, r, sign):
    """Unit half interval. Resolve each narrow support in stretched time."""
    t, m, side, center = params
    e = sign*2.3**3
    width = r**2
    z = np.exp(-1j*np.pi/6)*np.cbrt((1+r*e)/r)
    jet = np.array([z**-2, z**-1, 1], dtype=complex)
    a = X.T-e*Y

    def propagate(initial, generator, lo, hi):
        sol = solve_ivp(lambda x, y: generator(x)@y, (lo, hi), initial,
                        method="DOP853", atol=1e-13, rtol=1e-12)
        assert sol.success
        return sol.y[:, -1]

    def cutoff(x):
        if x <= 0:
            return 0.
        if x >= 1:
            return 1.
        return np.exp(-1/x)/(np.exp(-1/x)+np.exp(-1/(1-x)))

    jet = propagate(jet, lambda x: width*a-r*(1-cutoff(x))*Y, 0, 1)
    jet = expm((t-2*width)*a)@jet
    jet = propagate(jet, lambda x: width*a-bump(x)/NORM*(m*X/2+side*Y), -1, 1)
    jet = expm((1-t-2*width)*a)@jet
    u, v, w = propagate(jet, lambda x: width*a-bump(x)/NORM*center*Y, -1, 0)
    return [(v/u).real, (w/u).imag]


def main():
    x0 = certify()
    last = np.inf
    for r in [1e-6, 1e-9, 1e-12]:
        # Floating test only. r^2 can round out of a free flight length.
        sol = root(lambda x, r=r: shoot(x, r, 1)+shoot(x, r, -1), x0, tol=1e-10)
        err = np.linalg.norm(sol.fun, np.inf)
        delta = np.linalg.norm(sol.x-x0, np.inf)
        assert sol.success and err < 1e-8 and delta < last
        last = delta
        print(f"r={r}: residual {err:.3g}, parameter change {delta:.3g}")
    print("ALL PASS: interval contraction, rank four, both finite-width offsets")


if __name__ == "__main__":
    main()

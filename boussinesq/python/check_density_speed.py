"""Part I.5.5–6. Uniform channels, travel times and ballistic limits.

Use normalized outer lines rather than products of long transfers. Compare
their diagonal against the constant cubic, the free singularity on long
plateaus, and the time integral against independent energy differences for
smooth periodic jets. A matched step packet tests both signs of time.
Finite blocks and packets cannot establish any infinite-time assertion.
"""
import lax3
import numpy as np
from scipy.integrate import solve_ivp


def modes(energy, p, m=1.):
    # H = i(d^3 - m d) - p. Order the roots by real part, largest first.
    if m == 1. and np.isrealobj(energy):
        k = 2/np.sqrt(3)*np.sinh(np.arcsinh(1.5*np.sqrt(3)*(energy+p))/3)
        r = np.sqrt(4+3*k*k)/2
        roots = np.array([r-.5j*k, 1j*k, -r-.5j*k])
    else:
        roots = np.roots([1., 0., -m, 1j*(energy+p)])
        roots = roots[np.argsort(-roots.real)]
    return roots, roots[None, :]**np.arange(3)[:, None]


def push(basis, jet, length, side):
    roots, cols = basis
    # Remove the (possibly enormous) scalar before exponentiation.
    lead = roots[0 if side == 1 else -1]
    weights = np.linalg.solve(cols, jet)
    jets = (np.exp(np.outer(side*np.atleast_1d(length), roots-lead))*weights) @ cols.T
    return jets/jets[:, :1]


def pairing(left, right, m=1.):
    return left[:, 2]+right[:, 2].conj()-left[:, 1]*right[:, 1].conj()-m


def plateau():
    # Free on [-L,L], p=1 outside. On the right solve at the conjugate energy.
    errors = []
    for length in (8, 32, 128):
        z = 1j/length
        left = push(modes(z, 0., 0.), modes(z, 1., 0.)[1][:, 0], length, 1)
        right = push(modes(z.conjugate(), 0., 0.), modes(z.conjugate(), 1., 0.)[1][:, -1], length, -1)
        green = 1j/pairing(left, right, 0.)[0]
        errors.append(abs(green/lax3.g0(z)-1))
    assert errors[0] > errors[1] > errors[2] and errors[2] < 1e-10, errors
    print('interval of length 256, relative error against free diagonal', errors[-1])


def blocks():
    # Truncate after five alternating blocks. Continue constantly at either end.
    lengths = np.array([4., 16., 256., 65536., 4294967296.])
    worst = 0.
    for e in (-1.7, 0., 1.3):
        bases = [modes(e, j % 2) for j in range(len(lengths))]
        left, right = [bases[0][1][:, 0]], [bases[-1][1][:, -1]]
        for b, length in zip(bases, lengths):
            left.append(push(b, left[-1], length, 1)[0])
        for b, length in reversed(list(zip(bases, lengths))):
            right.insert(0, push(b, right[0], length, -1)[0])
        nodes, weights = np.polynomial.legendre.leggauss(64)
        time = 0.
        for j, (b, length) in enumerate(zip(bases, lengths)):
            width = min(32., length/2)
            x = width*(1+nodes)/2
            points = np.r_[x, length/2, length-x]
            l = push(b, left[j], points, 1)
            r = push(b, right[j+1], length-points, -1)
            density = 2*(1/pairing(l, r)).real
            assert min(density) > 0
            time += (length-2*width)*density[len(x)] + width/2*(weights @ (density[:len(x)]+density[-len(x):]))
            speed = (1+3*b[0][1].imag**2)
            if j >= 3:
                assert abs(speed*density[len(x)]-1) < 1e-10
                err = abs(np.sum(lengths[:j+1])/time-speed)/speed
                assert err < .02, err
                if j == 4:
                    worst = max(worst, err)
    assert worst < 1e-4, worst
    print('last block relative speed discrepancy', worst)
    return worst


def phase():
    # Compare differentiated B with the integral of the central solution
    # density on a smooth, nonconstant medium. No closed form is used.
    k = 2*np.pi
    pot = (lambda x: -1+.4*np.sin(k*x), lambda x: .4*k*np.cos(k*x),
           lambda x: .7*np.cos(k*x+.3), lambda x: 0.)

    def jets(energy):
        _, y = lax3.floquet(energy, 0., pot)
        v = y[:, 1]/y[0, 1]
        v /= np.sqrt(-lax3.lagrange_form(v, v, pot[0](0.)).real)

        def rhs(x, u):
            return np.r_[lax3.rhs(x, u[:3], -1j*energy, pot), abs(u[0])**2]

        sol = solve_ivp(rhs, (0., .83), np.r_[v, 0j], rtol=2e-12, atol=1e-14, method='DOP853')
        assert sol.success
        return np.stack([v, sol.y[:3, -1]]), sol.y[3, -1].real

    def gauge(y):
        return y*np.exp(-1j*np.angle(y[:, :1]))

    worst = 0.
    for e in (-2., -.1, 1.35):
        y, tau = jets(e)
        h = 1e-5
        yp, ym = jets(e+h)[0], jets(e-h)[0]
        v = gauge(y)
        dv = (gauge(yp)-gauge(ym))/(2*h)
        correction = [1j*lax3.lagrange_form(d, u, pot[0](x)) for d, u, x in zip(dv, v, [0., .83])]
        derivative = np.angle(yp[-1, 0]/ym[-1, 0])/(2*h)
        worst = max(worst, abs(tau-derivative-correction[1]+correction[0]))
    assert worst < 2e-8, worst
    print('phase and time identity, max absolute error', worst)
    return worst


def packet():
    # Match three ordinary jets exactly before integrating over energy.
    e, de = np.linspace(-.65, .65, 513, retstep=True)
    weight = (1-(e/.65)**2)**6
    weight /= np.sqrt(de*np.sum(weight**2))
    l, r = (np.array([modes(a, p)[0] for a in e]) for p in (0., 1.))
    speeds = np.array([1+3*l[:, 1].imag**2, 1+3*r[:, 1].imag**2])
    roots = np.stack([l[:, 0], r[:, 1], r[:, 2]], axis=-1)
    powers = np.arange(3)[None, :, None]
    rhs = -(l[:, 1, None, None]**powers)
    coeff = np.linalg.solve(roots[:, None, :]**powers, rhs)[:, :, 0]
    assert np.max(abs(abs(coeff[:, 1])**2*speeds[1]/speeds[0]-1)) < 1e-11
    x = np.arange(-450., 450., .25)
    table = np.empty((len(x), len(e)), complex)
    for side, mask in enumerate((x < 0, x >= 0)):
        ex = np.exp(np.outer(x[mask], l[:, 1] if side == 0 else r[:, 1]))
        ev = np.exp(np.outer(x[mask], l[:, 0] if side == 0 else r[:, 2]))
        table[mask] = ex*(1 if side == 0 else -coeff[:, 1])+ev*(coeff[:, 0] if side == 0 else -coeff[:, 2])
    table *= weight*de/np.sqrt(2*np.pi*speeds[0])

    def norm(a):
        return np.linalg.norm(a)/2

    errors = []
    for side, sign in enumerate((-1, 1)):
        row = []
        for t in (sign*20, sign*80):
            wave = np.exp(-1j*t*e)
            u, v = (table @ np.stack([wave, wave*speeds[side]], axis=1)).T
            assert abs(norm(u)-1) < 1e-5, (t, norm(u))
            row.append(norm(x/t*u-v))
        assert row[1] < .35*row[0], row
        errors.append(row)
    print('step, position / time error at |t|=20,80', errors)
    return max(row[1]/row[0] for row in errors)


def main():
    plateau()
    gap = blocks()
    err = phase()
    ratio = packet()
    print(f'ALL PASS, blocks {gap:.3g}, phase {err:.3g}, packet ratio {ratio:.3g}')


if __name__ == '__main__':
    main()

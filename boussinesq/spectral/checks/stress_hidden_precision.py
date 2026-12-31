"""Thirty-decimal Taylor cross-check on the right piece from the rounded 3b log.

The Taylor integrator is independent of SciPy. Break the nine cells at both flat ends and discard
a bump only within 1/180 of its flat endpoint, where it is below 3e-39.
This convergence check is numerical, not an enclosure.
"""

from itertools import pairwise

import check_hidden_composition as check
import mpmath as mp


def weights(t, step, order):
    # Series coefficients of exp(1-1/(1-(t+step*z)^2)).
    a, b, c = 1-t*t, -2*t*step, -step*step
    w = [-1/a]
    f = [mp.exp(1+w[0])]
    for k in range(1, order):
        w.append(-(b*w[k-1]+(c*w[k-2] if k >= 2 else 0))/a)
        f.append(sum(j*w[j]*f[k-j] for j in range(1, k+1))/k)
    return f


def right(amps, order):
    # lambda=-3, decay exponent with cube 3i and negative real part.
    s = mp.root(3, 3)*mp.exp(5j*mp.pi/6)
    jet = [mp.mpc(1), s, s*s]
    edge = mp.mpf(1)/180
    nodes = [edge]
    while nodes[-1] < mp.mpf('.5'):
        nodes.append(min(nodes[-1]*mp.mpf('1.25'), mp.mpf('.5')))
    nodes = [mp.mpf(1), *[1-t for t in nodes[:-1]], *nodes[::-1], mp.mpf(0)]
    grid = []
    for a, b in pairwise(nodes):
        step = b-a
        zero = [mp.mpf(0)]*order
        grid.append((step/3, weights(a, step, order) if a < 1 else zero,
                     weights(a-1, step, order) if b > 0 else zero))
    for cell in reversed(range(9)):
        for dx, left, right_bump in grid:
            def series(start, left=left, right_bump=right_bump, cell=cell):
                a = amps[start+cell-1] if cell > 0 else 0
                b = amps[start+cell] if cell < 8 else 0
                return [a*l+b*r for l, r in zip(left, right_bump, strict=True)]

            q, p = series(0), series(8)
            p[0] -= 3
            u, v, w = ([z] for z in jet)
            for k in range(order):
                factor = dx/(k+1)
                u.append(factor*v[k])
                v.append(factor*(w[k]-sum(q[j]*u[k-j] for j in range(k+1))/2))
                w.append(-factor*sum(1j*p[j]*u[k-j]+q[j]*v[k-j]/2 for j in range(k+1)))
            jet = [sum(u), sum(v), sum(w)]
    return jet


def main():
    mp.mp.dps = 30
    x = check.logged()['right']
    amps = [mp.mpf(str(v)) for v in x]
    first = right(amps, 36)
    second = right(amps, 46)
    diff = max(abs(a-b) for a, b in zip(first, second, strict=True))
    print('30 dps Taylor jets:', [mp.nstr(z, 20) for z in second])
    print('orders 36 and 46:', mp.nstr(diff, 5))
    direct = check.transfer('right', x, -3.)@check.s.start_jet('right', -3.)
    err = max(abs(complex(z)-y) for z, y in zip(second, direct, strict=True))
    print('DOP853 discrepancy:', err)
    print('ratios', [mp.nstr(z/second[2], 16) for z in second[:2]])
    assert diff < 1e-15 and err < 1e-9
    print('ALL PASS')


if __name__ == '__main__':
    main()

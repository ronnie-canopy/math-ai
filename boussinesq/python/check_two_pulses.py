"""Part IV. Certify the two-pulse limit suggested by check_pzero_spectrum.

At E=1 use two transverse real matching coordinates at the midpoint.
The complex Evans function has singular real Jacobian there. Bound a
Newton map on the exact printed box in (mass, separation) using Arb.
The passage from zero width to smooth bumps is analytic in the paper.
"""
from flint import acb, acb_mat, arb, ctx


def evaluate(m, d):
    i = acb(0, 1)
    z = (arb(3).sqrt()-i)/2
    # exp(-m X/2)e(z) and its mass derivative.
    jet = (1, z-m/2, z*z-m*z/2+m*m/8)
    dm = (0, -arb(1)/2, -z/2+m/4)
    y = [acb(0) for _ in range(3)]
    ym = [acb(0) for _ in range(3)]
    yd = [acb(0) for _ in range(3)]
    for t in (z, i, -z.conjugate()):
        factor = (t*d/2).exp()/(3*t*t)
        a = factor*(t*t*jet[0]+t*jet[1]+jet[2])
        b = factor*(t*dm[1]+dm[2])
        for j in range(3):
            y[j] += t**j*a
            ym[j] += t**j*b
            yd[j] += t**(j+1)*a/2
    u, v, w = y
    f = [(v*u.conjugate()).real, (w*u.conjugate()).imag]
    cols = [[(h[1]*u.conjugate()+v*h[0].conjugate()).real,
             (h[2]*u.conjugate()+w*h[0].conjugate()).imag] for h in (ym, yd)]
    return f, [list(row) for row in zip(*cols, strict=True)], abs(u)


def midpoint(m, d, k):
    """Free flow and k derivative via a block exponential, regular at k=0."""
    z = (arb(3).sqrt()-acb(0, 1))/2
    a = acb_mat(6, 6)
    for j in (0, 3):
        a[j, j+1] = a[j+1, j+2] = d/2
        a[j+2, j] = -acb(0, 1)*k**3*d/2
    a[5, 0] = -3*acb(0, 1)*k**2*d/2
    t = k*z
    jet = acb_mat([[1], [t-m/2], [t*t-m*t/2+m*m/8], [0], [z], [2*t*z-m*z/2]])
    y = (a.exp()*jet)
    u, v, du, dv = (y[j, 0] for j in (0, 1, 3, 4))
    return (v*u.conjugate()).real, (dv*u.conjugate()+v*du.conjugate()).real


def exclude_extra(m, d):
    # At every eigenvalue Re(v conjugate(u)) vanishes, even if u = 0.
    assert arb("7.445915") < 5*arb.pi()/2
    for j in range(320):
        k = arb(2*j+1, 1)/256
        g, dg = midpoint(m, d, k)
        lower = -g if j < 120 else dg if j < 136 else g
        assert lower > arb("0.04"), (j, lower)


def main():
    ctx.prec = 160
    m, d = arb("3.722957145508"), arb("1.430665120416")
    r = arb("1e-10")
    delta = arb(0, r)
    f, j, _ = evaluate(m, d)
    _, box, u = evaluate(m+delta, d+delta)
    assert u > 0 and 2*(m+r) < arb("7.445915")
    det = j[0][0]*j[1][1]-j[0][1]*j[1][0]
    inverse = [[(j[1][1]/det).mid(), (-j[0][1]/det).mid()],
               [(-j[1][0]/det).mid(), (j[0][0]/det).mid()]]
    for k, row in enumerate(inverse):
        step = abs(sum(a*b for a, b in zip(row, f, strict=True)))
        lip = sum(abs(int(k == l)-sum(row[h]*box[h][l] for h in range(2))) for l in range(2))
        assert lip < arb("1e-6") and step+lip*r < arb("1e-11"), (lip, step)
    assert box[0][0]*box[1][1]-box[0][1]*box[1][0] < arb("-0.24")
    exclude_extra(m+delta, d+delta)
    print("ALL PASS: contraction and 320 spectral intervals")


if __name__ == "__main__":
    main()

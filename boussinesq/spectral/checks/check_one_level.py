"""IX.2.1. Enclose a three-pulse example and exclude every other level.

Use a regular cube-root coordinate on each half-axis. The free jet in
the negative-energy test is conjugated, but the left p pulse is unchanged.
Also certify a real line at the start of a long constant core.
The paper handles positive widths by smooth dependence.
"""
from flint import acb, acb_mat, arb, ctx


def jet(k, sign, a, d):
    """Jet just before the center pulse, with k derivative."""
    i = acb(0, 1)
    z = (arb(3).sqrt()-sign*i)/2
    t = k*z
    matrix = acb_mat(6, 6)
    for j in (0, 3):
        matrix[j, j+1] = matrix[j+1, j+2] = d
        matrix[j+2, j] = -i*sign*k**3*d
    matrix[5, 0] = -3*i*sign*k**2*d
    y = matrix.exp()*acb_mat([[1], [t], [t*t+i*a], [0], [z], [2*t*z]])
    return [y[j, 0] for j in range(6)]


def tests(k, sign, a, d, q, b):
    u, v, w, du, dv, _ = jet(k, sign, a, d)
    g = ((v-q*u/4)*u.conjugate()).real
    h = ((w-q*v/4-acb(0, 1)*b*u/2)*u.conjugate()).imag
    dg = ((dv-q*du/4)*u.conjugate()+(v-q*u/4)*du.conjugate()).real
    return g, h, dg


def edge(a, d):
    """Free exponential expansion and derivatives in mass and length."""
    i = acb(0, 1)
    z = (arb(3).sqrt()-i)/2
    y, ya = [], []
    for j in range(4):
        e = z**j*(z*d).exp()
        f = sum(i*t**j*(t*d).exp()/(3*t*t) for t in (z, i, -z.conjugate()))
        y.append(e+a*f)
        ya.append(f)
    u, v, w, _ = y
    assert abs(u) > 0
    jac = [[((h[j]-y[j]*h[0]/u)/u).imag for h in (ya, y[1:])] for j in (1, 2)]
    return [(v/u).imag, (w/u).imag], jac, (v/u).real


def certify_edge():
    a, d = arb("1.827070854312288"), arb("0.736834689489643")
    r = arb("1e-10")
    f, j, _ = edge(a, d)
    _, box, s = edge(a+arb(0, r), d+arb(0, r))
    assert arb("0.68") < s < arb("0.69")
    det = j[0][0]*j[1][1]-j[0][1]*j[1][0]
    assert abs(det) > arb("0.30")
    inverse = [[(j[1][1]/det).mid(), (-j[0][1]/det).mid()],
               [(-j[1][0]/det).mid(), (j[0][0]/det).mid()]]
    for k, row in enumerate(inverse):
        step = abs(sum(x*y for x, y in zip(row, f, strict=True)))
        lip = sum(abs(int(k == l)-sum(row[h]*box[h][l] for h in range(2))) for l in range(2))
        assert lip < arb("1e-6") and step+lip*r < arb("1e-12")


def budgets():
    # Write x=sqrt(kappa/s). Low blocks cost < 4x and < 4/x at unit energy.
    assert 2/arb("0.69")-arb("0.01") > arb("2.88")
    assert arb("1.9") > arb("1.83")+arb("0.01")
    # L=2/x-2.35 on x<=1/2. The reduction in Q/x^2 is >= 1.06/(1+.265*x).
    assert arb("1.06") > arb("0.9")*(1+arb("0.265")/2)
    assert 2*(arb("2.35")-arb("1.83")-arb("0.01")) > 1


def main():
    ctx.prec = 128
    certify_edge()
    budgets()
    a, d = arb("0.9052176"), arb("1.253672")
    u, v, w, *_ = jet(arb(1), 1, a, d)
    assert abs(u) > 0
    q = 4*(v/u).real
    b = (2*w/u-q*v/(2*u)).imag
    p = 2*a-b
    assert b < 0 and arb("2.7540375") < q < p < arb("2.7540377")
    assert 1/p > arb("0.3631032")
    assert 4*arb.pi() > 2*q+2*p and 4*arb.pi() > q
    for j in range(64):
        k = arb(2*j+1, 1)/64
        g, _, dg = tests(k, 1, a, d, q, b)
        lower = -g if j < 28 else dg if j < 36 else g
        assert lower > arb("0.18"), (j, lower)
        assert tests(k, -1, a, d, q, b)[1] > arb("0.8"), j
    print("ALL PASS: 128 intervals, Q =", q, "P =", p)


if __name__ == "__main__":
    main()

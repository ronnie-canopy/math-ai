"""Numerical diagnostics for the large-order limit in berezin-volume-shift.tex.
Run with mpmath and python-flint. Riesz values here are interval trials, not global searches.
"""
import mpmath as m

m.mp.dps = 60
p = m.mpf('0.5')
levels = [m.pi**2*n**2 for n in range(1, 81)]


def heat(t):
    weights = [m.exp(-t*l) for l in levels]
    z = sum(weights)
    mean = m.fdot(levels, weights)/z
    var = m.fdot([(l-mean)**2 for l in levels], weights)/z
    return -m.log(m.sqrt(4*m.pi*t)*z)/t, mean, var


def stationarity(t):
    c, mean, _ = heat(t)
    return mean-c-p/t


def trial(g, t, c):
    # Best shift allowed by this energy. At g <= 10000 the list covers
    # all positive summands at the time tested.
    z = c+g/t
    assert z < levels[-1]
    s = sum((1-t*(l-c)/g)**g for l in levels if l < z)
    logratio = (m.loggamma(g+p+1)-m.loggamma(g+1)
                + p*m.log(4*m.pi*t/g)+m.log(s))
    return g/t*m.expm1(logratio/(g+p))


def interval_trials():
    t = m.findroot(stationarity, (m.mpf('.2'), m.mpf('.22')))
    c, _, var = heat(t)
    coef = (p-t*t*var)/(2*t)
    print('time, shift, predicted coefficient', *(m.nstr(v, 14) for v in (t, c, coef)))
    assert coef > 0 and abs(stationarity(t)) < m.mpf('1e-45')
    for g in (20, 50, 100, 500, 1000, 5000, 10000):
        scaled = g*trial(g, t, c)
        print(g, m.nstr(scaled, 13), 'scaled error', m.nstr(g*(scaled-coef), 8))
        assert abs(scaled-coef) < 2/g


def certify_interval():
    """Enclose the limiting constants with Arb, independent of the trials."""
    from flint import arb, ctx
    ctx.prec = 160
    pi = arb.pi()

    def evaluate(time):
        # x_n = pi^2 t (n^2 - 1). Moments of x_n, before normalization.
        assert time > arb("0.2") and 120*pi**2*time > 200
        xs = [pi**2*time*(n*n-1) for n in range(1, 11)]
        # For n >= 11 and j <= 2, x^j exp(-x) <= exp(-x/2).
        # First omitted x/2 > 100, successive x/2 gaps exceed 1.
        assert 23*pi**2*time/2 > 1
        tail = arb(0, 2*(-arb(100)).exp())
        z, first, second = [sum(x**j*(-x).exp() for x in xs)+tail
                            for j in range(3)]
        lognorm = (4*pi*time).log()/2 + z.log()
        residual = arb(1)/2 - first/z - lognorm
        shift = pi**2 - lognorm/time
        coef = (arb(1)/2 - second/z + (first/z)**2)/(2*time)
        return residual, shift, coef

    left = arb("0.21022248763976")
    right = arb("0.21022248763978")
    assert evaluate(left)[0] > 0 and evaluate(right)[0] < 0
    _, shift, coef = evaluate(left.union(right))
    assert arb("7.54969920960") < shift < arb("7.54969920961")
    assert arb("1.00740116931") < coef < arb("1.00740116933")
    print("Arb enclosures passed", shift, coef)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    interval_trials()
    certify_interval()

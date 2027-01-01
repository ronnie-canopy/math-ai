"""Single-block certificates for the moving endpoint note.
Run with assertions enabled. Uses Proposition 10 and the existing Airy scan.
"""
import certify_power as power
from flint import arb, ctx

ROWS = [
    ('2.01', 6, 6), ('2.02', 7, 6), ('2.025', 8, 6),
    ('2.028', 9, 6), ('2.0288', 11, 7), ('2.02885', 13, 7),
    ('2.028858', 15, 8), ('2.0288589', 20, 9)
]


def verify(c, exponent, m):
    d = 10**exponent
    q = arb(d)/2+3
    w = 1-arb(m)/arb(d).sqrt()
    assert w > 0 and 1-w > 1/q
    top = w*power.EE**2/(2*arb(c))
    beta = (top/((power.PI*d).log()*2/d+arb(2)/(3*d*d)).exp()).union(top)
    assert beta > 0
    # Use w*q as an upper bound on the gamma cutoff for every d' >= d.
    delta = (-q*(w-1-w.log())).exp()/((2*power.PI*q).sqrt()*(1-w-1/q))
    lower = 2*arb(-2).exp()*(1-delta)
    upper = power.bound(d, beta)
    assert upper > 0 and lower > upper
    print(c, d, 'ratio', lower/upper)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ctx.prec = 192
    # Select J=45 for this run. Restore the original module state on exit.
    old = power.AL
    try:
        power.AL = power.airy_zeros(46)
        for row in ROWS:
            verify(*row)
    finally:
        power.AL = old

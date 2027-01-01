"""Stronger slope checks for Lotfi Hermi. See notes/interval-length-referee.md.
Run with python-flint and a precision in bits, default 96.
"""
import sys

from flint import arb, ctx

if not __debug__:
    raise RuntimeError('The certificate needs assertions enabled')
ctx.prec = int(sys.argv[1]) if len(sys.argv) > 1 else 96
import check_interval_length as cert


def audit():
    # Cover the physical frequencies by the original three ranges.
    goal = arb(3)/8
    a, _ = cert.small()
    b = cert.large_kappa()
    assert a > goal and b > goal
    n, low = cert.middle(goal=goal)
    assert low > goal
    print('kappa >= 2 pi, slope > 3/8:', n, 'boxes, lower bounds', a, b, low, flush=True)
    # Below the first harmonic only the spectral continuation is meant.
    start = arb(1)/200
    small, _ = cert.small(start, arb(1), jensen=True)
    assert small > 0
    n, low = cert.middle(amin=start, kmin=arb(1), kmax=2*cert.PI)
    assert low > 0
    print('1 <= kappa <= 2 pi:', n, 'boxes, lower bounds', small, low)
    print('PASS at', ctx.prec, 'bits')


if __name__ == '__main__':
    audit()

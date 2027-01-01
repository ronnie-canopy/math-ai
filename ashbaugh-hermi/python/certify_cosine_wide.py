"""Sign of the fourth-order cost of a*cos(2 pi k s) for EVERY wide interval, k=1,2,3.

Prepared for Lotfi Hermi. Ball arithmetic, period one. See notes/cosine-wide.md.
With y = D - sqrt(pi) the coefficient K(D) of a^4 satisfies
  K(D) F0(D)^2 = d4*y + d2^2/2 + (error of order exp(-D^2/2)).
Two certified values of K therefore fix the line, and with it the sign for all
larger D and the limit of D*K(D). Values of K come from certify_cosine_range.py.
"""
from concurrent.futures import ProcessPoolExecutor

from certify_cosine_range import PI, F, ball, cover
from flint import arb

ROOT = PI.sqrt()


def value(job):
    """K at the side D with D^2 = pi w/(2k). Returned as strings for pickling."""
    k, w, N, M = job
    D = (PI*arb(w)/(2*k)).sqrt()
    alpha = (PI/D)**2
    K = (PI**2*k*k*D)**4/alpha**3*F(w, w, N, M, harmonic=k)
    return tuple(x.mid().str(40, radius=False)+' '+x.rad().upper().str(5, radius=False) for x in (D, K))


def read(text):
    mid, rad = text.split()
    return arb(mid)+ball(2*arb(rad))+ball(arb(10)**-30)


def theta(D):
    """sum over m>=1 of exp(-m^2 D^2)."""
    return sum((-m*m*D*D).exp() for m in range(1, 5))+ball(2*(-25*D*D).exp())


def error(D, k):
    """Bound for |K F0^2 - (d4 y + d2^2/2)|. It decreases for D >= 5."""
    s2 = (k*PI)**2                       # variance of the shift direction
    sd = (PI**2/3-PI).sqrt()             # standard deviation of the range
    T = (2*theta(D)).sqrt()              # L2 norm of (R-D)_+
    t2, t4 = s2/arb(2).sqrt()*T, s2**2/arb(24).sqrt()*T
    d2, d4 = s2/arb(2).sqrt()*sd, s2**2/arb(24).sqrt()*sd
    t0 = 2*D*theta(D)
    return d4*t0+t4*(D-ROOT+t0)+d2*t2+t2**2/2


def line(D, K, k):
    F0 = D-ROOT+2*D*theta(D)
    return D-ROOT, K*F0**2+ball(error(D, k))


def report(k, first, second):
    (D1, K1), (D2, K2) = [tuple(map(read, v)) for v in (first, second)]
    (y1, h1), (y2, h2) = line(D1, K1, k), line(D2, K2, k)
    slope = (h2-h1)/(y2-y1)
    assert slope < 0 and h2+ball(error(D2, k)) < 0
    print(f'k={k}: K<0 for all D >= {float(D2):.4f}.  lim D*K(D) =', slope.str(6),
          ' d2^2/2 =', (h2-slope*y2).str(6), flush=True)


def between(job):
    k, lo, hi, N, M = job
    cover(f'k={k}', lo, hi, -1, N, M, 1., harmonic=k)


if __name__ == '__main__':
    # w = 2k D^2/pi. Sides near 6.45 and 8, and the stretch from 3.99 to 8 for k=2,3.
    jobs = [(k, w*k, 512*k, m) for k in (1, 2, 3) for w, m in ((26.5, 12), (40.8, 15))]
    gaps = [(2, 20.2, 40., 256, 9), (2, 40., 81.7, 512, 15),
            (3, 30.3, 60., 256, 9), (3, 60., 122.5, 512, 15)]
    assert all(arb(lo) < 2*k*16/PI for k, lo, *_ in gaps[::2])
    with ProcessPoolExecutor(4) as pool:
        waiting = [pool.submit(between, g) for g in gaps]
        found = list(pool.map(value, jobs))
        for k in (1, 2, 3):
            report(k, *found[2*k-2:2*k])
        for w in waiting:
            w.result()

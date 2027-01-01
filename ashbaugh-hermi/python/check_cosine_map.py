"""Map d log C / d log D for a path near a*cos(2 pi s) on an interval, period one.

Prepared for Lotfi Hermi. Floating point evidence, no certified error bound.

The path is the polygon through 32 points of the cosine. On each straight piece
the kernel for moving walls is exactly the static killed kernel times
exp(-d(y-x)/(2h) - d^2/(4h)), where d is the displacement in time h. Every entry
is positive, so products lose nothing to cancellation. (A sine basis fails for
long intervals and large motions.) Gauss-Legendre quadrature is used in space.
The static kernel comes from reflections.

A second test takes random polygons that are odd in time and convex on half a
period. The folding argument in tex/moving-domains.tex orders their costs.
"""
from concurrent.futures import ThreadPoolExecutor
from math import pi

import numpy as np

STEPS = 32
H = 1/STEPS
B = np.cos(2*pi*np.arange(STEPS+1)/STEPS)
JUMPS = np.diff(B)


def log_mass(D, a, n, jumps=JUMPS):
    """log of the trace for the moving interval, up to a factor free of a."""
    u, w = np.polynomial.legendre.leggauss(n)
    x, w = D*u/2, D*w/2
    diff, total = x[:, None]-x[None, :], x[:, None]+x[None, :]
    kernel = np.zeros((n, n))
    reach = int(np.ceil(6*np.sqrt(4*H)/D))+2
    for m in range(-reach, reach+1):
        kernel += np.exp(-(diff+2*m*D)**2/(4*H))
        kernel -= np.exp(-(total+(2*m+1)*D)**2/(4*H))
    kernel = np.maximum(kernel, 0)*np.sqrt(w[:, None]*w[None, :])/np.sqrt(4*pi*H)
    product, log_scale = np.eye(n), 0.
    for d in jumps*a:
        # diff is x-y, from x to y in the moving frame
        product = product@(kernel*np.exp(d*diff/(2*H)-d*d/(4*H)))
        size = product.max()
        product /= size
        log_scale += np.log(size)
    return log_scale+np.log(np.trace(product))


def cost_and_slope(D, a, n, h=2e-3, jumps=JUMPS):
    """C, and dC/dlog D by a fourth-order difference."""
    c = {s: log_mass(D*np.exp(s*h), 0., n)-log_mass(D*np.exp(s*h), a, n, jumps)
         for s in (-2, -1, 0, 1, 2)}
    return c[0], (8*(c[1]-c[-1])-(c[2]-c[-2]))/(12*h)


def odd_convex(rng):
    """Displacements of a random polygon, odd in time, convex on [0, 1/2]."""
    jumps = rng.exponential(size=STEPS//2)*(rng.random(STEPS//2) < rng.choice([.15, .5, 1]))
    slopes = np.cumsum(jumps)
    slopes = slopes-slopes.mean()
    if np.ptp(slopes) == 0:
        return odd_convex(rng)
    whole = np.concatenate([slopes, slopes[::-1]])
    return whole/np.ptp(np.cumsum(whole))*2


def folding_test(pool, count=60):
    rng = np.random.default_rng(5)
    cases = [(np.exp(rng.uniform(np.log(.5), np.log(8))),
              np.exp(rng.uniform(np.log(.1), np.log(5))), odd_convex(rng))
             for _ in range(count)]
    values = np.array(list(pool.map(
        lambda c: cost_and_slope(c[0], c[1], 110, jumps=c[2]), cases)))
    if not np.all((values[:, 0] > 0) & (values[:, 1] < 0)):
        raise ArithmeticError('An odd convex path violates the proved order')
    print(count, 'odd convex paths, all slopes negative. d log C / d log D from',
          np.min(values[:, 1]/values[:, 0]), 'to', np.max(values[:, 1]/values[:, 0]))


def main():
    lengths = np.geomspace(.4, 10, 15)
    sizes = np.geomspace(.1, 6.4, 13)
    points = [(D, a) for D in lengths for a in sizes]
    with ThreadPoolExecutor(4) as pool:
        coarse, fine = [np.array(list(pool.map(lambda p: cost_and_slope(*p, n), points)))
                        for n in (90, 130)]
        folding_test(pool)
    D, a = np.array(points).T
    print('Points', len(points), ' largest relative cutoff change in C and slope',
          np.max(abs(coarse/fine-1), axis=0))
    free = np.sum(JUMPS**2)/(4*H)*a*a
    if not np.all((fine[:, 0] > 0) & (fine[:, 0] < free)):
        raise ArithmeticError('Cost outside its proved range (0, free cost)')
    # A polygon has jumps in velocity, so the narrow rate here is not the D^4
    # rate proved for bounded acceleration.
    print('Strictly negative slopes', np.sum(fine[:, 1] < 0))
    table = (fine[:, 1]/fine[:, 0]).reshape(len(lengths), len(sizes))
    print('d log C / d log D. Rows are D, columns are a.')
    print('         '+' '.join(f'{x:8.2f}' for x in sizes[::2]))
    for d, row in zip(lengths, table):
        print(f'{d:7.2f}  '+' '.join(f'{x:8.4f}' for x in row[::2]))
    if not np.all(fine[:, 1] < 0):
        raise ArithmeticError('A nonnegative slope: refine before drawing conclusions')


if __name__ == '__main__':
    main()

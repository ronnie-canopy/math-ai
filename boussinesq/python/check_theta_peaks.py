"""Paper 0, large theta peaks. Deterministic numerical checks, not proofs.

Use the square-lattice Weierstrass function via a row sum (constant fixed
by fourfold symmetry). On a fine phase grid test the one-point tail and
maxima over a short real segment and a full period. The latter must not
be counted twice when observing two periods. In genus three use rounded
periods from the test of Conjecture 3, checking pole strength and the
curvature density independently of phase sampling. These periods are
illustrative, not a replacement for check_conjecture3_certified.py.
"""

from itertools import product

import numpy as np
from scipy.optimize import root

PI = np.pi


def wp(z):
    # Sum over horizontal lattice rows. Subtract the regular part at 0.
    ans = PI**2/np.sin(PI*z)**2-PI**2/3
    for m in range(1, 8):
        for a in [1j*m, -1j*m]:
            ans += PI**2*(1/np.sin(PI*(z-a))**2-1/np.sin(PI*a)**2)
    return ans


def elliptic():
    assert abs(wp(.5+.5j)) < 1e-12
    assert abs(wp(1e-4)*1e-8-1) < 1e-12
    n = 4096
    # Outside this narrow strip |3 wp| is far below either test height.
    x = (np.arange(n)+.5)/n
    y = (np.arange(-n//16, n//16)+.5)/n
    vals = abs(3*wp(x[None, :]+1j*y[:, None]))
    for height in (3000, 12000):
        hits = vals > height
        point = height*hits.sum()/n**2
        # On a cyclic row with a single arc of hits, an interval of k
        # grid steps adds exactly k starting positions, until saturation.
        assert np.max((hits & ~np.roll(hits, 1, axis=1)).sum(axis=1)) == 1
        size = hits.sum(axis=1)
        assert abs(point-3*PI) < .07
        for k in [n//2, n, 2*n]:
            count = np.minimum(size[size > 0]+k, n).sum()
            scaled = np.sqrt(height)*count/n**2
            target = 2*np.sqrt(3)*min(1, k/n)
            assert abs(scaled-target) < .20
            print(f"H={height}, T={k/n:g}: scaled single {point:.4g}, window {scaled:.4g}")


def irrational():
    alpha = (np.sqrt(5)-1)/2
    for n in (100, 1000, 10000):
        # Lattice 1+i*alpha, i. Real line with offset i/2.
        a = np.arange(n+1)*alpha
        d = np.min(abs(a-np.floor(a)-.5))
        assert 1/16 < n*d < 2
        # Evaluate at horizontal projections onto the orbit. Period i
        # becomes a real period under multiplication by -i.
        tau = -alpha+1j
        z = d
        value = PI**2/np.sin(PI*z)**2-PI**2/3
        for m in range(-7, 8):
            if m:
                value += PI**2*(1/np.sin(PI*(z-m*tau))**2-1/np.sin(PI*m*tau)**2)
        assert abs(d*d*value-1) < 1e-6


def rotation_grid():
    # The closest returns can stall when a partial quotient is large.
    # At q_n visits the largest circular gap is at most 3/q_n.
    # Up to q_(n+1)/n^2 visits all points lie near the same grid.
    alpha = np.sqrt(10001)-100
    q, r = 200, 40001
    n = 2
    pts = np.arange(r//(n*n))*alpha % 1
    grid = np.sort(pts[:q])
    assert np.max(np.diff(np.r_[grid, grid[0]+1])) < 3/q
    assert np.max(abs(q*pts-np.rint(q*pts))) <= 1/(n*n)
    target = .5/q
    assert np.min(abs((pts-target+.5) % 1-.5)) >= .25/q


def genus_three():
    omega = 1j*np.array([[-.31602, -.44719, .46239], [.35885, -.13376, .20678],
                         [-.04193, .05026, .0304]])
    tau = np.array([[1.99808j, -.5+.70936j, .5-.10241j],
                    [-.5+.70936j, -.5+1.62454j, .5-.46696j],
                    [.5-.10241j, .5-.46696j, .92063j]])
    Y = tau.imag
    U = np.linalg.inv(omega)[:, 0]
    density = np.vdot(U, np.linalg.solve(Y, U)).real

    def theta(v, radius=6):
        offset = np.rint(-np.linalg.solve(Y, v.imag))
        n = np.array(list(product(range(-radius, radius+1), repeat=3)))+offset
        terms = np.exp(1j*PI*(np.einsum("ij,jk,ik->i", n, tau, n)+2*(n@v)))
        d = 2j*PI*(n@U)
        return terms.sum(), (terms*d).sum(), (terms*d*d).sum()

    def vals(pair):
        v = np.linalg.solve(omega, [*pair, 0])
        t = theta(v)[0]*np.exp(-PI*v.imag @ np.linalg.solve(Y, v.imag))
        return [t.real, t.imag]

    sol = root(vals, [1.5298, -2.4783], tol=1e-12)
    assert np.linalg.norm(vals(sol.x)) < 1e-11
    v = np.linalg.solve(omega, [*sol.x, 0])
    for h in [1e-4, 1e-5]:
        t, b, c = theta(v+h*U)
        assert abs(3*h*h*(c/t-(b/t)**2)+3) < 1e-5

    # Jensen mean at radius r, minus the known curvature correction.
    # A disc around a regular point with no zeros gives the density.
    v = np.array([.1+.12j, .2-.03j, .07j])

    def log_norm(z):
        y = z.imag
        return np.log(abs(theta(z)[0]))-PI*y @ np.linalg.solve(Y, y)

    r = .015
    avg = np.mean([log_norm(v+r*U*np.exp(2j*PI*j/48)) for j in range(48)])
    measured = 2*(log_norm(v)-avg)/(PI*r*r)
    print(f"genus 3 curvature: {density:.9f}, circle mean {measured:.9f}")
    assert abs(measured-density) < 1e-8


def main():
    elliptic()
    irrational()
    rotation_grid()
    genus_three()
    print("ALL PASS")


if __name__ == "__main__":
    main()

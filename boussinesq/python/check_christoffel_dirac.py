"""Finite diagnostics for tex/christoffel_3_systems.tex and §18 of notes/christoffel-endpoints.md.

Compare the canonical-system identities with independent Gauss integration,
including singular A and a Schrödinger spike. The column m,1 selects the
decaying solution after a free Dirac tail. Check finite Weyl residues and a
solvable example with two distinct subsequence limits. Use short transfers
for Gram matrices, since long growing columns can lose their determinant.
Double precision except for the integer counts, which need more than 53 bits.
These are diagnostics, not proofs of limits.
"""

import numpy as np
from flint import arb, ctx
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.optimize import brentq

J = np.array([[0., -1.], [1., 0.]])
I = np.eye(2)
PI = np.pi
X, W = leggauss(24)


def transfer(cells, z, integrate=True):
    t = I.astype(complex)
    g = np.zeros((2, 2), complex)
    for length, a, b in cells:
        generator = J @ (z*a - b)
        if integrate:
            for x, w in zip(X, W, strict=True):
                u = expm(generator*(x+1)*length/2) @ t
                g += (length*w/2)*(u.conj().T @ a @ u)
        t = expm(generator*length) @ t
    return t, g


def area(g):
    return np.sqrt(max(0., np.linalg.det(g).real))


def examples():
    rng = np.random.default_rng(418)
    free = [(1., I, 0*I)]
    dirac, schrodinger, singular = [], [], []
    for j in range(6):
        b = rng.normal(size=(2, 2))
        dirac.append((.25, I, (b+b.T)/2))
        v = 40. if j == 3 else rng.uniform(-2., 2.)
        schrodinger.append((.025 if j == 3 else .25, np.diag([1., 0.]), np.diag([v, -1.])))
        u = rng.normal(size=2)
        singular.append((.25, np.outer(u, u), 0*I))
    return free, dirac, schrodinger, singular


def gram_checks(cells):
    # Start a new block at every cut. A gauge of determinant one makes
    # its real Gram matrix a scalar. Test the lower bound in both directions.
    g0 = transfer(cells, 0.)[1].real
    d = area(g0)
    assert d > .01
    s = np.sqrt(d)*np.linalg.inv(np.linalg.cholesky(g0).T)
    np.testing.assert_allclose(s.T @ g0 @ s, d*I, atol=2e-13)
    for x in (-1.1, 0., .8):
        last = 0.
        for y in (.05, .4, 1.):
            z = x + 1j*y
            t, g = transfer(cells, z)
            lower = d/(1+2*d*abs(z))**2
            assert np.linalg.eigvalsh(s.T @ g @ s).min() >= lower - 1e-12
            a, b, c, e = t.ravel()
            k = g[0, 0].real
            np.testing.assert_allclose(k, abs(a)**2*(c/a).imag/y, rtol=2e-11)
            assert k > last
            last = k
            # Free tail has m=i. The backward Möbius action fixes the sign.
            m = (1j*e-b)/(a-1j*c)
            v = np.array([m, 1.])
            bound = (v.conj() @ g @ v).real
            assert 0 < bound <= m.imag/y + 1e-11
            assert k*bound >= area(g)**2 - 1e-11
            assert k >= y*lower**2/m.imag - 1e-11
            # Compare two successive allocations of the same block.
            t2, g2 = transfer(cells*2, z)
            np.testing.assert_allclose(t2, t @ t, atol=2e-12)
            assert g2[0, 0].real >= k*(1+2*y*lower) - 1e-11


def residues(cells):
    def entry(x):
        return transfer(cells, x, False)[0][0, 0].real

    grid = np.linspace(-10., 10., 401)
    a = np.array([entry(x) for x in grid])
    indices = np.flatnonzero(a[1:]*a[:-1] < 0)
    assert len(indices) >= 1
    for j in indices:
        root = brentq(entry, grid[j], grid[j+1], xtol=1e-14)
        t, g = transfer(cells, root)
        # m_R = -b/a has residue -1/k. Complex step differentiates a.
        da = transfer(cells, root+1e-7j, False)[0][0, 0].imag/1e-7
        np.testing.assert_allclose(t[0, 1].real/da, 1/g[0, 0].real, rtol=3e-10)
    return len(indices)


def alternating():
    # A=aI, B=0, each new block dominates its predecessors.
    # Count zeros in (-1,1] directly, without ever forming a large transfer.
    length = mass = 0
    for j in range(1, 9):
        rate = 1 if j % 2 else 3
        width = 2**(j*j)
        length += width
        mass += rate*width
        with ctx.workprec(160):
            q = mass/arb.pi()
            count = (q+.5).floor() - (-q+.5).floor()
            assert count.is_exact() and abs(count - 2*q) < 1
            count = int(count.unique_fmpz())
        if j <= 3:
            z = .2 + .002j
            t, g = transfer([(mass, I, 0*I)], z)
            np.testing.assert_allclose(t[0, 0], np.cos(z*mass), rtol=1e-11)
            np.testing.assert_allclose(g[0, 0], np.sinh(2*z.imag*mass)/(2*z.imag), rtol=1e-11)
        if j >= 7:
            assert abs(length/mass-1/rate) < 3e-4
            assert abs(count/(2*length)-rate/np.pi) < 1e-4
    # A single rank-one direction has no positive block area.
    assert area(transfer([(3., np.diag([1., 0.]), 0*I)], 0.)[1]) == 0


def spikes():
    """Integrate the first three oscillatory intervals in both coordinates.
    Reset the initial transfer to identity on each interval. Verify the phase
    of the first column and the free-tail density from the entire transfer.
    """
    for n in (1, 2, 3):
        freq = 2*np.pi*n**3
        for k in (.7, 1.4):
            def rhs(x, data, freq=freq, n=n, k=k):
                f = np.sin(freq*x)/n**2
                potential = 2*np.pi*n*np.cos(freq*x) + f**2
                raw = np.array([[0., -1.], [k*k-potential, 0.]])
                gauge = np.array([[f, -1.], [k*k, -f]])
                u, v = data[:8].reshape(2, 2, 2)
                return np.r_[(raw @ u).ravel(), (gauge @ v).ravel(),
                             k-f*np.sin(2*data[-1])]

            out = solve_ivp(rhs, (0, 1), np.r_[I.ravel(), I.ravel(), 0.],
                            method="DOP853", atol=1e-12, rtol=1e-11, max_step=.5/n**3)
            assert out.success
            u, v = out.y[:8, -1].reshape(2, 2, 2)
            np.testing.assert_allclose(u, v, atol=2e-9, rtol=0.)
            a, b, c, e = u.ravel()
            theta = out.y[-1, -1]
            assert abs(theta-k) <= 1/n**2
            assert abs(a*np.sin(theta)-c/k*np.cos(theta)) < 2e-9
            m = (1j*e/k-b)/(a-1j*c/k)
            assert abs(m.imag - 1/(k*a*a+c*c/k)) < 2e-9


def periodic_bands():
    """(3) in bands of random periodic systems: rho from the Floquet phase, w from the Weyl fixed point."""
    rng, done, worst = np.random.default_rng(5), 0, 0.0
    while done < 20:
        cells = []
        for _ in range(4):
            g, h = rng.normal(size=(2, 2)), rng.normal(size=(2, 2))
            a = g@g.T if rng.random() < .7 else np.outer(g[0], g[0])
            cells.append((-J@a, -.6*J@(h+h.T), a, rng.uniform(.3, 1)))
        total = sum(c[3] for c in cells)

        def cell(z, cells=cells):      # transfer and Gram matrix by a block exponential
            t, gram = I.astype(complex), np.zeros((2, 2), complex)
            for ja, jb, a, length in cells:
                m = jb-z*ja
                block = np.block([[-m.conj().T, a], [np.zeros((2, 2)), m]])
                e = expm(block*length)
                gram += t.conj().T@e[2:, 2:].conj().T@e[:2, 2:]@t
                t = e[2:, 2:]@t
            return t, gram

        x = rng.uniform(-4, 4)
        t, gram = cell(x)
        if abs(np.trace(t).real) > 1.9:
            continue
        phase = [np.arccos(np.trace(cell(x+s)[0]).real/2) for s in (-1e-5, 1e-5)]
        rho = abs(phase[1]-phase[0])/(2e-5*PI*total)
        value, vector = np.linalg.eig(cell(x+1e-9j)[0])
        decaying = vector[:, np.argmin(abs(value))]
        w = (decaying[0]/decaying[1]).imag/PI
        v, k = np.array([1, 0], complex), 0.0
        for _ in range(4000):
            k += (v.conj()@gram@v).real
            v = t@v
        worst = max(worst, abs(4000*total/k*rho/w-1))
        done += 1
    assert w > 0 and worst < 2e-3, worst
    print(f"20 band energies of periodic systems, L lambda_L rho/w = 1 within {worst:.1e}")


def main():
    roots = 0
    for cells in examples():
        gram_checks(cells)
        roots += residues(cells)
    alternating()
    spikes()
    periodic_bands()
    print(f"36 Gram, Weyl and growth checks, {roots} residues, 8 alternating lengths, 6 spike tests, rank-one control")
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""How rare is an eigenvalue of multiplicity mu (note eigenvalue-persistence.md, #236).

An eigenvalue E of multiplicity mu persists to first order in the direction dH exactly if
<u_i, dH u_j> = c delta_ij and <psi_0, dH u_j> = 0 for the eigenfunctions u_j and the remaining
bounded solution psi_0. These are mu(mu+2)-1 real conditions. Tested here:
A  products of free exponentials: independence for all coefficients (Vandermonde), one coefficient,
   coincidences between energies;
B  the double eigenvalue of order five of check_odd_double.py: first variation against differences,
   rank 8 (general) and 5 (even), and first-order persistence exactly on the kernel.
"""
import numpy as np
import sympy as sp
from scipy.linalg import expm, null_space

rng = np.random.default_rng(236)


def rank(m, tol=1e-9):
    s = np.linalg.svd(np.asarray(m), compute_uv=False)
    return int((s > tol*s[0]).sum())


# ---------- A. free exponentials ----------
def roots(n, lam):
    """Roots of i z^n = lam with Re z > 0, and the imaginary one first."""
    z = abs(lam)**(1/n)*np.exp(1j*(np.angle(-1j*lam)+2*np.pi*np.arange(n))/n)
    osc = z[np.argmin(abs(z.real))]
    return np.array([1j*osc.imag, *z[z.real > 1e-9*abs(lam)**(1/n)]])


def density(j, a, b):
    """Weight of exp((a+conj b)x) in the density of the symmetric operator of order j."""
    m, bb = j//2, np.conj(b)
    return (a*bb)**m*(1 if j % 2 == 0 else 1j*(a-bb))


def free_rank(n, lams, orders):
    """Real rank of the products (not |oscillating|^2) and the number of real unknowns."""
    exps, cols = [], []
    for lam in lams:
        z = roots(n, lam)
        assert len(z) == (n+1)//2
        for i, a in enumerate(z):
            for m, b in enumerate(z):
                if i or m:
                    exps.append(a+np.conj(b))
                    cols.append([density(j, a, b) for j in orders])
    exps, cols = np.array(exps), np.array(cols)
    # Different exponentials are independent, so the rank is the sum over the different sums s.
    left, total, sizes = list(range(len(exps))), 0, []
    while left:
        same = [i for i in left if abs(exps[i]-exps[left[0]]) < 1e-9]
        total += rank(cols[same])
        sizes.append(len(same))
        left = [i for i in left if i not in same]
    return total, len(exps), max(sizes)


def part_a():
    for n in (3, 5, 7, 9):
        k = (n-1)//2
        s = 1.3-0.4j
        t = np.roots(np.poly1d([1, s/2])**n+np.poly1d([-1, s/2])**n)
        gap = min(abs(t[i]-t[j]) for i in range(len(t)) for j in range(i))
        assert len(t) == n-1 and gap > 1e-3
        lams = [1.0, -1.0, 2.7, -0.4]
        full = free_rank(n, lams, range(n-1))
        assert full[0] == full[1] == 4*k*(k+2), (n, full)
        for j in range(n-1):
            assert free_rank(n, [1.0], [j])[0] == k*(k+2)
            assert free_rank(n, [1.0, -1.0], [j])[0] == k*(k+2)  # E and -E always coincide
            assert free_rank(n, [1.0, 2.7], [j])[0] == 2*k*(k+2)
        print(f"n={n}: {n-1} different roots t, all coefficients rank {full[0]} of {full[1]} at four energies, "
              f"each single coefficient {k*(k+2)} at one energy")
    # n = 5: two parallel diagonals of the pentagon, ratio the golden mean
    g = (1+5**.5)/2
    for sign in (1, -1):
        one = free_rank(5, [1.0, sign*g**5], [0])
        allc = free_rank(5, [1.0, sign*g**5], range(4))
        print(f"n=5, energies 1 and {sign*g**5:.4f}: g of order 0 alone {one[0]} of {one[1]}, all coefficients {allc[0]}")
        assert allc[0] == 16
        if one[0] < 16:
            print("   a coincidence that one coefficient does not separate")


# ---------- B. the double eigenvalue of order five ----------
B0 = np.diag([1., -1, 1, -1, 1])[:, ::-1]
S = {0: np.zeros((5, 5), complex), 1: np.zeros((5, 5), complex)}
S[0][0, 0] = 1
S[1][0, 1], S[1][1, 0] = 1j, -1j
Y = S[0]


def gen(lam, w):
    """w = {order: value}; jets y_0..y_4 of quasi-derivatives."""
    form = sum(v*S[j] for j, v in w.items())-lam*Y
    return np.diag(np.ones(4), 1)+1j*B0@form


def left_right(lam, steps):
    """Decaying planes from both ends, transported to the center cell boundary."""
    z = np.exp(1j*np.pi*np.array([-1, 3])/10)*lam**.2
    q = [np.array([r**j for j in range(5)]) for r in (z, -np.conj(z))]
    half = len(steps)//2
    a, b = q
    for w, h in steps[:half]:
        a = np.linalg.qr(expm(gen(lam, w)*h)@a)[0]
    for w, h in steps[half:][::-1]:
        b = np.linalg.qr(expm(-gen(lam, w)*h)@b)[0]
    return a, b


def certified_steps():
    """The values displayed in odd-double.md; the exact solution is within 1e-7 of them."""
    p = [-12.7033867335463, 0.777977438904802, 20.4057729337905, 1.13147740069701,
         -44.9642245831736, 1.20869923748687, 299.147623681692, 0.49753446020073]
    half = [({1: p[i]}, p[i+1]) for i in range(0, 8, 2)]
    return half+half[::-1]


def refine(steps, m):
    return [(dict(w), h/m) for w, h in steps for _ in range(m)]


def shifted(steps, order, d):
    return [({**w, order: w.get(order, 0)+e}, h) for (w, h), e in zip(steps, d, strict=True)]


def angles(lam, steps):
    """The two least singular values of (V_-, V_+): zero exactly at a double eigenvalue."""
    return np.linalg.svd(np.hstack(left_right(lam, steps)), compute_uv=False)[-2:]


def pairing(steps, order):
    """Real matrix: columns are cells, rows the 8 real entries of <psi_i, dH u_j>; also dE."""
    a, b = left_right(1., steps)
    v = null_space(np.hstack([a, -b]), rcond=1e-6)
    assert v.shape[1] == 2
    n0 = a@v[:2]
    bounded = null_space(np.vstack([a.conj().T@B0, b.conj().T@B0]), rcond=1e-6)
    assert bounded.shape[1] == 3
    # psi_0: the part of the bounded solutions not in the eigenspace
    q = np.linalg.qr(n0)[0]
    psi0 = null_space(np.vstack([q.conj().T, null_space(bounded.conj().T).conj().T]))
    assert psi0.shape[1] == 1
    full = np.hstack([n0, psi0])
    half = len(steps)//2
    pieces, y = [None]*len(steps), full
    for i in range(half-1, -1, -1):
        w, h = steps[i]
        y = expm(-gen(1., w)*h)@y
        pieces[i] = y
    y = full
    for i in range(half, len(steps)):
        pieces[i] = y
        y = expm(gen(1., steps[i][0])*steps[i][1])@y

    def integral(y0, w, h, form):
        # int y* form y over the cell by the block exponential (Van Loan)
        g = gen(1., w)
        big = np.zeros((10, 10), complex)
        big[:5, :5], big[:5, 5:], big[5:, 5:] = -g.conj().T, form, g
        e = expm(big*h)
        return y0.conj().T@(e[5:, 5:].conj().T@e[:5, 5:])@y0

    cells = [integral(y0, w, h, S[order]) for y0, (w, h) in zip(pieces, steps, strict=True)]
    mass = sum(integral(y0, w, h, Y) for y0, (w, h) in zip(pieces, steps, strict=True))
    # free tails: Gram matrix of the scalar entries for the decaying part
    for frame, end, sgn in ((0, pieces[0], 1), (1, y, -1)):
        z = np.exp(1j*np.pi*np.array([-1, 3])/10)
        z = z if frame == 0 else -np.conj(z)
        e = np.array([r**np.arange(5) for r in z]).T
        osc = np.array([[(-1j)**j] for j in range(5)])
        c = np.linalg.solve(np.hstack([e, osc, null_space(np.hstack([e, osc]).conj().T)]), end)
        assert np.abs(c[2, :2]).max() < 1e-4 and np.abs(c[3:]).max() < 1e-4
        ex = np.array([*z, -1j])
        gram = np.zeros((3, 3), complex)
        for i in range(3):
            for j in range(3):
                if min(i, j) < 2:
                    gram[i, j] = sgn/(np.conj(ex[i])+ex[j])
        mass = mass+c[:3].conj().T@gram@c[:3]

    def real(m):
        return [m[0, 0].real, m[1, 1].real, m[0, 1].real, m[0, 1].imag,
                m[2, 0].real, m[2, 0].imag, m[2, 1].real, m[2, 1].imag]

    return np.array([real(c) for c in cells]).T, np.array(real(mass)), n0, psi0


def part_b():
    steps = refine(certified_steps(), 3)
    print(f"double eigenvalue: least singular values {angles(1., steps)}")
    assert angles(1., steps).max() < 1e-8
    for order, name in ((1, "first-order coefficient"), (0, "scalar potential")):
        m, mass, n0, psi0 = pairing(steps, order)
        scale = np.abs(m).max(axis=1)
        mm = m/scale[:, None]
        sv = np.linalg.svd(mm, compute_uv=False)
        even = mm[:, :12]+mm[:, 12:][:, ::-1]
        se = np.linalg.svd(even, compute_uv=False)
        withe = rank(np.column_stack([mm, mass/scale]), 1e-7)
        print(f"{name}: singular values {sv[0]:.2f} .. {sv[-1]:.1e}, rank {rank(mm, 1e-7)}; even class "
              f"{se[4]:.1e} | {se[5]:.1e}, rank {rank(even, 1e-7)}")
        assert rank(mm, 1e-7) == 8 and rank(even, 1e-7) == 5 and withe == 8
        # first variation against differences: form(psi, d y_-) - form(psi, d y_+) = i <psi,(dH-dE)u>
        d = rng.normal(size=24)*np.repeat([1, 1, 1, 1, 1, 1, 1, 1], 3)
        d /= np.linalg.norm(d)
        eps, de = 1e-4, 0.3
        got = []
        for e in (eps, -eps):
            a, b = left_right(1+e*de, shifted(steps, order, e*d))
            # graphs over the fixed planes through n0: project with a fixed left inverse
            a0, b0 = left_right(1., steps)
            ya = a@np.linalg.lstsq(a0.conj().T@a, a0.conj().T@n0, rcond=None)[0]
            yb = b@np.linalg.lstsq(b0.conj().T@b, b0.conj().T@n0, rcond=None)[0]
            got.append(np.hstack([n0, psi0]).conj().T@B0@(ya-yb))
        diff = (got[0]-got[1])/(2*eps)/1j
        want = m@d-de*mass
        have = np.array([diff[0, 0].real, diff[1, 1].real, diff[0, 1].real, diff[0, 1].imag,
                         diff[2, 0].real, diff[2, 0].imag, diff[2, 1].real, diff[2, 1].imag])
        err = np.abs(have-want).max()/np.abs(want).max()
        print(f"   first variation, relative difference {err:.1e}")
        assert err < 1e-4
        # persistence: tangent directions give O(eps^2), others O(eps)
        tang = null_space(np.column_stack([mm, -mass/scale]), rcond=1e-7)
        assert tang.shape[1] == 25-8
        v = tang@rng.normal(size=tang.shape[1])
        v /= np.linalg.norm(v)
        r = [angles(1+e*v[-1], shifted(steps, order, e*v[:-1])).max() for e in (4e-3, 2e-3, 1e-3)]
        g = [min(angles(1+x, shifted(steps, order, e*d)).max() for x in np.linspace(-3*e, 3*e, 121))
             for e in (4e-3, 2e-3, 1e-3)]
        pr, pg = np.log2(r[0]/r[2])/2, np.log2(g[0]/g[2])/2
        print(f"   defect of the double eigenvalue: tangent direction power {pr:.2f}, random direction {pg:.2f}")
        assert abs(pr-2) < .25 and abs(pg-1) < .2
        # one of the two eigenvalues survives to first order if an eigenvector is orthogonal to the coupling
        e1 = 0.4
        for keep in (True, False):
            target = np.abs(mass).max()*rng.normal(size=8)
            if keep:
                rows = [0, 2, 3, 4, 5]  # (u_1,u_1), (u_1,u_2), (psi_0,u_1)
                target[rows] = e1*mass[rows]
            v = np.linalg.lstsq(mm, target/scale, rcond=1e-7)[0]
            size = np.linalg.norm(v)
            f = []
            for e in (2e-3, 1e-3, 5e-4):
                xs = [e1*e/size] if keep else np.linspace(-4*e, 4*e, 161)
                f.append(min(angles(1+x, shifted(steps, order, e*v/size)).min() for x in xs))
            power = np.log2(f[0]/f[2])/2
            print(f"   one eigenvalue, eigenvector {'orthogonal' if keep else 'not orthogonal'} to the coupling: power {power:.2f}")
            assert abs(power-(2 if keep else 1)) < .25


def reduced_chart():
    """Exact isotropic graphs, both signs, including repeated eigenvalues."""
    for sign in (-1, 1):
        for mu in range(2, 6):
            eye = sp.eye(mu)
            zero = sp.zeros(mu)
            form = zero.row_join(eye).col_join(eye.row_join(zero))
            form = sp.diag(form, sign)
            fixed = eye.col_join(zero).col_join(sp.zeros(1, mu))
            for rank in range(mu):
                p = sp.diag(*([1]*rank+[0]*(mu-rank)))
                q = sp.Matrix([[1+sp.I]*mu])
                z = -sp.I*p-sign*q.H*q/2
                graph = eye.col_join(z).col_join(q)
                assert (graph.H*form*graph).expand() == zero
                assert 2*mu-fixed.row_join(graph).rank() == mu-rank-1
                assert z.col_join(q).nullspace() == p.col_join(q).nullspace()


if __name__ == "__main__":
    reduced_chart()
    part_a()
    part_b()
    print("ALL PASS")

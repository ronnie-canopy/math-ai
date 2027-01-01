"""Every-phase transport, §9 of the velocity note.

Check the two-site determinant and direction identity (used in the proof archived
in notes/draft-history.md under #306), and the subadditive
block estimate for the integrated square. Use a free geometric sum and
nonconstant Jacobi matrices from rational rotations. Bloch diagonalization
gives the data, with dE = v dtheta/q. Missing this weight at edges or
replacing the complex square by its modulus square invalidates the test.
The examples are finite approximants, not a proof for an infinite-gap set.
"""

import numpy as np
import sympy as sp


def exact():
    a, x, y = sp.symbols("a x y", positive=True)
    # W(conj(phi),phi) = i, phi(0) = x, Re phi(1) = y.
    phi = sp.Matrix([x, y-sp.I/(2*a*x)])
    d = 2*a*sp.re(phi*phi.adjoint())
    assert sp.simplify(d.det()-1) == 0
    z = sp.Matrix([2, d[0, 0]-d[1, 1], 2*d[0, 1]])
    w = d.trace()
    assert sp.simplify(z.dot(z) - w**2) == 0
    h = sp.Matrix(sp.symbols("h:3", real=True))
    assert sp.simplify(w*(z/w-h).dot(z/w-h)-w*(1+h.dot(h))+2*z.dot(h)) == 0


def free():
    theta = (np.arange(65536)+0.5)*np.pi/65536
    # dE cancels the free flux weight. The edge supremum stays one.
    for n in (8, 64, 512):
        cross = abs(np.sin(n*theta)/(n*np.sin(theta)))
        assert cross.max() > 0.9999
        sample = theta[::4096]
        direct = abs(np.exp(-2j*sample[:, None]*np.arange(n)).mean(axis=1))
        assert np.max(abs(cross[::4096]-direct)) < 1e-12
        print(f"free N={n}, normalized integral {cross.mean():.6f}")
    assert cross.mean() < 0.01


def bloch(p, q, nodes, amo):
    x = 2*np.pi*(p*np.arange(q)/q + 0.138)
    a = np.ones(q) if amo else 1+0.14*np.cos(x+0.7)
    b = np.cos(x) if amo else 0.76*np.cos(x)
    theta = (np.arange(nodes)+0.5)*np.pi/nodes
    phase = np.exp(1j*theta)
    j = np.diag(b)+np.diag(a[:-1], 1)+np.diag(a[:-1], -1)
    h = np.broadcast_to(j, (nodes, q, q)).astype(complex)
    h[:, -1, 0] = a[-1]*phase
    h[:, 0, -1] = a[-1]*phase.conj()
    e, u = np.linalg.eigh(h)
    u = u.transpose(0, 2, 1)
    signed = -2*q*a[-1]*(u[:, :, -1].conj()*phase[:, None]*u[:, :, 0]).imag
    plus = signed > 0
    data = np.where(plus[:, :, None], u, u.conj())
    lam = np.where(plus, phase[:, None], phase[:, None].conj())
    v = abs(signed)
    assert v.min() > 1e-10
    # Each column of waves has q sites and is flux normalized.
    waves = data*np.sqrt(q/v[:, :, None])
    right = np.concatenate((waves[:, :, 1:], lam[:, :, None]*waves[:, :, :1]), axis=2)
    flux = 2*a*(waves.conj()*right).imag
    assert abs(flux+1).max() < 2e-7
    # Cut the bond (n,n+1). The right equation uses phi, the left
    # equation its conjugate. Reattach the bond by a Schur complement.
    mr = -right/(a*waves)
    ml = -(waves/(a*right)).conj()
    assert min(mr.imag.min(), ml.imag.min()) > 0
    reconstructed = 1/(1/ml-a*a*mr)
    density = abs(waves)**2
    assert abs(reconstructed/(1j*density)-1).max() < 2e-7
    assert abs(density.mean(axis=2)*v-1).max() < 2e-12
    # det D = 1, D = 2a Im G on two sites. Use the area formula for
    # stability close to edges. Test the normalized three-vector identity.
    w = 2*a*(density+abs(right)**2)
    z1 = 2*a*(density-abs(right)**2)
    z2 = 4*a*(waves.conj()*right).real
    direction_error = abs((4+z1**2+z2**2)/w**2 - 1).max()
    assert direction_error < 2e-8
    # Check a Cauchy transform from the same weighted density against
    # an independent solve on a long finite interval.
    from scipy.linalg import solve_banded

    m = 700
    k = np.arange(-m, m+1) % q
    point = 0.19+0.31j
    band = np.zeros((3, len(k)), complex)
    band[0, 1:] = band[2, :-1] = a[k[:-1]]
    band[1] = b[k]-point
    source = np.zeros((len(k), 2))
    source[m:m+2] = np.eye(2)
    direct = solve_banded((1, 1), band, source)[m:m+2]
    local = data[:, :, :2]
    green = np.einsum("mkn,mkl,mk->nl", local, local.conj(), 1/(e-point))
    # Opposite Bloch angle conjugates the projector only.
    green = (green+green.T)/(2*nodes)
    assert abs(green-direct).max() < 1e-11
    return data, lam, direction_error


def averaged(p, q, nodes, amo=False):
    data, lam, err = bloch(p, q, nodes, amo)
    squares = data**2
    phase = lam**2
    # Weighted by dE/pi, |phi|^2 becomes |u|^2 dtheta/pi. Each row of
    # the table has one starting site for every possible phase.

    def block(n):
        turns, rest = divmod(n, q)
        factor = (1-phase**turns)/(1-phase)
        local = np.concatenate((squares, phase[:, :, None]*squares), axis=2)
        prefix = np.cumsum(local, axis=2)
        prefix = np.concatenate((np.zeros_like(prefix[:, :, :1]), prefix), axis=2)
        total = (prefix[:, :, q:2*q]-prefix[:, :, :q])*factor[:, :, None]
        total += (prefix[:, :, rest:rest+q]-prefix[:, :, :q])*(phase**turns)[:, :, None]
        cross = abs(total).sum(axis=1).mean(axis=0)
        mass = abs(data)**2
        remainder = sum((np.roll(mass, -j, axis=2) for j in range(rest)), np.zeros_like(mass))
        discrepancy = abs(remainder-rest/q).sum(axis=1).mean(axis=0)
        return cross, discrepancy

    ell = q+1
    small, _ = block(ell)
    n = 32*q+3
    long, difference = block(n)
    tail, _ = block(n-ell)
    assert (long <= small+np.roll(tail, -ell)+1e-10).all()
    ceiling = sum(np.roll(small, -j) for j in range(n))/ell+2*ell
    assert (long <= ceiling+1e-10).all()
    assert long.max()/n < 0.07 and difference.max()/n < 0.02
    assert long.max()/n < small.max()/ell
    print(f"q={q}, nodes={nodes}, direction {err:.2g}, max cross/piN "
          f"{long.max()/n:.7f}, mass/piN {difference.max()/n:.7f}")
    return long/n


def main():
    exact()
    free()
    for p, q in ((3, 5), (8, 13), (21, 34)):
        first = averaged(p, q, 256)
        second = averaged(p, q, 512)
        assert abs(first-second).max() < 0.001
    print("almost Mathieu, lambda=1/2, rational approximant only")
    averaged(21, 34, 512, amo=True)
    print("ALL PASS")


if __name__ == "__main__":
    main()

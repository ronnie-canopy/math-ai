"""VII.5.1. Weighted center density with intermittent observation.

At a real regular energy compute the spatial mean and flux of the neutral
Floquet modes. Independently extrapolate the boundary density from two
complex energies and compare the entire matrix. The quotient example uses
both expanding and contracting directions with intermittent observation.
"""
import numpy as np
from check_weighted_windows import transfer
from scipy.linalg import eigh


def gram(blocks, z, j):
    t, obs = transfer(blocks, z, True, form=j)
    return t, (obs+obs.conj().T)/2


def boundary(blocks, z, j):
    t, _ = transfer(blocks, z, form=j)
    a, b = np.linalg.eig(t)
    assert np.min(abs(abs(a)-1)) > 1e-11
    assert sum(abs(a) > 1) == sum(np.diag(j) > 0)
    p = (b*(abs(a) > 1)) @ np.linalg.inv(b)
    return (p@j+j@p.conj().T-j)/2


def study(n, p, rng):
    j = np.diag([1.]*p+[-1.]*(n-p))
    counts = set()
    worst = 0.
    for _ in range(20):
        # Four whole units of zero weight, followed by rank-one observations.
        zero = np.zeros((n, n))
        cell = [(zero, zero)]*4
        for _ in range(n):
            x = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
            v = rng.normal(size=n)+1j*rng.normal(size=n)
            w = np.outer(v, v.conj())/np.linalg.norm(v)**2
            cell.append((w, .07*(x+x.conj().T)))
        e = rng.uniform(-2, 2)
        t, obs = gram(cell, e, j)
        assert np.linalg.eigvalsh(obs)[0] > 1e-8
        a, u = np.linalg.eig(t)
        ix = abs(abs(a)-1) < 1e-9
        assert np.all(abs(abs(a[~ix])-1) > 1e-4)
        counts.add(int(sum(ix)))
        x = u[:, ix]
        # Period averaging removes the off-diagonal terms since the
        # Floquet phases are distinct. Use the observed diagonal only.
        if sum(ix):
            phases = a[ix]
            assert np.min(abs(phases[:, None]-phases)+np.eye(sum(ix))) > 1e-5
            m = np.diag(np.diag(x.conj().T@obs@x).real)/len(cell)
            flux = x.conj().T@j@x
            b, c = eigh(flux, m)
            v = x@c
            pred = (v/(2*abs(b)))@v.conj().T
        else:
            pred = zero
        h = 1e-5
        limit = 2*boundary(cell, e+1j*h, j)-boundary(cell, e+2j*h, j)
        err = np.linalg.norm(limit-pred)/(1+np.linalg.norm(pred))
        worst = max(err, worst)
        assert np.linalg.norm((2*pred@j)@(2*pred@j)@x-x) < 1e-8
    print((n, p), counts, worst)
    assert len(counts) >= 2 and worst < 2e-5


def observation():
    # Two null modes grow as exp(±t) on even unit cells only. At the
    # real energy the center mode is orthogonal to both. Compute the
    # worst ratio of the observed complement to the window quadratic
    # form for a finite mesh of allowed imaginary perturbations.
    j = np.diag([1., 1., -1.])
    r = np.zeros((3, 3))
    r[1, 2] = r[2, 1] = .75
    w = np.eye(3)
    cell = [(w, r), (0*w, 0*r)]
    proj = np.diag([1., 0., 0.])
    vals = []
    for length in [2, 4, 8, 12, 16]:
        samples = []
        for h in np.linspace(-1/length, 1/length, 9):
            t, g = gram(cell, 1j*h, j)
            q = w+proj
            for i in range(-length//2, length//2):
                a = np.linalg.matrix_power(t, i)
                q = q+a.conj().T@g@a/(1+2*abs(i)+2)**2
            samples.append(eigh(w-proj, q, eigvals_only=True)[-1])
        vals.append(max(samples))
    print("sampled ratios", vals)
    assert all(np.diff(vals) < 0) and vals[-1] < .01


def profile():
    # Scalar J=±1, unit observation on the first third of each period.
    # On the appropriate side the exact envelope is exp(-eps * mass),
    # while the prediction is exp(-eps * distance/3). Per-period
    # contributions form a geometric series. Test both orientations.
    nodes, weights = np.polynomial.legendre.leggauss(16)
    y = (nodes+1)/2
    for shift in (0, 2):
        errors = []
        for h in (.1, .01, .001):
            exact = np.exp(-h*y)
            approx = np.exp(-h*(y+shift)/3)
            norm = h*np.dot(weights, exact**2)/(-2*np.expm1(-2*h))
            err = h*np.dot(weights, (exact-approx)**2)/(-2*np.expm1(-2*h))
            assert abs(norm-.5) < 1e-14 and 0 < err < .1*h*h
            errors.append(err)
        assert errors[-1] < .0002*errors[0]


if __name__ == "__main__":
    rng = np.random.default_rng(205)
    for n, p in [(3, 2), (4, 2), (5, 3)]:
        study(n, p, rng)
    observation()
    profile()
    print("ALL PASS")

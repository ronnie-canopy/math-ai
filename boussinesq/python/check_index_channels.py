"""Theorem VII.3.5: unequal deficiency indices leave |n_+ - n_-| channels.

(A) Truncated band unitaries of index one with random coins: [P, U] has rank at most 3, its flux
    sum gives the index. (A') The unitary UR of the proof: rank of UR - U, invariance of the
    half-line, and orthogonality of the translates of the wandering space, in both directions.
(B) First-order systems i J y' = (z + V) y, J = diag(1, 1, -1) and diag(1, 1, 1, -1): bounded
    measurable V, random in the middle, gapped outside. At real energies the limiting Weyl spaces
    give rank K = p + q - dim V_0 - dim U_0 >= p - q, with equality in the gap. Both signs of p-q occur.
(C) Deficiency indices of i D^n on the half-line, n = 3, 5, 7, 9: they differ by one.
Finite computations, they do not prove absolute continuity.
"""
import numpy as np
from scipy.linalg import expm


def rank(m, tol=1e-9):
    return int(np.sum(np.linalg.svd(m, compute_uv=False) > tol))


def make(rng, sites):
    # U = C diag(S^2, S^-1) on a ring of cells with two components; two cuts, look at one.
    n = 2*sites
    shift = np.zeros((n, n))
    for x in range(sites):
        shift[2*((x+2) % sites), 2*x] = 1
        shift[2*((x-1) % sites)+1, 2*x+1] = 1
    coin = np.zeros((n, n), complex)
    for x in range(sites):
        q, _ = np.linalg.qr(rng.normal(size=(2, 2))+1j*rng.normal(size=(2, 2)))
        coin[2*x:2*x+2, 2*x:2*x+2] = q
    u = coin@shift
    assert np.allclose(u.conj().T@u, np.eye(n))
    return u


def close_shift(rng, sites=90):
    # Half-line = cells >= c, up to the far cut, which no vector below reaches.
    u = make(rng, sites)
    n, c = 2*sites, sites//3
    p = np.zeros(n)
    p[2*c:] = 1
    window = slice(2*c-12, 2*c+12)

    def near(diag):                # eigenvalue-one vectors of a projector product near the cut
        w = np.zeros((n, n), complex)
        w[window, window] = diag[window, window]
        vals, vecs = np.linalg.eigh((w+w.conj().T)/2)
        return vecs[:, vals > 1-1e-9]
    pm, qm = np.diag(p), np.diag(1-p)
    out = near(pm@u.conj().T@qm@u@pm)      # H_1 minus ran(S+i): leaves H_1 in one step
    inn = near(pm@u@qm@u.conj().T@pm)      # H_1 minus ran(S-i)
    assert out.shape[1] == 1 and inn.shape[1] == 2
    a, b = out[:, 0], inn@np.linalg.qr(rng.normal(size=(2, 2))+1j*rng.normal(size=(2, 2)))[0]
    g = u.conj().T@b[:, 0]                 # U^{-1} V a, orthogonal to a here
    d = a-g
    r = np.eye(n)-np.outer(d, d.conj())    # exchanges a and g
    assert abs(np.vdot(a, g)) < 1e-10 and np.allclose(r@a, g)
    hat = u@r
    assert np.allclose(hat.conj().T@hat, np.eye(n)) and rank(hat-u) <= 2
    assert np.linalg.norm((qm@hat@pm)[window, window]) < 1e-9
    orbit = [b[:, 1]]
    for _ in range(12):
        orbit.append(hat@orbit[-1])
        orbit.insert(0, hat.conj().T@orbit[0])
    gram = np.array(orbit).conj()@np.array(orbit).T
    assert np.allclose(gram, np.eye(25), atol=1e-9)
    return rank(hat-u)


def walk(rng, sites=24):
    u = make(rng, sites)
    n = 2*sites
    # half-line projection for the cut between cells 11 and 12 (the other cut is far away)
    p = np.zeros(n)
    p[24:] = 1
    pm = np.diag(p)
    flux = u.conj().T@pm@u-pm
    near = slice(12, 36)   # rows that see only this cut
    local = flux[near, near]
    index = np.trace(local).real
    assert abs(index-round(index)) < 1e-12 and abs(round(index)) == 1
    com = (pm@u-u@pm)[8:40, 8:40]
    assert rank(com) <= 3
    evs = np.linalg.eigvalsh(local)
    assert round(np.sum(evs > 1-1e-9)-np.sum(evs < -1+1e-9)) == round(index)
    return round(index)


def weyl(jj, mats, tail, z, left):
    """Limiting Weyl space at 0 from the left (or right): solutions decaying at the constant tail."""
    m = -1j*np.linalg.inv(jj)@(z*np.eye(len(jj))+tail)
    vals, vecs = np.linalg.eig(m)
    keep = vals.real > 0 if left else vals.real < 0
    space = np.linalg.qr(vecs[:, keep])[0]
    for v, h in mats:
        gen = -1j*np.linalg.inv(jj)@(z*np.eye(len(jj))+v)
        space = np.linalg.qr(expm(gen*(h if left else -h))@space)[0]
    return space


def system(rng, p, q, energy, mass, gap):
    size = p+q
    jj = np.diag([1.]*p+[-1.]*q)
    tail = np.zeros((size, size), complex)
    for i in range(min(p, q)):
        tail[i, p+i] = tail[p+i, i] = mass
    if not gap:
        tail[:] = 0

    def rand():
        out = []
        for _ in range(5):
            a = rng.normal(size=(size, size))+1j*rng.normal(size=(size, size))
            out.append((a+a.conj().T, 0.15))
        return out

    lm, rm = rand(), rand()
    eps = 1e-9
    v = weyl(jj, lm, tail, energy+1j*eps, True)
    u = weyl(jj, rm, tail, energy-1j*eps, False)   # N_+(conj z)
    assert v.shape[1] == u.shape[1] == p
    pair = u.conj().T@jj@v
    proj = v@np.linalg.solve(pair, u.conj().T@jj)
    dual = np.linalg.inv(jj)@proj.conj().T@jj
    k = 0.5*(proj+dual-np.eye(size))@np.linalg.inv(jj)
    assert np.allclose(k, k.conj().T, atol=1e-6)
    assert np.linalg.eigvalsh((k+k.conj().T)/2).min() > -1e-6

    def rad(s):
        # In the reversed signature the entire limiting form can vanish.
        return s.shape[1]-rank(s.conj().T@jj@s, 1e-5)
    r = rank(k, 1e-5)
    assert r == size-rad(v)-rad(u) >= abs(p-q)
    return r


def deficiency(n):
    # i u^(n) = z u on (0, inf): exponents with negative real part, z = i and z = -i.
    sign = 1j**(n+1)
    counts = []
    for z in (1j, -1j):
        roots = np.roots([1]+[0]*(n-1)+[-z/1j])
        counts.append(int(np.sum(roots.real < 0)))
    assert sum(counts) == n and abs(counts[0]-counts[1]) == 1
    return counts, sign


def main():
    rng = np.random.default_rng(3)
    print("(A) index", {walk(rng) for _ in range(20)})
    print("(A') rank of UR - U", {close_shift(rng) for _ in range(20)}, "25 orthogonal translates")
    for p, q in ((2, 1), (3, 1), (3, 2), (1, 2)):
        got = [system(rng, p, q, e, 2., g) for e in (-1.1, .3, 1.4) for g in (True, False)]
        print("(B)", (p, q), "ranks gapped/free", got[::2], got[1::2])
        assert got[::2] == [abs(p-q)]*3 and got[1::2] == [p+q]*3
        assert system(rng, p, q, 5., 2., True) == p+q
    print("(C)", [deficiency(n)[0] for n in (3, 5, 7, 9)])
    print("ALL PASS")


if __name__ == "__main__":
    main()

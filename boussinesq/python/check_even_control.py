"""Theorem IV.2.7 with even coefficients: p = 0, q_1 >= 0 even, compactly supported and smooth.

A. Half interval: nonnegative bumps on (-a, 0) for which the decaying solution at energy 1 has at x = 0 a node, or the
   logarithmic derivative i y. The even extension then has the eigenvalue 1: the solution also decays on the right.
   The solution on the right half is integrated independently of the reflection argument.
B. Two energies at once (1 and 2.5), with a node at the first and y = 1 at the second.
C. The zero of D is simple and the constant solution at energy zero does not close up (n(0) != 0).
"""
from itertools import pairwise

import numpy as np
from parallel import pmap
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.optimize import least_squares

X = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0]], complex)
E = np.diag([1, 1], 1).astype(complex)
Y = np.zeros((3, 3), complex)
Y[2, 0] = 1j


def bump(s):
    return np.exp(1-1/(1-s*s)) if abs(s) < 1 else 0.


def solve(lam, q, v, a, b, cuts):
    pts = [a]+[c for c in cuts if a < c < b]+[b]
    for s, t in pairwise(pts):
        v = solve_ivp(lambda x, v: (E-lam*Y-q(x)*X/2)@v, (s, t), v, method="DOP853", rtol=1e-12, atol=1e-13).y[:, -1]
        v = v/np.linalg.norm(v)
    return v


def roots(lam):
    k = np.cbrt(lam)
    z = np.sqrt(3)/2*abs(k)-.5j*k
    return z, 1j*k, -np.conj(z)


def jet(r):
    return np.array([1, r, r*r], complex)


W = .3


def make(par):
    n = len(par)//2
    amp, cen = np.exp(par[:n]), -W-.05-np.cumsum(2*W+.05+np.exp(par[n:]))[::-1]+W
    cuts = sorted([c+s for c in cen for s in (-W, W)]+[-c+s for c in cen for s in (-W, W)])

    def q(x):
        return sum(a*bump((-abs(x)-c)/W) for a, c in zip(amp, cen, strict=True))
    return q, cen[0]-W-.1, cuts, amp, cen


NODES, STEPS = np.sqrt(3)/6, 40
H = 2*W/STEPS
LEFT = -1+2*np.arange(STEPS)/STEPS
G1 = np.array([bump(s+(.5-NODES)*2/STEPS) for s in LEFT])
G2 = np.array([bump(s+(.5+NODES)*2/STEPS) for s in LEFT])


def fast(lam, amp, cen):
    """Decaying solution at x = 0 by the fourth-order Magnus method. Only for the search."""
    A = E-lam*Y
    v, x = jet(roots(lam)[0]), cen[0]-W
    for a, c in zip(amp, cen, strict=True):
        v = expm((c-W-x)*A)@v
        for g, h in zip(G1, G2, strict=True):
            M1, M2 = A-a*g/2*X, A-a*h/2*X
            v = expm(H*(M1+M2)/2+np.sqrt(3)*H*H/12*(M2@M1-M1@M2))@v
        v, x = v/np.linalg.norm(v), c+W
    v = expm(-x*A)@v
    return v/np.linalg.norm(v)


def defect(par, targets, exact=False):
    q, a, cuts, amp, cen = make(par)
    out = []
    for lam, target in targets:
        v = solve(lam, q, jet(roots(lam)[0]), a, 0., cuts) if exact else fast(lam, amp, cen)
        t = np.array([0, 0, 1] if target is None else [1, 1j*target, target**2/2], complex)
        t = t/np.linalg.norm(t)
        d = v-t*np.vdot(t, v)
        out += [*d.real, *d.imag]
    return np.array(out)


def find(targets, nb, seed):
    rng = np.random.default_rng(seed)
    best = None
    for _ in range(60):
        p0 = np.concatenate((rng.uniform(.5, 3.5, nb), rng.uniform(-3, .3, nb)))
        r = least_squares(defect, p0, args=(targets,), bounds=([-6]*nb+[-6]*nb, [5]*nb+[1.2]*nb), max_nfev=40)
        if best is None or r.cost < best.cost:
            best = r
        if best.cost < 1e-20:
            break
    return least_squares(defect, best.x, args=(targets, True), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=6)


def report(job):
    name, targets, nb, seed = job
    lines = []
    r = find(targets, nb, seed)
    q, a, cuts, amp, cen = make(r.x)
    lines.append(f"{name}: amplitudes {np.round(amp, 4)}, centres +-{np.round(-cen, 4)}, half-line defect {np.sqrt(2*r.cost):.1e}")
    assert r.cost < 1e-18 and (amp > 0).all()
    for lam, _ in targets:
        z, ik, d = roots(lam)
        V = np.array([jet(z), jet(ik), jet(d)]).T

        def growth(mu, V=V, z=z):
            v = solve(mu, q, jet(roots(mu)[0]), a, -a, cuts)
            return np.linalg.solve(np.array([jet(s) for s in roots(mu)]).T, v)
        c = growth(lam)
        h = 1e-4
        cp, cm = growth(lam+h), growth(lam-h)
        lines.append(f"   energy {lam}: coefficients of the two solutions that do not decay {abs(c[0]):.1e}, {abs(c[1]):.1e}; "
              f"at energy +-1e-4 {abs(cp[0]):.1e}, {abs(cm[0]):.1e}")
        assert abs(c[:2]).max() < 1e-7 and min(abs(cp[0]), abs(cm[0])) > 1e-6
    v = solve(0., q, np.array([1, 0, 0], complex), a, -a, cuts)
    lines.append(f"   energy 0: jet of the solution constant on the left {np.round(v.real, 4)}")
    assert abs(v[2]) > 1e-3
    return "\n".join(lines)


if __name__ == "__main__":
    jobs = [("A node", [(1., None)], 2, 1), ("A y = 1", [(1., 1.)], 2, 2), ("B", [(1., None), (2.5, 1.)], 4, 3)]
    for out in pmap(report, jobs):
        print(out)
    print("PASS")

"""Codex. Finite-matrix diagnostics for notes/finner-quantum.md (not a proof)."""
from itertools import combinations
from math import atanh, cosh, log, sqrt

import numpy as np

rng = np.random.default_rng(4129)


def fun(a, f):
    p, u = np.linalg.eigh(a)
    return (u*f(p)) @ u.conj().T


def tr(a):
    return np.trace(a).real


def density(n):
    a = rng.standard_normal((n, n))+1j*rng.standard_normal((n, n))
    a = a @ a.conj().T + 0.25*np.eye(n)
    return a/tr(a)


def logm(a):
    return fun(a, np.log)


def entropy(a):
    return -tr(a @ logm(a))


def prod(matrices):
    a = np.eye(1)
    for b in matrices:
        a = np.kron(a, b)
    return a


def ordering(d, e):
    return list(e)+[i for i in range(d) if i not in e]


def lift(a, d, e):
    inv = np.argsort(ordering(d, e))
    x = np.kron(a, np.eye(2**(d-len(e))))
    return x.reshape((2,)*(2*d)).transpose([*inv, *(inv+d)]).reshape(x.shape)


def reduce_to(a, d, e):
    ix = np.array(ordering(d, e))
    x = a.reshape((2,)*(2*d)).transpose([*ix, *(ix+d)])
    n, m = 2**len(e), 2**(d-len(e))
    return np.trace(x.reshape(n, m, n, m), axis1=1, axis2=3)


def check(d, edges, c, orders, weights):
    assert all(sum(c for e in edges if i in e) - 1 < 1e-12 for i in range(d))
    assert all(b*a/(1-a) <= c+1e-12 for a, b in zip(orders, weights))
    for k in range(1, d+1):
        for S in combinations(range(d), k):
            j = [len(set(S)&set(e)) for e in edges]
            C = sum(c for m in j if m)+sum(1-c*sum(i in e for e in edges) for i in S)
            assert sum(b*max(0, m-1) for b, m in zip(weights, j)) <= C-1+1e-12
    Q = [density(2**len(e)) for e in edges]
    all_e = list(edges)
    coeff = [c]*len(edges)
    for i in range(d):
        slack = 1-c*sum(i in e for e in edges)
        if slack > 1e-10:
            all_e.append((i,))
            Q.append(density(2))
            coeff.append(slack)
    L = sum(w*lift(logm(q), d, e) for w, q, e in zip(coeff, Q, all_e))
    g = fun(L, np.exp)
    Z = tr(g)
    assert 0 < Z < 1
    P = g/Z
    singles = [reduce_to(P, d, (i,)) for i in range(d)]
    assert all(abs(tr(p)-1) < 1e-10 for p in singles)
    kl = gap = balanced = petz = dyadic = charge = 0.
    for i, (q, e, w) in enumerate(zip(Q, all_e, coeff)):
        p = reduce_to(P, d, e)
        R = prod([singles[j] for j in e])
        T = tr(p@(logm(p)-logm(R)))
        K = tr(p@(logm(p)-logm(q)))
        kl += w*K
        gap += w*entropy(p)
        if i >= len(edges):
            continue
        a, b = orders[i], weights[i]
        m = a*logm(q)+(1-a)*logm(R)
        W = fun(m, np.exp)
        D = -log(tr(W))/(1-a)
        ratio = tr(p@(logm(p)-logm(W/tr(W))))
        assert abs((1-a)*D+ratio-a*K-(1-a)*T) < 1e-10
        X = fun(q, lambda x: x**(a/2))
        Y = fun(R, lambda x: x**((1-a)/2))
        B = tr(X@X@Y@Y)
        cost = np.linalg.norm(X@Y-Y@X)**2/2
        assert abs(B-cost-tr(X@Y@X@Y)) < 1e-10
        assert 0 < tr(W) <= B-cost+1e-10
        balanced += b*D
        dyadic -= b*log(B-cost)/(1-a)
        petz -= b*log(B)/(1-a)
        charge += b*T
    gap -= entropy(P)
    assert abs(kl+gap+log(Z)) < 1e-10
    assert gap >= charge-1e-10 and -log(Z) >= balanced-1e-10
    assert balanced+1e-10 >= dyadic >= petz-1e-10
    return dyadic-petz


def pauli():
    I = np.eye(2)
    X = np.array([[0, 1], [1, 0]])
    Y = np.array([[0, -1j], [1j, 0]])
    V = np.diag([1, -1])
    ops = [prod(v) for v in ((X, X, I), (I, Y, Y), (V, I, V))]
    S = sum(ops)
    assert np.array_equal(S@S, 3*np.eye(8))
    for h in (0.1, 1., 4., 10.):
        L = h*S/2-1.5*log(4*cosh(h))*np.eye(8)
        G = fun(L, np.exp)
        Z = tr(G)
        assert abs(Z-cosh(sqrt(3)*h/2)/cosh(h)**1.5) < 1e-10
        for i in range(3):
            assert np.linalg.norm(reduce_to(G/Z, 3, (i,))-I/2) < 1e-10
        t = min(h, atanh(1/sqrt(3)))
        witness = 1.5*log(cosh(h)/cosh(t))-sqrt(3)*(h-t)/2
        assert -log(Z) >= witness-1e-10
        print(f"h={h:g}, log deficit={-log(Z):.6f}, witness={witness:.6f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Do not disable assertions")
    costs = []
    for _ in range(40):
        for d in (3, 4, 5):
            edges = list(combinations(range(d), d-1))
            c = 1/(d-1)
            # All subsets of size >=2 meet every edge of this cover.
            b = 1/(d*(d-1)*(d-2))
            costs.append(check(d, edges, c, [.25, .5, .75, .5, .25][:d],
                               [min(b, c*(1-a)/a) for a in [.25, .5, .75, .5, .25][:d]]))
        costs.append(check(4, [(0, 2), (1, 2), (1, 3)], .4, [.5, .6, .4], [.3, .2, .3]))
    assert min(costs) > 0
    print(len(costs), "systems; smallest correction", min(costs))
    pauli()

"""Finite examples for the midpoint arguments in heat-trace-bound.tex, independent of (S)."""
import numpy as np
from scipy.special import entr

if not __debug__:
    raise SystemExit("Enable assertions")


def entropy(x):
    return entr(np.maximum(x, 0)).sum()


def quantum(a):
    return entropy(np.linalg.eigvalsh(a))


def test(a, b):
    mid = (a+b)/2
    p, q = (x.diagonal().real for x in (a, b))
    jq = quantum(mid)-(quantum(a)+quantum(b))/2
    jx = entropy((p+q)/2)-(entropy(p)+entropy(q))/2
    assert jq+1e-11 >= np.abs(np.linalg.eigvalsh(a-b)).sum()**2/16
    h = np.linalg.norm(np.sqrt(p)-np.sqrt(q))**2
    assert h/4-1e-11 <= jx <= h+1e-11
    assert jx <= jq+1e-11


rng = np.random.default_rng(312)
for n in (2, 5, 16, 32):
    for rank in (1, n//2, n):
        x = rng.normal(size=(n, rank))+1j*rng.normal(size=(n, rank))
        a = x@x.conj().T/np.linalg.norm(x)**2
        phase = np.diag(np.exp(1j*rng.normal(size=n)))
        for b in (a, phase@a@phase.conj().T, np.eye(n)/n, a[::-1, ::-1]):
            test(a, b)

# Distinct couplings with the same two uniform marginals.
for n in (2, 3, 7):
    a = np.eye(n)/n
    b = np.full_like(a, 1/n**2)
    assert np.allclose(a.sum(0), b.sum(0)) and np.allclose(a.sum(1), b.sum(1))
    test(np.diag(a.ravel()), np.diag(b.ravel()))
print("PASS 48 state pairs and 3 pairs of couplings")

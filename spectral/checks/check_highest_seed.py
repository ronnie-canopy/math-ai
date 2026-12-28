"""IX.5.7 #342. Three-coordinate matching and three even point interactions."""
import numpy as np
import sympy as sp
from flint import acb, arb, ctx
from scipy.linalg import expm

ctx.prec = 128


def half_turn():
    f = sp.symbols("f", positive=True)
    N = sp.diag(1, 1, 1)*0
    N[0, 1] = N[1, 2] = 1
    A = N-f*f/2*N.T
    assert (A**3+f*f*A).expand() == sp.zeros(3)
    T = sp.eye(3)+2*A**2/f**2
    assert T.subs(f, sp.sqrt(2)) == sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
    assert (T*T.subs(f, 1)).applyfunc(sp.simplify) == sp.diag(1/f**2, 1, f**2)


def odd(n):
    k = n//2
    lower = np.exp(-2j*np.pi*np.arange(1, k+1)/n)
    z = np.arange(n)[:, None]
    modes = lower[None, :]**z
    L = modes @ (1j*lower**(-k)*abs(1-lower)**2/n)
    jet = 1j**z[:, 0]*L
    T = np.eye(n)
    T[k-1:k+2, k-1:k+2] = [[0, 0, 1], [0, -1, 0], [1, 0, 0]]
    assert np.max(abs(T@jet-1j**z[:, 0]*L.conj())) < 1e-12
    assert abs(L[k]-1j) < 1e-12
    # Conjugated free step and two lower pulses give the target.
    A = np.diag(np.ones(n-1), 1).astype(complex)
    A[-1, 0] = -1j*(-1)**(k+1)
    F = np.zeros_like(A)
    F[k, k-1] = F[k+1, k] = 1
    P = expm(-np.sqrt(2)*F)
    for d in (16, 64, 256):
        diag = np.ones(n)
        diag[k-1:k+2] = d, 1, 1/d
        M = P@expm(np.sqrt(2)/d*A*diag[:, None]/diag)@P
        assert np.max(abs(M-T)) < 4/d


def even(n, j):
    def kernel(x):
        val = acb(arb(1)/2)
        for l in range(1, n//2+1):
            w = acb(0, 2*arb.pi()*l/n).exp()
            val += w**(j+1)*(acb(0, x)*(w-1)).exp()
        return acb(0, 1)*val

    x = arb(7)/4
    k0, first, second = kernel(0), kernel(x), kernel(2*x)
    a, b, c, d = first.real, first.imag, second.real, second.imag
    assert k0.real < 0 and k0.imag.contains(0)
    assert a > b/2 and b > 0 and c < 0 and d > 0
    assert d-2*b > arb(".10") and 3*d/4-a+c-2*b < -arb(".18")
    print(n, j, [round(float(t), 5) for t in (k0.real, a, b, c, d)])
    y = ((a-c)-((a-c)**2+d*(d-2*b)).sqrt())/d
    q = acb(1, y)
    end = k0+(-2*first+second*q.conjugate())/q
    middle = k0.real-a-y*b
    assert end.imag.contains(0) and end.real < 0 and middle < 0
    jump = []
    for val in (end.real, middle):
        M = np.eye(n, dtype=complex)
        M[n-1-j//2, j//2] += 1j*n/float(val)
        jump.append(M)
    free = expm(1.75j*np.roll(np.eye(n), -1, axis=0))
    T = jump[0]@free@jump[1]@free@jump[0]
    modes = np.exp(2j*np.pi*np.outer(np.arange(n), np.arange(n))/n)
    match = np.column_stack((T@modes[:, n//2+1:], modes[:, 1:n//2+1]))
    assert np.linalg.svd(match, compute_uv=False)[-1] < 1e-10


half_turn()
for order in range(3, 102, 2):
    odd(order)
for pair in ((5, 2), (7, 2), (7, 4)):
    even(*pair)
print("PASS highest odd index through 101 and three low even cases")

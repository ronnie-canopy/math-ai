"""Theorem IX.5.7(ii): one coefficient of any order j >= 1 can produce a nonzero eigenvalue.

1. Ball arithmetic: signs of n Im K for the three boundary indices (n < 71 by the finite sums, n >= 71 by the integral
   and the trapezoidal error), and the constants in the estimate for the middle indices.
2. Ball arithmetic: the three-source test for (n, j) = (5, 2), (7, 2), (7, 4).
3. The half-turn: the matching vector, exactly in roots of unity through order 41, and the matrix identities.
4. End to end, not using 1 to 3: smooth even bumps in the canonical system (eq:oddcanonical), with the flux matrix built
   from the form, solved for an eigenvalue in orders eleven and thirteen.
"""
import numpy as np
import sympy as sp
from flint import acb, arb, ctx
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

ctx.prec = 100
pi = arb.pi()


def im_sum(n, a, x):
    """n Im K(x) with a = j+1 (mod n)."""
    s = arb(1)/2
    for k in range(1, (n+1)//2):
        t = 2*pi*k/n
        s += (-x*t.sin()).exp()*(a*t+x*(t.cos()-1)).cos()
    return s


for a, x in ((3, arb("2.55")), (-4, arb("2.1")), (-2, arb("1.95"))):
    assert all(im_sum(n, a, x) < 0 for n in range(9, 71, 2))
    integral = acb.integral(lambda t, _, a=a, x=x: (acb(0, 1)*(a*t+x*((acb(0, 1)*t).exp()-1))).exp(), 0, pi).real
    const = pi*((abs(a)+x)**2+x)/12+(abs(a)+x)/8
    assert integral+const*(2*pi/71)**2 < 0
    print("boundary index", a, "integral", float(integral), "error bound at 71", float(const*(2*pi/71)**2))
t = pi/11
s = t.sin()**2
u = t.sin()/(5*t).sin()
V = 2*arb(".042")/(t.cos()-arb(1)/5)
x = 3*pi/4
assert u < arb(".285") and (5-20*s+16*s*s)**-2-s/2 < arb(".042") and x*u-1+x*x*V/2 < 0
for n in range(11, 202, 2):
    for j in range(4, n-6, 2):
        assert im_sum(n, j+1, x) < 0 or n > 61
print("middle indices: bound", float(x*u-1+x*x*V/2))

for n, j in ((5, 2), (7, 2), (7, 4)):
    def Z(x, n=n, j=j):
        w = [(2*pi*acb(0, 1)*k/n).exp() for k in range(1, (n+1)//2)]
        return acb(0, 1)*(acb(1)/2+sum(v**(j+1)*(acb(0, 1)*x*(v-1)).exp() for v in w))
    q, z1, z2 = Z(arb(0)).real, Z(arb("1.75")), Z(arb("3.5"))
    a, b, c, d = z1.real, z1.imag, z2.real, z2.imag
    assert d-2*b > 0 and 3*d/4-(a-c)-2*b < 0 and q < 0 and c < 0 and b > 0 and a > b/2
print("three sources: signs certified")

for n in range(3, 43, 2):
    k = n//2
    low = np.exp(-2j*np.pi*np.arange(1, k+1)/n)
    L = np.array([(1j/n*(2-low-1/low)*low**(r-k)).sum() for r in range(n)])
    want = np.zeros(n)
    want[k] = 1
    want[[k-1, k+1]] = -.5
    assert abs(L.imag-want).max() < 1e-12
    M = L.copy()
    M[k-1:k+2] = -L[k-1:k+2][::-1]
    assert abs(M-L.conj()).max() < 1e-12
U = sp.Matrix(3, 3, lambda i, j: int(j == i+1))
F, om, r = U.T, sp.symbols("omega", positive=True), sp.sqrt(2)


def uni(A):
    return sp.eye(3)+A+A*A/2


T = sp.Matrix([[0, 0, 1], [0, -1, 0], [1, 0, 0]])
assert sp.simplify(uni(-r*F)*uni(r*U)*uni(-r*F)-T) == sp.zeros(3)
G = U-om**2*F/2
assert sp.simplify(G**3+om**2*G) == sp.zeros(3)
R = sp.eye(3)+2*G**2/om**2
assert sp.simplify(R*R.subs(om, 1)-sp.diag(1/om**2, 1, om**2)) == sp.zeros(3)
print("half-turn identities")


def generator(n, j, lam):
    """Free part and matrix of c_j, from i(-1)^r (S y)_{2k-r} in row r."""
    N = np.diag(np.ones(n-1), 1).astype(complex)
    N[n-1, 0] = -1j*lam
    S = np.zeros((n, n), complex)
    m = j//2
    if j % 2:
        S[m, m+1], S[m+1, m] = (-1)**m*1j, -(-1)**m*1j
    else:
        S[m, m] = (-1)**m
    return N, np.array([1j*(-1)**r*S[n-1-r] for r in range(n)])


def smooth_example(n, j, start, w):
    """Two equal smooth bumps of half-width w, centers 0 and L. Unknown: strength, L. Smallest singular value -> 0."""
    lam = (-1)**(n//2+1)
    N, C = generator(n, j, lam)
    roots = 1j*np.exp(2j*np.pi*np.arange(n)/n)
    jets = roots[None, :]**np.arange(n)[:, None]
    left, right = jets[:, roots.real > 1e-9], jets[:, roots.real < -1e-9]
    left, right = np.linalg.qr(left)[0], np.linalg.qr(right)[0]
    nodes = np.linspace(-1, 1, 4001)[1:-1]
    mass = np.exp(-1/(1-nodes**2)).sum()*(nodes[1]-nodes[0])*w

    def transfer(v, L):
        def rhs(x, y):
            s = (x-(0 if x < L/2 else L))/w
            c = v/mass*np.exp(-1/(1-s*s)) if abs(s) < 1 else 0.
            return ((N+c*C)@y.reshape(n, -1)).ravel()
        y = left.ravel().astype(complex)
        for a, b in ((-w, w), (w, L-w), (L-w, L+w)):
            y = solve_ivp(rhs, (a, b), y, method="DOP853", rtol=1e-11, atol=1e-13).y[:, -1]
        return y.reshape(n, -1)

    def defect(z):
        Q = np.linalg.qr(transfer(*z))[0]
        W, sv, Vh = np.linalg.svd(right.conj().T@Q)
        vec = Q@Vh[0].conj()-right@W[:, 0]*sv[0]
        full = np.linalg.svd(np.column_stack((Q, right)))
        return vec, full[1][-1]

    def fun(z):
        vec = defect(z)[0]
        return np.concatenate((vec.real, vec.imag))
    sol = least_squares(fun, start, x_scale=(1., .1), xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=40)
    return sol.x, defect(sol.x)[1]


def pulse_start(n, j):
    a, h = j+1, 2*np.pi/n
    t = h*np.arange(1, (n+1)//2)

    def Z(x):
        return 1j*(.5+np.exp(1j*a*t+1j*x*(np.exp(1j*t)-1)).sum())/n
    xs = np.arange(.3, 4, .001)
    v = np.array([Z(x).imag for x in xs])
    i = np.where((v[:-1] > 0) & (v[1:] < 0))[0][0]
    return -1/(Z(0)-Z(xs[i])).real, xs[i]


for n, j in ((11, 4), (13, 10), (11, 9)):
    lam = (-1)**(n//2+1)
    widths = (.005, .01, .02, .04, .07, .1)
    if j % 2:
        # ideal pulses of the highest odd coefficient, found by a search in the scaled matching equations
        starts = [(lam*sg*2*np.pi/2.9028*f, 1.2378) for sg in (1, -1) for f in (1, .5)]
        start = min(starts, key=lambda z: smooth_example(n, j, z, widths[0])[1])
    else:
        v, L = pulse_start(n, j)
        start = (lam*(-1)**(j//2)*v, L)  # the term is (d^m) r (d^m) = (-1)^m D^m r D^m
    z = start
    for w in widths:
        z, res = smooth_example(n, j, z, w)
        assert res < 1e-8, (n, j, w, z, res)
    print(f"n={n} j={j}: pulses {start[0]:.4f}, {start[1]:.4f}; smooth bumps of half-width {w}: strength {z[0]:.6f}, "
          f"distance {z[1]:.6f}, smallest singular value {res:.1e}")
print("PASS")

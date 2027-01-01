"""Theorem VII.3.1: nonnegative velocity near infinity leaves one channel.

(A) Exact, orders 3, 5, 7, variable coefficients: with A = i[H, x] and H u = E u,
    conj(u) A u = -conj(B(u, x u))', and B(u, x u) - x B(u, u) contains no x.
(B) Constant coefficients: a wave of positive flux, cut off to a window of length L,
    has Rayleigh quotient of A tending to its (negative) velocity.
(C) Order 3, line N_-(E + i eps) at the origin: B(v, v)/|v|^2 tends to zero for
    q_1 -> 0 from above with p not convergent, and stays positive for q_1 = 1.
(D) Steps in orders 3 and 5: one good end leaves (n + 1)/2 channels, so the bound k + 1 is attained.
Finite computations. They do not prove the limits.
"""
import numpy as np
import sympy as sp


def lagrange_terms(coefs, f, g, x):
    """B(f, g) = -i sum_j sum_{m<j} (-1)^m f^(j-1-m) (h_j conj g)^(m); g is already conjugated."""
    total = 0
    for j, h in coefs.items():
        for m in range(j):
            total += (-1)**m*sp.diff(f, x, j-1-m)*sp.diff(h*g, x, m)
    return -sp.I*total


def exact(n):
    x = sp.symbols("x", real=True)
    k = (n-1)//2
    sign = (-1)**((n+1)//2)
    u, v = sp.Function("u")(x), sp.Function("v")(x)  # v = conj(u)
    # H = sign D^n + sum over j of the symmetric (D^j a_j + a_j D^j)/2, a_j real.
    real = {j: sp.Function(f"a{j}")(x) for j in range(min(n-1, 3))}

    def power(j, f, c=1):
        return (-c*sp.I)**j*sp.diff(f, x, j)

    def apply(f, c=1):
        # c = -1 gives the complex conjugate operator, which acts on v.
        out = sign*power(n, f, c)
        for j, a in real.items():
            out += (power(j, a*f, c)+a*power(j, f, c))/2
        return sp.expand(out)

    F = sp.Function("F")(x)
    expr = sp.expand(apply(F).doit())
    coefs = {j: expr.coeff(sp.Derivative(F, (x, j)) if j > 1 else
                           (sp.Derivative(F, x) if j else F)) for j in range(n+1)}
    assert sp.expand(expr-sum(h*sp.diff(F, x, j) for j, h in coefs.items())) == 0
    assert coefs[n] == sp.I and coefs[n-1] == 0
    # Lagrange identity (H f) g* - f (H g)* = i B(f, g)'.
    lhs = apply(u)*v-u*apply(v, -1)
    assert sp.expand(lhs-sp.I*sp.diff(lagrange_terms(coefs, u, v, x), x)) == 0
    # u conj(A u) = -B(u, x u)' modulo the equation: the identity below holds for all u, v.
    conj_a = sp.expand(-sp.I*(apply(x*v, -1)-x*apply(v, -1)))
    flux = lagrange_terms(coefs, u, x*v, x)
    defect = sp.I*(u*conj_a+sp.diff(flux, x))
    equation = x*(apply(u)*v-u*apply(v, -1))   # zero when H u = E u, E real
    assert sp.expand(defect-equation) == 0
    remainder = sp.expand((flux-x*lagrange_terms(coefs, u, v, x)).doit())
    free = remainder.subs({sp.diff(w, x, j): sp.Symbol(f"{w.func}{j}")
                           for w in [u, v, *real.values()] for j in range(n, -1, -1)})
    assert not free.has(x)
    return k


def window(q=1.0, energy=0.1):
    # H = D^3 - q D: velocity 3 k^2 - q, form density |3^(1/2) D g|^2 - q |g|^2.
    roots = np.roots([1, 0, -q, -energy]).real
    kk = roots[np.argmin(3*roots**2-q)]
    vel = 3*kk**2-q
    err = []
    for L in (40.0, 160.0, 640.0):
        s = np.linspace(0, 1, 40001)[1:-1]
        eta = np.exp(-1/(s*(1-s)))
        d = np.gradient(eta, s)/L
        quot = np.sum(3*(d**2+kk**2*eta**2)-q*eta**2)/np.sum(eta**2)
        err.append(abs(quot-vel))
    assert vel < 0 and err[2] < err[1]/15 < err[0]/200 and err[2] < 1e-3
    return vel, err


def expm_batch(m):
    out = np.broadcast_to(np.eye(3, dtype=complex), m.shape).copy()
    term = out.copy()
    for j in range(1, 13):
        term = term@m/j
        out += term
    return out


def left_line(q1, p, energy, eps, length, h=0.05):
    """B(v,v)/|v|^2 at 0 for N_-(E+i eps); canonical jet (u, u', u''+q1 u/2), i u'''+... = z u."""
    count = int(length/h)
    x = -length+h*(np.arange(count)+0.5)
    q, pp, z = q1(x), p(x), energy+1j*eps
    # L_3 u = u''' + q u' + q'u/2 + i p u = -i z u; second jet component w = u'' + q u/2.
    m = np.zeros((count, 3, 3), complex)
    m[:, 0, 1] = 1
    m[:, 1, 2] = 1
    m[:, 1, 0] = -q/2
    m[:, 2, 1] = -q/2
    m[:, 2, 0] = -1j*(z+pp)
    start = m[0]
    vals, vecs = np.linalg.eig(start)
    v = vecs[:, np.argmax(vals.real)]
    for step in expm_batch(m*h):
        v = step@v
        v /= np.linalg.norm(v)
    # B = 2 Re(conj(w) u) - |u'|^2 in these jets.
    return 2*(np.conj(v[2])*v[0]).real-abs(v[1])**2


def decaying():
    # Three channels need |E + p| <= 2 (q_1/3)^(3/2); here q_1 -> 0 and p oscillates slowly.
    def q1(x):
        return 1.5/(1+x*x)**0.25

    def p(x):
        return 0.8*np.sin(np.sqrt(1+abs(x)))

    out = {}
    for energy in (0.3, 1.7):
        out[energy] = [left_line(q1, p, energy, eps, 12/eps) for eps in (0.1, 0.01, 0.002)]
        assert all(b > 0 for b in out[energy])
        assert out[energy][2] < out[energy][0]/5
    ones = [left_line(np.ones_like, np.zeros_like, 0.1, eps, 12/eps) for eps in (0.1, 0.01, 0.002)]
    assert ones[2] > 0.05
    return out, ones


def steps():
    # Multiplicity (n_- + n_+)/2 for constants near both ends (remark after VII.2.4).
    for n, good, bad, energy in ((3, [1, 0, 1, 0], [1, 0, -1, 0], 0.1),
                                 (5, [1, 0, 1, 0, 1, 0], [1, 0, -5, 0, 4, 0], 0.3)):
        num = []
        for sym in (good, bad):
            c = np.array(sym, float)
            c[-1] -= energy
            num.append(int(np.sum(abs(np.roots(c).imag) < 1e-9)))
        assert num == [1, n] and sum(num)//2 == (n+1)//2


def main():
    for n in (3, 5, 7):
        exact(n)
    print("(A) identities exact for n = 3, 5, 7")
    print("(B)", window())
    print("(C)", decaying())
    steps()
    print("(D) steps ok")
    print("ALL PASS")


if __name__ == "__main__":
    main()

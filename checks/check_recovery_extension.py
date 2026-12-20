"""Exact tests for notes/spectral-recovery-extension.tex.

Compute the change of parameter by coefficient extraction, then test the
elimination including both exceptional cases. Independently revert each
quintic at infinity over Q to verify the sharp pair. Test the free limit
and nonsymmetric gap data including the moving diagonal. The primitive has
an arbitrary constant. Center the two constants only after matching them.
"""

from itertools import product

import sympy as sp

w, A, B, C, L, M, K, J = sp.symbols("w A B C L M K J")
q, v, b, h, m = sp.symbols("q v b h m")
Q = (w**5 + C*w**4 + (L-5*A)*w**3 + (M-4*A*C+5*B/3)*w**2
     + (K+5*A**2-3*A*L+4*B*C/3)*w + J+2*A**2*C-10*A*B/3-2*A*M+B*L)


def coefficient(n):
    # Change of variable in [U^(5-n)] Q(w(U)), including n=5.
    # U^3=w^3-3*A*w+B and w*dU/U=(1-A/w^2)/(1-3*A/w^2+B/w^3) dw.
    exponent = sp.Rational(n-8, 3)
    poly = sp.Poly(Q*(w**2-A), w)
    value = 0
    for i in range(n//2+1):
        for j in range(i+1):
            power = 7-n+2*i+j
            if 0 <= power <= 7:
                value += (poly.nth(power)*sp.binomial(exponent, i)*sp.binomial(i, j)
                          * (-3*A)**(i-j)*B**j)
    return sp.expand(value)


def elimination():
    jet = [coefficient(n) for n in range(13)]
    assert jet[:6] == [1, C, L, M, K, J]
    assert jet[8] == jet[11] == 0

    def diff(n, delta, offset):
        return sp.expand((jet[n].subs({A: 1+delta, B: 3*offset})
                          - jet[n].subs({A: 1-delta, B: -3*offset}))/2)

    assert sp.expand(diff(6, 0, b)-2*b*(2*C-M)) == 0
    assert sp.expand(diff(7, 0, b)-b*(5-K)) == 0
    assert diff(9, 0, b).subs(K, 5) == -10*b**3/3
    W, X = v**2, q**2
    D = {n: sp.cancel(diff(n, v, q*v).subs(M, m+2*C).subs(C, (h+5*q)/2)/v)
         for n in (6, 7, 9, 10, 12)}
    k = 5+5*W/3+2*q*m
    assert sp.expand(D[6]-K+k) == 0
    D = {n: p.subs(K, k) for n, p in D.items()}
    assert sp.expand(D[7]-2*(1-X)*m+2*W*h/3) == 0
    assert sp.cancel(3*(D[7]+D[9])/(2*W) - ((3*X+1)*h-m+10*q*(X-1))) == 0
    assert sp.cancel(3*D[10]/(4*W) - (q*m-q*(X+3)*h+5*(1-X**2)+W/3)) == 0
    assert sp.cancel(3*(D[12]+2*D[10])/(8*W) - (q*W*h+q*(X-1)*m-4*W/3)) == 0
    qm = 2*(3*X+1)+10*X*(X-1)
    assert sp.expand(qm-2*(X+3)+5*(1-X**2)-(1-X)*(1-5*X)) == 0
    assert sp.expand(qm-2*(5*X-1)-2*(5*X-2)*(X-1)) == 0
    print("Exact change of variable and both elimination branches verified.")
    return jet


def sheet(Q0, N0):
    # Y=r*w. Recursively impose r^5*Q0(Y/r)=1 and 5*f/r^2=5*N0/(r^2 Q0').
    # No residue formula, primitive or inverse cubic is used here.
    coeff = sp.Poly(Q0, w).all_coeffs()
    num = sp.Poly(N0, w).all_coeffs()
    Y = [sp.S.One]

    def power(k, n):
        if n < 0:
            return 0
        if k == 0:
            return int(n == 0)
        if k == 1:
            return Y[n] if n < len(Y) else 0
        return sum(a*power(k-1, n-i) for i, a in enumerate(Y[:n+1]))

    den, ans = [], []
    for n in range(13):
        if n:
            err = sum(a*power(5-i, n-i) for i, a in enumerate(coeff))
            Y.append(-err/5)
        assert sum(a*power(5-i, n-i) for i, a in enumerate(coeff)) == int(n == 0)
        den.append(sum((5-i)*a*power(4-i, n-i) for i, a in enumerate(coeff[:-1])))
        rhs = 5*sum(a*power(2-i, n-i) for i, a in enumerate(num))
        ans.append((rhs-sum(a*den[n-i] for i, a in enumerate(ans)))/den[0])
    return ans


def sharp(jet):
    parameters = {C: -sp.Rational(53, 22), L: 3, M: -sp.Rational(33027, 7381),
                  K: sp.Rational(1942581, 450241), J: -5}
    direct, inverse, curves, norms = [], [], [], []
    u, z = sp.symbols("u z")
    for sign in (1, -1):
        data = {**parameters, A: sp.Rational(623+24*sign, 671), B: -sp.Rational(72*sign, 671)}
        curve = Q.subs(data).expand()
        curves.append(curve)
        primitive = w**3-3*data[A]*w+data[B]
        norms.append(sp.resultant(primitive-u, z-curve, w))
        bound = sp.Rational(3, 4)
        assert bound**2 < data[A] < 1
        assert [sp.sign(curve.subs(w, x)) for x in (-2, -1, -bound, 0, bound, 1, 2, 3)] == [
            -1, 1, 1, -1, 1, 1, -1, 1]
        centered = curve.subs(w, w-parameters[C]/5).expand()
        assert centered.coeff(w, 4) == 0
        assert centered.coeff(w, 2) != 0
        direct.append(sheet(curve, w**2-data[A]))
        inverse.append([p.subs(data) for p in jet])
    assert curves[0] != curves[1]
    assert sp.degree(sp.resultant(*norms, z), u) == 15-12
    assert direct[0][:12] == direct[1][:12] and inverse[0][:12] == inverse[1][:12]
    gap = direct[0][12]-direct[1][12]
    assert gap == -sp.Rational(348571828224, 456357429616737605)
    assert inverse[0][12]-inverse[1][12] == -sp.Rational(38730203136, 91271485923347521)
    assert gap == sp.Rational(9, 5)*(inverse[0][12]-inverse[1][12]) != 0
    print(f"Two interior pairs agree through t^27. [t^28] 5(f_+ - f_-) = {gap}")


def slopes():
    assert sheet(w**5, w**2) == [1]+[0]*12
    R = sp.prod(w-i for i in (-6, -2, -1, 4, 5))
    for a, d in ((-4, 1), (-6, 1), (-4, 4), (-2, -1)):
        values = sheet(R, (w-a)*(w-d))
        assert values[:3] == [1, -a-d, a*d-R.expand().coeff(w, 3)/5]
        # The two roots in the partner variable are negatives of the KdV coordinates.
        slopes_seen = set()
        for e, f in product((1, -1), repeat=2):
            s1, s2 = e*sp.sqrt(R.subs(w, a)), f*sp.sqrt(R.subs(w, d))
            da, dd = 2*s1/(a-d), 2*s2/(d-a)
            cx, dx = -da-dd, da*d+a*dd
            assert sp.simplify(-(cx*a+dx)/2-s1) == 0
            assert sp.simplify(-(cx*d+dx)/2-s2) == 0
            # Differentiate the oval equations at the observation point only.
            dda = 2*(R.diff(w).subs(w, a)-s1*(da-dd))/(a-d)**2
            ddd = 2*(R.diff(w).subs(w, d)-s2*(dd-da))/(d-a)**2
            poly = (w+a)*(w+d)
            px = da*(w+d)+dd*(w+a)
            pxx = dda*(w+d)+ddd*(w+a)+2*da*dd
            assert sp.expand((w-2*(a+d))*poly**2+poly*pxx/2-px**2/4+R.subs(w, -w)) == 0
            slopes_seen.add((cx, dx))
        assert len(slopes_seen) == 2**sum(R.subs(w, root) != 0 for root in (a, d))
    print("Free sheet and four asymmetric gap data, including both turning points, verified.")


def projector():
    # Paper 0, Theorem 4.1. Build the jet matrix of -L on Bu=z*u directly
    # from the two differential expressions. All energies z remain symbolic.
    x, z = sp.symbols("x z")
    R = sp.prod(w-j for j in (-9, -3, 1, 4, 7))
    for s, t in ((90, 24), (-90, 24), (90, -24), (-90, -24)):
        gamma = [sp.Integer(-8), sp.Integer(3)]
        signs = [sp.Integer(s), sp.Integer(t)]
        assert all(R.subs(w, y) == v0**2 for y, v0 in zip(gamma, signs))
        # Solve (gamma_j-gamma_k)*gamma_j' = 2*s_j, and similarly for s_j.
        for i in range(4):
            dg, ds = [], []
            for j in range(2):
                gap = gamma[j]-gamma[1-j]
                scale = (i+1)*gap.subs(x, 0)
                err = 2*signs[j]-gap*gamma[j].diff(x)
                dg.append(err.expand().coeff(x, i)/scale)
                err = R.diff(w).subs(w, gamma[j])-gap*signs[j].diff(x)
                ds.append(err.expand().coeff(x, i)/scale)
            gamma = [a+d*x**(i+1) for a, d in zip(gamma, dg)]
            signs = [a+d*x**(i+1) for a, d in zip(signs, ds)]
        b1, b0 = sum(gamma), sp.prod(gamma)
        V = 2*b1
        jets = sp.symbols("u0:7")
        u = sum(a*x**i/sp.factorial(i) for i, a in enumerate(jets))
        Lu = -u.diff(x, 2)+V*u
        L2u = -Lu.diff(x, 2)+V*Lu
        Bu = (L2u.diff(x)+b1*Lu.diff(x)-b1.diff(x)*Lu/2
              + b0*u.diff(x)-b0.diff(x)*u/2)
        eq = sp.Poly(Bu-z*u, x)
        higher = sp.solve([eq.nth(0), eq.nth(1)], jets[5:], dict=True)[0]
        yjet = sp.Poly(-Lu, x)
        mat = sp.Matrix([sp.factorial(i)*yjet.nth(i).subs(higher)
                         for i in range(5)]).jacobian(jets[:5])
        char = w*sp.eye(5)-mat
        assert sp.expand(char.det()-R+z**2) == 0
        assert sp.expand(char.cofactor(4, 0)-(w+8)*(w-3)) == 0
    print("Nonsymmetric quintic: characteristic polynomial and projector numerator for all four signs.")


def partial_fractions():
    # R(y)=z^2. On the five simple roots sum N/R' is zero.
    # For z=1 use the free limit to check the sign against 1/(5*k^4).
    roots = (-6, -2, -1, 4, 5)
    P = sp.prod(w-i for i in roots)
    N = (w+4)*(w-1)
    terms = [(N/P.diff(w)).subs(w, i) for i in roots]
    assert sum(terms) == 0
    assert sp.cancel(sum(term/(w-i) for term, i in zip(terms, roots))-N/P) == 0
    k = sp.Symbol("k")
    assert sp.cancel((w**2/(5*w**4)).subs(w, k**2)-1/(5*k**4)) == 0


def odd_orders():
    # Check the product degree for distinct curves at the first possible
    # correction after matching the leading terms, and at a late correction.
    u, z = sp.symbols("u z")
    for g in range(1, 6):
        p, k = 2*g+1, g+1
        assert 2*g+2*k*p == p**2+2*p-1
        assert sp.gcd(sum(w**j for j in range(g)), w**p-1) == 1
        for n in (2, p):
            norm = sp.resultant(w**k-u, z-w**p-w**(p-n), w)
            cross = sp.resultant(z**k-u**p, norm, z)
            assert sp.degree(cross, u) == p*k-n
        edges = list(range(-g, g+1))
        roots = [j+sp.S.Half for j in edges[:-1:2]]
        R = sp.prod(w-j for j in edges)
        N = sp.prod(w-j for j in roots)
        assert all(R.subs(w, x) > 0 for x in roots)
        for signs in product((1, -1), repeat=g):
            # Linear map from s_j to N_x, valid for arbitrary magnitudes.
            nx = sum(-2*e*sp.cancel(N/(w-x))/N.diff(w).subs(w, x)
                     for e, x in zip(signs, roots))
            assert sp.degree(nx, w) < g
            assert [nx.subs(w, x) for x in roots] == [-2*e for e in signs]
    print("Product degrees, block sums and derivative inversion for g=1 through 5 verified.")


def main():
    odd_orders()
    projector()
    partial_fractions()
    sharp(elimination())
    slopes()
    print("ALL PASS")


if __name__ == "__main__":
    main()

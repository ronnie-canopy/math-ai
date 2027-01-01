"""Theta functions of two sheaves on the singular curve of C[t^3,t^4,t^5].

The kernels span(X, X^2+2u2) and span(X^2+2u2), X = x+u1, give a line bundle
and a maximal torsion-free sheaf that is not locally free. Their Wronskians
X^2-2u2 and X^2+2u2 are the theta functions. With omega_1 = dk, omega_2 = k dk
(k = 1/t) test exactly: the 2-, 3- and 4-point cycle sums, and eta_1, eta_2
from the shift u - A(P), A(P) = (k, k^2/2), and u_1 = 3 (log theta)'' for the
operator with this wave function. Control: exchange the two thetas.
"""
from itertools import combinations, permutations

import sympy as sp

U1, U2, T, X = sp.symbols("u1 u2 t x")


def wave(sheaf):
    """exp(-xt) psi = P(exp(xt)) exp(-xt), up to a factor t^-n."""
    y = X + U1
    fs = [y, y**2 + 2*U2] if sheaf == "line" else [y**2 + 2*U2]
    n = len(fs)
    m = sp.Matrix(n + 1, n + 1, lambda i, j: sp.diff(fs[j], X, i) if j < n else T**i)
    theta = m[:n, :n].det()
    return sp.expand(theta), sp.cancel(m.det()/theta/T**n)


def frame(q, at):
    rows = []
    for _ in range(3):
        rows.append(sp.cancel(q))
        q = sp.diff(q, X) + T*q
    return sp.Matrix([sp.cancel(r.subs(at)) for r in rows])


def left(w):
    """Row v with v(t) w(e t) = 3 t^2 at e = 1 and 0 at the other cube roots."""
    # Split w by powers modulo 3: w(e t) = sum_r e^r w_r(t).
    parts = [sp.zeros(3, 1) for _ in range(3)]
    for i in range(3):
        for term in sp.Add.make_args(sp.expand(w[i])):
            c, e = term.as_coeff_exponent(T)
            parts[int(e) % 3][i] += c*T**e
    m = sp.Matrix.hstack(*parts)
    assert sp.cancel(m.det()) != 0
    return (sp.Matrix([[T**2, T**2, T**2]])*m.inv()).applyfunc(sp.cancel)


def data(sheaf, at):
    theta, q = wave(sheaf)
    w = frame(q, at)
    v = left(w)
    assert sp.cancel((v*w)[0] - 3*T**2) == 0
    return theta, w, v


def cycle_sum(w, v, ts):
    """(-1)^(N+1)/N sum over S_N, as a coefficient of dt_1...dt_N."""
    n = len(ts)
    ps = [(w*v).subs(T, t) for t in ts]
    out = 0
    for s in permutations(range(1, n)):
        order = (0, *s)
        m = sp.eye(3)
        den = 1
        for i in range(n):
            m = m*ps[order[i]]
            den *= ts[order[i]]**3 - ts[order[(i + 1) % n]]**3
        out += m.trace()/den
    return (-1)**(n + 1)*out


def theta_side(theta, ts, at):
    """sum of d^N log theta times omega, omega_j = -t^(-j-1) dt."""
    f = sp.log(theta)
    for t in ts:
        f = -sp.diff(f, U1)/t**2 - sp.diff(f, U2)/t**3
    out = f.subs(at)
    if len(ts) == 2:
        out += 1/(ts[0] - ts[1])**2
    return out


def main():
    points = [{X: 0, U1: sp.Rational(3, 2), U2: sp.Rational(1, 3)}, {X: 0, U1: 2, U2: sp.Rational(-5, 7)}]
    nums = [sp.Rational(3), sp.Rational(-5, 2), sp.Rational(7, 3), sp.Rational(11, 5)]
    a, b = sp.symbols("a b")
    thetas = {s: wave(s)[0] for s in ("line", "sheaf")}
    y = X + U1
    assert sp.expand(thetas["line"] - (y**2 - 2*U2)) == 0
    assert sp.expand(thetas["sheaf"] - (y**2 + 2*U2)) == 0
    for sheaf in ("line", "sheaf"):
        theta, q = wave(sheaf)
        jets = [q]
        for _ in range(3):
            jets.append(sp.diff(jets[-1], X) + T*jets[-1])
        c1, c0 = 3*sp.diff(sp.log(theta), X, 2), sp.Symbol("c0")
        rest = sp.cancel(jets[3] + c1*jets[1] + c0*jets[0] - T**3*q)
        c0_val = sp.solve(sp.numer(sp.together(rest)).subs(T, 7), c0)[0]
        assert sp.cancel(rest.subs(c0, c0_val)) == 0
        other = thetas["sheaf" if sheaf == "line" else "line"]
        for at in points:
            theta, w, v = data(sheaf, at)
            # two points symbolically, three and four at rational points
            two = cycle_sum(w, v, [a, b]) - theta_side(theta, [a, b], at)
            assert sp.cancel(sp.together(two)) == 0
            for n in (3, 4):
                for ts in combinations(nums, n):
                    lhs = cycle_sum(w, v, list(ts))
                    assert sp.nsimplify(lhs - theta_at(theta, ts, at)) == 0
                    assert sp.nsimplify(lhs - theta_at(other, ts, at)) != 0
            # eta_s = [k_b^s] Pi_1.(t) w(b)/(w_1(b)(b^3 - t^3)) dz
            k = sp.Symbol("k")
            row = w[0]*v
            wb = w.subs(T, 1/k)
            gen = sp.cancel((row*wb)[0]/wb[0]*k**3/(1 - k**3*T**3))
            shift = sp.log(theta).subs({U1: U1 - k, U2: U2 - k**2/2}, simultaneous=True)
            for s in (1, 2):
                eta = sp.cancel(sp.series(gen, k, 0, s + 1).removeO().coeff(k, s))
                rhs = T**(s - 1)
                for j, u in ((1, U1), (2, U2)):
                    h = sp.cancel(sp.diff(shift, u).subs(at))
                    rhs -= sp.series(h, k, 0, s + 1).removeO().coeff(k, s)/T**(j + 1)
                assert sp.cancel(eta - rhs) == 0
    print("ALL PASS")


def theta_at(theta, ts, at):
    """Same as theta_side at numbers: differentiate with symbols first."""
    sy = sp.symbols(f"s0:{len(ts)}")
    return sp.cancel(theta_side(theta, list(sy), at).subs(dict(zip(sy, ts))))


if __name__ == "__main__":
    main()

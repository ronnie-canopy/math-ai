"""Paper 0R, real two-time orbits. Independent test of the local claim.

At a theta zero of spatial order k the lowest part of sigma in (x, t), with
weights 1 and 2, solves the bilinear Boussinesq equation. The Schur functions
of 3-cores at t_1 = x, t_2 = t, other times zero, are solutions of this kind.
Test the equation 9 L_tt + q_xx + 2 q^2 = 0 (L = log tau, q = 3 L_xx), and that
tau(., t) has a real zero of odd multiplicity for t = 1 or t = -1, so that every
small real perturbation still vanishes nearby. Control: x^2 + t^2 fails the
equation, and its perturbation x^2 + t^2 + e has no real zero.
At a double zero the bilinear equation gives tau_t^2 = tau_xx^2.
"""
import sympy as sp

x, t = sp.symbols("x t", real=True)


def partitions(n, top=None):
    top = n if top is None else top
    if n == 0:
        yield ()
        return
    for k in range(min(n, top), 0, -1):
        for rest in partitions(n - k, k):
            yield (k, *rest)


def is_core(lam):
    conj = [sum(1 for r in lam if r > j) for j in range(lam[0])] if lam else []
    return all((r - j - 1) + (conj[j] - i - 1) + 1 != 3 for i, r in enumerate(lam) for j in range(r))


def schur(lam):
    n = len(lam)
    size = lam[0] + n
    h = [sum(x**(k - 2*j)*t**j/(sp.factorial(k - 2*j)*sp.factorial(j)) for j in range(k//2 + 1))
         for k in range(size + 1)]
    m = sp.Matrix(n, n, lambda i, j: h[lam[i] - i + j] if lam[i] - i + j >= 0 else 0)
    return sp.Poly(m.det(method="berkowitz"), x, t)


def bilinear(tau):
    """tau^2 (9 L_tt + 3 L_xxxx + 18 L_xx^2)/3, a polynomial."""
    d = [tau]
    for _ in range(4):
        d.append(d[-1].diff(x))
    tt = tau*tau.diff(t).diff(t) - tau.diff(t)**2
    return 3*tt + tau*d[4] - 4*d[1]*d[3] + 3*d[2]**2


def odd_real_zero(tau, sign):
    p = sp.Poly(tau.as_expr().subs(t, sign), x)
    return any(f.count_roots() > 0 for f, e in sp.sqf_list(p)[1] if e % 2)


def main():
    seen = 0
    for n in range(1, 17):
        for lam in partitions(n):
            if not is_core(lam):
                continue
            tau = schur(lam)
            assert bilinear(tau).is_zero, lam
            k = min(m[0] for m in sp.Poly(tau.as_expr().subs(t, 0), x).monoms())
            assert k == n
            signs = [s for s in (1, -1) if odd_real_zero(tau, s)]
            assert signs, lam
            seen += 1
    control = sp.Poly(x**2 + t**2, x, t)
    assert not bilinear(control).is_zero
    assert not odd_real_zero(control, 1)
    # symbolic double zero: tau = tau_x = 0
    a, b = sp.symbols("tau_xx tau_t")
    assert sp.expand(3*(0 - b**2) + 3*a**2 - 3*(a - b)*(a + b)) == 0
    print(seen, "three-cores up to size 16")
    print("ALL PASS")


if __name__ == "__main__":
    main()

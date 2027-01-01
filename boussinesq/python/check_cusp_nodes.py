"""Cusp values of the pre-modular forms of the Lame equation from the nodes of the limit curve (notes/cusp-nodes.md,
#251).

Units pi = 1.  Everything is exact.
A  The limit q -> 0: f = prod (d - j cot x) exp(ikx) solves y'' = (n(n+1)/sin^2 x - k^2) y, the Wronskian of f(k), f(-k)
   vanishes exactly at k = 0, +-1, ..., +-n, and exp(2 pi i a) -> T(k) = prod (k+j)/(k-j).
B  The number of points of the fibre and the orders a_n, b_n/2 of Chen, Kuo and Lin, for n <= 60.
C  For 0 < s < 1 the cusp polynomial is prod_j prod_m (X - i(j+1-2m)), against the generators H for n <= 6.
D  The full leading coefficients at s = 0 and s = 1/2, against the theta series for n <= 6.
E  Halphen's operator, n = 4, 5, 7: every pole u of T is a node u, u - 2l with multiplicity l,
   the sum of the l is (n^2-1)/3, the product over the nodes is the cusp polynomial of the generator H,
   and for n = 4 the coefficients at s = 1/2.
"""
import sympy as sp
from check_elliptic_weight import X, cusp_order, g2, g3, generator, h, halphen, lame

I = sp.I
k, c, w, y = sp.symbols("k c w y")                                # c = cot x, w = y^2 = exp(2 pi i r)


def d(f):
    """Derivative of f(c) exp(ikx), without the exponential."""
    return sp.expand(I * k * f - (1 + c ** 2) * sp.diff(f, c))


def transfer(n):
    return sp.prod([(k + j) / (k - j) for j in range(1, n + 1)])


def part_a(top=8):
    f, ok = sp.Integer(1), True
    for n in range(1, top + 1):
        f = sp.expand(d(f) - n * c * f)                           # raises the index from n - 1 to n
        ok &= sp.expand(d(d(f)) - (n * (n + 1) * (1 + c ** 2) - k ** 2) * f) == 0
        up, down = f.subs(c, -I), f.subs(c, I)                    # Im x -> +infinity, -infinity
        ok &= sp.cancel(up / down - transfer(n)) == 0
        g = f.subs(k, -k)
        dg = sp.expand(-I * k * g - (1 + c ** 2) * sp.diff(g, c))
        wronskian = sp.expand(f * dg - g * d(f))
        ok &= sp.expand(wronskian + 2 * I * k * sp.prod(k**2-j**2 for j in range(1, n+1))) == 0
    return ok


def part_b(top=60):
    ok = True
    for n in range(1, top + 1):
        half = sp.Rational(1, 2)
        counts = {s: sum(1 for j in range(1, n + 1) for m in range(j + 1) if 0 < m - s < j)
                  for s in (0, sp.Rational(1, 3), half)}
        ok &= counts[0] + n == counts[half] == counts[sp.Rational(1, 3)] == n * (n + 1) // 2
        order = {s: sum(sp.Rational(j, 2) for j in range(1, n + 1) for m in range(j + 1) if 0 < m - s < j and j
                        == 2 * (m - s))
                 for s in counts}
        low, high = n // 2, (n + 1) // 2
        ok &= order[0] == sp.Rational(low * (low + 1),
                                      2) and order[half] == sp.Rational(high ** 2, 2) and order[sp.Rational(1, 3)] == 0
    return ok


def leading(n, half):
    s, value = sp.Rational(int(half), 2), sp.Integer(1)
    for j in range(1, n + 1):
        residue = sp.prod([sp.Integer(j + i) for i in range(1, n + 1)]) / sp.prod([sp.Integer(j - i)
                                                                                   for i in range(1, n + 1) if i != j])
        for m in range(j + 1):
            if 0 < m - s < j:
                gap = j - 2 * (m - s)
                value *= I * gap if gap else I * residue * (1 / w - w)
    if not half:
        value *= (-I) ** n * sp.factorial(n) * (1 - (-1) ** n * w) / (1 - w)
    return (-1) ** (n * (n + 1) // 2) * value


def part_cd(top=6):
    ok_c = ok_d = True
    for n in range(1, top + 1):
        h = generator(lame(n))
        cusp = sp.expand(h.subs({g2: sp.Rational(4, 3), g3: sp.Rational(8, 27)}))
        total, der, i = 0, cusp, 0
        while der != 0:
            total += der / (6 ** i * sp.factorial(i))             # exp(eta_1 D^2/2), eta_1 = 1/3
            der, i = sp.diff(der, X, 2), i + 1
        ok_c &= sp.expand(total - sp.prod([X - I * (j + 1 - 2 * m) for j in range(1, n + 1)
                                           for m in range(1, j + 1)])) == 0
        for half in (False, True):
            low = (n + int(half)) // 2
            power = low ** 2 if half else low * (low + 1)
            order, actual = cusp_order(h, half, power, leading=True)
            ok_d &= order == power and sp.cancel(actual - leading(n, half).subs(w, y ** 2)) == 0
    return ok_c, ok_d


def limit_transfer(n, shift):
    """T(k) for y_xxx + q y_x + q_x y/2 = lam y, q = shift - (n^2-1)(c^2 + 2/3),
    and the constant C = k^2 + k k' + k'^2."""
    big = n * n - 1
    names = sp.symbols(f"a0:{n}")
    f = sum(a * c ** j for j, a in enumerate(names))
    q = shift - big * (c ** 2 + sp.Rational(2, 3))
    const = shift + sp.Rational(big, 3)
    f1 = d(f)
    eq = d(d(f1)) + q * f1 - (1 + c ** 2) * sp.diff(q, c) * f / 2 - (const * I * k - I * k ** 3) * f
    known = {names[-1]: sp.Integer(1)}
    for co in sp.Poly(sp.expand(eq), c).all_coeffs():
        co = sp.expand(co.subs(known))
        left = [a for a in names if co.has(a)]
        if not left:
            assert sp.cancel(co) == 0
            continue
        known[left[-1]] = sp.cancel(sp.solve(co, left[-1])[0].subs(known))
    f = f.subs(known)
    return sp.cancel(f.subs(c, -I) / f.subs(c, I)), const


def part_e():
    ok = True
    root = sp.Symbol("root")
    for n, shift, sub in ((4, 4, h ** 2 / 12), (4, -4, h ** 2 / 12), (5, 0, None),
                          (7, sp.Rational(60, 7), 49 * h ** 2 / 2700), (7, sp.Rational(-60, 7), 49 * h ** 2 / 2700)):
        transfer_n, const = limit_transfer(n, shift)
        num, den = sp.fraction(transfer_n)
        nodes = []
        for u in sp.roots(sp.Poly(den, k)):
            sizes = [m for m in range(1, n + 1) if sp.simplify(3 * (u - m) ** 2 + m ** 2 - const) == 0]
            ok &= len(sizes) == 1
            nodes.append((u, sizes[0]))
        ok &= sum(m for _, m in nodes) == sp.Rational(n * n - 1, 3)
        # no zero for real s, except at p = 0
        ok &= all(sp.im(u) != 0 or u == m or abs(u - m) > m for u, m in nodes)
        poly = generator(halphen(n, sub), sub)
        cusp = sp.expand(poly.subs({g2: sp.Rational(4, 3), g3: sp.Rational(8, 27), h: shift}))
        total, der, i = 0, cusp, 0
        while der != 0:
            total += der / (6 ** i * sp.factorial(i))
            der, i = sp.diff(der, X, 2), i + 1
        product = sp.prod([X - I * (u + 1 - 2 * m) for u, size in nodes for m in range(1, size + 1)])
        ok &= sp.simplify(sp.expand(total - sp.expand(product))) == 0
        ok &= sp.discriminant(sp.Poly(total, X), X) != 0
        if n == 4:
            value = sp.Integer(-1)
            for u, size in nodes:
                residue = sp.cancel(num / sp.diff(den, k)).subs(k, u)
                for m in range(1, size + 1):
                    gap = sp.simplify(u - 2 * m + 1)
                    value *= I * gap if gap != 0 else I * residue * root
            ok &= sp.simplify(value + (640 if shift > 0 else 40) * I * root) == 0   # root = 1/w - w; halphen-cusp.md
    return ok


if __name__ == "__main__":
    results = [part_a(), part_b(), *part_cd(), part_e()]
    print(dict(zip("ABCDE", results, strict=True)))
    print("ALL PASS" if all(results) else "FAIL")

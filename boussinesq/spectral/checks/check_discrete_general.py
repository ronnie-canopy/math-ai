"""Exact reconstruction of periodic [-2,1] operators from split Green zeros.

Work over a prime field so there is no numerical root assignment. Solve for
the normalized Bloch functions from their divisors and both infinity
conditions, then compare the full transfer polynomial and adjugate entry.
A finite test does not establish genericity. At even period the residue
selects the parity of the product of d's, essential for the inverse.
"""

from itertools import combinations
from math import comb, prod

from flint import nmod_mat, nmod_poly

P = 1000000007
X = nmod_poly([0, 1], P)
ZERO = X*0
ONE = ZERO+1


def data(rows):
    # Transfer based at the jet (psi_1, psi_0, psi_{-1}).
    M = [[ZERO+int(i == j) for j in range(3)] for i in range(3)]
    for b, c, d in rows[1:]+rows[:1]:
        a, l, r = M
        M = [[(X-b)*x-c*y-d*z for x, y, z in zip(a, l, r, strict=True)], a, l]
    (a, b, c), (d, e, f), (g, h, i) = M
    U = a+e+i
    V = a*e+a*i+e*i-b*d-c*g-f*h
    W = (-1)**(len(rows)+1)*prod(row[2] for row in rows) % P
    return U, V, W, d, f*g-d*i


def zeros(rows):
    n = len(rows)
    genus = 3*(n-1)//2
    U, V, W, a, c = data(rows)
    H = -c**3-U*c*c*a-V*c*a*a+W*a**3
    # The highest term cancels for even n because one residue is zero.
    roots = sorted(int(x) for x, _ in H.roots())
    if len(roots) != 2*genus or H.degree() != 2*genus:
        return None
    disc = U*U*V*V-4*V**3+4*W*U**3-27*W*W-18*U*V*W
    if disc.degree() != 3*n or disc.gcd(disc.derivative()*H).degree() or a.gcd(H).degree():
        return None
    points = [(x, int(-c(x)/a(x))) for x in roots]
    if n % 2 == 0:
        other = prod(row[2] for row in rows[1::2]) % P
        assert int(c[n//2-1]) == -other % P
        assert int(V[n//2]) == (other+prod(row[2] for row in rows[::2])) % P
    return points


def basis(U, W, D, k, n, parity):
    # Write psi_k = (A + w B + (W/w) C)/den. B is monic.
    g = len(D)
    # At the ramified end the orders of 1 and 1/w differ in parity.
    if n % 2:
        da, dc = g-(k+1)//2, g-(k+n+1)//2
    else:
        da, dc = g-k//2, g-(k+n)//2
    db = g+k-n
    # Reduce modulo the denominator at the two unselected sheets.
    rows = []
    for x, w in D:
        powers = [pow(x, j, P) for j in range(g+1)]
        u = (int(U(x))-w) % P
        rows.append(powers[:da+1]+[v*u % P for v in powers[:db]]+[0]*(dc+1)+[-powers[db]*u % P])
        rows.append([0]*(da+1)+powers[:db]+[v*w % P for v in powers[:dc+1]]+[-powers[db] % P])
    if n % 2 == 0 and k % 2:
        # One extra zero at Q_0.
        rows.append([0]*da+[parity]+[0]*(db+dc)+[W, 0])
    assert len(rows) == len(rows[0])-1
    M = nmod_mat([r[:-1] for r in rows], P)
    sol = M.solve(nmod_mat([[r[-1]] for r in rows], P))
    v = [int(sol[j, 0]) for j in range(len(rows))]
    return (nmod_poly(v[:da+1], P), nmod_poly(v[da+1:da+1+db]+[1], P),
            W*nmod_poly(v[da+1+db:], P))


def recover(n, fixed, D):
    U, V, W, _, c = fixed
    parity = 0 if n % 2 else (int(V[n//2])+int(c[n//2-1])) % P
    den = prod((X-x for x, _ in D), start=ONE)
    phi = [(den, ZERO, ZERO)]
    for k in range(1, n):
        phi.append(basis(U, W, D, k, n, parity))
    phi.append((ZERO, den, ZERO))
    for a, b, h in (phi[n-2], phi[n-1]):
        t = h*pow(W, -1, P)
        phi.append((b+U*t, -t, a-V*t))

    def vector(j):
        return [int(f[k]) for f in phi[j] for k in range(2*n+len(D)+2)]

    rows = []
    for k in range(n):
        target = [int((f*X-h)[i]) for f, h in zip(phi[k], phi[k+1], strict=True)
                  for i in range(2*n+len(D)+2)]
        M = nmod_mat([vector(k), vector(k-1), vector(k-2), target], P).transpose()
        R, rank = M.rref()
        assert rank == 3 and all(R[j, j] == 1 for j in range(3))
        rows.append(tuple(int(R[j, 3]) for j in range(3)))
    assert all(d for _, _, d in rows)
    assert data(rows) == fixed
    return tuple(rows)


def test(rows):
    n = len(rows)
    pts = zeros(rows)
    g = len(pts)//2
    fixed = data(rows)
    lifts = [recover(n, fixed, D) for D in combinations(pts, g)]
    count = comb(2*g, g)
    assert len(set(lifts)) == count and tuple(rows) in lifts
    assert len({L[1][0] for L in lifts}) == (count if n > 2 else 1)
    for L, R in zip(lifts, reversed(lifts), strict=True):
        assert all(R[j] == (L[-j][0], L[(1-j) % n][1], L[(2-j) % n][2]) for j in range(n))
    print(f"N={n}, g={g}, {count} exact lifts, {len({L[1][0] for L in lifts})} distinct b_1")


def main():
    # Reproducible split examples found by sampling integer triples.
    test([(912063168, 806224158, 292313141), (870009145, 737922298, 199683461)])
    test([(828505222, 267680804, 584237808), (35522394, 154104491, 337524133),
          (845159681, 419252147, 971834991)])
    test([(541699481, 768113891, 55806764), (240660391, 2636287, 948609344),
          (431447875, 94330666, 953571317), (185037324, 820145890, 69028608)])
    test([(727450600, 587589863, 506796703), (6547121, 829779895, 545335695),
          (195314979, 251954186, 617798511), (478254007, 38676113, 878076319),
          (700858552, 902049322, 45790596)])
    print("ALL PASS")


if __name__ == "__main__":
    main()

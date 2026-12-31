"""Check #324: finitely smooth pairs whose slow Weyl coordinates agree up to exponentially small terms.

1. Solve the two edge conditions order by order (ball arithmetic) for q = y^-2 f(X), P = y^-3 g(X), X = eta y^(k+2).
   The coefficients come out real, which is not imposed: it is the flux identity.
2. Independent test: Taylor series in y of the original third-order equation in ordinary jets, 40 digits.
   The slow difference is exponentially small, the fast one has size r^(-k-2).
3. Control: dropping the coefficient f_2 (for k = 0 also f_4) restores an algebraic slow difference.
"""

from flint import acb, acb_poly, ctx
from mpmath import ff, fsum, lu_solve, matrix, mp, mpc, mpf

ctx.prec = 600
mp.dps = 40


def coefficients(n_max, k0):
    ka = k0 + 2
    i, r3 = acb(0, 1), acb(3).sqrt()
    a, g = (-1 - i*r3)/2, (-1 + i*r3)/2
    s, t = 1 - a, 1 - g
    zero, third = acb_poly([]), acb(1)/3
    phase = (-i*ka*acb.pi()/3).exp()

    def mono(c, k):
        return acb_poly([0]*k + [c])

    def solve(rhs, d):  # polynomial solution of p' = d p - rhs
        p, j = zero, 1
        while len(rhs) > 0:
            p, rhs, j = p + rhs*(1/d**j), rhs.derivative(), j + 1
        return p

    def fact(n):
        x = acb(1)
        for j in range(2, n + 1):
            x *= j
        return x

    size = n_max + 1
    u, v, f, h, a1, b1, c1 = ([zero]*size for _ in range(7))
    fc, gc = {1: acb(1)}, {}
    f[1], c1[0] = mono(acb(1), k0), acb_poly([1])
    for n in range(1, size):
        su = sum((f[j]*b1[n-j] for j in range(1, n)), zero)*third
        sv = sum((f[j]*a1[n-j] for j in range(1, n)), zero)*third
        for j in range(3, n, 2):
            m = n - j
            cu = c1[m]*a - sum((c1[x]*u[m-x] for x in range(m)), zero)
            cv = c1[m]*g - sum((c1[x]*v[m-x] for x in range(m)), zero)
            su, sv = su + h[j]*cu*(-i/3), sv + h[j]*cv*(-i/3)
        u0, v0 = solve(su, s), solve(sv, t)
        if n == 1:
            v0 = solve(f[1]*third, t)
        elif n % 2:
            deg = ka*n - 3
            gc[n] = -u0[0]/((-i/3)*a*fact(deg)/s**(deg+1))
            h[n] = mono(gc[n], deg)
            u0, v0 = u0 + solve(h[n]*(-i/3*a), s), v0 + solve(h[n]*(-i/3*g), t)
        else:
            deg = ka*n - 2
            w = [acb(0)] + [v[j][0] for j in range(1, n)] + [v0[0]]

            def pairing(w, n=n):
                return sum((w[j]*w[n+1-j].conjugate()*phase**(n+1-j) + w[j].conjugate()*phase**j*w[n+1-j]
                            for j in range(2, n + 1, 2)), acb(0))

            r0 = pairing(w)
            w[n] += fact(deg)/t**(deg+1)/3
            fc[n] = -r0/(pairing(w) - r0)
            f[n] = mono(fc[n], deg)
            v0 = v0 + solve(f[n]*third, t)
        u[n], v[n] = u0, v0
        a1[n] = v[n]*(1-a) - sum((u[j]*v[n-j] for j in range(1, n)), zero)*g
        b1[n] = v[n]*a + u[n]*(1-g) - sum((u[j]*u[n-j] for j in range(1, n)), zero)*g
        c1[n] = u[n] + v[n]
    for c in [*fc.values(), *gc.values()]:
        assert abs(complex(c.imag)) < 1e-100, "a coefficient is not real"

    def real(c):
        return mpf(c.real.str(35, radius=False))

    return {n: real(c) for n, c in fc.items()}, {n: real(c) for n, c in gc.items()}


def ratios(z, eta, k0, fc, gc):
    """(u, v) at the split; free for x < -1, q = y^-2 f, p = -q_x/(2 sqrt 3) + P for -1 < x < 0, y = -x."""
    ka, r3 = k0 + 2, mp.sqrt(3)
    q = {ka*n - 2: c*eta**n for n, c in fc.items()}
    pot = {ka*n - 3: c*eta**n for n, c in gc.items()}
    b = (1 - 1j/r3)/2
    top = int(80 + 12*abs(z))
    cols = []
    for start in range(3):
        w = [mpc(0)]*(top + 4)
        w[start] = mpc(1)
        for m in range(top + 1):
            x = z**3*w[m]
            for k, c in q.items():
                if k <= m:
                    x += c*(m-k+1)*w[m-k+1]
                if 1 <= k <= m + 1:
                    x += b*k*c*w[m+1-k]
            for k, c in pot.items():
                if k <= m:
                    x -= 1j*c*w[m-k]
            w[m+3] = -x/((m+3)*(m+2)*(m+1))
        cols.append(w)
    al = mp.expjpi(-mpf(2)/3)
    roots = [z, z*al, z*mp.conj(al)]
    # w'' + b q w is continuous where q jumps
    end = matrix([[(-1)**d*fsum(cols[j][k]*ff(k, d) for k in range(d, top + 4)) for j in range(3)] for d in range(3)])
    data = matrix([1, z, z**2 - b*fsum(q.values())])
    c = lu_solve(end, data)
    jet = matrix([c[0], -c[1], 2*c[2] + b*q.get(0, mpf(0))*c[0]])
    m = lu_solve(matrix([[r**d for r in roots] for d in range(3)]), jet)
    out = m[1]/m[0], m[2]/m[0]
    assert all(mp.isfinite(x) for x in out)
    return out


def main():
    for k0 in (0, 1, 2):
        fc, gc = coefficients(24, k0)
        print("k =", k0, " f_2, f_4, g_3, g_5 =", *(mp.nstr(x, 8) for x in (fc[2], fc[4], gc[3], gc[5])))
        if k0 == 0:
            assert abs(fc[2] + mpf(1)/2) + abs(gc[3] + mp.sqrt(3)/18) < 1e-30  # the terms of #323, F = y
        for angle in (mpf(0), mpf(1)/12, mpf(1)/6):
            for r in (10, 16):
                z = r*mp.expjpi(angle)
                (u1, v1), (u2, v2) = ratios(z, mpf(1), k0, fc, gc), ratios(z, mpf(-1), k0, fc, gc)
                slow, fast = abs(u1-u2), abs(v1-v2)*r**(k0+2)
                print(f"  arg {float(angle):.3f} pi  r {r}: slow {mp.nstr(slow, 4)}  fast * r^(k+2) {mp.nstr(fast, 6)}")
                assert slow < mp.exp(-1.2*r)
                assert abs(fast - 2*mp.factorial(k0)/(3*mp.sqrt(3)**(k0+1))) < 2e-3
        z = mpf(16)
        kept = abs(ratios(z, mpf(1), k0, fc, gc)[0] - ratios(z, mpf(-1), k0, fc, gc)[0])
        for drop in ((2, 4) if k0 == 0 else (2,)):
            cut = {n: c for n, c in fc.items() if n != drop}
            control = abs(ratios(z, mpf(1), k0, cut, gc)[0] - ratios(z, mpf(-1), k0, cut, gc)[0])
            print(f"  control without f_{drop}:", mp.nstr(control, 4), " with it:", mp.nstr(kept, 4))
            assert control > 20*kept
    print("ALL PASS")


if __name__ == "__main__":
    main()

"""Uniform derivative bounds for the whole-line growing-mode pair of #138 as the measure becomes Cantor-like.

Claude, 25 December 2026. The whole-line claim (2) of notes/weyl-cantor.md needs sup |q^(r)|, sup |p^(r)| bounded
uniformly over finite atomic approximations of a singular measure. Proof sketch tested here (ledger, #138):
||a||^2 <= (2/3) v_max from int |a_E|^2 / v <= 2/3; the row equation a''' = -iEa - q a' - (q'/2 + i p) a gives
M3 <= c0 + c1 M1; Kolmogorov's inequality M1 <= (9/8)^(1/3) M0^(2/3) M3^(1/3) on R then bounds M1, and induction
bounds higher derivatives.

Measure: stage j of the middle-thirds Cantor law on [1, 2] (2^j atoms of mass 2^-j), j = 1..5. Rows
g_j = sqrt(c_j)(-1/(3k_j^2)) e^{i k_j x}; with E = diag(g_j(x)), T = I + E* C E, C_ij = i/(k_j - conj k_i), so
a = gK = 1^T (W + C)^{-1} E^{-*} with W = (E E*)^{-1}; this form stays stable as x -> -infinity.
q = 6 sum v |a|^2, q' = 12 sum v Re(a' conj a), q'' = 12 sum v (Re(a'' conj a) + |a'|^2), a' = g'K + A a,
a'' = g''K + B a + (2 Re B + A^2) a + A a' (K' = K g* g K). Tests on x in [-80, 30] (step 0.25):
 (a) max |q| <= 4 v_max^2 and sum |a_j|^2 / v_j <= 2/3 at every grid point and stage;
 (b) max |q|, |q'|, |q''| change by less than 25% from stage 4 to stage 5 (no growth as atoms cluster);
 (c) q' and q'' from the formulas agree with centred differences of q at three points (formula check).
Finite stages only: this is evidence for uniformity, not a proof.
"""

import mpmath as mp

mp.mp.dps = 120


def cantor_atoms(stage):
    ivs = [(mp.mpf(1), mp.mpf(2))]
    for _ in range(stage):
        new = []
        for lo, hi in ivs:
            t = (hi - lo) / 3
            new += [(lo, lo + t), (hi - t, hi)]
        ivs = new
    return [(lo + hi) / 2 for lo, hi in ivs], [mp.mpf(1) / len(ivs)] * len(ivs)


def upper_root(E):
    return mp.cbrt(E) * mp.exp(2j * mp.pi / 3)  # E > 0: upper root of k^3 = E


def setup(stage):
    en, ms = cantor_atoms(stage)
    k = [upper_root(e) for e in en]
    gam = [mp.sqrt(c) * (-1 / (3 * kk * kk)) for c, kk in zip(ms, k, strict=True)]
    n = len(k)
    C = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            C[i, j] = 1j / (k[j] - mp.conj(k[i]))
    return k, gam, C


def fields(x, k, gam, C):
    n = len(k)
    e = [gam[j] * mp.exp(1j * k[j] * x) for j in range(n)]
    M = C.copy()
    for j in range(n):
        M[j, j] += 1 / abs(e[j]) ** 2
    Minv = M**-1

    def row(power):  # 1^T diag((ik)^power) (W + C)^{-1} E^{-*}  =  g^(power) K
        r = mp.matrix(1, n)
        for j in range(n):
            s = mp.mpc(0)
            for i in range(n):
                s += (1j * k[i]) ** power * Minv[i, j]
            r[0, j] = s / mp.conj(e[j])
        return r

    a, g1K, g2K = row(0), row(1), row(2)
    A = mp.re(sum(a[0, j] * mp.conj(e[j]) for j in range(n)))
    B = sum(g1K[0, j] * mp.conj(e[j]) for j in range(n))
    a1 = g1K + A * a  # K' = K g* g K since T' = -g* g
    a2 = g2K + B * a + (2 * mp.re(B) + A * A) * a + A * a1
    v = [mp.im(kk) for kk in k]
    q = 6 * sum(v[j] * abs(a[0, j]) ** 2 for j in range(n))
    q1 = 12 * sum(v[j] * mp.re(a1[0, j] * mp.conj(a[0, j])) for j in range(n))
    q2 = 12 * sum(v[j] * (mp.re(a2[0, j] * mp.conj(a[0, j])) + abs(a1[0, j]) ** 2) for j in range(n))
    mass = sum(abs(a[0, j]) ** 2 / v[j] for j in range(n))
    return q, q1, q2, mass


def main():
    ok = True
    xs = [mp.mpf(-80) + mp.mpf(i) / 4 for i in range(441)]
    maxima = {}
    for stage in range(1, 6):
        k, gam, C = setup(stage)
        vmax = max(mp.im(kk) for kk in k)
        vals = [fields(x, k, gam, C) for x in xs]
        mq = max(abs(t[0]) for t in vals)
        m1 = max(abs(t[1]) for t in vals)
        m2 = max(abs(t[2]) for t in vals)
        mm = max(t[3] for t in vals)
        maxima[stage] = (mq, m1, m2)
        print(f"stage {stage} ({2**stage:2d} atoms): max|q| = {mp.nstr(mq, 6)}, max|q'| = {mp.nstr(m1, 6)}, "
              f"max|q''| = {mp.nstr(m2, 6)}, max mass sum = {mp.nstr(mm, 6)}, 4 v_max^2 = {mp.nstr(4 * vmax**2, 4)}",
              flush=True)
        ok &= mq <= 4 * vmax**2 and mm <= mp.mpf(2) / 3 + mp.mpf(10) ** -20
    growth = [abs(maxima[5][i] / maxima[4][i] - 1) for i in range(3)]
    print("(b) relative change stage 4 -> 5:", [mp.nstr(t, 3) for t in growth])
    ok &= max(growth) < 0.25
    k, gam, C = setup(3)
    h = mp.mpf(10) ** -20
    err = mp.mpf(0)
    for x in (mp.mpf(-7), mp.mpf(-1), mp.mpf(4)):
        qm, qc, qp = (fields(x + s * h, k, gam, C)[0] for s in (-1, 0, 1))
        _, q1, q2, _ = fields(x, k, gam, C)
        err = max(err, abs((qp - qm) / (2 * h) - q1), abs((qp - 2 * qc + qm) / h**2 - q2))
    print(f"(c) formula vs finite differences: {mp.nstr(err, 3)}")
    ok &= err < 1e-8
    print("ALL PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)

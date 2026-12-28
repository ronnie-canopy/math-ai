"""Second variation at the disc of the original linear zeta functionals (rows 31, 35).

Claude, for notes/zeta-second-variation.md.  Perturb the unit disc by the area-preserving
conformal map f(z) = (z + e z^{l+1}) / sqrt(1 + (l+1) e^2).  Pulling back, T_s(f(B)) = Tr[(G rho)^s]
with G the Dirichlet Green operator of B and rho = |f'|^2 = 1 + e phi1 + e^2 phi2 + O(e^3),
  phi1 = 2(l+1) r^l cos(l th),   phi2 = (l+1)^2 r^{2l} - (l+1).
Hence  T_s(f(B)) - T_s(B) = e^2 c2_s(l) + O(e^3)  with
  c2_s = s sum_j mu_j^s <j|phi2|j> + (s/2) sum_{j,k} mu_j mu_k h_{s-2}(mu_j, mu_k) |<j|phi1|k>|^2,
mu_j = 1/lambda_j and h the complete homogeneous polynomial.  Sums run over Bessel modes with
j_{v,m} < X; the s=2 entry converges like X^-2 and is Richardson-extrapolated.

Checks (about 20 s):
 1. c2 agrees with finite-e diagonalisation of G^{1/2} rho G^{1/2} (Richardson in e) for l=2, 5.
 2. For rows n=31, 35 of the plane, sum_s [T_s]F_n * (-c2_s) > 0 for l=2..12, while l=1
    (a translation to first order) gives zero to truncation accuracy.
 3. High-mode law: (c2_s(40) - c2_s(20)) / 20 = -s T_s(B) to within 0.5 percent, s=3..8,
    T_s(B) summed independently from the Rayleigh recurrence."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import jn_zeros, jv

from check_zeta_inverse import pole, table
from check_zeta_two_balls import ball_traces


def zeros_upto(v, X):
    n = max(1, int(X / np.pi) + 2)
    z = jn_zeros(v, n)
    while z[-1] < X:
        n *= 2
        z = jn_zeros(v, n)
    return z[z < X]


def c2(l, X, S):
    x, w = leggauss(int(2.2 * X) + 60)
    r = (x + 1) / 2
    w = w / 2
    vmax = int(X)
    Z = {v: zeros_upto(v, X) for v in range(vmax + l + 1)}
    Z = {v: z for v, z in Z.items() if len(z)}
    cache = {}

    def basis(v):
        v = abs(v)
        if v not in cache:
            z = Z[v]
            cache[v] = (jv(v, np.outer(r, z)) / jv(v + 1, z), 1 / z**2)
        return cache[v]

    out = np.zeros(S + 1)
    phi2 = (l + 1) ** 2 * r ** (2 * l) - (l + 1)
    for v in Z:
        U, mu = basis(v)
        d = 2 * np.einsum('q,qm->m', w * phi2 * r, U**2)
        for s in range(2, S + 1):
            out[s] += (1 if v == 0 else 2) * s * np.sum(mu**s * d)
    for v in range(-vmax - l, vmax + 1):
        if abs(v) not in Z or abs(v + l) not in Z:
            continue
        Ua, mua = basis(v)
        Ub, mub = basis(v + l)
        M2 = (2 * (l + 1) * (Ua.T * (w * r ** (l + 1))) @ Ub) ** 2
        A, B = np.meshgrid(mua, mub, indexing='ij')
        PM = A * B * M2
        h, Bk = np.ones_like(A), np.ones_like(A)
        for s in range(2, S + 1):
            if s > 2:
                Bk = Bk * B
                h = A * h + Bk
            out[s] += s * np.sum(PM * h)      # (s/2) * 2 for the mirrored pairs (v, v-l)
    return out


def c2x(l, X, S):
    a, b = c2(l, X // 2, S), c2(l, X, S)
    b[2] += (b[2] - a[2]) / 3
    return b


def finite(l, e, X, S):
    x, w = leggauss(int(2.2 * X) + 60)
    r = (x + 1) / 2
    w = w / 2
    modes = [(v, j) for v in range(-int(X) - 1, int(X) + 2) for j in zeros_upto(abs(v), X)]
    vs = np.array([m[0] for m in modes])
    js = np.array([m[1] for m in modes])
    R = np.array([jv(abs(v), j * r) / jv(abs(v) + 1, j) for v, j in modes])
    K = np.where(vs[:, None] == vs[None, :],
                 2 * (R * (w * r * (1 + (l + 1) ** 2 * e**2 * r ** (2 * l)))) @ R.T, 0)
    K += np.where(np.abs(vs[:, None] - vs[None, :]) == l,
                  2 * (R * (w * r * (l + 1) * e * r**l)) @ R.T, 0)
    K /= 1 + (l + 1) * e**2
    ev = np.linalg.eigvalsh(K / np.outer(js, js))
    return np.array([np.sum(ev**s) for s in range(S + 1)])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    # 1. perturbation formula against finite e
    for l in (2, 5):
        c = c2x(l, 80, 8)
        T0, T1, T2 = (finite(l, e, 40, 8) for e in (0.0, 0.01, 0.02))
        fd = (4 * (T1 - T0) / 1e-4 - (T2 - T0) / 4e-4) / 3
        for s in range(3, 9):
            assert abs(fd[s] / c[s] - 1) < 1e-4, (l, s, fd[s], c[s])
            assert c[s] < 0
        print('l=%d: second-order formula matches finite perturbations, s=3..8' % l)
    # 2. rows 31 and 35
    S = 35
    B = table(2, S, [pole(k, S) for k in range(1, S // 2 + 1)])
    coef = {n: {s: float(4**s * v) for s, v in B[n].items()} for n in (31, 35)}
    for l in range(1, 13):
        d = -c2x(l, 60, S)
        assert all(d[s] > 0 for s in range(2, S + 1))
        vals = {n: sum(a * d[s] for s, a in coef[n].items()) for n in coef}
        if l == 1:
            assert all(abs(v) < 1e-4 for v in vals.values()), vals
        else:
            assert all(v > 0 for v in vals.values()), (l, vals)
        print('l=%2d  second variation: n=31 %+.5e   n=35 %+.5e' % (l, vals[31], vals[35]))
    # 3. high-mode law
    T = ball_traces(2, 8)
    lo, hi = c2x(20, 100, 8), c2x(40, 100, 8)
    for s in range(3, 9):
        ratio = -(hi[s] - lo[s]) / 20 / (s * float(T[s]))
        assert abs(ratio - 1) < 5e-3, (s, ratio)
    print('high-mode slope equals s T_s(B) within 0.5 percent, s=3..8')
    TT = ball_traces(2, S)
    for n in (31, 35):
        num = sum(a * s * float(TT[s]) for s, a in coef[n].items())
        den = sum(abs(a) * s * float(TT[s]) for s, a in coef[n].items())
        assert num > 0
        print('n=%d dilation limit sum_s c_s s T_s = %.5e (relative %.4f)' % (n, num, num / den))
    print('second-variation check passed')

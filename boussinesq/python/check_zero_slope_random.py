"""Slope of the density of states at zero for random coefficients (Theorem XII.7.1, #238).

H = i L_{m+1} from (VII.6), S = -d^2 - Q, Q = -kappa^2 on unit cells, kappa independent and uniform on {0.3, 1, 2}.
Claim: nu((-h,h))/(2h) -> E G(0)^m/(2 pi (r!)^2), G the zero energy Green diagonal of S, r = m/2. Then
Im E G_H(0,0,ih) -> E G(0)^m/(2 (r!)^2).

Left side: jets U_j = L_j u satisfy U_j' = U_{j+1} - j(m-j+1) Q U_{j-1}, U_m' = h u - m Q U_{m-1} at lambda = ih,
a real system without derivatives of Q. The solutions that vanish at -infinity and the annihilator of those that vanish
at +infinity come from QR iteration. Right side: the two Riccati solutions of S y = 0. Same sample for both sides,
so the ratio has little noise. No formula is shared by the two sides.

Also E 1/G = 2 gamma_S (gamma_S from the growth of transfers),
and the bound E G^m (2 gamma_S)^m >= 1 of Theorem XII.7.1.
Critical S (Q = -f' - f^2, f = +-1 alternating with random lengths, gamma_S = 0): kappa E G_kappa -> 0 for S + kappa.
"""
from itertools import pairwise
from math import factorial

import numpy as np
from scipy.linalg import expm

KAPPA = np.array([0.3, 1.0, 2.0])
CHAINS, BURN = 6000, 40
NODES, WEIGHTS = np.polynomial.legendre.leggauss(8)
NODES, WEIGHTS = (NODES+1)/2, WEIGHTS/2


def generator(m, kap, h):
    a = np.zeros((m+1, m+1))
    for j in range(m+1):
        if j < m:
            a[j, j+1] = 1
        if j:
            a[j, j-1] = j*(m-j+1)*kap**2
    a[m, 0] += h
    return a


def steps(m, kap, h):
    """Transfers from 0 to the nodes and to 1."""
    a = generator(m, kap, h)
    return np.array([expm(a*t) for t in [*NODES, 1.0]])


def third(m, h, idx):
    """Mean of Im G_H(x,x,ih) over the middle cell of each chain."""
    tr = np.array([steps(m, k, h) for k in KAPPA])
    p = sum(np.linalg.eigvals(generator(m, 1.0, h)).real > 0)
    rng = np.random.default_rng(1)
    psi = np.linalg.qr(rng.normal(size=(len(idx), m+1, p)))[0]
    lam = np.linalg.qr(rng.normal(size=(len(idx), m+1, p)))[0]
    for c in range(BURN):
        psi = np.linalg.qr(tr[idx[:, c], -1]@psi)[0]
        lam = np.linalg.qr(np.swapaxes(tr[idx[:, -1-c], -1], 1, 2)@lam)[0]
    mid = tr[idx[:, BURN]]
    out = np.zeros(len(idx))
    for q, w in enumerate(WEIGHTS):
        y = mid[:, q]@psi
        back = mid[:, -1]@np.linalg.inv(mid[:, q])
        ann = np.swapaxes(lam, 1, 2)@back
        c = np.linalg.solve(ann@y, ann[:, :, -1:])
        out += w*(y[:, :1]@c)[:, 0, 0]
    return out.mean()                                   # signed: the jump of G is -i e_m, so the jet divided by i has +


def second(m, idx):
    """Mean of G^m over the middle cell of each chain."""
    kap = KAPPA[idx]
    a, b = np.ones(len(idx)), np.ones(len(idx))

    def move(s, k, t):
        th = np.tanh(k*t)
        return k*(s+k*th)/(k+s*th)
    for c in range(BURN):
        a, b = move(a, kap[:, c], 1.0), move(b, kap[:, -1-c], 1.0)
    k = kap[:, BURN]
    return sum(w*(1/(move(a, k, q)+move(b, k, 1-q))**m).mean() for q, w in zip(NODES, WEIGHTS, strict=True))


def exponent(idx):
    """Lyapunov exponent of S at zero along all chains in a row."""
    k = KAPPA[idx.ravel()]
    a, tot = 1.0, 0.0
    for q in k:                                         # y'/y = a at the left end of the cell
        tot += np.log(np.cosh(q)+a*np.sinh(q)/q)
        th = np.tanh(q)
        a = q*(a+q*th)/(q+a*th)
    return tot/len(k)


def critical(ks, periods=400):
    """kappa E G_kappa for y = exp(X), X' = +-1 on random lengths, X back to zero after each tent: S y = 0."""
    rng = np.random.default_rng(3)
    lens = rng.uniform(0.3, 1.5, periods)
    out = []
    for kap in ks:
        q = np.sqrt(1+kap)                              # -Q = f' + f^2: 1 in the cells, jumps of f are point masses
        # Riccati a = y'/y: a -> a + (jump of f); f = +1 then -1 in each tent
        seq = [(ell, jump) for ell in lens for jump in (2.0, -2.0)]

        def run(cells, q=q):
            vals, a = [], 1.0
            for ell, jump in cells:
                a += jump
                x = ell*NODES
                vals.append(q*(a+q*np.tanh(q*x))/(q+a*np.tanh(q*x)))
                th = np.tanh(q*ell)
                a = q*(a+q*th)/(q+a*th)
            return np.array(vals)
        right = run(seq)
        # the left solution: reflect the string; f changes sign, so the jumps met are the same with order reversed
        rev = [(seq[i][0], seq[(i+1) % len(seq)][1]) for i in range(len(seq)-1, -1, -1)]
        left = run(rev)[::-1, ::-1]
        g = 1/(right+left)
        ell = np.repeat(lens, 2)
        sel = slice(len(ell)//4, 3*len(ell)//4)
        out.append(kap*(g[sel]@WEIGHTS*ell[sel]).sum()/ell[sel].sum())
    return out


def main():
    rng = np.random.default_rng(5)
    idx = rng.integers(0, len(KAPPA), size=(CHAINS, 2*BURN+1))
    ok = True
    hs = [1e-1, 1e-2, 1e-3, 1e-4]
    for m in (2, 4, 6):
        right = second(m, idx)/(2*factorial(m//2)**2)
        ratio = [third(m, h, idx)/right for h in hs]
        good = abs(ratio[-1]-1) < 0.02
        ok &= good
        print(f'order {m+1}: E G^m/(2 (r!)^2) = {right:.6f}, ratio at h = 1e-1..1e-4:',
              ' '.join(f'{x:.4f}' for x in ratio),
              ' differences', ' '.join(f'{abs(y-x):.1e}' for x, y in pairwise(ratio)), 'ok' if good else 'FAIL')
    gam, inv = exponent(idx[:, :BURN]), second(-1, idx)
    good = abs(inv/(2*gam)-1) < 0.01
    ok &= good
    print(f'E 1/G = {inv:.5f}, 2 gamma_S = {2*gam:.5f}', 'ok' if good else 'FAIL')
    low = [second(m, idx)*inv**m for m in (2, 4, 6)]
    ok &= min(low) > 1
    print('E G^m (2 gamma_S)^m =', ' '.join(f'{x:.3f}' for x in low), '(at least 1, equality for constant Q)')
    kg = critical([1e-1, 1e-2, 1e-3])
    ok &= kg[2] < kg[1] < kg[0]
    print('critical S: kappa E G_kappa at kappa = 1e-1, 1e-2, 1e-3:', ' '.join(f'{x:.4f}' for x in kg))
    print('ALL PASS' if ok else 'FAIL')
    raise SystemExit(0 if ok else 1)


if __name__ == '__main__':
    main()

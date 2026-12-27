"""Slope and expansion at zero when 0 lies in any gap of S = -d^2 - Q, S not positive (notes/zero-slope-gap.md, #239).

Q = pi^2 + b_n cos(2 pi x) on the cell [n, n+1), b_n independent in {6, 9, 12}: zero lies in the first gap above the lowest band, the
Green diagonal G(x) = G(x,x) of S at zero changes sign. H = i L_{m+1} of (VII.6), m = 2r. Claims:
  E G_H(0,0,ih) = i (C_0 - C_1 h + C_2 h^2 - ...),  C_j = E K^{j+1}(0,0),  C_0 = E G^m/(2 (r!)^2),
  K(x,t) = (r!)^-2 (B if (-1)^r (x-t) >= 0, G(x)^r G(t)^r - B otherwise),
  B = sum_{p=1}^r (-1)^{p+1} C(2r,r+p)/C(2r,r) G(x,t)^{2p} (G(x)G(t))^{r-p}.
Left: jets U_j = L_j u, transfers of order m+1 by RK4, solutions selected by QR iteration, values at five h, polynomial fit.
Right: the two second-order solutions, trapezoidal sums (one long string). The same string for both sides.
"""
from math import comb, factorial

import numpy as np

B_VALUES = np.array([6.0, 9.0, 12.0])
STEPS = 64                                               # grid steps per cell
CELLS, PAD = 60, 14


def transfers(m, h):
    """One-step transfers of the jets of order m+1 (h added to the last row) for each amplitude, on the grid."""
    n = m+1
    up = np.diag(np.ones(m), 1)
    low = np.diag([float(j*(n-j)) for j in range(1, n)], -1)
    low = np.where(up.T > 0, low, 0)
    corner = np.zeros((n, n))
    corner[m, 0] = h
    sub, dx = 8, 1/STEPS
    out = np.empty((len(B_VALUES), STEPS, n, n))
    for a, b in enumerate(B_VALUES):
        def gen(x, b=b):
            return up+corner-(np.pi**2+b*np.cos(2*np.pi*x))*low
        for i in range(STEPS):
            y, d = np.eye(n), dx/sub
            for k in range(sub):
                x = i*dx+k*d
                k1 = gen(x)@y
                k2 = gen(x+d/2)@(y+d/2*k1)
                k3 = gen(x+d/2)@(y+d/2*k2)
                k4 = gen(x+d)@(y+d*k3)
                y = y+d/6*(k1+2*k2+2*k3+k4)
            out[a, i] = y
    return out


def green_side(m, h, word):
    """Mean over the middle cells of Im G_H(x,x,ih)."""
    steps = transfers(m, h)[word].reshape(-1, m+1, m+1)
    r = m//2
    p = r+int(r % 2 == 0)                                # solutions growing to the right; the slow one belongs to them for even r
    rng = np.random.default_rng(0)
    left = np.empty((len(steps)+1, m+1, p))
    left[0] = np.linalg.qr(rng.normal(size=(m+1, p)))[0]
    for i, t in enumerate(steps):
        left[i+1] = np.linalg.qr(t@left[i])[0]
    ann = np.linalg.qr(rng.normal(size=(m+1, p)))[0]
    vals = np.zeros(len(steps)+1)
    for i in range(len(steps), -1, -1):
        c = np.linalg.solve(ann.T@left[i], ann.T[:, -1])
        vals[i] = left[i, 0]@c
        if i:
            ann = np.linalg.qr(steps[i-1].T@ann)[0]
    return vals[PAD*STEPS:-PAD*STEPS-1].mean()


def kernel_side(r, word):
    """C_0, C_1, C_2 from the kernel, and the range of G."""
    # y'' = -Q y: jets (u, u'), m = 1 in (VII.6) has L_2 = d^2 + Q
    steps = transfers(1, 0.0)[word].reshape(-1, 2, 2)
    size = len(steps)+1
    yp, lp, ym, lm = np.empty(size), np.zeros(size), np.empty(size), np.zeros(size)
    dp, dm = np.empty(size), np.empty(size)
    v, log = np.array([1.0, 0.3]), 0.0
    for i in range(size):
        if i:
            v = steps[i-1]@v
            log += np.log(np.hypot(*v))
            v = v/np.hypot(*v)
        yp[i], dp[i], lp[i] = v[0], v[1], log
    v, log = np.array([1.0, -0.3]), 0.0
    for i in range(size-1, -1, -1):
        if i < size-1:
            v = np.linalg.solve(steps[i], v)
            log += np.log(np.hypot(*v))
            v = v/np.hypot(*v)
        ym[i], dm[i], lm[i] = v[0], v[1], log
    wr = dp*ym-yp*dm                                    # times exp(lp+lm): constant
    g = yp*ym/wr
    k = np.arange(size)
    lo, hi = np.minimum.outer(k, k), np.maximum.outer(k, k)
    # G(x,t) = y_+(x<) y_-(x>)/Wronskian, the Wronskian taken at x<
    two = yp[lo]*ym[hi]/wr[lo]*np.exp(np.clip(lm[hi]-lm[lo], -700, 50))
    b = sum((-1)**(p+1)*comb(2*r, r+p)/comb(2*r, r)*two**(2*p)*np.multiply.outer(g, g)**(r-p) for p in range(1, r+1))
    side = (-1)**r*(k[:, None]-k[None, :]) >= 0
    ker = np.where(side, b, np.multiply.outer(g**r, g**r)-b)/factorial(r)**2
    mid = slice(PAD*STEPS, size-PAD*STEPS-1)
    k2 = ker@ker/STEPS
    c = [np.diag(ker)[mid].mean(), np.diag(k2)[mid].mean(), np.einsum('ij,ji->i', k2, ker)[mid].mean()/STEPS]
    return np.array(c), g[mid].min(), g[mid].max(), ker.min()


def main():
    word = np.random.default_rng(4).integers(0, len(B_VALUES), CELLS+2*PAD)
    ok = True
    for r in (1, 2, 3):
        c, lo, hi, kmin = kernel_side(r, word)
        unit = 0.05*c[0]/abs(c[1])
        hs = unit*np.arange(1, 7)
        v = np.array([green_side(2*r, h, word) for h in hs])
        fit = np.polynomial.polynomial.polyfit(hs/unit, v, 5)[:3]/unit**np.arange(3)
        err = np.abs(fit/(c*np.array([1, -1, 1]))-1)
        good = err[0] < 1e-3 and err[1] < 1e-2 and err[2] < 3e-2
        ok &= good and lo < 0 < hi
        print(f'order {2*r+1}: G in [{lo:.3f}, {hi:.3f}], min K {kmin:.2e}; C = {c}; fit {fit}; errors', ' '.join(f'{e:.1e}' for e in err),
              'ok' if good else 'FAIL')
    print('ALL PASS' if ok else 'FAIL')
    raise SystemExit(0 if ok else 1)


if __name__ == '__main__':
    main()

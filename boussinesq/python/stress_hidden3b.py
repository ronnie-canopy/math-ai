"""Overnight stress test of Theorem V.4.3 (scratch, Mac mini): three energies, three sites, all 8 subsets.

Reuses check_hidden_many.py (imported, not edited): integrate, roots, rhs_factory, insert, green. Background pieces are
found by a parallel least-squares search (8 bumps per coefficient, rerun 2026-12-18 after the 5-bump search stalled at
1.4e-4 and interval), with Codex's three-coordinate residual.
"""
import sys
import time
from itertools import combinations

import numpy as np
from scipy.optimize import least_squares

sys.path.insert(0, '.')
import check_hidden_many as h
from parallel import pmap

LAMBDAS = (2.0, -3.0, 5.0)
SITES = np.array([0.0, 4.0, 8.0])
NB = 8
PIECES = {'mid1': (0.0, 4.0), 'mid2': (4.0, 8.0), 'right': (8.0, 11.0)}
LEFT = (-3.0, 0.0)
LEFT_AMPS = np.zeros(2*NB)
LEFT_AMPS[1], LEFT_AMPS[NB+2] = .8, .5
h.SITES, h.LAMBDAS, h.END = SITES, LAMBDAS, 19.0


def bumps(x, interval):
    a, b = interval
    t = (x-a-(b-a)*np.arange(1, NB+1)/(NB+1))/((b-a)/(NB+1))
    out = np.zeros(NB)
    inside = abs(t) < 1
    out[inside] = np.exp(1-1/(1-t[inside]**2))
    return out


def piece(params, interval):
    def pair(x):
        if not interval[0] < x < interval[1]:
            return 0., 0.
        phi = bumps(x, interval)
        return float(phi @ params[:NB]), float(phi @ params[NB:])
    return pair


def start_jet(name, lam):
    if name == 'right':
        s = h.roots(lam)[2]
        return [1+0j, s, s*s]
    return [0j, 0j, 1+0j]


def residual(params, name):
    interval = PIECES[name]
    pair = piece(params, interval)
    out = []
    for lam in LAMBDAS:
        y = h.integrate(h.rhs_factory(pair, lam), interval[1], interval[0], start_jet(name, lam), dense=False).y[:, -1]
        out += [(y[0]/y[2]).imag, (y[1]/y[2]).real, (y[1]/y[2]).imag]
    return np.array(out)


def attempt(args):
    name, seed = args
    rng = np.random.default_rng(seed)
    fit = least_squares(residual, rng.uniform(-4, 4, 2*NB), args=(name,), bounds=(-40, 40), method='trf',
                        xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=1500)
    return np.concatenate([[np.max(abs(fit.fun))], fit.x])


def background(amps):
    parts = [piece(LEFT_AMPS, LEFT)]+[piece(amps[name], PIECES[name]) for name in PIECES]

    def pair(x):
        q = p = 0.
        for part in parts:
            dq, dp = part(x)
            q, p = q+dq, p+dp
        return q, p
    return pair


def main():
    t0 = time.time()
    amps = {}
    for name in PIECES:
        res = pmap(attempt, [(name, seed) for seed in range(60)])
        best = res[np.argmin(res[:, 0])]
        print(f'A. piece {name}: best residual {best[0]:.1e}, amplitudes {np.round(best[1:], 4).tolist()}', flush=True)
        assert best[0] < 1e-10
        amps[name] = best[1:]
    pair0 = background(amps)
    for lam in LAMBDAS:
        sol = h.right_solution(pair0, lam)
        jets = sol.sol(SITES)
        rel = np.max(abs(jets[:2]))/np.min(abs(jets[2]))
        print(f'   lambda={lam}: max |f, f\'|/|f\'\'| at the sites {rel:.1e}', flush=True)
        assert rel < 1e-7
    worst = np.inf
    for mu in np.linspace(-40, 40, 801):
        if abs(mu) < 1e-9:
            continue
        sv = h.roots(mu)[2]
        jet = h.integrate(h.rhs_factory(pair0, mu), PIECES['right'][1], LEFT[0], [1, sv, sv*sv], dense=False).y[:, -1]
        c = h.left_coefficients(jet, mu, 0.)
        worst = min(worst, (abs(c[1])+abs(c[2]))/sum(abs(c)))
    print(f'   eigenvalue scan on [-40, 40]: min relative non-L2 left part {worst:.3f}', flush=True)

    alphas = {2.0: 1.0, -3.0: 1.5, 5.0: 0.7}
    orders = [s for k in range(4) for s in combinations(LAMBDAS, k)]+[LAMBDAS[::-1]]
    operators = {}
    for order in orders:
        pair = pair0
        for lam in order:
            pair, sol = h.insert(pair, lam, alphas[lam])
            rel = np.max(abs(sol.sol(SITES)[0]))/abs(sol.sol(SITES[0])[2])
            assert rel < 1e-6, (order, lam, rel)
        operators[order] = pair
    xs = np.linspace(-10., 14., 241)
    order_error = max(np.max(abs(np.subtract(operators[LAMBDAS](x), operators[LAMBDAS[::-1]](x)))) for x in xs)
    print(f'B. 8 subsets inserted; coefficient difference between the two orders of the full set {order_error:.1e}',
          flush=True)
    green_error = 0.
    for z in (2j, 1+.7j, -2.5+1j):
        base = h.green(z, pair0)
        for order, pair in operators.items():
            err = np.max(abs(h.green(z, pair)-base))
            green_error = max(green_error, err)
            print(f'C. z={z}, subset {order}: max Green difference {err:.1e} (entries ~{np.max(abs(base)):.2f})',
                  flush=True)
    print(f'DONE in {time.time()-t0:.0f} s: Green error {green_error:.2e}, order error {order_error:.2e}, scan {worst:.3f}')


if __name__ == '__main__':
    main()

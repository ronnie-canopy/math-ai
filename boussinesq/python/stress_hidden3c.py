"""Rerun of the V.4.3 stress test (scratch, Mac mini), 2026-12-19: three energies, three sites, all 8 subsets.

stress_hidden3b.py stopped at its site check: the pieces were fitted to 7e-16, 5e-15 and 1.7e-13, but the composed
background gave max |f, f'|/|f''| = 2.7e-6 at the sites for lambda = -3 (2.5e-8 for lambda = 2) against 1e-7. Two
suspects, both numerical: the site jets were read from the DOP853 dense-output interpolant, and the integrator tolerance
(rtol 1e-11) is amplified by amplitudes near the bound 40. This rerun
  A. polishes each piece from the amplitudes logged by 3b (rounded to 4 decimals, so a polish is needed) at the tight
     tolerance, without a new random search;
  A'. measures the site ratio from exact endpoint values (integration stopped at each site), at the standard and at the
     tight tolerance: if it drops with the tolerance, the 3b failure was integration error;
  B., C. then the insertions (all 8 subsets, both orders of the full set) and the Green matrix at the three sites, with
     the tight tolerance throughout. The asserts of 3b are replaced by recorded numbers and a final verdict.
Reuses stress_hidden3b.py and check_hidden_many.py (imported, not edited).
"""
import re
import sys
import time
from itertools import combinations

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

sys.path.insert(0, '.')
import check_hidden_many as h
import stress_hidden3b as s3

LOG = '../notes/stress/stress3b.log'  # copy of ~/overnight/stress3b.log on the Mac mini
TOL = {'standard': (1e-11, 1e-13, .05), 'tight': (1e-13, 1e-15, .01)}


def set_tol(name):
    rtol, atol, step = TOL[name]

    def integrate(rhs, start, stop, v, dense=True):
        sol = solve_ivp(rhs, (start, stop), v, method='DOP853', rtol=rtol, atol=atol, max_step=step,
                        dense_output=dense)
        assert sol.success
        return sol
    h.integrate = integrate


def logged_amplitudes():
    amps = {}
    with open(LOG) as fh:
        lines = fh.readlines()
    for line in lines:
        m = re.match(r'A\. piece (\w+): best residual .*amplitudes (\[.*\])', line)
        if m:
            amps[m.group(1)] = np.array(eval(m.group(2)))
    return amps


def site_ratio(pair, lam):
    """max |f, f'| / min |f''| at the sites, from integrations stopped exactly at each site."""
    s = h.roots(lam)[2]
    v = [np.exp(s*h.END), s*np.exp(s*h.END), s*s*np.exp(s*h.END)]
    jets = [h.integrate(h.rhs_factory(pair, lam), h.END, x, v, dense=False).y[:, -1] for x in s3.SITES]
    jets = np.array(jets).T
    return np.max(abs(jets[:2]))/np.min(abs(jets[2]))


def main():
    t0 = time.time()
    set_tol('tight')
    amps = {}
    for name, start in logged_amplitudes().items():
        fit = least_squares(s3.residual, start, args=(name,), bounds=(-40.0001, 40.0001), method='trf',
                            xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400)
        amps[name] = fit.x
        print(f'A. piece {name}: residual at the logged amplitudes {np.max(abs(s3.residual(start, name))):.1e}, '
              f'after polish {np.max(abs(fit.fun)):.1e} ({time.time()-t0:.0f} s)', flush=True)
    pair0 = s3.background(amps)
    ratios = {}
    for tol in ('standard', 'tight'):
        set_tol(tol)
        for lam in s3.LAMBDAS:
            ratios[tol, lam] = site_ratio(pair0, lam)
            print(f"A'. {tol} tolerance, lambda={lam}: max |f, f'|/|f''| at the sites {ratios[tol, lam]:.1e}",
                  flush=True)
    set_tol('tight')

    worst = np.inf
    for mu in np.linspace(-40, 40, 801):
        if abs(mu) < 1e-9:
            continue
        sv = h.roots(mu)[2]
        jet = h.integrate(h.rhs_factory(pair0, mu), s3.PIECES['right'][1], s3.LEFT[0], [1, sv, sv*sv],
                          dense=False).y[:, -1]
        c = h.left_coefficients(jet, mu, 0.)
        worst = min(worst, (abs(c[1])+abs(c[2]))/sum(abs(c)))
    print(f'   eigenvalue scan on [-40, 40]: min relative non-L2 left part {worst:.3f} ({time.time()-t0:.0f} s)',
          flush=True)

    alphas = {2.0: 1.0, -3.0: 1.5, 5.0: 0.7}
    orders = [s for k in range(4) for s in combinations(s3.LAMBDAS, k)]+[s3.LAMBDAS[::-1]]
    operators, insert_worst = {}, 0.
    for order in orders:
        pair = pair0
        for lam in order:
            pair, sol = h.insert(pair, lam, alphas[lam])
            rel = np.max(abs(sol.sol(s3.SITES)[0]))/abs(sol.sol(s3.SITES[0])[2])
            insert_worst = max(insert_worst, rel)
        operators[order] = pair
    print(f'B. insertions: worst |f|/|f\'\'| at the sites {insert_worst:.1e} ({time.time()-t0:.0f} s)', flush=True)
    xs = np.linspace(-10., 14., 241)
    order_error = max(np.max(abs(np.subtract(operators[s3.LAMBDAS](x), operators[s3.LAMBDAS[::-1]](x)))) for x in xs)
    print(f'B. coefficient difference between the two orders of the full set {order_error:.1e}', flush=True)
    green_error, scale = 0., 0.
    for z in (2j, 1+.7j, -2.5+1j):
        base = h.green(z, pair0)
        scale = max(scale, np.max(abs(base)))
        for order, pair in operators.items():
            err = np.max(abs(h.green(z, pair)-base))
            green_error = max(green_error, err)
            print(f'C. z={z}, subset {order}: max Green difference {err:.1e} (entries ~{np.max(abs(base)):.2f})',
                  flush=True)
    site = max(ratios['tight', lam] for lam in s3.LAMBDAS)
    print(f'DONE in {time.time()-t0:.0f} s: site ratio {site:.1e} (standard tol '
          f"{max(ratios['standard', lam] for lam in s3.LAMBDAS):.1e}), Green error {green_error:.2e} "
          f'(entries ~{scale:.2f}), order error {order_error:.2e}, scan {worst:.3f}')
    ok = site < 1e-7 and green_error < 1e-6*max(scale, 1) and worst > 1e-2
    print('VERDICT:', 'PASS' if ok else 'NOT PASSED (see numbers above)')


if __name__ == '__main__':
    main()

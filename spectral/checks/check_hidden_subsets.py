"""V.3.7. Repeat the eight subsets and both full orders on a fresh 3b refit.

Keep the original exponential normalization, alpha and tail integral in
check_hidden_many.insert. Tighten integration and scale the three jet absolute tolerances.
All Green matrices still use the original integrator. The finite interval
and fitted zeros make these numerical diagnostics.
"""
from itertools import combinations
from unittest.mock import patch

import check_hidden_composition as fit
import numpy as np
from check_hidden_composition import h, s
from scipy.integrate import solve_ivp


def integrate_tail(rhs, start, stop, v, dense=True):
    assert len(v) == 4 and start == h.END
    atol = [1e-15*abs(v[0])]*3+[1e-15]
    sol = solve_ivp(rhs, (start, stop), v, method='DOP853', rtol=1e-13,
                    atol=atol, max_step=.025, dense_output=dense)
    assert sol.success
    return sol


def main():
    amps = {name: fit.polish(name, x) for name, x in fit.logged().items()}
    pair = s.background(amps)
    alphas = {2.: 1., -3.: 1.5, 5.: .7}
    orders = [o for n in range(1, 4) for o in combinations(s.LAMBDAS, n)]
    orders.extend([s.LAMBDAS[::-1][:2], s.LAMBDAS[::-1]])
    operators = {(): pair}
    max_ratio = 0.
    with patch.object(h, 'integrate', integrate_tail):
        for order in orders:
            lam = order[-1]
            operators[order], sol = h.insert(operators[order[:-1]], lam, alphas[lam])
            y = sol.sol(s.SITES)
            ratio = abs(y[:2]).max()/abs(y[2]).min()
            print(order, 'global ratio', ratio, flush=True)
            max_ratio = max(max_ratio, ratio)
            assert ratio < 1e-7
    a, b = operators[s.LAMBDAS], operators[s.LAMBDAS[::-1]]
    err = max(abs(np.subtract(a(x), b(x))).max() for x in np.linspace(-10, 14, 241))
    print('order error', err, flush=True)
    order_error, green_error = err, 0.
    assert err < 1e-7
    for z in (2j, 1+.7j, -2.5+1j):
        base = h.green(z, pair)
        err = max(abs(h.green(z, operators[o])-base).max() for o in orders)
        print(z, 'max Green error', err, flush=True)
        green_error = max(green_error, err)
        assert err < 1e-7
    print(f'PASS site {max_ratio:.3g}, order {order_error:.3g}, Green {green_error:.3g}')


if __name__ == '__main__':
    main()

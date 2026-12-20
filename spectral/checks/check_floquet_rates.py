"""I.4.5(i). Regression checks for the two Floquet rates and the signed grid search."""
from contextlib import redirect_stdout
from io import StringIO
from types import SimpleNamespace
from unittest.mock import patch

import lax3
import numpy as np
import search_constant_c as search


def main():
    worst = 0.
    for sign in (1, -1):
        theta = np.array([1., -float(sign)])
        q, dq, p = search.unpack(theta, 0)
        for energy in (1., 1.3855, 1.94986, 2., 4.45, 100.):
            lam = sign*energy
            exact = max(abs(np.roots([1, 0, -1, -lam-p(0)]).imag))
            computed = search.gap(lam, q, dq, p) + np.sqrt(3)/4*energy**(1/3)
            worst = max(worst, abs(computed-exact))
        crossing = search.threshold(theta, 0)
        print('sign', sign, 'crossing', crossing)
        assert abs(crossing-1.94986) < 1e-5
    print('largest constant rate error', worst)
    assert worst < 1e-8

    # A moderate period transfer for which the small eigenvalue is still resolved.
    theta = np.array([.2, .4, .5, -.2, .1, -.3])
    q, dq, p = search.unpack(theta, 1)
    pot = (q, dq, p, lambda x: -.1*np.sin(x)-.3*np.cos(x))
    for lam in (-1.8, 1.8):
        frame = lax3.monodromy(lam, 0., pot, period=search.L, rtol=1e-13)
        rates = np.log(abs(np.linalg.eigvals(frame)))/search.L
        actual = search.gap(lam, q, dq, p) + np.sqrt(3)/4*abs(lam)**(1/3)
        print('periodic', lam, actual, rates.min(), rates.max())
        assert max(abs(actual+rates.min()), abs(actual-rates.max())) < 1e-8

    # Both transitions in (1.9,1.95). A cutoff based on the lower grid
    # endpoint can skip the larger transition on the second sign.
    corner = np.array([1., -1.])
    with patch.object(search, 'gap', lambda e, *_: abs(e)-(1.91 if e > 0 else 1.94)):
        assert abs(search.threshold(corner, 0)-1.94) < 5e-8
    out = StringIO()
    with patch.object(search, 'gap', return_value=-1.), redirect_stdout(out):
        assert search.threshold(corner, 0) == 4.45
    assert 'warning' in out.getvalue() and '4.45' in out.getvalue()
    with patch.object(search, 'solve_ivp', return_value=SimpleNamespace(success=False, message='test')):
        try:
            search.gap(1., q, dq, p)
        except RuntimeError as exc:
            assert 'incomplete monodromy' in str(exc)
        else:
            raise AssertionError('solver failure accepted')
    print(f'PASS cubic error {worst:.3g}, crossing {crossing:.9f}, periodic and signed grid')


if __name__ == '__main__':
    main()

"""Part IV. Small-energy trains, finite occupation probabilities vs Gram solutions."""
from itertools import product

import numpy as np
from check_soliton_density import gram, spectral
from scipy.special import expit, softmax


def check(signs):
    n = len(signs)
    v = 0.5**np.arange(n)
    k = v*(np.array(signs)/np.sqrt(3)+1j)
    assert max(abs(k**3+8*np.array(signs)*v**3/(3*np.sqrt(3)))) < 1e-14
    r = abs((k[:, None]-k)/(k[:, None]-k.conj()))**2
    np.fill_diagonal(r, 1)
    lower = np.prod(r, axis=1)
    states = np.array(list(product((0., 1.), repeat=n)))
    log_pair = np.sum((states @ np.triu(np.log(r), 1))*states, axis=1)
    rates = 2*(states @ v)

    def occupation(x):
        weights = softmax(log_pair-rates*x)
        return weights @ states, (weights*(rates-weights@rates)) @ states

    err = 0.
    for x in (-3., -0.4, 0., 1., 4.):
        prob, m = occupation(x)
        h, q, p, residues = gram(k, 2*v, x)
        err = max(err, max(abs(abs(h)**2-m)), abs(q-6*v@m), abs(p-6*(v*k.real)@m),
                  spectral(k, residues, m, 0.2+0.4j))
        assert np.all(prob >= expit(np.log(lower)-2*v*x)-1e-13)
        assert np.all(prob <= expit(-2*v*x)+1e-13)
        assert min(m) > -1e-13 and np.sum(m/v) <= 2/3+1e-12
    assert err < 1e-9
    # Check one whole state at a time, using the natural length 1/v_j.
    for j, scale in enumerate(v):
        left, right = [occupation(t/scale)[0][j] for t in (-25., 25.)]
        assert abs(left-right-1) < 1e-11
    print("states, minimum conditional factor, max error", n, lower.min(), err)


def scaled_train(size):
    # Divide each Gram row and column by the square root of its diagonal.
    # Keep phases outside the linear solve. No large exponentials are formed.
    v = 2.**(-np.arange(size))
    k = v*((-1.)**np.arange(size)/np.sqrt(3)+1j)
    cauchy = 2j*np.sqrt(v[:, None]*v)/(k[:, None]-k.conj())
    bound = 0.
    for x in (0., -4., 4., -2.**(size-1), 2.**(size-1)):
        s = expit(-2*v*x)
        t = expit(2*v*x)
        gram_scaled = np.diag(t)+np.sqrt(s[:, None]*s)*cauchy
        sol = np.linalg.solve(gram_scaled, np.sqrt(2*v*s))
        m = t*abs(sol)**2
        assert np.isfinite(m).all() and (m/v).sum() <= 2/3+1e-10
        if abs(x) <= 4:
            direct = abs(gram(k, 2*v, x)[0])**2
            assert np.max(abs(m-direct)) < 1e-11
        bound = max(bound, (m/v).sum())
    print("scaled train", size, "largest weighted mass", bound)


if __name__ == "__main__":
    for size in (1, 4, 8):
        check([1]*size)
        check([(-1)**j for j in range(size)])
    for size in (16, 64, 128, 256):
        scaled_train(size)
    print("PASS")

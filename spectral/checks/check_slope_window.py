"""VII.2.19. Window bounds on slopes for fifth-order Floquet examples.

Compute on one period only. Normalize each growing column at the far end
and sum the resulting geometric products from that end. Direct powers
overflow, and the unscaled Schur complement is ill-conditioned. Compare
the finite-height inverse pencil with its real degenerate limit and the
long-window limit with flux quotients and complex Floquet slopes.
These examples have no averaged singular part.
"""

import numpy as np
from check_odd_order import symmetric_operator, trig
from scipy.linalg import eigvalsh


def data(op, z, sign, r):
    lam, jets, _ = op.floquet(z, 0.)
    rate = np.log(abs(lam))
    if np.imag(z):
        mask = sign*rate > 0
    else:
        flux = np.diag(jets.conj().T @ op.bmatrix(0.) @ jets).real
        mask = (sign*rate > 1.e-7) | ((abs(rate) < 1.e-7) & (sign*flux > 0))
    idx = np.flatnonzero(mask)[::sign]
    assert len(idx) == (3 if sign == 1 else 2)
    modes = jets[:, idx]
    multiplier = lam[idx]**sign
    if not np.imag(z):
        multiplier[r:] /= abs(multiplier[r:])
    nodes, weights = np.polynomial.legendre.leggauss(48)
    waves = op.transfer(z, 0., sign, modes, t_eval=sign*(nodes+1)/2)[0]
    gram = (waves.conj()*weights) @ waves.T/2
    b = sign*modes.conj().T @ op.bmatrix(0.) @ modes
    b = (b+b.conj().T)/2
    if not np.imag(z):
        assert np.max(abs(b[:r]), initial=0.) < 1.e-9
        b[:r, :] = b[:, :r] = 0.
    return multiplier, gram, b


def window(d, length):
    mult, gram, b = d
    # Columns divided by mult**(length-1). The observation then sums the
    # powers of the inverse, starting at zero. B must be scaled as well.
    inv = 1/mult
    step = np.outer(inv.conj(), inv)
    end = inv**(length-1)
    obs = gram*np.sum(step[:, :, None]**np.arange(length), axis=2)
    return (obs+obs.conj().T)/2, b*np.outer(end.conj(), end)


def compare(op, energy, sign, r):
    q = (3 if sign > 0 else 2)-r
    if q == 0:
        return np.zeros(3)
    d = data(op, energy, sign, r)
    _, gram, b = d
    expected = np.sort((np.diag(gram)[r:]/np.diag(b)[r:]).real)
    h = 2.e-5
    near = data(op, energy+1j*h, sign, r)
    slopes = np.sort(np.log(abs(near[0][r:]))/h)
    slope_err = max(abs(np.cumsum(slopes-expected)))
    obs, form = window(d, 5)
    boundary = 1/eigvalsh(form, obs)[::-1][:q]
    obsh, formh = window(near, 5)
    pencil = 1/eigvalsh(formh, obsh)[::-1][:q]
    near_err = max(abs(pencil-boundary))
    assert near_err < 2.e-3
    for length in (5, 32, 320, 3200):
        obs, form = window(d, length)
        eff = obs[r:, r:]-obs[r:, :r] @ np.linalg.solve(obs[:r, :r], obs[:r, r:])
        ratios = eigvalsh(eff, form[r:, r:])/length
        direct = 1/eigvalsh(form, obs)[::-1][:q]/length
        assert max(abs(direct-ratios)) < 1.e-9
        # The theorem concerns the limiting sums. Check the actual
        # compressed matrix, including its off-diagonal entries.
        normalized = eff/(length*np.sqrt(np.outer(np.diag(form)[r:].real, np.diag(form)[r:].real)))
        error = np.linalg.norm(normalized-np.diag((np.diag(gram)[r:]/np.diag(b)[r:]).real))
        assert error*length < 12
    return np.array([near_err, error, slope_err])


def main():
    for amplitude in (0., .4):
        op = symmetric_operator(5, {3: trig(5., []), 1: trig(4., [])},
                                {0: trig(0., [(amplitude, 1, "cos"), (.375*amplitude, 2, "sin")])})
        errors = np.max([compare(op, e, sign, r) for e, r in ((.3, 0), (2.5, 1), (10., 2))
                         for sign in (1, -1)], axis=0)
        print(f"Amplitude {amplitude}: height, Schur and partial-sum errors", errors)
        assert np.all(errors < [2.e-3, 4.e-3, 1.e-7])
    print("ALL PASS")


if __name__ == "__main__":
    main()

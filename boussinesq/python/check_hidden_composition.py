"""V.4.3: three-site composition of three hidden-energy solutions.

Reproduce the rounded starting data from stress_hidden3b, fit the nine real
conditions with the variational equation, and check the GLOBAL ratio from 3b.
Start at the edge of the support with value 1. The free tail is exact and
a tiny exponential start can make an absolute error tolerance ineffective.
A finite trial at the prescribed energies does not exclude other eigenvalues.
"""
import ast
import re
from pathlib import Path

import check_hidden_many as h
import numpy as np
import stress_hidden3b as s
from scipy.integrate import solve_ivp

ENERGIES = np.asarray(s.LAMBDAS)
LOG = Path(__file__).resolve().parents[1]/'notes/stress/stress3b.log'


def logged():
    return {name: np.array(ast.literal_eval(values)) for name, values in
            re.findall(r'piece (\w+): best residual .*? amplitudes (\[.*?\])', LOG.read_text())}


def jet_map(name, amplitudes):
    """Propagate three jets and all sixteen parameter derivatives together."""
    interval = s.PIECES[name]
    start = np.zeros((3, 3, 17), complex)
    start[:, :, 0] = [s.start_jet(name, e) for e in ENERGIES]

    def rhs(x, flat):
        y = flat.reshape(start.shape)
        phi = s.bumps(x, interval)
        q, p = amplitudes.reshape(2, s.NB)@phi
        dy = np.empty_like(y)
        dy[:, 0] = y[:, 1]
        dy[:, 1] = y[:, 2] - (q/2)*y[:, 0]
        dy[:, 2] = (-1j*(ENERGIES+p))[:, None]*y[:, 0] - (q/2)*y[:, 1]
        dy[:, 1, 1:9] -= y[:, 0, :1]*(phi/2)
        dy[:, 2, 1:9] -= y[:, 1, :1]*(phi/2)
        dy[:, 2, 9:] -= y[:, 0, :1]*(1j*phi)
        return dy.ravel()

    sol = solve_ivp(rhs, interval[::-1], start.ravel(), method='DOP853',
                    rtol=6e-14, atol=4e-16, max_step=.025)
    assert sol.success
    y = sol.y[:, -1].reshape(start.shape)
    z = y[:, :2, :]/y[:, 2:, :1]
    z[:, :, 1:] -= z[:, :, :1]*(y[:, 2:, 1:]/y[:, 2:, :1])
    f = np.stack((z[:, 0].imag, z[:, 1].real, z[:, 1].imag), axis=1).reshape(9, 17)
    return f[:, 0], f[:, 1:]


def polish(name, amps, freeze=True):
    x = amps.copy()
    active = abs(x) < 39.9 if freeze else np.ones(len(x), bool)
    for step in range(5):
        r, jac = jet_map(name, x)
        if step == 0:
            print(name, 'initial', max(abs(r)), 'condition', np.linalg.cond(jac[:, active]))
        if max(abs(r)) < 5e-13 or step == 4:
            break
        x[active] += np.linalg.lstsq(jac[:, active], -r, rcond=None)[0]
    print(name, 'final', max(abs(r)), 'iterations', step, 'change', max(abs(x-amps)), 'peak', max(abs(x)))
    assert max(abs(r)) < 2e-11 and max(abs(x)) <= 40
    return x


def transfer(name, params, energy, rtol=1e-13):
    left, right = interval = s.PIECES[name]
    pair = s.piece(params, interval)

    def rhs(x, flat):
        q, p = pair(x)
        a = np.array([[0, 1, 0], [-q/2, 0, 1], [-1j*(energy+p), -q/2, 0]])
        return (a@flat.reshape(3, 3)).ravel()

    sol = solve_ivp(rhs, (right, left), np.eye(3, dtype=complex).ravel(),
                    method='DOP853', rtol=rtol, atol=rtol/100, max_step=.015)
    assert sol.success
    return sol.y[:, -1].reshape(3, 3)


def composed(amps, energy):
    jets = []
    u = s.start_jet('right', energy)
    for name in reversed(s.PIECES):
        u = transfer(name, amps[name], energy)@u
        jets.append(u)
    jets = np.array(jets[::-1])
    local = abs(jets[:, :2]).max(axis=1)/abs(jets[:, 2])
    full = abs(jets[:, :2]).max()/abs(jets[:, 2]).min()
    print(energy, 'global', full, 'local', local, 'scales', abs(jets[:, 2]))
    return full


def normalized_ratio(amps, energy, start, scale, atol, rtol):
    pair = s.background(amps)
    v = np.asarray(s.start_jet('right', energy))*scale
    sol = solve_ivp(h.rhs_factory(pair, energy), (start, 0.), v, method='DOP853',
                    rtol=rtol, atol=atol, max_step=.05, t_eval=s.SITES[::-1])
    assert sol.success and sol.y.shape == (3, 3)
    return np.max(abs(sol.y[:2]))/np.min(abs(sol.y[2]))


def main():
    rounded = logged()
    assert set(rounded) == set(s.PIECES)
    # Taylor calculation in stress_hidden_precision.py at 30 decimal digits.
    reference = np.array([1.34947636487355e-5-2.36094253558454e-5j,
                          -2.66652643594117e-5+4.00468535184048e-5j,
                          -4.050318792773769-2.315145387068084j])
    approx = transfer('right', rounded['right'], -3.)@s.start_jet('right', -3.)
    assert max(abs(approx-reference)) < 1e-9
    amps = {k: polish(k, v) for k, v in rounded.items()}
    for energy in ENERGIES:
        assert composed(amps, energy) < 1e-7
        scale = np.exp(h.roots(energy)[2]*h.END)
        historical = h.right_solution(s.background(amps), energy).sol(s.SITES)
        cold = np.max(abs(historical[:2]))/np.min(abs(historical[2]))
        normal = normalized_ratio(amps, energy, h.END, 1., 1e-13, 1e-11)
        edge = normalized_ratio(amps, energy, 11., 1., 1e-13, 1e-11)
        relative = normalized_ratio(amps, energy, h.END, scale, 1e-13*abs(scale), 1e-11)
        print('initial scale', abs(scale), 'old', cold, 'normalized', normal,
              'edge', edge, 'rescaled atol', relative)
        assert max(normal, edge, relative) < 1e-7
    print('ALL PASS')


if __name__ == '__main__':
    main()

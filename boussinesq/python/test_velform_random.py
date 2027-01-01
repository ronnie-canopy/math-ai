"""M3: random non-periodic test of Theorem I.5.4 (nonnegative velocity form, q_1 positive on intervals).

Usage from python:  python test_velform_random.py COUNT SEED

Coefficients. q_1 = -3(phi'' + phi'^2) - m_0 with m_0 >= 0 and
phi = A_1 cos(2 pi x + t_1) + A_2 cos(4 pi x + t_2) + B exp(-(x - c)^2/s^2): a periodic background plus a Gaussian bump,
so the coefficients are not periodic. Then w = e^phi > 0 solves -3w'' - q_1 w = m_0 w, and the ground state transform
gives inf spec(-3d^2 - q_1) >= m_0 >= 0 exactly. Only samples with max q_1 > 0 are kept. p = P cos(2 pi x + t_3) +
C exp(-(x - d)^2/s_2^2).

Weyl lines. The left line at lambda is the forward-dominant solution from x0 - LINT; the right one enters as the
backward-dominant solution at conj(lambda), as in lax3.green_dominant.
Integration runs in chunks of 4 with renormalization. The jets at LINT and 1.5 LINT are compared,
and the worse distance between lines is reported.

Asserted at E in {-1, -0.2, 0.3, 1.5}, base points x0 in {-1, 0, 0.37, 2}:
  h^(2/3)|G_H(x0, x0, E + ih)| <= 3 and Re b >= h^(2/3)/3 for h = 0.1, 1e-3 (Theorem I.5.4);
  at h = 1e-8: Re(r_L - r_R) > 0 (strict separation) and 2 Re b = |r_L - r_R|^2 (real-energy pairing).
Prints one JSON summary. A finite random test: it cannot exclude singular spectrum.
"""

import json
import sys

import lax3
import numpy as np
from parallel import pmap
from scipy.integrate import solve_ivp

LINT = 40.0
ENERGIES = (-1.0, -0.2, 0.3, 1.5)
POINTS = (-1.0, 0.0, 0.37, 2.0)
HS = (0.1, 1e-3, 1e-8)


def make(seed):
    rng = np.random.default_rng(seed)
    while True:
        a1, a2 = rng.uniform(-0.12, 0.12, 2)
        t1, t2, t3 = rng.uniform(0, 2 * np.pi, 3)
        b, c, s = rng.uniform(-0.6, 0.6), rng.uniform(-1, 1), rng.uniform(0.3, 1.2)
        pa, cb, d, s2 = rng.uniform(-1, 1), rng.uniform(-1.5, 1.5), rng.uniform(-1, 1), rng.uniform(0.3, 1.5)
        m0 = rng.choice([0.0, rng.uniform(0, 0.5)])
        w1, w2 = 2 * np.pi, 4 * np.pi

        def derivs(x, a1=a1, a2=a2, t1=t1, t2=t2, b=b, c=c, s=s, w1=w1, w2=w2):
            y = x - c
            g = b * np.exp(-y * y / s**2)
            d1 = -a1 * w1 * np.sin(w1 * x + t1) - a2 * w2 * np.sin(w2 * x + t2) - 2 * y / s**2 * g
            d2 = -a1 * w1**2 * np.cos(w1 * x + t1) - a2 * w2**2 * np.cos(w2 * x + t2) + (
                4 * y * y / s**4 - 2 / s**2) * g
            d3 = (a1 * w1**3 * np.sin(w1 * x + t1) + a2 * w2**3 * np.sin(w2 * x + t2)
                  + (-8 * y**3 / s**6 + 12 * y / s**4) * g)
            return d1, d2, d3

        def q1(x, m0=m0):
            d1, d2, _ = derivs(x)
            return -3 * (d2 + d1 * d1) - m0

        def dq1(x):
            d1, d2, d3 = derivs(x)
            return -3 * (d3 + 2 * d1 * d2)

        def p(x, pa=pa, t3=t3, cb=cb, d=d, s2=s2, w1=w1):
            return pa * np.cos(w1 * x + t3) + cb * np.exp(-(x - d) ** 2 / s2**2)

        xs = np.linspace(-3, 3, 2401)
        qmax = max(q1(x) for x in xs)
        if qmax > 0:
            params = {"a1": a1, "a2": a2, "b": b, "c": c, "s": s, "p": pa, "C": cb, "d": d, "s2": s2, "m0": float(m0),
                      "qmax": float(qmax)}
            return (q1, dq1, p, lambda x: 0.0), params


def dominant(lam, x0, pot, forward, length):
    z = -1j * lam
    v = np.array([1.0, 0.3 - 0.2j, 0.1 + 0.4j], dtype=complex)
    x = x0 - length if forward else x0 + length
    step = 4.0 if forward else -4.0
    while (x < x0) if forward else (x > x0):
        x1 = min(x + step, x0) if forward else max(x + step, x0)
        sol = solve_ivp(lax3.rhs, (x, x1), v, args=(z, pot), rtol=1e-10, atol=1e-12, method="DOP853")
        v = sol.y[:, -1]
        v = v / np.linalg.norm(v)
        x = x1
    return v


def line_dist(u, v):
    return float(np.sqrt(max(0.0, 1 - abs(np.vdot(u, v)) ** 2)))


def run(seed):
    pot, params = make(seed)
    out = {"seed": seed, "params": params, "maxG": 0.0, "minReb": np.inf, "minsep": np.inf, "maxpair": 0.0,
           "maxconv": 0.0, "fails": []}
    for e in ENERGIES:
        for x0 in POINTS:
            for h in HS:
                lam = e + 1j * h
                psi = dominant(lam, x0, pot, True, LINT)
                chi = dominant(np.conj(lam), x0, pot, False, LINT)
                psi2 = dominant(lam, x0, pot, True, 1.5 * LINT)
                chi2 = dominant(np.conj(lam), x0, pot, False, 1.5 * LINT)
                out['maxconv'] = max(out['maxconv'], line_dist(psi, psi2), line_dist(chi, chi2))
                psi, chi = psi / psi[0], chi / chi[0]
                q = pot[0](x0)
                rl, rr = psi[1], chi[1]
                b = (psi[2] + q / 2) + np.conj(chi[2] + q / 2) - rl * np.conj(rr)
                g = 1j / b
                if h >= 1e-3:
                    val = abs(g) * h ** (2 / 3)
                    out['maxG'] = max(out['maxG'], val)
                    out['minReb'] = min(out['minReb'], b.real / h ** (2 / 3))
                    if val > 3 or b.real < h ** (2 / 3) / 3:
                        out['fails'].append(['bound', e, x0, h, val])
                else:
                    sep = (rl - rr).real
                    pair = abs(2 * b.real - abs(rl - rr) ** 2) / max(1.0, abs(rl - rr) ** 2)
                    out['minsep'] = min(out['minsep'], sep)
                    out['maxpair'] = max(out['maxpair'], pair)
                    if sep <= 0:
                        out['fails'].append(['separation', e, x0, sep])
    return out


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    results = list(pmap(run, [seed * 100000 + k for k in range(count)]))
    fails = [r for r in results if r['fails']]
    summary = {
        "count": count, "seed": seed,
        "max_h23_G": max(r['maxG'] for r in results),
        "min_Reb_over_h23": min(r['minReb'] for r in results),
        "min_separation": min(r['minsep'] for r in results),
        "max_pairing_defect": max(r['maxpair'] for r in results),
        "max_line_convergence": max(r['maxconv'] for r in results),
        "max_q1": max(r['params']['qmax'] for r in results),
        "failures": [{"seed": r['seed'], "params": r['params'], "fails": r['fails']} for r in fails],
    }
    print(json.dumps(summary, indent=1, default=float))
    print('ALL PASS' if not fails else 'FAILURES')


if __name__ == '__main__':
    main()

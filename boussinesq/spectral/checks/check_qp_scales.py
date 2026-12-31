"""VIII.4.4. Match one physical core with the same outer controls at N=72,1292.

Use actual golden rotation buffers, then detune by a Fibonacci return from
the next annulus. Compare finite tail log gains and the re-matched lines.
Never subtract nearby large orbit phases in floating point. Tests of
individual controls do not certify the simultaneous functional fixed point.
"""
import numpy as np
from check_qp_operator import ALPHA, chart, cores, free, local

L = 10.
S = .02
T = .013
N = 1292


def batch(e, controls):
    v, roots = free(e)
    # Limit memory and avoid large BLAS reductions inside solve_ivp.
    a = np.concatenate([cores(np.full(len(chunk), e), chunk)
                        for chunk in np.array_split(controls, (len(controls)+127)//128)])
    return np.linalg.inv(v) @ a @ v, np.exp(L*roots)


def incoming(a, g, n):
    left, right = np.eye(3)[[0, 2]]
    gains, ratios = [], []
    for matrices, forward in [(a[N-n:N], True), (a[N+1:N+n][::-1], False)]:
        y = left if forward else right
        logs = []
        for m in matrices:
            y = g*(m @ (g*y)) if forward else np.linalg.solve(m, y/g)/g
            scale = y[0 if forward else 2]
            logs.append(np.log(abs(scale)))
            y = y/scale
            ratios.append(np.linalg.norm(y[1:] if forward else y[:2]))
        gains.append(sum(logs))
        if forward:
            left = g*y
        else:
            right = y/g
    assert max(ratios) < .05
    assert min(gains) > 12*(n-1)
    return left, right, gains


def main():
    jac, de = local()
    phases = (np.arange(-N, N)*ALPHA+T+.5) % 1-.5
    arc = np.clip((.5-abs(phases))/.39, 0, 1)*np.clip(phases, -.11, .11)
    offsets = np.zeros((len(arc), 3))
    offsets[:, 0] = .025*np.clip((abs(phases)-.06)/.05, 0, 1)
    controls = (offsets-np.outer(S*arc, de))@np.linalg.inv(jac).T
    e = S*T
    a, g = batch(e, controls)
    centre = controls[N].copy()
    for n, next_n, index in [(72, 1292, 30), (1292, 23184, 36)]:
        left, right, gains = incoming(a, g, n)

        def mismatch(control, energy, u, w):
            core = batch(energy, control[None])[0][0]
            return chart(core@u)-chart(w)

        initial = mismatch(centre, e, left, right)
        if n > 72:
            assert np.linalg.norm(initial) < 1e-10
        for _ in range(5):
            centre -= np.linalg.solve(jac, mismatch(centre, e, left, right))
        err = np.linalg.norm(mismatch(centre, e, left, right))
        assert err < 1e-10
        # F_j alpha - F_(j-1) = (-1)^(j-1) alpha^j.
        delta = (-1)**(index-1)*ALPHA**index
        assert 1e-4/next_n < abs(delta) < 1e-4/n
        shifted = e-S*delta
        other, gap = batch(shifted, controls)
        u, w, _ = incoming(other, gap, n)
        miss = mismatch(centre, shifted, u, w)
        slope = miss@de/(de@de)/(shifted-e)
        assert .75 < slope < 1.25
        # Independently test the detuned window on both incident axes.
        other[N] = batch(shifted, centre[None])[0][0]
        totals = []
        for forward in (True, False):
            y = np.eye(3)[0 if forward else 2]
            total = 0.
            for m in (other[N-n:N+n] if forward else other[N-n:N+n][::-1]):
                y = gap*(m@(gap*y)) if forward else np.linalg.solve(m, y/gap)/gap
                total += np.log(np.linalg.norm(y))
                y /= np.linalg.norm(y)
            totals.append(total)
            assert abs(y[0 if forward else 2]) > .999
        assert min(totals) > 24*n
        print(f"N={n} residual={err:.2g} detuning slope={slope:.5f} "
              f"buffer log gains={np.round(gains, 1)} detuned={np.round(totals, 1)}")
    print("ALL PASS")


if __name__ == "__main__":
    main()

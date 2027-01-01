"""Numerical scan of the branch and sign claims in the proof of V.2.10 (stress test, not part of run_checks).

Claude, 2026-12-19. The proof of Theorem V.2.10 (thm:manyfibres) selects one root of the cubic over the upper
half-plane and claims: (a) it is a holomorphic section, i.e. it is simple at every complex branch point, where only
the other two roots meet; (b) on the real axis the density (w+1)/(3w^2+u) is positive on the selected real root and
negative on the others where there are three real roots, and negative on the single real root elsewhere (except at
the exceptional energies a_i, where it vanishes). check_many_fibres.py tests (a) and (b) only along vertical rays at
band centres. This script tests
  A. every zero of the discriminant in the upper half-plane: continue the selected root from height 1e4 along two
     different paths (straight, and horizontal-then-vertical) to the branch point and compare its distance from the
     colliding pair with the pair's own separation;
  B. the sign pattern at N real energies spread over all bands, crowded geometrically near every real branch value
     and every a_i.
Coordinates as in check_many_fibres.track: w = y/p, w^3 + u w + v = 0 with u = -3 + sum q(q-d), v = 2x^2 + sum r q(q-d),
q = delta/(x-a). Mesh-based: this is evidence, not a certificate. Run from python.
"""
import itertools
import sys
import time

import check_many_fibres as cm
import mpmath as mp
import numpy as np
import sympy as sp

N_REAL = int(sys.argv[1]) if len(sys.argv) > 1 else 200_000


def params_of(k, mode):
    s, t, _p, _rem, weights, _center = cm.curve(k, mode)
    data = cm.DATA[:k]
    par = [(float(a), float(r), float(d), abs(float(w))) for (a, r, d), w in zip(data, weights, strict=True)]
    return s, t, par


def uv(x, par):
    u = -3 + 0 * x
    v = 2 * x**2
    for a, r, d, delta in par:
        q = delta / (x - a)
        u = u + q * (q - d)
        v = v + r * q * (q - d)
    return u, v


def cubic_roots(x, par):
    """Roots of w^3 + u w + v for an array of x, by companion eigenvalues."""
    u, v = uv(np.asarray(x, dtype=complex), par)
    n = u.size
    comp = np.zeros((n, 3, 3), dtype=complex)
    comp[:, 1, 0] = 1
    comp[:, 2, 1] = 1
    comp[:, 0, 2] = -v
    comp[:, 1, 2] = -u
    return np.linalg.eigvals(comp), u


def continue_branch(path, par):
    """Follow the selected root along a polyline; start at the root of largest real part high in C+."""
    w, _ = cubic_roots(np.array([path[0]]), par)
    w = w[0][np.argmax(w[0].real)]
    worst = 0.0
    for z0, z1 in itertools.pairwise(path):
        s, step = 0.0, 1e-3
        while s < 1:
            ds = min(step, 1 - s)
            z = z0 + (s + ds) * (z1 - z0)
            roots, _ = cubic_roots(np.array([z]), par)
            roots = roots[0]
            i = np.argmin(abs(roots - w))
            others = np.delete(roots, i)
            sep = min(abs(others - roots[i]))
            jump = abs(roots[i] - w)
            if jump > 0.2 * sep and ds > 1e-14:
                step = ds / 2
                continue
            worst = max(worst, jump / sep if sep > 0 else np.inf)
            w, s = roots[i], s + ds
            step = min(2 * ds, 0.05)
    return w, worst


def part_a(s, t, par, scale_x):
    disc = sp.Poly(-4 * s**3 - 27 * t**2, cm.x)
    mp.mp.dps = 60
    coeffs = [mp.mpf(sp.Rational(c).p) / mp.mpf(sp.Rational(c).q) for c in disc.all_coeffs()]
    zs = [complex(z) for z in mp.polyroots(coeffs, maxsteps=400, extraprec=600)]
    upper = [z / scale_x for z in zs if z.imag > 1e-9]
    results = []
    for z in upper:
        roots, _ = cubic_roots(np.array([z]), par)
        roots = roots[0]
        pair_sep = min(abs(roots[i] - roots[j]) for i in range(3) for j in range(i + 1, 3))
        ends = []
        for path in ([1e4j + z.real, z], [1e4j + 0.0, 1e4j + z.real, z]):
            w, worst = continue_branch(path, par)
            i = np.argmin(abs(roots - w))
            dist = min(abs(np.delete(roots, i) - roots[i]))
            ends.append((w, dist, worst))
        agree = abs(ends[0][0] - ends[1][0])
        results.append((z, pair_sep, ends[0][1], ends[1][1], agree, max(ends[0][2], ends[1][2])))
    return results


def part_b(par, branch_real, n_total):
    marks = sorted([*branch_real, *[a for a, _, _, _ in par]])
    lo, hi = marks[0] - 50, marks[-1] + 50
    pts = [np.linspace(lo, hi, n_total // 2)]
    for m in marks:
        g = np.geomspace(1e-12, 1.0, n_total // (4 * len(marks)))
        pts += [m + g, m - g]
    x = np.unique(np.concatenate(pts))
    x = x[np.min(abs(x[:, None] - np.array([a for a, _, _, _ in par])[None, :]), axis=1) > 1e-13]
    bad, count3, count1 = 0, 0, 0
    for chunk in np.array_split(x, max(1, x.size // 200_000)):
        roots, u = cubic_roots(chunk, par)
        real = abs(roots.imag) < 1e-9 * (1 + abs(roots))
        dens = ((roots + 1) / (3 * roots**2 + u[:, None])).real
        nreal = real.sum(axis=1)
        pos = ((dens > 0) & real).sum(axis=1)
        three = nreal == 3
        count3 += three.sum()
        count1 += (~three).sum()
        # three real roots: exactly one positive; one real root: none positive (ties at a_i excluded above)
        near = np.min(abs(chunk[:, None] - np.array(marks)[None, :]), axis=1) < 1e-10
        bad += int(((three & (pos != 1)) | (~three & (pos != 0)))[~near].sum())
    return x.size, count3, count1, bad


def curve_target(k, target, eps):
    """check_many_fibres.curve with an arbitrary target polynomial B (relative residues B(a_i)/P'(a_i)).

    Returns None when the exact structural tests fail at this eps (then a smaller eps is tried)."""
    x = cm.x
    data = cm.DATA[:k]
    p = sp.prod(x - a for a, _, _ in data).expand()
    s, t = -3 * p**2, 2 * x**2 * p**3
    weights = []
    for a, _, _ in data:
        h = sp.div(p, x - a, x)[0]
        weights.append(target.subs(x, a) / h.subs(x, a))
    scale = eps / max(map(abs, weights))
    for (a, r, d), weight in zip(data, weights, strict=True):
        delta = abs(weight) * scale
        h = sp.div(p, x - a, x)[0]
        add = delta**2 * h**2 - d * delta * p * h
        s += add
        t += add * r * p
    s, t = s.expand(), t.expand()
    disc = sp.Poly(-4 * s**3 - 27 * t**2, x)
    ok = (disc.degree() == 6 * k + 4 and disc.sqf_part().degree() == disc.degree()
          and disc.count_roots(-sp.oo, sp.oo) == 2 * k + 2 and disc.count_roots(-2, 2) == 2 and disc.eval(0) > 0
          and all(disc.eval(a) < 0 and disc.count_roots(a, a + 1) == 2 for a, _, _ in data))
    rem = sp.Poly(-p**3 - s * p + t, x).exquo(sp.Poly(p, x))
    ok = ok and rem.sqf_part().degree() == 2 * k + 2 and rem.count_roots(-sp.oo, sp.oo) == 0
    if not ok:
        return None
    par = [(float(a), float(r), float(d), abs(float(w * scale))) for (a, r, d), w in zip(data, weights, strict=True)]
    return s, t, par


def random_instances(n_per_k, seed):
    rng = np.random.default_rng(seed)
    x = cm.x
    for k in (1, 2, 3):
        for _ in range(n_per_k):
            deg = int(rng.integers(0, k))
            coeffs = [sp.Rational(int(rng.integers(-40, 41)), int(rng.integers(1, 9))) for _ in range(deg + 1)]
            coeffs[0] = coeffs[0] or sp.Integer(1)
            target = sum(c * x**i for i, c in enumerate(coeffs))
            if any(target.subs(x, a) == 0 for a, _, _ in cm.DATA[:k]):
                continue
            yield k, sp.expand(target)


def run_random(n_per_k, seed):
    t0 = time.time()
    worst_ratio, worst_agree, total_bad, eps_needed, count = np.inf, 0.0, 0, [], 0
    for k, target in random_instances(n_per_k, seed):
        eps, got = sp.Rational(1, 100), None
        while got is None and eps > sp.Rational(1, 10**8):
            got = curve_target(k, target, eps)
            if got is None:
                eps /= 10
        if got is None:
            print(f"  k={k} B={target}: exact structure not reached down to eps=1e-8", flush=True)
            total_bad += 1
            continue
        s, t, par = got
        eps_needed.append(float(eps))
        for _z, pair_sep, d1, d2, agree, _w in part_a(s, t, par, 1.0):
            worst_ratio = min(worst_ratio, min(d1, d2) / max(pair_sep, 1e-300))
            worst_agree = max(worst_agree, agree)
        branch_real = [float(r) for r in sp.Poly(-4 * s**3 - 27 * t**2, cm.x).real_roots()]
        _n, _c3, _c1, bad = part_b(par, branch_real, N_REAL // 20)
        total_bad += bad
        count += 1
        print(f"  k={k} B={target} eps={float(eps):.0e}: sign violations {bad} [{time.time()-t0:.0f} s]", flush=True)
    print(f"RANDOM seed {seed}: {count} instances, eps used {sorted(set(eps_needed))}, min selected/colliding "
          f"{worst_ratio:.3g}, max path disagreement {worst_agree:.2e}, failures {total_bad}")
    return worst_ratio > 10 and worst_agree < 1e-6 and total_bad == 0


def main():
    t0 = time.time()
    if len(sys.argv) > 2:
        ok = run_random(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 0)
        print("VERDICT:", "PASS" if ok else "NOT PASSED (see numbers above)")
        return
    worst_ratio, worst_agree, total_bad = np.inf, 0.0, 0
    for k, mode in [(1, "moment"), (2, "moment"), (3, "moment"), (3, "sample")]:
        s, t, par = params_of(k, mode)
        # x in check_many_fibres is the scaled energy itself; the parametrization uv() uses the same x.
        res = part_a(s, t, par, 1.0)
        for z, pair_sep, d1, d2, agree, worst in res:
            ratio = min(d1, d2) / max(pair_sep, 1e-300)
            worst_ratio = min(worst_ratio, ratio)
            worst_agree = max(worst_agree, agree)
            print(f"  k={k} {mode} branch point {z:.6g}: colliding pair sep {pair_sep:.2e}, "
                  f"selected root distance {d1:.3g} / {d2:.3g} (two paths), path agreement {agree:.1e}, "
                  f"max step/sep {worst:.3g}", flush=True)
        disc = sp.Poly(-4 * s**3 - 27 * t**2, cm.x)
        branch_real = [float(r) for r in disc.real_roots()]
        n, c3, c1, bad = part_b(par, branch_real, N_REAL)
        total_bad += bad
        print(f"k={k} {mode}: {len(res)} upper branch points; real scan {n} points "
              f"({c3} with three real roots, {c1} with one), sign violations {bad}  [{time.time()-t0:.0f} s]",
              flush=True)
    print(f"SUMMARY: min (selected distance / colliding separation) {worst_ratio:.3g}, "
          f"max path disagreement {worst_agree:.2e}, real sign violations {total_bad}")
    ok = worst_ratio > 10 and worst_agree < 1e-6 and total_bad == 0
    print("VERDICT:", "PASS" if ok else "NOT PASSED (see numbers above)")


if __name__ == "__main__":
    main()

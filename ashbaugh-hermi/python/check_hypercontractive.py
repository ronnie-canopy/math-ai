"""Tests for notes/hypercontractive-stability.md.

1. Gaussian and other inputs in the smoothing estimate
       -log |P_T h|_R >= c (p-1)/p^2 (1 - e^(-2T)) inf_b H^2(h^p, G_b),   R = 1 + (p-1) e^(2T), |h|_p = 1.
2. The truncated estimate  integral over rho <= 4 of |rho'|^2 / rho <= 2 D(rho) + 40 H^2.
3. Graphs: the log deficit against the covariance of each root indicator with the number of trees.
4. Any symmetric kernel 0 <= A <= I, with the determinantal covariance checked by listing all subsets.
Floating point, dimension one for the inputs. Not a proof.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.optimize import minimize_scalar

if not __debug__:
    raise SystemExit("Assertions required")
X, DX = np.linspace(-14, 14, 1401, retstep=True)
GAMMA = np.exp(-X**2 / 2) / np.sqrt(2 * np.pi) * DX


def hellinger(f):
    """Squared distance of f gamma to the nearest translate of gamma."""
    def value(b):
        return 2 - 2 * (np.sqrt(f) * np.exp(-(X - b)**2 / 4 + X**2 / 4) @ GAMMA)
    return min(minimize_scalar(value, bounds=(b - 0.6, b + 0.6), method="bounded", options={"xatol": 1e-8}).fun
               for b in np.arange(-6, 6.1, 1))


def inputs():
    rng = np.random.default_rng(5)
    yield "far bump", 0.97 + 0.03 * np.exp(4 * X - 8)
    yield "rare far bump", 0.9995 + 0.0005 * np.exp(5 * X - 12.5)
    yield "oscillation", 1 + 0.9 * np.sin(9 * X)
    yield "bump and oscillation", (1 + 0.1 * np.sin(9 * X)) * (0.9995 + 0.0005 * np.exp(5 * X - 12.5))
    yield "gap", 1.0 - 0.999999 * (abs(X - 0.5) < 0.4)
    yield "half line", 1e-9 + (X > 0.3)
    yield "two wells", np.exp(-(X**2 - 4)**2 / 6 + X**2 / 2)
    for k in range(4):
        c = rng.normal(size=6) / np.arange(1, 7)
        yield f"random {k}", np.exp(sum(c[j] * np.cos((j + 1) * X * 0.8 + j * k) for j in range(6)))


def smoothing(item):
    name, f = item
    f = f / (f @ GAMMA)
    dist = hellinger(f)
    worst = np.inf
    for T in (0.03, 0.3, 1, 3):
        rho = np.exp(-T)
        kernel = np.exp(-(X[None, :] - rho * X[:, None])**2
                        / (2 * (1 - rho**2))) / np.sqrt(2 * np.pi * (1 - rho**2)) * DX
        for p in (1.0001, 1.01, 1.3, 2, 6, 40):
            r = 1 + (p - 1) / rho**2
            if r > 60:
                continue
            log_n = np.log((kernel @ f**(1 / p))**r @ GAMMA) / r
            assert log_n < 1e-9
            worst = min(worst, -log_n * p**2 / ((p - 1) * (1 - rho**2) * dist))
    log_f = np.log(np.maximum(f, 1e-280))
    info = f * np.gradient(log_f, DX)**2
    deficit = 0.5 * info @ GAMMA - (f * log_f) @ GAMMA
    plain = (np.sqrt(f) - 1)**2 @ GAMMA
    assert info[f <= 4] @ GAMMA[f <= 4] <= 2 * deficit + 40 * plain
    return f"  {name:21} squared distance {dist:.5f}, smallest ratio {worst:.3f}", worst


def gaussian():
    worst = np.inf
    for v in np.r_[np.geomspace(1e-3, 0.97, 30), np.geomspace(1.03, 1e4, 40)]:
        dist = 2 - 2 * np.sqrt(2 * np.sqrt(v) / (1 + v))
        for p in 1 + np.geomspace(1e-5, 1e3, 40):
            for T in np.geomspace(1e-3, 8, 25):
                a, q = np.exp(-2 * T), 1 / p
                r = 1 + (p - 1) / a
                c = q * (1 / v - 1)
                d = 1 + c * (1 - a)
                log_n = -q / 2 * np.log(v) - np.log(d) / 2 - np.log1p(r * c * a / d) / (2 * r)
                if (p - 1) / p**2 * (1 - a) * dist < 1e-8:
                    continue
                worst = min(worst, -log_n * p**2 / ((p - 1) * (1 - a) * dist))
    return worst


def graphs(seed):
    """Random weighted graphs, random root weights, independent variances at the vertices."""
    rng = np.random.default_rng(seed)
    worst = np.inf
    for _ in range(400):
        m = int(rng.integers(2, 9))
        W = np.triu(np.exp(rng.normal(0, 2, (m, m))) * (rng.random((m, m)) < 0.5), 1)
        W[np.arange(m - 1), np.arange(1, m)] += np.exp(rng.normal(0, 2, m - 1))
        W = W + W.T
        x = np.exp(rng.normal(0, 2.5, m))
        M = (np.diag(W.sum(1)) - W) / np.sqrt(np.outer(x, x))
        A = np.linalg.inv(np.eye(m) + M)
        A2 = np.linalg.inv(np.eye(m) + 4 * M)
        theta, cov = np.diag(A), np.diag(A - A @ A)
        drop = theta - np.diag(A2)
        assert np.all(drop >= 0.75 * cov - 1e-9) and np.all(drop <= 3 * cov + 1e-9)
        lam = np.sort(np.linalg.eigvalsh(M))[1]
        kappa = min((lam + 0.25) / (lam + 1), 0.5)
        a = kappa * np.diag(A2) / theta
        q = (1 - kappa) / (1 - a)
        rest = np.linalg.eigvalsh(A - kappa * A2)
        assert rest[0] > -1e-9 and rest[-1] <= 1 - kappa + 1e-9
        assert np.all(theta * (1 - q) >= drop / 4 - 1e-9) and np.all(a <= 0.5 + 1e-12)
        for size in (0.02, 0.5, 2):
            v = np.exp(size * rng.normal(size=m) * (rng.random(m) < 0.7))
            gap = 0.5 * (theta @ np.log(v) + np.linalg.slogdet(np.eye(m) + (1 / v - 1)[:, None] * A)[1])
            dist = 2 - 2 * np.sqrt(2 * np.sqrt(v) / (1 + v))
            assert gap > -1e-10
            if cov @ dist > 1e-7:
                worst = min(worst, gap / (cov @ dist))
    return worst


def kernels(seed):
    """Random symmetric kernels with spectrum in [0, 1], signs allowed, eigenvalues often near 0 or 1."""
    rng = np.random.default_rng(100 + seed)
    worst = np.inf
    for k in range(500):
        m = int(rng.integers(1, 7))
        U = np.linalg.qr(rng.normal(size=(m, m)))[0]
        t = rng.beta(0.3, 0.3, m)
        A = (U * t) @ U.T
        theta, cov = np.diag(A), np.diag(A - A @ A)
        if k < 10:
            prob, sizes, member = [], [], []
            for mask in range(2**m):
                inside = np.array([mask >> i & 1 for i in range(m)], float)
                prob.append(abs(np.linalg.det(np.diag(1 - inside) - A)))      # P(S = this set)
                sizes.append(inside.sum())
                member.append(inside)
            prob, sizes, member = map(np.array, (prob, sizes, member))
            assert abs(prob.sum() - 1) < 1e-10 and np.allclose(prob @ member, theta)
            assert np.allclose((prob * sizes) @ member - theta * (prob @ sizes), cov)
        for size in (0.05, 0.5, 2):
            v = np.exp(size * rng.normal(size=m))
            gap = 0.5 * (theta @ np.log(v) + np.linalg.slogdet(np.eye(m) + (1 / v - 1)[:, None] * A)[1])
            dist = 2 - 2 * np.sqrt(2 * np.sqrt(v) / (1 + v))
            assert gap > -1e-10
            if cov @ dist > 1e-7:
                worst = min(worst, gap / (cov @ dist))
    return worst


if __name__ == "__main__":
    with ProcessPoolExecutor(6) as pool:
        first = pool.submit(gaussian)
        second = pool.map(smoothing, inputs())
        third = pool.map(graphs, range(8))
        fourth = pool.map(kernels, range(6))
        print(f"smoothing, Gaussian inputs: smallest ratio {first.result():.4f}, limit for small perturbations 2")
        low = []
        for line, worst in second:
            print(line)
            low.append(worst)
        assert min(low) > 0
        print(f"graphs with separate variances: smallest deficit / sum of Cov(root, trees) distance^2 = {min(third):.4f}")
        print(f"general kernels between 0 and 1: smallest ratio {min(fourth):.4f}, set probabilities agree")
    print("PASS")

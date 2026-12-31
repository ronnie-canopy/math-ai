"""#265. Compare signed block bounds with Floquet sums for periodic systems."""
import numpy as np
from scipy.linalg import expm


def test(j, cells, z, sharp=False):
    n = len(j)
    p = int(sum(j > 0))
    form = np.diag(j)
    steps = [expm(-1j*(r+z*w)/j[:, None]) for r, w in cells]
    period = len(steps)
    transfer = np.eye(n)
    for step in steps:
        transfer = step @ transfer
    rates = np.sort(np.log(abs(np.linalg.eigvals(transfer)))) / period
    for sign, true in [(1, rates[n-p:]), (-1, -rates[:n-p][::-1])]:
        gains = []
        for step in steps:
            t = step if sign > 0 else np.linalg.inv(step)
            g = sign*(t.conj().T @ form @ t-form)/(2*z.imag)
            d, u = np.linalg.eigh(g)
            assert d.min() > -1e-10
            root = (u*np.sqrt(d.clip(min=0))) @ u.conj().T
            mu = np.linalg.eigvalsh(root @ np.diag(sign/j) @ root)
            gains.append(np.log1p(2*z.imag*mu[-len(true):].clip(min=0))/2)
        bound = np.mean(gains, axis=0).cumsum()
        assert np.all(true.cumsum() >= bound-1e-9)
        if sharp:
            np.testing.assert_allclose(true.cumsum(), bound, atol=1e-10)


def main():
    rng = np.random.default_rng(265)
    count = 0
    for n in range(2, 7):
        for p in range(1, n):
            j = np.where(np.arange(n) < p, 1., -1.)*rng.uniform(1, 2, n)
            for eps in (0.01, 0.2, 0.5):
                z = 0.4+eps*1j
                test(j, [(np.zeros((n, n)), np.diag(rng.uniform(.1, 1, n)))], z, True)
                for rank in (1, n):
                    cells = []
                    for _ in range(4):
                        r = rng.normal(size=(n, n))/n
                        a = rng.normal(size=(n, rank))/np.sqrt(n)
                        cells.append((r+r.T, a @ a.T))
                    test(j, cells, z)
                count += 3
    print('ALL PASS', count, 'systems, both signs, all partial sums')


if __name__ == '__main__':
    main()

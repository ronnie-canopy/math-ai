"""VII.3.6 (thm:systemlimits). Constant unequal tails joined through a mixing slab.

Compare exact propagating mode counts at E=0 to double precision Weyl ranks.
Separate null singular values below 1e-9 from positive ones above 1e-5.
Check the VII.3.7 minimum over tails, odd scalar root counts and the zero energy gauge for a rapidly oscillating family.
No spectral limits certified.
"""
from itertools import product

import numpy as np
from scipy.linalg import expm


def main():
    rng = np.random.default_rng(213)
    count = 0
    for p, q in [(3, 0), (0, 2), (2, 2), (3, 2), (1, 4), (4, 3)]:
        n = p+q
        j = np.diag([1]*p+[-1]*q)
        scale = np.diag(np.linspace(.85, 1.2, n))
        b = scale@j@scale
        a = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
        slab = (a+a.conj().T)/10
        transfer = expm(-1j*np.linalg.solve(b, slab))
        assert np.linalg.norm(transfer.conj().T@b@transfer-b) < 1e-11

        def tail(s, side, n=n, p=p, scale=scale):
            # s opposite-sign pairs coupled by mass 1 in normalized coordinates.
            w = np.eye(n, dtype=complex)[:, :p]
            for k in range(s):
                w[p+k, k] = side*1j
            return np.linalg.solve(scale, w)

        readings = []
        for l in range(min(p, q)+1):
            readings.append([])
            for r in range(min(p, q)+1):
                v = transfer@tail(l, 1)
                u = tail(r, -1)
                proj = v@np.linalg.solve(u.conj().T@b@v, u.conj().T@b)
                k = (proj-.5*np.eye(n))@np.linalg.inv(b)
                k = (k+k.conj().T)/2
                ev = np.linalg.eigvalsh(k)
                assert np.all((np.abs(ev) < 1e-9) | (ev > 1e-5))
                assert 2*np.sum(ev > 1e-5) == (n-2*l)+(n-2*r)
                readings[-1].append(np.sum(ev > 1e-5))
                assert np.linalg.norm((np.eye(n)-proj)@v) < 1e-10
                assert np.linalg.norm(u.conj().T@b@(np.eye(n)-proj)) < 1e-10
                count += 1
        for axis in (0, 1):
            assert np.array_equal(np.min(readings, axis=axis), max(p, q)-np.arange(min(p, q)+1))
        # Alternating +/- slab potential. Average absolute size stays fixed.
        gen = -1j*np.linalg.inv(b)
        errors = []
        for m in (16, 64, 256):
            step = expm(gen@(np.eye(n)-slab)/(2*m))@expm(gen@(np.eye(n)+slab)/(2*m))
            errors.append(np.linalg.norm(np.linalg.matrix_power(step, m)-expm(gen)))
        assert errors[-1] < .08*errors[0]+1e-12
    for n in (3, 5, 7, 9):
        for s in range(n//2+1):
            # Real simple roots and s nonreal pairs, all with sum zero.
            d = n-2*s
            roots = list(range(-(d//2), d//2+1))+[1j*j for j in range(-s, s+1) if j]
            real = np.roots(np.poly(roots))
            assert np.sum(abs(real.imag) < 1e-8) == d
            # One simple real root on the free opposite tail at nonzero energy.
            free = np.roots([1]+[0]*(n-1)+[-1])
            assert np.sum(abs(free.imag) < 1e-8) == 1
            assert sum(real.imag > 1e-8)+sum(free.imag < -1e-8) == n-((n+1)//2-s)
    # Three right half-lines with mass gaps. Pairing opposite surplus
    # coordinates removes one free line per pair from the separate minima.
    cases = [(p, q, s) for p in range(4) for q in range(4) if p+q
             for s in range(min(p, q)+1)]
    for triple in product(cases, repeat=3):
        plus = sum(max(q-p, 0) for p, q, s in triple)
        minus = sum(max(p-q, 0) for p, q, s in triple)
        channels = sum(max(p, q)-s for p, q, s in triple)-min(plus, minus)
        incoming = sum(p-s for p, q, s in triple)
        outgoing = sum(q-s for p, q, s in triple)
        assert channels == max(incoming, outgoing)
    print(len(cases)**3, "three-end counts")
    print(count, "tail pairs, six signatures. ALL PASS")


if __name__ == "__main__":
    main()

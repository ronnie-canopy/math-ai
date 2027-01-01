"""Check spectral determinants for r < N using the physical Green jets.

The reciprocal-divisibility witness uses shifts congruent to -1 modulo m. Extract the extremal
power of the auxiliary variable from the unsplit implicit physical series.
"""

from math import comb, factorial, gcd, prod

from check_span_blocks import differences
from check_span_uniform import P, rank
from flint import fmpz_mat, nmod_mat


def weight(h, m, a):
    if a <= 0 or (a+1) % m:
        return 0
    return factorial(h-1)//factorial((a+1)//m-1)


def complete(h, j):
    return sum(comb(h-2+i, i)*(h+1)**(j-i) for i in range(j+1))


def prediction(h, m):
    ell = m*(h+1)
    pairs = [(k, f) for f in range(h) for k in range(1, m*(h-f)+1)]
    w = sum(ell-2*k for k, _ in pairs)
    scale = 1
    for _, v in pairs:
        scale *= h-v
    matrix = fmpz_mat([[weight(h, m, ell-k-l)*complete(h, h-1-u-v)
                        for k, u in pairs] for l, v in pairs])
    predicted = 1
    for k in range(1, h+1):
        x = 1
        for i in range(k):
            x *= factorial(h-1)//factorial(h-1-i)*factorial(i)
        z = fmpz_mat([[complete(h, h-1-i-j) for j in range(k)] for i in range(k)])
        predicted *= (x*abs(int(z.det())))**m
    assert predicted and predicted == abs(int(matrix.det()))
    edge = factorial(h)*(h+1)
    return 2*w-len(pairs), scale*predicted*edge


def direct(h, m):
    n = h*m
    power, coefficient = prediction(h, m)
    degree = (2*n-3)*(m*h*(h+1)//2+h)
    # epsilon^a times epsilon^(a-1) gives the exponent 2a-1.
    vals = [rank(n, h, [h-1], epsilon=k,
                 weight=lambda a, k=k: weight(h, m, a)*pow(k, a-1, P) % P)
            for k in range(degree+1)]
    coeff = [0]*(power+1)
    basis = [1]
    for k, delta in enumerate(differences(vals)):
        for i, c in enumerate(basis[:power+1]):
            coeff[i] = (coeff[i]+c*delta) % P
        inv = pow(k+1, -1, P)
        basis = [((a-k*b)*inv) % P for a, b in zip([0]+basis, basis+[0])]
    actual = next((i for i, c in enumerate(coeff) if c), None)
    print(f"N={n}, r={h}: predicted {power}, observed {actual}, determinant {coefficient % P} vs {coeff[-1]}")
    assert not any(coeff[:power])
    assert coeff[power] and (coeff[power]**2-coefficient**2) % P == 0


def general(h, m, e):
    n, r = m*h, e*h
    period = m*(r+1)
    a = [m*q//e for q in range(e)]

    def weight(q, k):
        if not (0 <= q < e and a[q] < k < n):
            return 0
        return pow(2, (n+m-k)**2, P) if q == 0 else int(k == n-1)*pow(3, q*q, P) % P
    perturb = {(r-q, n-k): weight(q, k) for q in range(e) for k in range(a[q]+1, n)}
    cols, free, _ = rank(n, r, [h-1], epsilon=1, perturb=perturb)
    base, _, _ = rank(n, r, [h-1], epsilon=1, perturb={})
    pairs = [(q, k, f) for f in range(h) for q in range(e) for k in range(a[q]+1, n-m*f+1)]
    assert len(pairs) == len(free)
    # Work on the direct physical series. Keep the nonwrapping, maximal-rho, maximal-q terms.
    for i, (w, z) in enumerate(free):
        start = (n*(r+1-w)-z-1) % period+1
        q = (start-1)//n
        for j in range(len(cols[i])):
            end = j % period+1
            qp = (period-end-1)//n
            delta = end-start
            if end < period and delta > 0 and (delta-1)//n == e-1-q-qp:
                cols[i][j] = (cols[i][j]-base[i][j]) % P
            else:
                cols[i][j] = 0
    cols[-h:] = base[-h:]
    det = int(nmod_mat(cols, P).det())
    predicted = factorial(h)*e**(h-1)*(r+1)
    scale = prod(e-q+e*(h-1-v) for q, k, v in pairs)
    zvals = [sum(comb(h-2+i, i)*(r+1)**(j-i) for i in range(j+1)) % P for j in range(h)]
    zvals += [0]*h
    matrix = nmod_mat([[weight(e-1-q-b, n+m-k-l)*zvals[h-1-f-v] % P
                        for q, k, f in pairs] for b, l, v in pairs], P)
    for p in range(1, h+1):
        inds = [(q, k) for q in range(e) for k in range(a[q]+1, m*p+1)]
        X = nmod_mat([[weight(e-1-q-b, n+m-k-l) for q, k in inds] for b, l in inds], P)
        assert X.det(), (n, r, p)
    predicted *= scale*int(matrix.det())
    print("general", n, r, det, predicted % P)
    assert det and (det**2-predicted**2) % P == 0


def check_indices():
    """Count remaining rows before applying any coefficient identities."""
    count = 0
    for m in range(2, 14):
        for e in range(1, m):
            if gcd(m, e) != 1:
                continue
            for h in range(3, 8):
                n, r = m*h, e*h
                period = m*(r+1)
                numerator = set()
                retained = set()
                for i in range(1, r+1):
                    for j in range(n):
                        if m*i <= e*j:
                            continue
                        f, q = divmod(r-i, e)
                        k = n-j-m*f
                        assert m*q//e < k <= n-m*f
                        s = n*q+k
                        assert n*(r+1-i)-j == s+period*f
                        if j:
                            numerator.add((s, f))
                        retained.add((period-s, h-1-f))
                assert not numerator.intersection(retained)
                assert numerator | retained == {(l, u) for l in range(1, period) for u in range(h)}
                count += 1
    print(f"Reflected row partition verified for {count} triples")


def main():
    check_indices()
    for m, e in ((2, 1), (3, 2), (4, 3), (5, 2), (5, 3), (5, 4), (7, 5)):
        general(3, m, e)
    general(4, 3, 2)
    general(5, 4, 3)
    for h, m in ((3, 2), (3, 3), (4, 2)):
        direct(h, m)
    for h in range(3, 9):
        for m in (2, 3, 4):
            prediction(h, m)
    print("ALL PASS")


if __name__ == "__main__":
    main()

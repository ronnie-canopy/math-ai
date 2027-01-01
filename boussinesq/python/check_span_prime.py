"""Certify separation in the local log systems by squarefree characteristic
polynomials modulo P. Normalize the first coefficient to one before elimination.
Compare the two-variable case with the explicit ratio of the two roots.
"""
import json
from math import comb
from pathlib import Path

from check_span_cubic import P, quotient
from flint import nmod_mat, nmod_mpoly_ctx, nmod_poly


def certificate(r, d):
    b = r-d
    ctx = nmod_mpoly_ctx.get(tuple(f'a{i}' for i in range(2, d+1)), P)
    one = ctx.constant(1)
    a = [one, one, *ctx.gens()]+[one*0]*b
    log = [one*0]
    for i in range(1, r+1):
        log.append(a[i]-sum(j*log[j]*a[i-j] for j in range(1, i))*pow(i, -1, P))
    size = comb(r, d)//r
    basis, mats = quotient(log[b+1:r], list(range(b+1, r)), size, list(range(2, d+1)))
    mat = nmod_mat(size, size, P)
    for ex, c in log[r].to_dict().items():
        term = nmod_mat([[int(i == j) for j in range(size)] for i in range(size)], P)
        for m, e in zip(mats, ex, strict=True):
            if e:
                term = term*m**e
        mat += term*int(c)
    f = mat.charpoly()
    assert len(basis) == size and f[0] and f.gcd(f.derivative()).degree() == 0
    # Reconstruct the coordinates and verify the certificate directly,
    # independently of the correctness of the quotient algorithm.
    row = nmod_mat([[1]+[0]*(size-1)], P)
    powers = []
    for _ in range(size):
        powers.append(row.tolist()[0])
        row = row*mat
    rhs = nmod_mat([(nmod_mat([powers[0]], P)*m).tolist()[0] for m in mats], P)
    coeff = nmod_mat(powers, P).transpose().solve(rhs.transpose()).transpose()
    unit = nmod_poly([1], P)
    coords = [unit, unit]+[nmod_poly(list(map(int, line)), P) for line in coeff.tolist()]
    coords += [unit*0]*b
    logs = [unit*0]
    for i in range(1, r+1):
        logs.append((coords[i]-sum(j*logs[j]*coords[i-j] for j in range(1, i))*pow(i, -1, P)) % f)
    assert not any(logs[b+1:r])
    assert logs[r] == nmod_poly([0, 1], P) % f
    if d == 2:
        x = nmod_poly([0, 1], P)
        # A=1 fixes the two factors as (1+xvar/(1+x)), (1+x*xvar/(1+x)).
        modulus = x**(r-1)+1
        val = (1+x**r)*pow(r, -1, P)
        assert not sum(int(f[i])*val**i*(1+x)**(r*(size-i)) for i in range(size+1)) % modulus
    return [list(map(int, f.coeffs())), *[list(map(int, line)) for line in coeff.tolist()]]


def main():
    assert P == 1000003
    data = {str(r): [certificate(r, d) for d in range(2, r)] for r in (3, 5, 7, 11, 13)}
    assert data == json.loads(Path(__file__).with_name("span_prime.json").read_text())
    print("ALL PASS")


if __name__ == "__main__":
    main()

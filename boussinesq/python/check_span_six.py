"""Test local separation by the first and last coefficients, even at collisions.
Use the full unnormalized quotient so branches at a_1=0 are included.
"""
from math import comb

from check_span_cubic import P, quotient
from flint import nmod_mat, nmod_mpoly_ctx, nmod_poly


def pair(r, d):
    b = r-d
    # For d>b, exponentiate the free log coefficients instead.
    m = min(d, b)
    ctx = nmod_mpoly_ctx.get(tuple(f'a{i}' for i in range(1, m+1)), P)
    one = ctx.constant(1)
    a = [one, *ctx.gens()]+[one*0]*(r-m)
    log = [one*0]
    for i in range(1, r+1):
        if d <= b:
            log.append(a[i]-sum(j*log[j]*a[i-j] for j in range(1, i))*pow(i, -1, P))
        else:
            log.append(sum(j*a[j]*(log[i-j] if j < i else one) for j in range(1, i+1))*pow(i, -1, P))
    size = comb(r, d)
    eq = log[r-m+1:r]+[log[r]+(1 if d > b else -1)]
    _, mats = quotient(eq, list(range(r-m+1, r+1)), size, list(range(1, m+1)))
    ident = nmod_mat([[int(i == j) for j in range(size)] for i in range(size)], P)
    last = mats[-1]
    if d > b:
        exp = [ident]
        for i in range(1, d+1):
            acc = ident*0
            for j in range(1, min(i, b)+1):
                acc += (mats[j-1]*exp[i-j])*j
            exp.append(acc*pow(i, -1, P))
        last = exp[d]
    op = mats[0]+17*last
    f = op.charpoly()
    assert f.degree() == size and f.gcd(f.derivative()).degree() == 0
    row = nmod_mat([[1]+[0]*(size-1)], P)
    powers = []
    for _ in range(size):
        powers.append(row.tolist()[0])
        row = row*op
    rhs = nmod_mat([z.tolist()[0] for z in mats], P)
    coeff = nmod_mat(powers, P).transpose().solve(rhs.transpose()).transpose()
    unit = nmod_poly([1], P)
    coords = [unit]+[nmod_poly(list(map(int, line)), P) for line in coeff.tolist()]
    if b < d:
        u = [unit]
        for i in range(1, d+1):
            u.append(sum(j*coords[j]*u[i-j] for j in range(1, min(i, b)+1))*pow(i, -1, P) % f)
    else:
        u = coords
    assert (u[1]+17*u[d]) % f == nmod_poly([0, 1], P)
    u += [unit*0]*b
    logs = [unit*0]
    for i in range(1, r+1):
        logs.append((u[i]-sum(j*logs[j]*u[i-j] for j in range(1, i))*pow(i, -1, P)) % f)
    assert not any(logs[b+1:r]) and logs[r] == unit
    assert (b*logs[b]*u[d]+r) % f == 0
    # Differentiate log U directly. Check both responses at every solution.
    inv = [unit]
    for i in range(1, r):
        inv.append(-sum(u[j]*inv[i-j] for j in range(1, i+1)) % f)
    # A perturbation xU/a_d changes the inherited coefficient by one.
    assert all(sum(u[j]*inv[i-j] for j in range(i+1)) % f == 0 for i in range(1, r))
    # x^2 H' - d x gives the response to forcing H_{b+1}.
    delta = [unit*0]+[(j-1-d)*u[j-1] for j in range(1, d+1)]
    for i in range(b+1, r+1):
        value = sum(delta[j]*inv[i-j] for j in range(1, min(i, d)+1)) % f
        assert value == (b*logs[b] if i == b+1 else unit*0)
    return size


def first_group(r, b):
    # Differentiate the full log at a truncated exponential with P_r=0.
    # Solve for changes in A through P_{r-1} given a unit log row.
    from math import factorial

    a = 7
    coeff = [pow(a, i, P)*pow(factorial(i), -1, P) % P for i in range(r)]
    inv = [1]
    for i in range(1, r):
        inv.append(-sum(coeff[j]*inv[i-j] for j in range(1, i+1)) % P)
    jac = nmod_mat([[inv[i-j] if i >= j else 0 for j in range(1, r)]
                    for i in range(2, r+1)], P)
    change = jac.solve(nmod_mat([[int(i == b)] for i in range(2, r+1)], P))
    force = -pow(a, r, P)*pow(factorial(r), -1, P)
    degree = r-b+1
    assert (r*force*int(change[0, 0])-degree*coeff[degree]) % P == 0


def main():
    for r in (6, 9, 10):
        first_group(r, 2)
        print(r, [pair(r, d) for d in range(2, r-1)], flush=True)
    first_group(6, 3)
    print("ALL PASS")


if __name__ == "__main__":
    main()

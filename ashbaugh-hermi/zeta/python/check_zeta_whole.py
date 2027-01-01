"""For Lotfi Hermi. Exact formal coefficients via log radial Airy coordinate."""
from math import comb

from flint import fmpq as Q
from flint import fmpq_mpoly_ctx
from flint import fmpq_poly as P
from flint import fmpq_series as S

if not __debug__:
    raise RuntimeError("Enable assertions")
ring = fmpq_mpoly_ctx.get(['z', 'y'])
z, y = ring.gens()


def logzeros(N):
    x = P([0, 1])
    U = [x]
    for n in range(1, N+1):
        t = U+[P([])]
        D = [p.derivative() for p in t]
        E = [p.derivative() for p in D]
        H = [p.derivative() for p in E]

        def mul(A, B):
            return [sum((A[k]*B[j-k] for k in range(j+1)), P([])) for j in range(n+1)]
        # V = (exp(2 e U)-1)/e
        V = []
        for j in range(n+1):
            V.append(2*t[j]+sum((2*(k+1)*t[k]*V[j-1-k] for k in range(j)), P([]))/(j+1))
        D2 = mul(D, D)
        rhs = (2*x*D2[n]-mul(mul(D2, D2), V)[n]-mul(D, H)[n]/2+3*mul(E, E)[n]/4)
        sol = P([])
        for k in range(n+1, -1, -1):
            sol[k] = (rhs[k]-Q((k+3)*(k+2)*(k+1), 2)*sol[k+3])/(2+4*k)
        assert 2*sol+4*x*sol.derivative()+sol.derivative().derivative().derivative()/2 == rhs
        U.append(sol)
    return U


def bern(n, a):
    return sum(comb(n, j)*Q.bernoulli(j)*a**(n-j) for j in range(n+1))


def rows(N, a, U):
    L = [z*0 for _ in range(N+1)]
    for m, poly in enumerate(U, 1):
        for j, c in enumerate(poly):
            if not c:
                continue
            assert (m-j) % 3 == 0 and m >= j
            term = c*y**j*(24*z)**((m-j)//3)
            L[m-1] -= term
            if m <= N:
                L[m] -= 2*a*term
    for r in range(1, N+2):
        b = 2*r+1
        for k in range(max(0, 3*r-N), b+1):
            L[3*r-k] -= (24*z)**r*comb(b, k)*bern(b-k, Q(-1))/(b*2**k*r)
    assert L[0] == -y-z
    W = [1+0*z]
    for n in range(1, N+1):
        L[n] += Q((-1)**(n+1)*2**n, n*(n+1))*(bern(n+1, a)-bern(n+1, Q(-1, 2)))
        W.append(sum((k*L[k]*W[n-k] for k in range(1, n+1)), 0*z)/n)
        terms = W[-1].to_dict()
        for j in range(2*n, 0, -1):
            for i in range(2*n-j+1):
                c = terms.pop((i, j), 0)
                if c:
                    terms[i, j-1] = terms.get((i, j-1), 0)+(3*(a+i)+j+Q(1, 2))*c
                    terms[i+1, j-1] = terms.get((i+1, j-1), 0)-3*c
        assert all(not c or (i <= n and j == 0) for (i, j), c in terms.items())
        yield [terms.get((i, 0), Q(0)) for i in range(n+1)]


from math import factorial

from flint import arb as A
from flint import arb_series as Series
from flint import ctx


def moments(N):
    """Integrals for offsets 1/2 and 1, divided by Gamma(a), not Gamma(a+j)."""
    ctx.prec = 576
    ctx.cap = 200
    pi = A.pi()
    z0 = A(16)/3
    nn = 2*N+2
    M = 450
    K = [A(-1)/2, A(1)/8]
    for k in range(2, M+1):
        K.append((3*k-4)*K[-1]/4+sum(K[j]*K[k-j] for j in range(1, k)))
    C = [(-1)**k*K[k]*4*pi.sqrt()*A(12)**(A(k)/2)/((3*A(k)-1)/2).gamma() for k in range(M+1)]
    # Integral on z<16/3 using Taylor series in sqrt(z).
    gam = [A(0)]+[z0.gamma_lower(A(i)/2) for i in range(1, M+nn+1)]
    out = [A(0)]
    for b in range(1, nn+1):
        err = abs(C[M])*gam[M+b]
        out.append(sum(C[k]*gam[k+b] for k in range(M))+A(0, err.upper()))

    # z=s^6/12 on s>=2
    roots = [-A.airy_ai_zero(i) for i in range(1, 161)]
    assert roots[-1] > 80
    h = A(1)/50
    weights = [2*h**(i+1)/(i+1) for i in range(0, ctx.cap, 2)]
    for panel in range(100):
        mid = 2+(2*panel+1)*h
        s = Series([mid, 1])
        power = s**3/A(12).sqrt()
        airy = Series([0])
        for root in roots:
            airy += (-root*s**2).exp()
        term = 12*pi.sqrt()*s**2*(-power**2).exp()*airy
        for b in range(1, nn+1):
            term = term*power
            out[b] += sum(w*term[2*i] for i, w in enumerate(weights))
    for b in range(1, nn+1):
        # Cauchy radius .1, step .02, plus omitted roots and far tail
        ga = (A(b)/2).gamma()
        err = 4*4000*factorial((b+1)//2)*(A(20)/19)**((b+1)//2)*Q(5, 4)/5**ctx.cap
        err += ga*(1000*A(-240).exp()+2**((b+1)//2)*A(-1944).exp())
        out[b] += A(0, err.upper())
    return {Q(1, 2): [t/pi.sqrt() for t in out[1::2]], Q(1): out[2::2]}


def bottom(N):
    ctx.cap = N+9
    t = S([0, 1])
    s = ((1-(-2*t).exp())/(2*t)).sqrt()
    deriv = (-t).exp()/s
    angle = S([deriv[i]/(2*i+1) for i in range(N+5)])
    H = 3*(t.exp()-(-t).exp()-2*t*s*angle)/(4*t**2)
    assert H[0] == 1

    def w(n):
        return H[n]*factorial(n+2)/2
    return [w(0)]+[w(n)-w(n-1) for n in range(1, N+1)]


if __name__ == "__main__":
    import sys

    from check_zeta_rate import P as reference
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    assert 3 <= N <= 100
    independent = bottom(N)
    U = logzeros(N)
    for a, F in moments(N).items():
        print(a, F[0].str(24))
        for n, row in enumerate(rows(N, a, U), 1):
            if a == Q(1, 2):
                assert row[0] == independent[n]
            terms = [v*t for v, t in zip(row, F)]
            C = sum(terms)
            if n <= 3:
                assert all(v == reference[n][i](a) for i, v in enumerate(row))
            assert abs(C) > 0 and C.rel_accuracy_bits() > 100, (a, n, C)
            if n == 80:
                assert sum(map(abs, terms)) > 10**33*abs(C)
            parity = (-1)**(n//2)*C*A.pi()**n/factorial(n-1)
            print(a, n, C.str(15), float(parity), float(sum(map(abs, terms))/abs(C)),
                  float(abs(terms[-1])/abs(C)), C.rel_accuracy_bits(), flush=True)
    print('PASS')

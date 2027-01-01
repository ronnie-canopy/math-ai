# Exact finite checks for notes/codex-normal-filtration.md. No packages required.
# julia --startup-file=no python/check_normal_filtration.jl
# The direct tests build the matrix Q -> Laplacian(G Q) on monomials.
# They do not infer its nullity from the filtration argument.

const Rat = Rational{BigInt}
C(b, n) =
    if n < 0
        big(0)
    elseif b == 0
        big(n == 0)
    else
        binomial(big(b + n - 1), n)
    end
slit(d, k) = sum((C(d - 1, n) for n in (k-2):-2:0); init=big(0))
function monomials(n, k)
    n == 1 && return [(k,)]
    [(i, tail...) for i in 0:k for tail in monomials(n - 1, k - i)]
end

# A sparse column is keyed by the exponent tuple of the output monomial.
function nullity(G, lap, k; half=false)
    n = length(first(G)[2])
    m = sum(first(G)[2])
    @assert all(sum(a) == m && length(a) == n for (_, a) in G)
    basis = Dict{Tuple,Dict{Tuple,Rat}}()
    cols = 0
    for a in monomials(n, k - m)
        half && a[1] < a[2] && continue  # nonnegative weight of the quotient
        cols += 1
        v = Dict{Tuple,Rat}()
        for (g, b) in G
            e = a .+ b
            for (i, j, c) in lap
                w = c * g * e[i] * (e[j] - (i == j))
                iszero(w) && continue
                t = ntuple(r -> e[r] - (r == i) - (r == j), n)
                v[t] = get(v, t, 0) + w
                iszero(v[t]) && delete!(v, t)
            end
        end
        while !isempty(v)
            t = maximum(keys(v))
            factor = v[t]
            if !haskey(basis, t)
                basis[t] = Dict(b => x / factor for (b, x) in v)
                break
            end
            for (b, x) in basis[t]
                v[b] = get(v, b, 0) - factor * x
                iszero(v[b]) && delete!(v, b)
            end
        end
    end
    cols - length(basis)
end

# Gegenbauer profile of degree k-a, leading coefficient 1.
# Evaluate even and odd parts at z^2=t after factoring out z for odd degree.
function profile(d, k, a, t)
    m = k - a
    h = big(1)//big(1)
    value = h
    for n in (m-2):-2:0
        h = -h * (n + 2) * (n + 1) / ((m - n) * (m + n + d + 2a - 1))
        value = value * t + h
    end
    value
end

# Polynomial arithmetic in ascending powers, independent of the spacing lemma.
function remainder(A, B)
    R = copy(A)
    while length(R) >= length(B)
        c = last(R) / last(B)
        for i in eachindex(B)
            R[end-length(B)+i] -= c * B[i]
        end
        while !isempty(R) && iszero(last(R))
            pop!(R)
        end
    end
    R
end

function profiles(d, k)
    P = zeros(Rat, k + 1)
    P[end] = 1
    for j in (k-2):-2:0
        P[j+1] = -(j + 1) * (j + 2) * P[j+3] / ((k - j) * (k + j + d - 1))
    end
    v = [P]
    for j in 1:k
        push!(v, collect(1:(k-j+1)) .* v[end][2:end])
    end
    v
end

function spacing()
    rows = 0
    for d in 2:10, k in 2:16
        v = profiles(d, k)
        for a in 0:(k-1), b in (a+1):k
            A, B = v[a+1], v[b+1]
            while !isempty(B)
                A, B = B, remainder(A, B)
            end
            @assert length(A) - 1 <= b - a - 1
            rows += 1
        end
    end
    println("PASS $rows exact polynomial gcd comparisons.")
end

function direct()
    tests = 0
    for d in 2:5, k in 3:(d<=3 ? 11 : 8)
        n = d + 1
        e(ids...) = ntuple(j -> count(==(j), ids), n)
        real_lap = [(i, i, 1) for i in 1:n]
        mixed = [(1, 2, 2); [(i, i, 1) for i in 3:n]]
        M = slit(d, k)
        @assert nullity([(1, e(1, 2))], real_lap, k) == M
        # Leading terms s^p0 z and s^p0 x^l with a second null pair x,y.
        for p0 in 1:min(3, k-1)
            term = [(1, p0 .* e(1) .+ e(3))]
            @assert nullity(term, mixed, k; half=true) == slit(d, k - p0 + 1)
            tests += 1
            d == 2 && continue
            two = [(1, 2, 2), (3, 4, 2), [(i, i, 1) for i in 5:n]...]
            for l in 1:min(3, k-p0)
                term = [(1, p0 .* e(1) .+ l .* e(3))]
                @assert nullity(term, two, k; half=true) == slit(d, k - p0 - l + 2)
                tests += 1
            end
        end
        # s(z^2-c^2 q), with a nonzero profile root at order k-2.
        h = d + 2 * (k - 2) + 1
        G = [(h, e(1, 3, 3)), (-2, e(1, 1, 2)), [(-1, e(1, i, i)) for i in 3:n]...]
        orders = [a for a in 0:k if iszero(profile(d, k, a, 1//h))]
        @assert maximum(orders) == k - 2
        predicted = sum(C(d - 1, a - 1) for a in orders)
        @assert nullity(G, mixed, k; half=true) == predicted <= M
        # Real zonal cubic. Here the quotient has both signs of weight.
        h = d + 2 * (k - 3) + 3
        G = [(h, e(3, 3, 3)), [(-3, e(3, i, i)) for i in 1:n]...]
        orders = [a for a in 0:k if isodd(k - a) && iszero(profile(d, k, a, 3//h))]
        @assert maximum(orders) == k - 3
        predicted = sum(C(d - 1, a) + C(d - 1, a - 1) for a in orders)
        @assert nullity(G, real_lap, k) == predicted <= M
        tests += 3
        if k >= 4
            # Even degree and no equatorial factor. The quartic is the
            # homogenized monic profile at order k-4.
            s = d + 2 * (k - 4)
            h = (s + 5) * (s + 3)
            G = [(h, e(3, 3, 3, 3))]
            append!(G, [(-6 * (s + 3), e(3, 3, i, i)) for i in 1:n])
            append!(G, [(3, e(i, i, j, j)) for i in 1:n for j in 1:n])
            B = Rat[3, 0, -6*(s+3), 0, h]
            orders = [a - 1 for (a, P) in enumerate(profiles(d, k)) if isempty(remainder(P, B))]
            @assert maximum(orders) == k - 4
            predicted = sum(C(d - 1, a) + C(d - 1, a - 1) for a in orders)
            @assert nullity(G, real_lap, k) == predicted <= M
            tests += 1
        end
        if d >= 3
            # The split cubic in Claude's Section 8, with unequal coefficients.
            G = [[(2, e(3, i, i)) for i in 1:2]; [(3, e(1, i, i)) for i in 3:n]]
            @assert nullity(G, real_lap, k) <= M
            tests += 1
        end
    end
    # Negative control. The unqualified statement for all real quadratics fails.
    bad = [(6, (2, 0, 0, 0)), [(-1, ntuple(j -> 2 * (i == j), 4)) for i in 1:4]...]
    @assert nullity(bad, [(i, i, 1) for i in 1:4], 3) == 3 > slit(3, 3) == 2
    println("PASS $tests exact Laplacian matrices, plus the quadratic negative control.")
end

function counts()
    rows = 0
    for d in 2:48
        # Count the weight-p transverse coefficients by prefix sums.
        T = cumsum([C(d - 2, j) for j in 0:192])
        @assert T == [C(d - 1, j) for j in 0:192]
        for k in 2:192
            M = slit(d, k)
            @assert sum(T[(k-1):-2:1]) == M
            @assert sum(T[(k-2):-3:1]) <= M
            @assert sum((T[a+1] + (a > 0 ? T[a] : 0) for a in (k-3):-4:0); init=big(0)) <= M
            rows += 1
        end
    end
    @assert binomial(46, 3) + slit(3, 45) + 1 == 15687
    println("PASS $rows dimension and degree pairs, including the zero-variable convention.")
end
# S^2 at j=M_k. Compute the residual of L-20 on (1-z^2) times
# the supplied polynomial, in ascending powers of z.
function residual(P)
    f = [P; 0; 0] - [0; 0; P]
    out = [4 .* P; 0; 0]
    for n in 0:(length(f)-1)
        out[n+1] += (n * (n + 1) - 20) * f[n+1]
        if n >= 2
            out[n-1] -= n * (n - 1) * f[n+1]
        end
    end
    out
end

function endpoint()
    c2 = big(3)//7
    cap = Rat[-1, 0, 7]
    band = Rat[0, 1, 0, -4//3, 0, -2//3, 0, -2]
    @assert all(iszero, residual(cap)) && -1 + 7c2 > 0
    @assert residual(band) == [0, 0, 0, 0, 0, 60, 0, -200, 0, 140]
    @assert all(<(0), band[4:2:end])
    @assert evalpoly(c2, band[2:2:end]) == 51//343
    for k in 4:4:128
        T = big(2k - 1)
        v = profiles(2, k)
        P = v[k-2]
        @assert P ./ last(P) == [0, -3//T, 0, 1]
        k == 4 && continue
        Q = v[k-6]
        ratio = evalpoly(3//T, Q[2:2:end]) / last(Q)
        @assert ratio == 48 * (T - 9) * (T + 3)//(T^3 * (T - 2) * (T - 4)) > 0
    end
    for k in 2:128
        M = slit(2, k)
        if isodd(k)
            # Odd monomials in three coordinates, less q times those
            # two degrees lower, telescope through degree k.
            octant = sum(k - a - b >= 1 && isodd(k - a - b) for a in 1:2:k for b in 1:2:(k-a))
            @assert 4octant == binomial(k, 2) + M
        else
            @assert k ÷ 3 < M
            for m in 3:k
                @assert sum(C(1, k - m - 2i) for i in 0:k) < M
                bound = sum(C(1, a) + C(1, a - 1) for a in (k-m):(-(m+1)):0)
                @assert bound <= M
                @assert (bound == M) == (m == 3 && k % 4 == 0)
            end
        end
    end
    println("PASS S^2 endpoint through degree 128, cap and band residuals and angular profiles.")
end

# Expanded homogeneous perturbation, multiplied by 100 times the normalization.
# The quotient in nullity() ranges over ALL forms in d+1 variables.
function perturbed(d, k)
    a = d == 2 ? Int(iseven(k)) : k - 3
    b = k - a
    v = profiles(d, k)[a+1]
    @assert isodd(b) && b >= 3 && !iszero(v[2])
    G = Tuple{Rat,Tuple}[]
    for j in 0:(b÷2)
        coeff = 100 * v[b-2j+1] / last(v)
        for r in monomials(d + 1, j)
            multi = factorial(big(j)) ÷ prod(factorial.(r))
            push!(G, (coeff * multi, ntuple(i -> 2r[i] + (i == 1 ? b - 2j : 0), d + 1)))
        end
        push!(G, ((-1)^j * binomial(big(b), 2j), ntuple(i -> if i == 1
            2j
        elseif i == 2
            b - 2j
        else
            0
        end, d + 1)))
    end
    want = C(d - 1, a) - C(d - 1, a - 2)
    got = nullity(G, [(i, i, 1) for i in 1:(d+1)], k)
    @assert got == want > 0
end

function latitude()
    tests = 0
    rows = 0
    for d in 2:48
        # h[a+1] computed by subtracting traces in the full polynomial space.
        h = [C(d, a) - C(d, a - 2) for a in 0:192]
        for k in 2:192
            uncut = [(k - a + 1) ÷ 2 for a in 0:k]
            @assert sum(uncut .* h[1:(k+1)]) == binomial(big(d + k - 1), d)
            bound = iseven(k) ? uncut[1] * h[1] : big(0)
            for a in (k-1):-2:0
                n = uncut[a+1]
                @assert n == uncut[a+2] + 1
                # Cost when no mode is kept at the threshold vs. a double mode.
                lost = (n - 1) * (h[a+1] + h[a+2])
                kept = n * h[a+1] + (n - 2) * h[a+2]
                bound += n == 1 ? lost : max(kept, lost)
            end
            @assert bound == binomial(big(d + k - 2), d)
            if k >= 3
                B = max(big(1), C(d - 1, k - 3) - C(d - 1, k - 5))
                @assert sum((h[a+1] for a in (k-4):-4:0); init=big(0)) <= slit(d, k - 1)
                @assert B <= slit(d, k - 1)
                @assert (B == slit(d, k - 1)) == (k <= 4)
            end
            rows += 1
        end
    end
    for d in 2:7, k in 3:(d==2 ? 15 : 11-d)
        perturbed(d, k)
        tests += 1
    end
    println("PASS $rows angular counts and $tests exact perturbed divisor matrices.")
end

spacing()
direct()
counts()
endpoint()
latitude()

# Compare the separated piece count to the exact space odd on the three
# boundary mirrors. Include all odd powers of the out-of-plane coordinate.
function lunes()
    rows = 0
    for d in 2:10, k in 2:36
        odd = [sum((C(d - 2, i - z) for z in 1:2:i); init=big(0)) for i in 0:k]
        full = cumsum([C(d - 1, i) for i in 0:k])
        half = cumsum(odd)
        best = big(0)
        for p in 2:(k+1)
            wide = sum((full[k+1-cld(n*p, p-1)] for n in 1:fld(k*(p-1), p)); init=big(0))
            small = sum((half[k+1-n] for n in p:p:k); init=big(0))
            mirrors = sum((odd[k+1-n] for n in p:p:k); init=big(0))
            @assert wide + 2 * small == binomial(big(d + k - 2), d) + mirrors
            @assert 0 <= mirrors <= slit(d, k - 1)
            if p == 2 || (d == 2 && iseven(k) && p == 3)
                best = mirrors
            end
            @assert mirrors <= best
            rows += 1
        end
        if d == 2
            @assert best == (isodd(k) ? k ÷ 2 : (k + 2) ÷ 6)
        elseif (d, k) == (3, 5)
            @assert best == 3
        end
    end
    println("PASS $rows lune counts and mirror dimensions.")
end

lunes()

# Quintic threshold. Count the cap and half-band, enumerate all possible
# high-dimensional patterns at a maximum, and check the cubic ranks directly.
function quintics()
    exceptional = Set{Tuple{Int,Int}}()
    for d in 3:128
        D = binomial(d, 2)
        T = d + 7
        p = profiles(d, 5)
        @assert p[1] == [0, 15//(T * (T - 2)), 0, -10//T, 0, 1]
        @assert p[4] == [-60//T, 0, 60]
        @assert [sign((T - 2) * (u^2 - 10u) + 15 * T) for u in (1, 5, T)] == [1, -1, 1]
        h = [C(d, a) - C(d, a - 2) for a in 0:3]
        o = [sum((C(d - 1, a - i) - C(d - 1, a - i - 2) for i in 1:2:a); init=big(0)) for a in 0:3]
        @assert sum(h .* [2, 1, 1, 1]) + sum(o) == binomial(big(d + 3), d) + D
        @assert slit(d, 4) == D + 1
        for h0 in 0:d
            bound0 = 1 + h0 + max(0, binomial(h0 + 1, 2) - 1)
            if 9 * (d - h0) >= 3 * d + 18
                @assert bound0 <= D
            end
            if 0 < h0 < d - 1
                @assert binomial(h0 + 1, 2) + (d - h0 + 1)^2 ÷ 4 <= D
            end
        end
        for r in 0:d, s in 0:(d-r)
            1 + r + r * s + (d - r - s)^2 ÷ 4 > D || continue
            @assert r + s == d
            push!(exceptional, (r, s))
            lam = (6 + 3 * (s - r))//(d + 4 - s + r)
            F = 3 + lam
            @assert F > 1 && all(t -> (t - lam) / (2 * t) > 0, (-F, F))
        end
        d > 12 && continue
        lap = [(i, i, 1) for i in 1:(d+1)]
        # z(Tw^2-q), with z the first and w the second variable.
        G = [(Rat((j == 2 ? T : 0) - 1), ntuple(i -> Int(i == 1) + 2 * (i == j), d + 1)) for j in 1:(d+1)]
        @assert nullity(G, lap, 5) == D
        Z = [(Rat((j == 1 ? T : 0) - 3), e) for (j, (_, e)) in enumerate(G)]
        @assert nullity(Z, lap, 5) == C(d, 2) - 1 > D
    end
    @assert exceptional == Set([(1, 2), (2, 1), (3, 0), (2, 2), (3, 1)])
    println("PASS quintic angular counts and exceptional cases through d=128, cap and zonal ranks through d=12.")
end

quintics()

# Test all four coefficients before imposing the harmonicity equations.
# The five-point stencil is exact on polynomials through degree five.
function quintic_expansion()
    inner(x, y) = sum(x .* y)
    function lap(f, x)
        A = 0
        for j in eachindex(x)
            e = Int.(eachindex(x) .== j)
            A += -f(x + 2 * e) + 16 * f(x + e) - 30 * f(x) + 16 * f(x - e) - f(x - 2 * e)
        end
        A//12
    end
    tests = 0
    for d in 3:7, seed in 1:10
        seq(j) = mod(seed * j^2 + 3 * j + seed^2, 13) - 6
        a = [seq(j) for j in 1:d]
        b = [seq(j + 5) for j in 1:d]
        B = [seq(i + j + 7) for i in 1:d, j in 1:d]
        alpha = seq(13)
        y = [seq(j + 9) for j in 1:d]
        terms = [(seq(2i + 3j + 5k), i, j, k) for i in 1:d for j in i:d for k in j:d]
        C0(v) = sum(c * v[i] * v[j] * v[k] for (c, i, j, k) in terms)
        A0(v) = inner(a, v .^ 2)
        function product(X)
            z = X[1]
            v = X[2:end]
            (z^3 + z * A0(v) + C0(v)) * (alpha * z^2 + 2 * z * inner(b, v) + inner(v, B * v))
        end
        L = lap(C0, y) / 4
        grad = zeros(Int, d)
        for (c, i, j, k) in terms
            grad[i] += c * y[j] * y[k]
            grad[j] += c * y[i] * y[k]
            grad[k] += c * y[i] * y[j]
        end
        lam = (3 + sum(a))//2
        F = 3 + lam
        t = 2 * a .+ lam
        tau = (alpha + sum(B[i, i] for i in 1:d))//2
        c3 = F * alpha + tau
        c2 = inner((F .+ t) .* b, y) + alpha * L
        c1 = inner(B * y, t .* y) + (alpha + tau) * A0(y) + inner(b, grad) + 2 * inner(b, y) * L
        c0 = inner(B * y, grad + L * y) + tau * C0(y) + inner(b, y) * A0(y)
        for z in -1:2
            @assert lap(product, [z; y]) == 4 * (((c3 * z + c2) * z + c1) * z + c0)
            tests += 1
        end
    end
    println("PASS $tests direct quintic Laplacian evaluations.")
end

quintic_expansion()

# Group the y coordinates by the numbers 3/2-a_i. Group 1 has value zero
# and may be empty. The distinguished z coordinate contributes separately.
harmdim(n, k) =
    if k == 0
        1
    elseif n == 0
        0
    else
        binomial(n + k - 1, k) - (k < 2 ? 0 : binomial(n + k - 3, k - 2))
    end
function tripleweight(p, t)
    degrees = zeros(Int, length(p))
    for j in t
        degrees[j] += 1
    end
    prod(harmdim(p[j], degrees[j]) for j in eachindex(p))
end

# All triples are sorted lexicographically. Keep only triples incomparable
# to the first chosen one, or discard the first one.
function antichain(a)
    isempty(a) && return 0
    t, w = first(a)
    b = [(u, v) for (u, v) in a if u[2] < t[2] || u[3] < t[3]]
    max(w + antichain(b), antichain(a[2:end]))
end

function sextic_table()
    rows = Int[]
    for d in 5:14
        K = binomial(d + 1, 3)
        top = 0
        for mask in 0:((1<<d)-1)
            # Place optional cuts before each of d coordinates.
            p = [0]
            for i in 0:(d-1)
                if isodd(mask >> i)
                    push!(p, 0)
                end
                p[end] += 1
            end
            max(p[1] + 1, maximum(p)) <= d - 5 && continue
            M = length(p)
            a = Tuple{NTuple{3,Int},Int}[]
            for i in 1:M, j in i:M, k in j:M
                i == k && p[i] >= d - 1 && continue
                i == k == 1 && 9 * (d - p[1]) < 24 + 3 * d && continue
                w = tripleweight(p, (i, j, k)) + (i == 1 ? tripleweight(p, (j, k)) : 0)
                w > 0 && push!(a, ((i, j, k), w))
            end
            val = antichain(a)
            top = max(top, val)
            if val + d + 1 > K
                @assert d == 5 && p in ([1, 4], [2, 3], [3, 2])
                t = p[1] == 3 ? (1, 1, 2) : (1, 2, 2)
                @assert (t, val) in a
                @assert antichain(filter(pair -> pair[1] != t, a)) + d + 1 <= K
            end
        end
        push!(rows, top)
    end
    @assert rows == [18, 28, 42, 62, 91, 128, 174, 230, 297, 376]
    println("PASS sextic antichains d=5:14 ", rows)
end

sextic_table()

function cap_counts()
    # Sturm chain of successive derivatives, valid since all roots are
    # simple and real. Count zeros to the right by signs at ±sqrt(r).
    checks = 0
    variations(a) = sum((a[i] != a[i+1] for i in 1:(length(a)-1)); init=0)
    for d in 2:10, k in 3:22
        v = profiles(d, k)
        T = 2 * k + d - 3
        for r in unique([1//T, 3//T, 1//6, 1//2, 4//5])
            r < 1 || continue
            signs = Int[]
            for a in 0:k
                P = v[a+1]
                parity = (k - a) % 2
                push!(signs, sign(sum(P[2j+parity+1] * Rat(r)^j for j in 0:((k-a)÷2))))
            end
            modes = big(0)
            tied = big(0)
            for b in 1:k
                pos = filter(!iszero, signs[(b+1):end])
                neg = filter(!iszero, [(-1)^(k - a) * signs[a+1] for a in b:k])
                hit = iszero(signs[b+1])
                radial = variations(pos) + variations(neg) + 2 * hit
                @assert radial == k - b + hit
                modes += radial * C(d - 1, b - 1)
                tied += hit * C(d - 1, b - 1)
            end
            @assert modes == binomial(big(d + k - 2), d) + tied
            if r == 1//T
                @assert tied >= C(d - 1, k - 3)
                if k == 6
                    @assert tied == binomial(d + 1, 3)
                end
            end
            checks += 1
        end
    end
    for d in 5:12
        lap = [(i, i, 1) for i in 1:(d+1)]
        K = binomial(d + 1, 3)
        @assert 3 * C(d, 3) + 3 < binomial(d + 4, 4) + K
        G = [(Rat((j == 2 ? d + 9 : 0) - 1), ntuple(i -> Int(i == 1) + 2 * (i == j), d + 1)) for j in 1:(d+1)]
        @assert nullity(G, lap, 6) == K
        mirrors = [(Rat(j == 1 ? 1 : -3), ntuple(i -> Int(i == 1) + 2 * (i == j), d + 1)) for j in 1:2]
        @assert nullity(mirrors, lap, 6) == K + 1
    end
    println("PASS $checks pairs of radial counts and sextic cap and mirror ranks through d=12.")
end

cap_counts()

# All high-weight incomparable subsets in dimension four. The appended
# zero represents z, and the groups here have zero-based indices as in print.
function four_rows()
    rows = Set()
    # group sizes, sorted triple labels, total weight, b, J (nothing = blocked)
    expected = Set([
        ("121", "012,111", 6, 9//5, 272//207),
        ("022", "012,111", 6, 3//2, 3//2),
        ("022", "022,112", 6, 9//7, nothing),
        ("22", "011", 6, 3, nothing),
        ("31", "001", 8, 6, 29//20),
        ("22", "001", 8, 9//2, 3//2),
        ("13", "011", 10, 18//7, nothing),
        ("04", "011", 9, 9//4, nothing),
    ])
    for mask in 0:15
        p = [0]
        for i in 0:3
            isodd(mask >> i) && push!(p, 0)
            p[end] += 1
        end
        a = Tuple{NTuple{3,Int},Int}[]
        for i in 1:length(p), j in i:length(p), k in j:length(p)
            i == k && (p[i] >= 3 || i == 1) && continue
            w = tripleweight(p, (i, j, k)) + (i == 1 ? tripleweight(p, (j, k)) : 0)
            w > 0 && push!(a, ((i, j, k), w))
        end
        function visit(used, remaining, total)
            if total > 5
                @assert length(p) in (2, 3)
                if length(p) == 3
                    @assert length(used) == 2
                    @assert count(==(3), used[1]) != count(==(3), used[2])
                    @assert sum(used[1]) == sum(used[2])
                end
                freqs = [i - 1 for i in eachindex(p) for _ in 1:p[i]]
                b = 36//(4 * (sum(first(used)) - 3) + 2 * sum(freqs))
                A = 3//2 .- b .* freqs
                L = 12 + 2 * sum(A) .+ 8 .* A
                p0 = 30 + 2 * sum(A)
                @assert p0 > 12
                @assert all(!iszero(A[i]) || !iszero(L[i]) for i in 1:4)
                J = any(iszero, L) ? nothing : 1 + (p0 - 12) / p0 * sum(2 .* A ./ L)
                push!(rows, (join(p), join((join(t .- 1) for t in used), ","), total, b, J))
            end
            for (t, w) in remaining
                rest = filter(pair -> !all(pair[1] .<= t) && !all(t .<= pair[1]) && pair[1] > t, remaining)
                visit([used; t], rest, total + w)
            end
        end
        visit(NTuple{3,Int}[], a, 0)
    end
    @assert rows == expected
    println("PASS all eight dimension-four cases and exact projection obstructions.")
end

# Direct test on every basis element of C, B and trace-free D in R^4.
function transpose_four()
    n = 4
    function lap(F)
        L = Dict{NTuple{4,Int},Int}()
        for (a, c) in F, i in 1:n
            a[i] < 2 && continue
            e = ntuple(j -> a[j] - 2 * (i == j), n)
            L[e] = get(L, e, 0) + c * a[i] * (a[i] - 1)
        end
        L
    end
    pair(f, g) = sum((c * get(g, a, 0) * prod(factorial.(a)) for (a, c) in f); init=0)
    shift(A, C) = Dict((a .+ C) => c for (a, c) in A)
    tests = 0
    for C in monomials(n, 3), b in monomials(n, 1), e in monomials(n, 2)
        e[1] == 2 && continue
        B = Dict(b => 1)
        D = Dict(e => 1)
        maximum(e) == 2 && (D[(2, 0, 0, 0)] = -1)
        @assert pair(lap(lap(shift(D, C))), B) == 4 * pair(lap(shift(B, C)), D)
        tests += 1
    end
    println("PASS $tests exact transpose identities for degree six.")
end

four_rows()
transpose_four()

# Recover coefficients of Delta(GQ) directly with a seven-point stencil
# exact through degree six. No harmonicity or zero alpha is imposed.
function projection_check()
    function lap(f, x)
        y = -490 * length(x) * f(x)
        for i in eachindex(x)
            e = Int.(eachindex(x) .== i)
            for (j, w) in enumerate((270, -27, 2))
                y += w * (f(x + j * e) + f(x - j * e))
            end
        end
        y//180
    end
    count = 0
    for d in 3:6, seed in 1:10
        value(i) = mod(seed * i^2 + 5 * i + seed, 17) - 8
        a = [value(i + 2) for i in 1:d]
        b = [value(i + 3) for i in 1:d]
        alpha = seed
        A(y) = sum(a .* y .^ 2)
        B(y) = sum(b .* y)
        C0(y) = sum(value(i + 3 * j + 2 * k) * y[i] * y[j] * y[k] for i in 1:d for j in i:d for k in j:d)
        D(y) = sum(value(i + 4 * j) * y[i] * y[j] for i in 1:d for j in i:d)
        E(y) = sum(value(i) * y[i]^3 for i in 1:d)
        function prod6(X)
            z = X[1]
            y = X[2:end]
            (z^3 + z * A(y) + C0(y)) * (alpha * z^3 + z^2 * B(y) + z * D(y) + E(y))
        end
        p = 30 + 2 * sum(a)
        for y in ([value(i + j) for i in 1:d] for j in 1:3)
            f(z) = lap(prod6, [z; y])
            r = f(1) + f(-1) - 2 * f(0)
            t = f(2) + f(-2) - 2 * f(0)
            z4 = (t - 4 * r) / 24
            z2 = r / 2 - z4
            @assert z4 == lap(D, y) + p * alpha
            lhs = sum(
                (12 + 2 * sum(a) + 4 * a[i] + 4 * a[j]) * value(i + 4 * j) * y[i] * y[j] for i in 1:d for j in i:d
            )
            @assert z2 - A(y) * z4 == lhs - (p - 12) * alpha * A(y) + lap(v -> C0(v) * B(v), y)
            count += 1
        end
    end
    println("PASS $count degree-six coefficient comparisons with nonzero alpha.")
end

function fixed_degree()
    samples = 0
    for n in 3:130, d in (3n, 3n + 1, 4n, 6n, 16n^2)
        N = d + 1
        K = C(d - 1, n)
        @assert (K - C(N, n - 2)) * (d + n) == (d - n) * C(N, n)
        @assert C(d - 2, n) + 2 * C(N, n - 2) < K
        @assert sum(C(N - 2j, n - 1) for j in 0:3) > 2 * C(N, n - 1)
        @assert K >= 2 * C(N, n - 1)
        # Section 10, r=3. Pascal's identity leaves a nonzero remainder.
        lost = C(d - 2, n) + C(d - 2, n - 1)
        @assert K - lost == C(d - 1, n - 2)
        @assert 12 * lost > 11 * K && 11 * K >= 24 * C(N, n - 1)
        @assert 6 * C(N - 3, n - 1) < C(N, n)
        h(m, t) = C(m, t) - C(m, t - 2)
        @assert h(N - 3, n) + 2 * h(N - 3, n - 2) + C(N, n - 2) < K
        for t in (n, n - 2)
            @assert sum((j + 1) * h(d - 1, t - j) for j in 0:t) == h(N, t) < 2 * h(d - 1, t)
        end
        samples += 1
    end
    # The exact profile recurrence checks the rescaling and the cap orders.
    cases = 0
    for k in 6:28, d in (3 * (k - 3), 16 * (k - 3)^2)
        T = 2 * k + d - 3
        v = profiles(d, k)
        for s in 1:(k-1)
            scaled = sum(v[k-s+1][s-2*j+1] * big(T)^j for j in 0:(s÷2))
            norm = v[k-s+1][end]
            tot = zero(Rat)
            herm = big(0)
            factor = one(Rat)
            for j in 0:(s÷2)
                c = (-1)^j * factorial(big(s)) ÷ (big(2)^j * factorial(big(j)) * factorial(big(s - 2 * j)))
                herm += c
                tot += factor * c
                factor *= big(T)//(T - 2 * j)
            end
            @assert tot * norm == scaled
            @assert iszero(herm) == (s == 2)
            @assert iszero(tot) == (s == 2)
            cases += 1
        end
    end
    println("PASS $samples linear dimension counts and $cases scaled angular profiles.")
end

projection_check()
fixed_degree()

# Section 4. Start from the two counts in dimension three. Each increase
# of dimension takes partial sums. Compare with the direct formulas too.
function lune_transition()
    lastn = 1700
    delta = [binomial(big(n ÷ 2 + 2), 2) - (n + 1) for n in 0:lastn]
    crossing = Dict(4 => 9, 5 => 11, 6 => 12, 8 => 15, 10 => 19, 20 => 35, 50 => 83, 100 => 164, 800 => 1297)
    for d in 4:1000
        for i in 2:length(delta)
            delta[i] += delta[i-1]
        end
        j = findfirst(>(0), delta)
        @assert !isnothing(j) && all(>(0), @view delta[j:end])
        @assert delta[j-2] < 0
        if d >= 20
            # Empirical check of the second term for the interpolated ratio.
            a = -delta[j-1]//C(d - 1, j - 2)
            b = delta[j]//C(d - 1, j - 1)
            root = j + 1 + a / (a + b)
            t = root - 1 - d//2
            @assert (t - 5//d)^2 < 5 * ((5d + 4)//10)^2 < (t + 5//d)^2
        end
        if haskey(crossing, d)
            @assert j + 2 == crossing[d]
            for n in (j - 2, j - 1)
                L = sum((i + 1) * C(d - 2, n - 2i) for i in 0:(n÷2))
                @assert L - C(d - 1, n) == delta[n+1]
            end
        end
    end
    println("PASS cap and lune crossings through dimension 1000, degrees 3 to 1703.")
end
lune_transition()

# S^3, degree six. Recompute the two trace maps on monomials. After
# multiplication by the common denominator the degrees are bounded by 12.
function three_sphere_traces()
    poly = Dict{NTuple{3,Int},Rat}
    function add!(F, e, w)
        F[e] = get(F, e, 0) + w
    end
    function lap(F)
        H = poly()
        for (e, w) in F, i in 1:3
            e[i] < 2 && continue
            add!(H, ntuple(j -> e[j] - 2 * (i == j), 3), w * e[i] * (e[i] - 1))
        end
        H
    end
    function mul(F, G)
        H = poly()
        for (e, w) in F, (f, t) in G
            add!(H, e .+ f, w * t)
        end
        H
    end
    x = (1, 0, 0)
    y = (0, 1, 0)
    v = (0, 0, 1)
    for m in 2:20
        a = Rat(m)
        b = -2 - 4a / 3
        S = 2a + b
        p = 30 + 2S
        L = 12 + 2S + 8a
        A = poly(2 .* x => a, 2 .* y => a, 2 .* v => b)
        D = poly(2 .* x => a * (p - 12) / L, 2 .* y => a * (p - 12) / L, 2 .* v => -b * (p - 12) / L)
        function trace(F, alpha)
            d = alpha ? D : poly(x .+ v => 1)
            E = lap(mul(F, d))
            if alpha
                for (e, w) in mul(A, lap(F))
                    add!(E, e, -w)
                end
                for (e, w) in F
                    add!(E, e, 6w)
                end
            end
            for e in keys(E)
                E[e] /= -(6 + 2S + 4 * ((3 - e[3]) * a + e[3] * b))
            end
            T = lap(E)
            if alpha
                for (e, w) in lap(F)
                    add!(T, e, w)
                end
            end
            T
        end
        U(F, e) = get(trace(F, false), e, 0)
        V(F, e) = get(trace(F, true), e, 0)
        radial(e) = poly(2 .* x .+ e => 1, 2 .* y .+ e => 1)
        square(e) = poly(2 .* v .+ e => 1)
        det(e, f) = U(radial(e), f) * V(square(e), e) - U(square(e), f) * V(radial(e), e)
        den = 11 * (2a - 3) * (2a + 3) * (7a + 6) * (8a + 21) * (20a + 3)
        @assert den * det(x, v) == -192 * (2464a^4 + 37464a^3 + 111348a^2 + 129735a + 28512)
        @assert den * det(v, x) == -288 * (448a^4 - 25536a^3 - 53136a^2 - 51462a - 32967)
        @assert U(poly((2, 0, 1) => 1, (0, 2, 1) => -1), x) == 72 * (2a - 3) / ((8a + 21) * (20a + 3))
        for F in (poly((3, 0, 0) => 1, (1, 2, 0) => -3), poly((0, 3, 0) => 1, (2, 1, 0) => -3))
            @assert all(iszero, values(trace(F, true))) && all(iszero, values(trace(F, false)))
        end
    end
    for a in -4:4, c in -4:4
        b = -2 - c//3 - a
        L = 4 * (a - b)
        M = 8 + 28c//3
        Q = L - M
        R = 6M
        P = -Q - R / 3
        d = 4a - 6
        e = 4 * (2b - a) - 6
        f = 4 * (2c - a) - 6
        @assert 3 * (3P * e * f + 3Q * d * f + R * d * e) == -256 * (a - c) * (3a + 4c + 6) * (6a + 2c + 21)
    end
    lap4 = [(i, i, 1) for i in 1:4]
    @assert nullity([(1, (1, 1, 1, 0))], lap4, 6) == 3
    @assert nullity([(11, (2, 1, 0, 0)), (-1, (0, 3, 0, 0)), (-1, (0, 1, 2, 0)), (-1, (0, 1, 0, 2))], lap4, 6) == 4
    println("PASS S^3 sextics: 19 trace tests, 81 factorizations, mirror and cap dimensions.")
end

three_sphere_traces()

# Cap count in all dimensions. The cleared profile F is built by
# f <- (U-2j+2) f + c_j U^(j-1), starting at f = 1+c_1.
# Test the listed rational factors in Z first, then find a prime
# at which the remaining factor has no root, even at the listed roots.
function exact_cap_roots(s)
    roots = Tuple{Int,Int}[]
    iseven(s) && push!(roots, (s + 1, 1))
    s % 3 == 2 && push!(roots, (-3, 1))
    s % 4 == 2 && push!(roots, (-1, 1))
    s == 8 && push!(roots, (-4, 11))
    for (a, b) in roots
        c = -big(s) * (s - 1) ÷ 2
        f = 1 + c
        power = big(1)
        for j in 2:(s÷2)
            c = -c * (s - 2j + 2) * (s - 2j + 1) ÷ (2j)
            power *= a
            f = f * (a - (2j - 2) * b) + c * power
        end
        @assert f == 0
    end
    roots
end

function cap_prime(s, p, roots)
    residues = [mod(a * invmod(b, p), p) for (a, b) in roots]
    allunique(residues) || return false
    c = [1]
    for j in 1:(s÷2)
        push!(c, mod(-c[end] * (s - 2j + 2) * (s - 2j + 1) * invmod(2j, p), p))
    end
    for u in 0:(p-1)
        f = 1 + c[2]
        d = 0
        power = 1
        for j in 2:(s÷2)
            d = mod(d * (u - 2j + 2) + f + c[j+1] * (j - 1) * power, p)
            power = mod(power * u, p)
            f = mod(f * (u - 2j + 2) + c[j+1] * power, p)
        end
        if u in residues
            (f == 0 && d != 0) || return false
        elseif f == 0
            return false
        end
    end
    true
end

function prime_screen()
    primes = [p for p in 1031:2:1163 if all(i -> p % i != 0, 3:2:isqrt(p))]
    largest = 0
    for s in 3:1024
        roots = exact_cap_roots(s)
        j = findfirst(p -> cap_prime(s, p, roots), primes)
        @assert !isnothing(j)
        largest = max(largest, primes[j])
    end
    println("PASS cap profiles 3:1024, largest certifying prime $largest.")
end
prime_screen()

# Integer tests for the cap profile. The polynomial recurrence clears
# denominators without dividing by anything depending on U.
function cap_profile_checks()
    L = big(1)
    tests = 0
    for q in 1:63
        L = lcm(L, q)
        q < 11 && continue
        p = findfirst(i -> q % i == 0, 2:q) + 1
        e = 1
        while p^e < q
            e += 1
        end
        p^e == q || continue
        @assert (2L)^2 < big(p)^(e * q - (q - 1) ÷ (p - 1) - (p == 2 ? e : 0))
        tests += 1
    end
    println("PASS $tests prime power bounds from 11 to 63.")
    # All U dividing 5040. Evaluate F_J modulo a prime using exact
    # coefficients c_j reduced modulo the same prime.
    function cleared(s, U, p)
        c = 1
        f = 1
        power = 1
        for j in 1:(s÷2)
            c = mod(-c * (s - 2j + 2) * (s - 2j + 1), p)
            c = mod(c * invmod(2j, p), p)
            f = mod((j == 1 ? f : f * (U - 2j + 2)) + c * power, p)
            power = mod(power * U, p)
        end
        f
    end
    cases = 0
    for U in 5:5040
        5040 % U == 0 || continue
        for s in 3:(U-2)
            @assert cleared(s, U, 1000000007) != 0 || cleared(s, U, 998244353) != 0
            cases += 1
        end
    end
    for s in 4:2:64
        @assert cleared(s, s + 1, 1000000007) == 0
    end
    println("PASS $cases small cap profiles, plus the s+1 controls.")
end
cap_profile_checks()

# Second evaluation via the differentiated three-term profile recurrence.
# H_s = U(U-1)...(U+2-s) V_floor(s/2)(U). The small cases are
# rechecked over Z. For the rest, verify the predicted exact valuation.
function cap_recurrence()
    function vp(a, p)
        @assert !iszero(a)
        r = 0
        while iszero(mod(a, p))
            r += 1
            a = div(a, p)
        end
        r
    end
    tests = small = 0
    Ulist = [U for U in 5:5040 if 5040 % U == 0]
    # Include ordinary and high-contact cases, and terms beyond Q.
    for Q in (11, 13, 16, 25, 27, 32, 49, 64, 81, 121, 125, 128, 169, 243, 256, 343, 512)
        append!(Ulist, [Q, 2Q, 6Q, 8Q, 10Q])
    end
    for U in unique(Ulist)
        a, b = big(1), big(0)
        prime = 0
        Q = 1
        x = div(U, gcd(U, 2))
        for p in 2:x
            x == 1 && break
            power = 1
            while x % p == 0
                x ÷= p
                power *= p
            end
            if power > Q
                Q = power
                prime = p
            end
        end
        denval = Q < 11 ? 0 : vp(U, prime)
        for s in 3:(U-2)
            a, b = b, (U + 3 - 2s) * b - (s - 1) * (U - 1) * (U + 3 - s) * a
            @assert !iszero(b)
            if Q < 11
                small += 1
            else
                denval += vp(U + 2 - s, prime)
                expected = denval + vp(s - 2, prime) + vp(U - s - 1, prime) - Int(prime == 2)
                h, remnant = divrem(b, big(prime)^expected)
                @assert iszero(remnant) && !iszero(mod(h, prime))
                tests += 1
            end
        end
    end
    println("PASS integer recurrence: $small small cases and $tests valuation identities.")
end
cap_recurrence()

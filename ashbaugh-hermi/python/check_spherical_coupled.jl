# Second interval verification of the coupled ball comparison on spheres, dimensions 4 to 14 (Theorem 5.2, label
# sphcoupled, of tex/every-index.tex).
#
# Written from the paper. It uses the interval type, splines and barrier test of check_flat_coupled.jl and no
# Python code. Only the rows and weights are read, as data, from check_spherical_coupled.py. Radial functions are
# summed from their own power series at the centre and at the ball boundary. Lengths are scaled by the ball radius
# R, x=r/R, u=|log x|. Each quantity is carried with its derivative in R, so a cell of radii is covered by the
# mean value theorem. Failed cells are bisected.
#   julia --startup-file=no -t 8 python/check_spherical_coupled.jl
#       all dimensions and controls, about five minutes
#   julia --startup-file=no -t 4 python/check_spherical_coupled.jl 9 10
#       selected dimensions
#   julia --startup-file=no -t 8 python/check_spherical_coupled.jl quick
#       one narrow cell from each row and the controls
include("check_flat_coupled.jl")

"the same product as in check_flat_coupled.jl with two multiplications when the signs are known"
function Base.:*(a::G, b::G)
    if a.l >= 0
        b.l >= 0 && return G(dn(a.l * b.l), up(a.h * b.h))
        b.h <= 0 && return G(dn(a.h * b.l), up(a.l * b.h))
        return G(dn(a.h * b.l), up(a.h * b.h))
    elseif a.h <= 0
        b.l >= 0 && return G(dn(a.l * b.h), up(a.h * b.l))
        b.h <= 0 && return G(dn(a.h * b.h), up(a.l * b.l))
        return G(dn(a.l * b.h), up(a.l * b.l))
    end
    b.l >= 0 && return G(dn(a.l * b.h), up(a.h * b.h))
    b.h <= 0 && return G(dn(a.h * b.l), up(a.l * b.l))
    G(dn(min(a.l * b.h, a.h * b.l)), up(max(a.l * b.l, a.h * b.h)))
end

# ---------- a quantity depending on R: m at the middle radius, d its R derivative on the cell,
# c its values on the cell ----------
struct Q{T}
    m::I{T}
    d::I{T}
    c::I{T}
    w::T
end          # w is the half width of the cell
mk(m::I{T}, d::I{T}, c::I{T}, w::T) where {T} = Q{T}(m, d, meet(c, m + d * I{T}(-w, w)), w)
mk(m::I{T}, d::I{T}, w::T) where {T} = Q{T}(m, d, m + d * I{T}(-w, w), w)
zer(::Type{T}) where {T} = I(zero(T))
cst(a::I{T}, w::T) where {T} = Q{T}(a, zer(T), a, w)
Base.:+(a::Q, b::Q) = mk(a.m + b.m, a.d + b.d, a.c + b.c, a.w)
Base.:-(a::Q, b::Q) = mk(a.m - b.m, a.d - b.d, a.c - b.c, a.w)
Base.:-(a::Q) = Q(-a.m, -a.d, -a.c, a.w)
Base.:*(a::Q, b::Q) = mk(a.m * b.m, a.c * b.d + a.d * b.c, a.c * b.c, a.w)
Base.:/(a::Q, b::Q) = (q=a.c / b.c; mk(a.m / b.m, (a.d - q * b.d) / b.c, q, a.w))
sq(a::Q) = mk(sq(a.m), 2 * (a.c * a.d), sq(a.c), a.w)
Base.sqrt(a::Q) = (s=sqrt(a.c); mk(sqrt(a.m), a.d / (2 * s), s, a.w))
for op in (:+, :-)
    @eval Base.$op(a::Q{T}, b::I{T}) where {T} = Q{T}($op(a.m, b), a.d, $op(a.c, b), a.w)
end
Base.:+(b::I{T}, a::Q{T}) where {T} = a + b
Base.:-(b::I{T}, a::Q{T}) where {T} = (-a) + b
Base.:*(a::Q{T}, b::I{T}) where {T} = Q{T}(a.m * b, a.d * b, a.c * b, a.w)
Base.:*(b::I{T}, a::Q{T}) where {T} = a * b
Base.:/(a::Q{T}, b::I{T}) where {T} = Q{T}(a.m / b, a.d / b, a.c / b, a.w)
Base.:/(b::I{T}, a::Q{T}) where {T} = cst(b, a.w) / a
for op in (:+, :-, :*, :/)
    @eval Base.$op(a::Q{T}, b::Union{Int,Float64}) where {T} = $op(a, convert(I{T}, b))
    @eval Base.$op(b::Union{Int,Float64}, a::Q{T}) where {T} = $op(convert(I{T}, b), a)
end
sf(a::Q{BigFloat}) = mk(sf(a.m), sf(a.d), sf(a.c), up(Float64(a.w)))

# ---------- r cot r=1-sum b_j r^(2j), b_j=2 zeta(2j)/pi^(2j), and (r/sin r)^2=1+sum (2j-1) b_j r^(2j) ----------
const NB = 100
const BC = let c = [convert(G, 1)]           # r c'=c-c^2-r^2 for c=r cot r
    for j in 1:NB
        s = convert(G, j == 1 ? 1 : 0)
        for i in 1:(j-1)
            s = s + c[i+1] * c[j-i+1]
        end
        push!(c, -s / (2j + 1))
    end
    [-c[j+1] for j in 1:NB]
end
const BF = sf.(BC)
"for r<=1.7: k=r cot r, sigma=(r/sin r)^2, (1-k)sigma/r^2 and (sigma-k)/r^2. All coefficients are positive, so all but k increase"
function curv(r::F)
    r.h <= 1.7 || error("range")
    v = sq(r)
    n = 36
    p = Z
    q = Z
    for j in n:-1:1
        p = p * v + BF[j]
        q = q * v + BF[j] * (2j - 1)
    end
    # b_j<=3.3/pi^(2j) and v/pi^2<.3, so the omitted terms are below 1e-16
    e = 1e-15
    p = p + F(0.0, e)
    q = q + F(0.0, e)
    sg = 1 + v * q
    1 - v * p, sg, p * sg, p + q
end
"k and sigma at radii Rx, x in the interval X, as functions of R"
function ks(X::F, R::Q{Float64})
    f(l, h) = (a=curv(I(l)); b=curv(I(h)); (F(b[1].l, a[1].h), F(a[2].l, b[2].h), F(a[3].l, b[3].h), F(a[4].l, b[4].h)))
    m = (R.m * X)
    c = (R.c * X)
    A = f(max(m.l, 0.0), m.h)
    B = f(max(c.l, 0.0), c.h)
    g = R.c * sq(X)
    mk(A[1], -(g * B[4]), B[1], R.w), mk(A[2], 2 * (g * B[3]), B[2], R.w)
end

# ---------- the ball of radius R ----------
"coefficients in x^2 of the solution regular at 0 of w''+(N1/x)w'+(A-c(sigma-1)/x^2)w=0, w(0)=1"
function centre(N1::Int, c, A, R2, J)
    o = convert(G, 1)
    sR = Any[]
    p = R2
    for i in 1:J
        push!(sR, p * (BC[i] * (2i - 1)) * c)
        p = p * R2
    end
    TT = typeof(A)
    e = TT[A*0+1]
    for j in 1:J
        s = -(A * e[j])
        for i in 1:j
            s = s + sR[i] * e[j-i+1]
        end
        push!(e, s / (2j * (2j + N1 - 1)))
    end
    e
end
"bound of the majorant with all signs positive on |x|<=X, for radius up to Rh and frequency up to A: v''<=C v, v'(0)=0"
function major(c, A::Float64, Rh::Float64, X)
    r = big(up(Rh * X))
    r < 3.1 || error("majorant range")
    C = big(A) + big(c) * (1 / sin(r)^2) * big(Rh)^2 * 1.0001
    exp(sqrt(C) * X) * 1.0001
end
function freq2(d, j, R::Float64)       # squared scaled frequency at an exact radius, angular order j=0,1
    N = d - 1
    c = j == 0 ? convert(G, (N * (N - 2))) / 4 : convert(G, (N * (N + 2))) / 4
    cf = Float64(mid(c))
    R2 = I(big(R)) * I(big(R))
    J = 60
    f(a) = (
        e=centre(N + 2j, c, I(big(a)), R2, J);
        s=e[end];
        for i in J:-1:1
            s = s + e[i]
        end;
        s
    )
    # Newton in floating point with one derivative, then a certified sign change
    a = (j == 0 ? Float64(mid(firstz(d - 2)))^2 : Float64(mid(firstz(d)))^2) + cf * R^2 / 3 * 1.2
    h = 1e-4
    for _ in 1:12
        v = Float64(mid(f(a)))
        dv = (Float64(mid(f(a + h))) - v) / h
        s = v / dv
        a -= s
        abs(s) < 1e-13 && break
    end
    t = Float64(major(cf, a + 1, R, 1.6) * big(1.6)^(-2J) * 2)
    w = 1e-12
    while !((f(big(a) - w) - I(big(t))).l > 0 && (f(big(a) + w) + I(big(t))).h < 0)
        w *= 4
        w < 1e-6 || error("bracket")
    end
    sqrt(a + w) < 2 * 3.14159 + sqrt(3.14159^2 + cf) - 1e-3 || error("third zero")      # sigma>=1, as in the paper
    F(dn(a - w), up(a + w))
end
"""The scaled frequency A(R)=lambda_1 of -Delta+q on the unit ball, q=c(sigma(Rx)-1)/x^2,
with its R derivative on the cell.
A'=<q'> is computed at the middle radius by implicit differentiation. A''=<q''>-2 sum <w1,q'wj>^2/(Aj-A1),
and the sum is at
most Var(q')<=osc(q')^2/4 divided by the gap. A gap g is certified by a negative end value at A1+g below the third zero.
The gap changes with R at rate at most osc(q').
Both q' and q'' increase in x."""
function freqQ(d, j, Rl, Rm, Rh, w)
    N = d - 1
    c = j == 0 ? convert(G, (N * (N - 2))) / 4 : convert(G, (N * (N + 2))) / 4
    cf = Float64(mid(c))
    a = freq2(d, j, Rm)
    J = 60
    X = 1.6
    aa = G(big(a.l), big(a.h))
    Rb = I(big(Rm))
    o = convert(G, 1)
    z = convert(G, 0)
    w0 = big(0.0)
    val(e) = (
        local s = e[end];
        for i in J:-1:1
            s = s + e[i]
        end;
        s
    )
    f(qa, qR) = val(centre(N + 2j, c, qa, sq(qR), J)).d
    hh = 0.04
    M = Float64(major(cf, a.h + 1, Rm + hh, X) / hh * big(X)^(-2J) * 2)
    fR = f(Q(aa, z, aa, w0), Q(Rb, o, Rb, w0)) + G(big(-M), big(M))
    fA = f(Q(aa, o, aa, w0), Q(Rb, z, Rb, w0)) + G(big(-M), big(M))
    fA.h < 0 || error("simple zero")
    d1 = -(fR / fA)
    R2 = sq(Rb)
    Rc = I(big(Rh))
    s1 = z
    s2 = z
    p = o
    n = 60
    v = sq(Rc)     # q'(1) and q''(1) at the largest radius
    for i in 1:n
        u = BC[i] * ((2i - 1) * 2i) * p
        s1 = s1 + u * Rc
        s2 = s2 + u * (2i - 1)
        p = p * v
    end
    tl = I(big(4 * (2n + 3)^3) * (Rh^2 / 9.8)^n)
    s1 = c * (s1 + tl)
    s2 = c * (s2 + tl)
    q0 = c * 2 / 3
    osc = (s1 - q0 * I(big(Rl))).h
    g = 0.0
    for t in (16.0, 12.0, 9.0, 7.0, 5.0, 3.0, 2.0, 1.0)
        b = a.h + t
        sqrt(b) < 2 * 3.14159 + sqrt(3.14159^2 + cf) - 1e-3 || continue
        Mb = Float64(major(cf, b + 1, Rm, X) * big(X)^(-2J) * 2)
        (val(centre(N + 2j, c, I(big(b)), R2, J)) + I(big(Mb))).h < 0 && (g=t; break)
    end
    g > 0 || error("gap")
    gp = I(big(g)) - I(osc) * I(w)
    gp.l > 0 || error("gap")
    lo = (q0 - I(osc) * I(osc) / (2 * gp)).l
    mk(aa, d1 + G(min(lo, big(0.0)), s2.h) * G(-w, w), w), g
end
const FZ = Dict{Int,G}()
const FZL = ReentrantLock()
firstz(n) = lock(() -> get!(() -> firstzero(n), FZ, n), FZL)
struct QPoly
    c::Vector{Q{Float64}}
    t::Float64
    td::Float64
end                     # tails for the value and for the R derivative
function ev(p::QPoly, y::F)
    s = p.c[end]
    for j in (length(p.c)-1):-1:1
        s = s * y + p.c[j]
    end
    e = F(-p.t, p.t)
    mk(s.m + e, s.d + F(-p.td, p.td), s.c + e, s.w)
end
function shift(p::QPoly, y::F)
    s = p.c[end]
    for j in (length(p.c)-1):-1:2
        s = s * y + p.c[j]
    end
    e = F(-p.t, p.t)
    mk(s.m + e, s.d + F(-p.td, p.td), s.c + e, s.w)
end
der(p::QPoly) = QPoly([p.c[j+1] * j for j in 1:(length(p.c)-1)], p.t, p.td)
mv(p::QPoly, q::QPoly, y::F) = (m=mid(y); a=ev(p, I(m)) + ev(q, y) * (y - m); a)
function trim(p::QPoly, X)            # for |y|<=X<1, covering two derivatives
    n = length(p.c)
    t = td = 0.0
    f = n -> n^2 * X^max(n - 4, 0)
    while n > 5 && f(n) * mag(p.c[n].c) < 1e-16 && f(n) * mag(p.c[n].d) < 1e-13
        t += f(n) * mag(p.c[n].c)
        td += f(n) * mag(p.c[n].d)
        n -= 1
    end
    QPoly(p.c[1:n], 1.01 * (p.t + t), 1.01 * (p.td + td))
end
struct SBall
    d::Int
    R::Q{Float64}
    A1::Q{Float64}
    B1::Q{Float64}
    E2::Q{Float64}
    D0::Q{Float64}
    H0::Q{Float64}
    sR::Q{Float64}
    kR::Q{Float64}
    A::NTuple{3,QPoly}
    N::NTuple{3,QPoly}
    S0::NTuple{3,QPoly}
    S1::NTuple{3,QPoly}
    cg::Q{Float64}
end
const TOP = 1.6
const XC = 0.8
const YC = 0.45               # centre expansion for x<=XC, expansion at the sphere for x>=1-YC
function sball(d, Rl::Float64, Rh::Float64)
    N = d - 1
    Rm = (Rl + Rh) / 2
    w = big(up(max(Rh - Rm, Rm - Rl)))
    o = convert(G, 1)
    R = mk(I(big(Rm)), o, G(big(Rl), big(Rh)), w)
    c0 = convert(G, N * (N - 2)) / 4
    c1 = convert(G, N * (N + 2)) / 4
    A, B = freqQ(d, 0, Rl, Rm, Rh, w)[1], freqQ(d, 1, Rl, Rm, Rh, w)[1]
    R2 = sq(R)
    J = 90
    e0 = centre(N, c0, A, R2, J)
    e1 = centre(N + 2, c1, B, R2, J)
    # tails. h0 is a step in R used to bound R derivatives: the majorant is a convex increasing function of R
    h0 = 0.04
    cf0, cf1 = Float64(mid(c0)), Float64(mid(c1))
    Ah, Bh = Float64(A.c.h), Float64(B.c.h)
    dA, dB = Float64(A.d.h), Float64(B.d.h)
    X = min(2.0, 2.95 / (Rh + h0))
    Ma(h, X) = max(major(cf0, up(Ah + dA * h), Rh + h, X), X * major(cf1, up(Bh + dB * h), Rh + h, X))
    M, Md = Ma(0.0, X), Ma(h0, X) / h0
    val(e) = (
        local s = e[end];
        for i in J:-1:1
            s = s + e[i]
        end;
        local t = M * big(X)^(-2J);
        local td = Md * big(X)^(-2J);
        mk(s.m + G(-t, t), s.d + G(-td, td), w)
    )
    slo(e) = (
        local s = e[end] * (2J);
        for i in J:-1:1
            s = s + e[i] * (2 * (i - 1))
        end;
        local t = 4J * M * big(X)^(-2J);
        local td = 4J * Md * big(X)^(-2J);
        mk(s.m + G(-t, t), s.d + G(-td, td), w)
    )
    n0 = -slo(e0)
    n1 = -(slo(e1) + val(e1))
    (n0.c.l > 0 && n1.c.l > 0) || error("normal derivative")
    # expansions at x=1: q=R cot(Rx) satisfies q'=-(R^2+q^2), sigma=x^2(R^2+q^2)
    tn = G(-big(1e-60), big(1e-60))                      # more than the terms omitted from cos and sin for r<2
    c_(r) = (
        local s = o;
        local t = o;
        for i in 1:40
            t = -(t * r * r) / ((2i - 1) * 2i)
            s = s + t
        end;
        s + tn
    )
    s_(r) = (
        local s = r;
        local t = r;
        for i in 1:40
            t = -(t * r * r) / (2i * (2i + 1))
            s = s + t
        end;
        s + tn
    )
    ct(r) = r.h == 0 ? o : r * c_(r) / s_(r)
    k0m = ct(R.m)
    kl, kh = Rl == 0 ? o : ct(I(big(Rl))), ct(I(big(Rh)))
    kq = mk(k0m, -(R.c * G(big(curv(I(Rl))[4].l), big(curv(I(Rh))[4].h))), G(kh.l, kl.h), w)
    JJ = Rh > 1.2 ? 124 : 92
    q = [kq]
    sg = typeof(kq)[]
    for j in 0:JJ
        s = q[1] * q[j+1]
        for i in 1:j
            s = s + q[i+1] * q[j-i+1]
        end
        j == 0 && (s = s + R2)
        push!(sg, s)
        push!(q, -s / (j + 1))
    end
    at(v, j) = j < 0 ? kq * 0 : v[j+1]
    sx = [at(sg, j) + 2 * at(sg, j - 1) + at(sg, j - 2) for j in 0:JJ]           # sigma at 1+y
    function ser(c, lam, ang)     # x^2 w''+N x w'+(lam x^2-c(sigma-1)-ang)w=0, w(1)=0, w'(1)=-1
        local z = kq * 0
        sc = [v * c for v in sx]
        local f = [z, z - 1]
        for j in 0:(JJ-2)
            local s =
                f[j+2] * (2j * (j + 1) + N * (j + 1)) +
                f[j+1] * (j * (j - 1) + N * j - ang) +
                c * f[j+1] +
                lam * (at(f, j) + 2 * at(f, j - 1) + at(f, j - 2))
            for i in 0:j
                s = s - sc[i+1] * f[j-i+1]
            end
            push!(f, -s / ((j + 2) * (j + 1)))
        end
        f
    end
    f = ser(c0, A, 0)
    h = ser(c1, B, N)
    a = [-f[j+2] for j in 0:(JJ-4)]
    b = [-h[j+2] for j in 0:(JJ-4)]
    one_ = kq * 0 + 1
    hal = kq * 0 - convert(G, N) / 2
    meet(a[2].m, hal.m)
    meet(b[2].m, hal.m)
    a[1] = b[1] = one_
    a[2] = b[2] = hal                        # equal by the equations at x=1
    nn = [a[j+2] - b[j+2] for j in 1:(JJ-6)]
    ϱ = X - 1
    L = length(nn)
    ge = big(0.0)
    for j in L:3000
        ge += big(j + 3)^3 * big(YC)^(j) / big(ϱ)^(j + 3)
    end
    Mn = max(M / n0.c.l, M / n1.c.l)
    Mdn = max(Md / n0.c.l + M * mag(n0.d) / n0.c.l^2, Md / n1.c.l + M * mag(n1.d) / n1.c.l^2)
    t, td = Float64(2 * Mn * ge), Float64(2 * Mdn * ge)
    t < 1e-9 && td < 1e-6 || error("tail $t")
    D3(p) = (p=trim(p, YC); r=der(p); (p, r, der(r)))
    P3(c) = D3(QPoly(sf.(c[1:L]), t, td))
    gc = big(0.0)
    for j in J:3000
        gc += big(j + 1)^3 * (big(XC) / X)^(2j - 4) * 4
    end
    C3(c) = (p=trim(QPoly(sf.(c), Float64(M * gc), Float64(Md * gc)), XC^2); r=der(p); (p, r, der(r)))
    A1 = sf(A)
    B1 = sf(B - A)
    RR = sf(R)
    kR, sR = ks(I(1.0), RR)
    D0 = B1 - N * sR
    D0.c.l > 0 || error("D0")
    H0 = D0 / 3
    meet(H0.m, sf(nn[1] * 2).m)
    SBall(
        d,
        RR,
        A1,
        B1,
        sf(A - R2 * (convert(G, N * N) / 4 + d)),
        D0,
        H0,
        sR,
        kR,
        P3(a),
        P3(nn),
        C3(e0),
        C3(e1),
        sf(n0 / n1),
    )
end

# ---------- coefficients ----------
struct SData
    b::SBall
    k0::F
    k2::F
    y0::Q{Float64}
    be::Q{Float64}
    sp::NTuple{4,Spline}
    q::Vector{Float64}
end
function SData(b, q)
    M = I(q[1])
    (M.l > 3 && q[end] > 0) || error("weights")
    y0 = b.sR * M / b.D0
    SData(
        b,
        sqrt(3 / M),
        3 / M,
        y0,
        y0 * q[end] + 1,
        (Spline(KI, [1; q[2:9]]), Spline(KP, [1; q[10:18]]), Spline(KY, [1; q[19:26]]), Spline(KG, [q[27:34]; 0.0])),
        q,
    )
end
struct SSide
    u::Vector{Float64}
    X0::Vector{Float64}
    F1::Vector{F}
    V::Vector{F}
    tau::Vector{F}
    ap::Vector{F}
    s::Vector{F}
    k1::Vector{F}
    e::Int
    a0::Float64
end
function vee(D::SData, E::F, sg, W, om, td, t)
    b = D.b
    N = b.d - 1
    P = I(Float64(N * (N - 2))) / 4
    sg * P - b.A1 * E +
    1 / I(4.0) +
    ((b.B1 * E - sg * N) * W - W * sq(om) - b.E2 * E * sq(t + W - D.be) / (D.be * 4)) / t - sq(td / (t * 2))
end
"(sigma-sigma_R)/s and (sqrt(sigma/sigma_R)-1)/s for s=log x between 0 and s1 (or -s1), by Taylor's formula with integral remainder"
function quot(b::SBall, sU::F, XX::F)
    k, s = ks(XX, b.R)
    kR, sR = b.kR, b.sR
    h = sU / 2
    d2 = s * (sq(1 - k) * 4 + (s - k) * 2)
    z2 = (sq(1 - k) - (k - s)) * sqrt(s / sR)
    (1 - kR) * sR * 2 + d2 * h, (1 - kR) + z2 * h
end
function inside(D::SData, h)
    b = D.b
    d = b.d
    N = d - 1
    u = mesh(3.0, h, KI)
    n = length(u) - 1
    ee = EXPO(h)
    F1, V, tau, ap, sv, kv = [Vector{F}(undef, n) for _ in 1:6]
    o = 1 / I(2.0)
    for i in 1:n
        U = F(u[i], u[i+1])
        x = span(ee[i][1], ee[i+1][1])
        E = sq(x)
        Y, Yu, Y1 = ev(D.sp[1], u[i], u[i+1])
        k, sg = ks(x, b.R)
        if u[i] < 0.3
            e1 = span(ee[i][2], ee[i+1][2])
            m = span(ee[i][3], ee[i+1][3])
            e2 = span(ee[i][4], ee[i+1][4])
            y = meet(F(dn(ee[i+1][1].l - 1), min(up(ee[i][1].h - 1), 0.0)), -(U * e1))
            A, dA = mv(b.A[1], b.A[2], y), mv(b.A[2], b.A[3], y)
            NN, dN = mv(b.N[1], b.N[2], y), mv(b.N[2], b.N[3], y)
            Gq = NN / A
            g = 1 - Gq * sq(y)
            W = sq(g)
            dG = dN / NN - dA / A
            P1 = Gq * (1 + g) * sq(e1)
            p = P1 * sq(U)
            om = Gq * (dG * y + 2) / g * (U * x * e1)
            q = Gq / (1 + g) * sq(e1)
            # (1-um)(1-u^2q)=1+u(-m-uq+u^2 m q)
            w1 = mul(U, cst(-m, b.R.w) - q * U + (q * U) * (U * m), -(dG * (e1 / 2)))
            F1i = w1 - m - dA / A * x - I(Float64(N)) / 2 + o
            n1 = u[i] < 0.02 ? shift(b.N[1], y) / b.N[1].c[1] : (NN / b.N[1].c[1] - 1) / y
            a1 = u[i] < 0.02 ? shift(b.A[1], y) : (A - 1) / y
            z = cst(mul(U, -e2, -e2), b.R.w)
            z = mul(U, z, -((n1 - a1) / A * e1))
            z = mul(U, z, -(Gq * (U * sq(e1) / 2)))
            t0 = P1 * U / D.y0 + Y1
            z = mul(U, z, t0)
            _, zq = quot(b, -U, F(x.l, 1.0))
            u[i] > 0.1 && (zq = nar(zq, (sqrt(sg / b.sR) - 1) / (-U)))
            a_ = mul(U, mul(U, -(P1 * U), isq(U, z)), -zq)
            t = p + D.y0 * Y
            if u[i] > 0.03
                a_ = nar(a_, sqrt(sg) * W / (sqrt(p * t) * D.k0) - 1 / U)
                F1i = nar(F1i, W * om / p + 1 / U - m - dA / A * x - I(Float64(N)) / 2 + o - 2 / U)
            end
            ap[i] = a_.c
            F1[i] = F1i.c
        else
            v = E
            s0, s1 = mv(b.S0[1], b.S0[2], v), mv(b.S1[1], b.S1[2], v)
            l0 = mv(b.S0[2], b.S0[3], v) / s0 * (2 * v)
            l1 = mv(b.S1[2], b.S1[3], v) / s1 * (2 * v)
            g = b.cg * s1 / s0 * x
            W = sq(g)
            p = 1 - W
            om = l1 - l0 + 1
            t = p + D.y0 * Y
            F1[i] = (W * om / p - l0 - I(Float64(N)) / 2 + o - 2 / U).c
            ap[i] = (sqrt(sg) * W / (sqrt(p * t) * D.k0) - 1 / U).c
        end
        t.c.l > 0 || error("t inside")
        V[i] = vee(D, E, sg, W, om, D.y0 * Yu + W * om * 2, t).c
        tau[i] = (W / t).c
        sv[i] = sg.c
        kv[i] = k.c - 1
    end
    SSide(u, zeros(n), F1, V, tau, ap, sv, kv, 1, 0.0)
end
nar(a::Q, b::Q) = mk(meet(a.m, b.m), meet(a.d, b.d), meet(a.c, b.c), a.w)
const EX = Dict{Float64,Any}()
const EXL = ReentrantLock()
EXPO(h) = lock(() -> get!(() -> expo.(mesh(3.0, h, KI)), EX, h), EXL)
const OX = Dict{Float64,Any}()
const OXL = ReentrantLock()
"mesh points with e^u and (e^2u-1)/u, shared by all cells with the same step"
OUTX(h) = lock(OXL) do
    get!(OX, h) do ;
        u = mesh(TOP + 0.05, h, vcat(KP, KY, KG))
        u, [sf(ex(big_(v))) for v in u], [v == 0 ? I(2.0) : sf((ex(2 * big_(v)) - 1) / big_(v)) for v in u]
    end
end
function outside(D::SData, h, top)
    b = D.b
    d = b.d
    N = d - 1
    uu, xb, et = OUTX(h)
    uu[end] >= top || error("range")
    n = searchsortedfirst(uu, top) - 1
    u = uu[1:(n+1)]
    mm = Vector{Q{Float64}}(undef, n)
    rs = similar(mm)
    V, tau, ap, sv, kv = [Vector{F}(undef, n) for _ in 1:5]
    P_ = I(Float64(N * (N - 2))) / 4
    for i in 1:n
        U = F(u[i], u[i+1])
        x = F(xb[i].l, xb[i+1].h)
        E = sq(x)
        Et = F(et[i].l, et[i+1].h)
        Y, Yu, Y1 = ev(D.sp[3], u[i], u[i+1])
        g2, gu, _ = ev(D.sp[4], u[i], u[i+1])
        k, sg = ks(x, b.R)
        if u[i] < KP[end]
            P, Pu, p1 = ev(D.sp[2], u[i], u[i+1])
        else
            c = I(D.sp[2].v[end]) * sq(I(KP[end]))
            P = c / sq(U)
            Pu = -2 * P / U
            p1 = (P - 1) / U
        end
        w2 = 2 * g2 + sq(U * g2)
        W = 1 + sq(U) * w2
        g = 1 + sq(U) * g2
        o1 = (2 * g2 + U * gu) / g
        (g.l > 0 && P.l > 0 && Y.l > 0) || error("outer weights")
        if u[i] < 0.25
            sd, zq = quot(b, U, F(1.0, x.h))
            u[i] > 0.1 && (sd=nar(sd, (sg - b.sR) / U); zq=nar(zq, (sqrt(sg / b.sR) - 1) / U))
        else
            sd = (sg - b.sR) / U
            zq = (sqrt(sg / b.sR) - 1) / U
        end
        d1 = (b.B1 * Et - sd * N) / b.D0
        mm[i] = ((d1 * W + U * w2 - p1) * 3 - Pu) / P
        rs[i] =
            sg * P_ - b.A1 * E + 1 / I(4.0) - sq(Pu / (2 * P)) -
            (cst(W * sq(o1), b.R.w) + b.E2 * (E * sq(U) / 4) * sq(b.H0 * P + w2)) / (b.H0 * P)
        t = D.y0 * Y
        V[i] = vee(D, E, sg, cst(W, b.R.w), cst(U * o1, b.R.w), D.y0 * Yu, t).c
        tau[i] = (W / t).c
        sv[i] = sg.c
        kv[i] = 1 - k.c
        z0 = u[i] < 0.05 ? mul(U, U * w2, isq(U, mul(U, Y1, p1))) : (W / sqrt(P * Y) - 1) / U
        ap[i] = mul(U, zq, cst(z0, b.R.w)).c
    end
    a0 = -mm[1].c.l / 4 + 0.05
    X0 = zeros(n)
    for i in 1:n
        c = (mm[i] + 4 * I(a0)).c
        (i > 1 || c.l > 0) || error("pole")
        x = i == 1 ? dn(c.l / u[2]) : (c / F(u[i], u[i+1])).l
        X0[i] = (I(x) + rs[i].c - sq(I(a0))).l
    end
    SSide(u, X0, fill(I(-a0), n), V, tau, ap, sv, kv, -1, a0)
end
function tailin(D::SData, u)
    b = D.b
    d = b.d
    N = d - 1
    x = F(0.0, expo(u)[1].h)
    v = sq(x)
    k, sg = ks(x, b.R)
    s0, s1 = ev(b.S0[1], v), ev(b.S1[1], v)
    l0 = ev(b.S0[2], v) / s0 * (2 * v)
    l1 = ev(b.S1[2], v) / s1 * (2 * v)
    g = b.cg * s1 / s0 * x
    W = sq(g)
    p = 1 - W
    om = l1 - l0 + 1
    t = p + D.y0 * D.sp[1].v[end]
    p.c.l > 0 || error("centre")
    (
        f=(W * om / p - l0 - I(Float64(N)) / 2 + 1 / I(2.0)).c,
        V=vee(D, v, sg, W, om, W * om * 2, t).c,
        tau=(W / t).c,
        cp=(sqrt(sg) * W / (sqrt(p * t) * D.k0)).c,
        s=sg.c,
        k1=k.c - 1,
    )
end
const SE = F(2.4674, 2.46741)                       # pi^2/4, the value of sigma at the equator
"constants on a piece [u,v] of the outer tail, up to the equator. There 1<=sigma<=pi^2/4 and 0<=k<=1"
tailout(D::SData, u) = [
    tailpart(D, a, b) for (a, b) in zip((u, 1.9, 2.4), (1.9, 2.4, Inf)) if
    a == u || a > u && (D.b.R.c.l <= 0.01 || a < up(log(1.5708 / D.b.R.c.l)))
]
function tailpart(D::SData, u, v)
    rv = v == Inf ? 9.0 : up(D.b.R.c.h * sf(ex(big_(v))).h)
    S = F(curv(I(min(1.57, dn(D.b.R.c.l * sf(ex(big_(u))).l))))[2].l, rv >= 1.55 ? SE.h : min(SE.h, curv(I(rv))[2].h))
    iu = F(v == Inf ? 0.0 : dn(2 / v), up(2 / u))
    b = D.b
    E = sf(ex(2 * big_(u))).l
    ph = b.H0 * (I(D.sp[2].v[end]) * sq(I(KP[end])))
    t = D.y0 * D.sp[3].v[end]
    (
        E=E,
        ph=ph.c,
        t=t.c,
        BA=(b.B1 / ph - b.A1 - b.E2 * ph / 4).c,
        BV=(b.B1 / t - b.A1 - b.E2 * sq(t + 1 - D.be) / (D.be * t * 4)).c,
        S=S,
        iu=iu,
        P=I(Float64((b.d - 1) * (b.d - 3))) / 4,
    )
end

# ---------- tests ----------
function residual(D, S::SSide, i, x, V, s0, s1)
    u0, u1 = S.u[i], S.u[i+1]
    h = I(u1) - u0
    H(j) = F(min(s0[j], s1[j]), max(s0[j], s1[j]))
    dS(j) = (I(s1[j]) - s0[j]) / h
    g, J, c = H(1), H(2), H(3)
    dg, dJ, dc = dS(1), dS(2), dS(3)
    F1 = S.F1[i]
    gu = u0 == 0 ? dg : hull(I(s0[1]) / u0, I(s1[1]) / u1)
    Ju = u0 == 0 ? dJ : hull((I(s0[2]) - 1) / u0, (I(s1[2]) - 1) / u1)
    (dg + 4 * gu + (2 * F1 - g) * g + x).l,
    (dc - sq(c) + V).l, dJ + 2 * Ju - 2 * S.ap[i] + J * (F1 - g - c + S.k1[i]),
    (S.s[i] * (1 - D.k2 * sq(J))).l
end
"outward sweep. zero=(u1,u2) forces J to zero between these points"
function sweep(D, S::SSide, L, all, c0, kd; check=true, ramp=nothing, top=Inf)
    g, J, c = 0.0, 1.0, c0
    n = length(S.V)
    k2 = mid(D.k2)
    rL = sqrt(L * k2) * 1.0001
    out = nothing
    for i in 1:n
        u0, u1 = S.u[i], S.u[i+1]
        h = u1 - u0
        x = S.X0[i]
        f, ap, s, k1 = mid(S.F1[i]), mid(S.ap[i]), mid(S.s[i]), mid(S.k1[i])
        Vi = S.V[i] + kd * S.s[i] * S.tau[i]
        vl = Vi.l
        q = L * (S.e > 0 && u0 > 1.5 ? 1.0 : S.s[i].l) * (1 - k2 * J * J)
        a1 = a2 = 0.0
        if check && S.e > 0 && u0 > 1.5
            a1 = a2 = 0.3 + 0.04sqrt(L)
        elseif check && S.e < 0 && u0 > 0.7
            a1 = 0.4 * (max(q, 0.0) + max(x + S.a0^2, 0.0))
            a2 = 0.4 * (max(q, 0.0) + max(vl, 0.0))
        end
        a = a1 - (x + q + (2 * f - g) * g)
        jn = (J + h * (2 * ap - J * (f - g - c + k1)) + 2h / u1) / (1 + 2h / u1)
        rp = 1.0
        if ramp !== nothing && u1 > ramp[1]
            rp = max(0.0, (ramp[2] - u1) / (ramp[2] - ramp[1]))
            lim = ramp[3] * rp
            jn = rp == 0 ? 0.0 : min(jn, lim)
        end
        z = (
            u0 == 0 ? g + h * a / 5 : g + h * max((a - 4g / u1) / (1 + 4h / u1), a - 4g / u0),
            jn,
            c + h * (c * c - vl - q + a2),
        )
        if check
            la = min(1.0, 0.5 * sqrt(L) * u1 + 0.01)
            ok = false
            k = 1.02
            s0 = (g, J, c)
            sh = sqrt(S.s[i].h)
            for _ in 1:16
                r1, r2, w, qq = residual(D, S, i, x, Vi, s0, z)
                if good(r1, r2, qq, up(up(up(mag(w)^2) * D.k2.h) * S.s[i].h), L, all)
                    ok = true
                    break
                end
                m = rL * sh * mag(w) * k + 1e-9
                b1 = m / la - (r1 + L * qq)
                b2 = m * la - (r2 + L * qq)
                j = rp < 1 ? z[2] : z[2] - h * mid(w) / (u0 == 0 ? 3 : 1 + 2h / u1)
                z = (z[1] + h * max(b1, 0.0) / (u0 == 0 ? 5 : 1 + 4h / u1), j, z[3] + h * max(b2, 0.0))
                k *= 1.1
            end
            ok || return (false, Float64(i), J, c, 0.0)
        end
        if u1 >= top                                     # possible equators. The end condition 1/2-Psi>=0 on this cell
            gm, cm, Jm = max(g, z[1]), max(c, z[3]), max(abs(J), abs(z[2]))
            A = I(0.5) + 2 / I(u1) - S.a0 - gm
            B = I(0.5) - cm
            (
                A.l > 0 &&
                B.l > 0 &&
                (Jm == 0 || (!all && (I(A.l) * B.l - I(L) * (D.k2 * (S.s[i] * sq(I(Jm))))).l >= 0))
            ) || return (false, Float64(i), Jm, cm, 1.0)
        end
        g, J, c = z
        abs(g) < 1e4 && abs(c) < 1e4 && abs(J) < 1e3 || return (false, Float64(i), J, c, 2.0)
    end
    (true, g, J, c, 0.0)
end
function endin(D, L, all, kd, t, s)
    _, g, J, c, _ = s
    q = (t.s * (1 - D.k2 * sq(I(J)))).l
    w = -2 * t.cp + I(J) * (t.f - g - c + t.k1)
    good(
        ((2 * t.f - g) * I(g)).l,
        (t.V + kd * t.s * t.tau - sq(I(c))).l,
        q,
        up(up(up(mag(w)^2) * D.k2.h) * t.s.h),
        L,
        all,
    )
end
function endout(D::SData, L, all, kd, t, a0, s, even)
    _, g, J, c, _ = s
    N = D.b.d - 1
    S = t.S
    (t.BA.l > 0 && t.BV.l > 0) || return false
    as = I(a0) + g
    iu = t.iu
    q = (S * (1 - D.k2 * sq(I(J)))).l
    q > 0 || return false
    w = -2 * sqrt(S) / (D.k0 * sqrt(t.ph * t.t)) + I(J) * (iu - as - c + F(0.0, 1.0))
    r1 = (t.BA * t.E + t.P + 0.25 - N * S / t.ph - sq(iu - as)).l
    r2 = (t.BV * t.E + t.P + 0.25 + (kd - N) * S / t.t - sq(I(c))).l
    good(r1, r2, q, up(up(up(mag(w)^2) * D.k2.h) * S.h), L, all) || return false
    even || return true
    A = I(0.5) - as
    B = I(0.5) - c
    A.l > 0 && B.l > 0 && (J == 0 || (!all && (I(A.l) * B.l - I(L) * (D.k2 * (SE * sq(I(J))))).l >= 0))
end
function startc(D, S, L, kd, even, top)
    a, b = -400.0, 400.0
    for _ in 1:22
        m = (a + b) / 2
        s = sweep(D, S, L, false, m, kd; check=false, top=even ? top : Inf)
        (s[1] && (top < Inf || s[4] < 0)) ? (a = m) : (b = m)
    end
    a
end
"""inward barrier from the end of the outer mesh. In even degrees it must stay below 1/2 on cells that may contain the
equator"""
function fromequator(f, S, ul, start, cap)
    p = start
    for i in length(f):-1:1
        zone = S.u[i+1] >= ul
        h = S.u[i+1] - S.u[i]
        if zone && cap
            p = min(p, 0.5 - 1.05 * h * max(f[i].h, 0.0) - 1e-9)
        end
        q = barrier(f, S.u, i:i, p)
        q > -Inf || return -Inf
        zone && cap && max(p, q) > 0.5 && return -Inf
        p = q
    end
    p
end
function axial(D::SData, S::SSide, t, ul, far)
    g = 0.0
    for i in eachindex(S.V)
        u0, u1 = S.u[i], S.u[i+1]
        h = u1 - u0
        hh = I(u1) - u0
        x = S.X0[i]
        f = S.F1[i]
        k = 1e-9
        ok = false
        z = g
        for _ in 1:22
            a = k + (u0 > 0.7 ? 0.4 * max(x + S.a0^2, 0.0) : 0.0) - (x + (2mid(f) - z) * z)
            z = u0 == 0 ? g + h * a / 5 : g + h * max((a - 4g / u1) / (1 + 4h / u1), a - 4g / u0)
            G_ = F(min(g, z), max(g, z))
            dg = (I(z) - g) / hh
            gu = u0 == 0 ? dg : hull(I(g) / u0, I(z) / u1)
            if (dg + 4 * gu + (2 * f - G_) * G_ + x).l >= 0
                ok = true
                break
            end
            k = 4k + 1e-6
        end
        ok && abs(z) < 1e4 || return false
        u1 >= ul && (I(0.5) + 2 / I(u1) - S.a0 - max(g, z)).l <= 0 && return false
        g = z
    end
    far || return true
    all(p -> p.BA.l > 0 && (p.BA * p.E + p.P + 0.25 - (D.b.d - 1) * p.S / p.ph - sq(p.iu - S.a0 - g)).l > 0, t) &&
        (I(0.5) - S.a0 - g).l > 0
end
function cell(d, Rl, Rh, par, node, h; nmax=40, full=false)
    b = sball(d, Rl, Rh)
    D = SData(b, par)
    A = inside(D, h)
    lg(R) = log(pi / 2 / R)
    ul = Rh == 0 ? Inf : lg(Rh) - 1e-12
    uh = Rl == 0 ? Inf : lg(Rl) + 1e-12
    far = ul >= TOP + 0.02
    B = outside(D, h, far ? TOP : uh)
    far && B.u[end] >= ul && error("range")
    far && (ul = B.u[end] + 1)
    ti = tailin(D, A.u[end])
    to = far ? tailout(D, B.u[end]) : nothing
    N = d - 1
    f2(t) = 2 * d - 4 * t - sq(pos(t - (I(Float64(d)) / 2 + 1)))
    res = Dict{String,Float64}()
    for (nm, k) in (("R0", t -> Z), ("R1", t -> N - 2 * t), ("R2", f2))
        fi = [A.V[i] + A.s[i] * k(A.tau[i]) for i in eachindex(A.V)]
        fo = [B.V[i] + B.s[i] * k(B.tau[i]) for i in eachindex(B.V)]
        ok = (ti.V + ti.s * k(ti.tau)).l >= 0
        if far
            ok &= all(t -> t.BV.l > 0 && (t.BV * t.E + t.P + 0.25 - N * t.S / t.t + t.S * k(1 / t.t)).l > 0, to)
            p = ok ? fromequator(fo, B, Inf, 0.0, false) : -Inf
        else
            p = ok ? fromequator(fo, B, ul, nm == "R1" ? 150.0 : 0.5, nm != "R1") : -Inf
        end
        if nm == "R0"
            s = searchsortedfirst(A.u, node)
            p = barrier(fi, A.u, 1:(s-1), p)
            q = barrier(fi, A.u, length(fi):-1:s, 0.0)
            res[nm] = min(p, q) > -Inf ? 1.0 : -Inf
        else
            res[nm] = dn(p + barrier(fi, A.u, length(fi):-1:1, 0.0))
        end
    end
    res["ax"] = axial(D, B, to, ul, far) ? 1.0 : -Inf
    bad = Int[]
    gap = Inf
    ue = far ? TOP : ul
    info = []
    if full || all(>(0), values(res))
        for n in 1:nmax
            L = Float64(n * (n + d - 2))
            all_ = n == nmax
            even = iseven(n) || all_
            kd = 2 * (d - 2)
            a, b_ = startc(D, A, L, kd, false, Inf), startc(D, B, L, kd, even, far ? Inf : ul)
            gap = min(gap, a + b_)
            ok = false
            for (th, r) in (
                (0.43, 0),
                (0.25, 0),
                (0.43, 1),
                (0.25, 1),
                (0.12, 1),
                (0.43, 2),
                (0.25, 2),
                (0.6, 1),
                (0.12, 2),
                (0.05, 1),
                (0.05, 2),
                (0.02, 2),
                (0.6, 2),
            )
                all_ && r == 0 && continue
                c = a - th * (a + b_)
                s = sweep(D, A, L, all_, c, kd; ramp=all_ ? (0.0, 1e9, 0.99999 / sqrt(D.k2.h)) : nothing)
                s[1] && endin(D, L, all_, kd, ti, s) || (full && push!(info, (n, th, r, "in", s)); continue)
                rr = if r == 0
                    nothing
                elseif r == 1
                    (0.35ue, 0.97ue, 1.0)
                else
                    (0.0ue, 0.97ue, 1.02)
                end
                w = sweep(D, B, L, all_, -c, kd; ramp=rr, top=even && !far ? ul : Inf)
                w[1] && (!far || all(t -> endout(D, L, all_, kd, t, B.a0, w, even), to)) ||
                    (full && push!(info, (n, th, r, "out", w)); continue)
                ok = true
                break
            end
            ok || push!(bad, n)
            !ok && !full && break
        end
    end
    all(>(0), values(res)) && isempty(bad), res, gap, bad, info, D, A, B
end

# ---------- the rows ----------
const DATA = read(joinpath(@__DIR__, "check_spherical_coupled.py"), String)
const WTS = Dict(m[1] => parse.(Float64, split(m[2])) for m in eachmatch(r"\"([a-z]\d+)\":\s*\"([-0-9. ]+)\"", DATA))
struct Row
    d::Int
    a::Float64
    b::Float64
    h::Float64
    step::Float64
    node::Float64
    w::String
end
const ROWS = [
    (
        g(x) = ceil(parse(Float64, x) * 2^20) / 2^20;
        r=split(l);
        Row(
            parse(Int, r[1]),
            g(r[2]),
            g(r[3]),
            1 / (6 * parse(Int, r[4])),
            parse(Float64, r[5]),
            parse(Float64, r[6]),
            r[7],
        )
    ) for l in split(match(r"TABLE\s*=\s*\"\"\"\n(.*?)\n\"\"\""s, DATA)[1], "\n")
]
"rational bounds for the first radii: the zonal polynomial of degree k is negative at some z>cos R*"
function caps()
    for (d, k, v, j) in zip(
        4:14,
        [2, 2, 2, 2, 2, 2, 2, 4, 6, 8, 19],
        [111, 116, 119, 122, 124, 125, 127, 100, 85, 70, 40],
        [445, 400, 372, 345, 325, 316, 297, 541, 660, 765, 922],
    )
        R = big(v)//100
        z = big(j)//1000
        p, q = big(1)//1, z
        for i in 1:(k-1)
            p, q = q, ((2i + d - 1) * z * q - i * p) / (i + d - 1)
        end
        # the sum exceeds cos R
        q < 0 && 1 - R^2 / 2 + R^4 / 24 - R^6 / 720 + R^8 / 40320 < z < 1 || error("cap $d")
        S = [r for r in ROWS if r.d == d]
        S[1].a == 0 && Rational{BigInt}(S[end].b) >= R && all(S[i].b == S[i+1].a for i in 1:(length(S)-1)) ||
            error("radius range $d")
    end
end
function try_cell(r::Row, l, u, h)
    try
        x = cell(r.d, l, u, WTS[r.w], r.node, h)
        (x[1], x[2], x[3], string(x[4]))
    catch e
        e isa ErrorException || rethrow()
        (false, Dict{String,Float64}(), Inf, e.msg)
    end
end
function run(rows; levels=7, pr=true)
    t0 = time()
    J = Tuple{Int,Float64,Float64,Float64}[]
    for (i, r) in enumerate(rows)
        n = ceil(Int, (r.b - r.a) / (SCALE[] * r.step) - 1e-9)
        g = [r.a + (r.b - r.a) * (k / n) for k in 0:n]
        g[1] = r.a
        g[end] = r.b
        all(diff(g) .> 0) || error("grid")
        append!(J, [(i, g[k], g[k+1], r.h) for k in 1:n])
    end
    cnt = zeros(Int, length(rows))
    m1 = fill(Inf, length(rows))
    m2 = copy(m1)
    mg = copy(m1)
    open_ = 0
    tried = 0
    for lev in 1:levels
        out = Vector{Any}(undef, length(J))
        tried += length(J)
        Threads.@threads :greedy for k in eachindex(J)
            out[k] = try_cell(rows[J[k][1]], J[k][2], J[k][3], J[k][4])
        end
        K = similar(J, 0)
        for (j, o) in zip(J, out)
            i, l, u, h = j
            if o[1]
                cnt[i] += 1
                m1[i] = min(m1[i], o[2]["R1"])
                m2[i] = min(m2[i], o[2]["R2"])
                mg[i] = min(mg[i], o[3])
            else
                m = (l + u) / 2
                push!(K, (i, l, m, h / 1.25), (i, m, u, h / 1.25))
                lev >= levels - 1 &&
                    pr &&
                    println("  open ", rows[i].d, " [", l, ",", u, "] ", o[2], " gap ", o[3], " ", o[4])
            end
        end
        J = K
        isempty(J) && break
        pr && (@printf("  level %d: %d cells left, %.0f s\n", lev, length(J), time() - t0); flush(stdout))
    end
    for (i, r) in enumerate(rows)
        pr && @printf(
            "d=%2d  %.4f<=R<=%.4f  %s  cells %d  R1 %.4f  R2 %.4f  least pair gap %.3f%s\n",
            r.d,
            r.a,
            r.b,
            r.w,
            cnt[i],
            m1[i],
            m2[i],
            mg[i],
            any(j[1] == i for j in J) ? "  OPEN" : ""
        )
    end
    pr && @printf("cells tried %d, %.0f s\n", tried, time() - t0)
    isempty(J)
end
const SCALE = Ref(0.5)
function sphmain(args)
    t = time()
    caps()
    ds = [parse(Int, a) for a in args if all(isdigit, a)]
    q = "quick" in args
    rows = [r for r in ROWS if isempty(ds) || r.d in ds]
    q && (rows = [Row(r.d, r.a, r.a + 2.0^round(log2(r.step / 4)), r.h, r.step, r.node, r.w) for r in rows])
    ok = run(rows)
    # wrong dimension, a transverse weight that is too small, an axial weight that only the pairs reject
    if q || isempty(ds)
        w = WTS["t4"]
        W = copy(w)
        W[19:26] .*= 0.2
        Y = copy(WTS["k10"])
        Y[10:18] .*= 2
        for (n, (d, l, u, v)) in enumerate(((12, 1.1, 1.1005, w), (4, 0.5, 0.505, W), (10, 1.06, 1.0605, Y)))
            z, why = try
                c = cell(d, l, u, v, 0.3, 1 / 2400)
                (
                    c[1],
                    string(
                        "scalar tests ",
                        [k for (k, x) in c[2] if x <= 0],
                        ", degrees ",
                        c[4],
                        ", gap ",
                        round(c[3]; digits=3),
                    ),
                )
            catch e
                e isa ErrorException || rethrow()
                (false, e.msg)
            end
            println("control ", n, z ? " PASSED, ERROR" : " fails as required: " * why)
            ok &= !z
        end
    end
    @printf("%s %.0f s\n", ok ? "PASS" : "FAIL", time() - t)
    exit(ok ? 0 : 1)
end
if abspath(PROGRAM_FILE) == (@__FILE__)
    sphmain(ARGS)
end

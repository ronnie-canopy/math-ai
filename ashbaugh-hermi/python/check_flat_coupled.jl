# Second interval verification of the coupled ball comparison in flat space, dimensions 4 to 15 at every index and
# dimension 16 through index seven (Theorems 4.5 and 6.5 of tex/every-index.tex).
#
# Written from the paper. It shares no code with python/check_hyperbolic_coupled.py and uses neither Arb nor
# another interval library. Bessel functions are summed from their own power series at 0 and at 1. Only the
# weights are the same data.
#   julia --startup-file=no -t 4 check_flat_coupled.jl [dimensions] [control]
using Printf
setprecision(BigFloat, 256)

# ---------- intervals. Every operation is rounded to nearest and then moved out by one step ----------
struct I{T<:AbstractFloat}
    l::T
    h::T
end
const F = I{Float64}
const G = I{BigFloat}
dn(x) = prevfloat(x)
up(x) = nextfloat(x)
I(x::T) where {T<:AbstractFloat} = I{T}(x, x)
Base.convert(::Type{I{T}}, x::Real) where {T} = I{T}(T(x), T(x))   # used with exactly representable numbers only
Base.promote_rule(::Type{I{T}}, ::Type{S}) where {T,S<:Union{Int,Float64}} = I{T}
Base.:+(a::I{T}, b::I{T}) where {T} = I{T}(dn(a.l + b.l), up(a.h + b.h))
Base.:-(a::I{T}, b::I{T}) where {T} = I{T}(dn(a.l - b.h), up(a.h - b.l))
Base.:-(a::I{T}) where {T} = I{T}(-a.h, -a.l)
function Base.:*(a::I{T}, b::I{T}) where {T}
    p, q, r, s = a.l * b.l, a.l * b.h, a.h * b.l, a.h * b.h
    I{T}(dn(min(p, q, r, s)), up(max(p, q, r, s)))
end
function Base.:/(a::I{T}, b::I{T}) where {T}
    (b.l > 0 || b.h < 0) || error("division by an interval containing zero")
    p, q, r, s = a.l / b.l, a.l / b.h, a.h / b.l, a.h / b.h
    I{T}(dn(min(p, q, r, s)), up(max(p, q, r, s)))
end
for op in (:+, :-, :*, :/)
    @eval Base.$op(a::I{T}, b::Union{Int,Float64}) where {T} = $op(a, convert(I{T}, b))
    @eval Base.$op(a::Union{Int,Float64}, b::I{T}) where {T} = $op(convert(I{T}, a), b)
end
sq(a::I{T}) where {T} =
    (p=a.l * a.l; q=a.h * a.h; I{T}(a.l <= 0 <= a.h ? zero(T) : max(dn(min(p, q)), zero(T)), up(max(p, q))))
Base.sqrt(a::I{T}) where {T} = (a.l >= 0 || error("sqrt"); I{T}(max(dn(sqrt(a.l)), zero(T)), up(sqrt(a.h))))
hull(a::I{T}, b::I{T}) where {T} = I{T}(min(a.l, b.l), max(a.h, b.h))
meet(a::I{T}, b::I{T}) where {T} = (l=max(a.l, b.l); h=min(a.h, b.h); l <= h || error("empty intersection"); I{T}(l, h))
mag(a) = max(abs(a.l), abs(a.h))
mid(a) = (a.l + a.h) / 2
pos(a::I{T}) where {T} = I{T}(max(a.l, zero(T)), max(a.h, zero(T)))
sf(a::G) = F(dn(Float64(a.l)), up(Float64(a.h)))          # Float64 rounds to nearest, so one step covers it
big_(x::Float64) = I(BigFloat(x))
const Z = I(0.0)
"exp for |x|<=8, from the Taylor series of exp(x/16) with a geometric tail"
function ex(x::G)
    y = x / 16
    mag(y) <= 1 / 2 || error("exp range")
    s = convert(G, 1)
    t = s
    for j in 1:60
        t = t * y / j
        s = s + t
    end
    r = mag(t)
    s = s + G(-r, r)                                  # tail < |t|*(1/2+1/4+...)
    for _ in 1:4
        s = s * s
    end
    s
end

# ---------- the ball ----------
"S(r)=sum (-1)^j (k r/2)^(2j)/(j! (nu+1)_j) at x=k^2 and its r derivative"
function bess(nu2::Int, x::G, r::G; J=90)    # nu=nu2/2
    q = x * r * r / 4
    t = convert(G, 1)
    s = t
    d = convert(G, 0)
    for j in 1:J
        t = -(t * q) / (j * (convert(G, nu2) / 2 + j))
        s = s + t
        d = d + t * (2 * j)
    end
    e = mag(t)
    mag(q) < J * J / 4 || error("series range")
    s + G(-e, e), (d + G(-4J * e, 4J * e)) / r
end
"""First zero k of J_nu. A sign + at a and - at b puts an odd number of zeros below b. The radial equation
w''=((nu^2-1/4)/r^2-k^2)w and Poincare put the third zero at k>=2 pi+sqrt(pi^2+nu^2-1/4),
so b below that bound suffices."""
function firstzero(nu2::Int)
    f(k) = bess(nu2, I(k) * I(k), convert(G, 1))[1]
    a = big(2.0)
    f(a).l > 0 || error("start")
    while f(a + big(0.125)).l > 0
        a += big(0.125)
    end
    b = a + big(0.125)
    f(b).h < 0 || error("sign")
    Float64(b) < 2 * 3.14159 + sqrt(3.14159^2 + nu2^2 / 4 - 0.25) - 1e-3 || error("third zero")
    for _ in 1:245
        m = (a + b) / 2
        v = f(m)
        if v.l > 0
            a = m
        elseif v.h < 0
            b = m
        else
            break
        end
    end
    G(a, b)
end
"polynomial with a uniform tail bound on |y|<=1 for value and derivative"
struct Poly
    c::Vector{F}
    t::Float64
end
function ev(p::Poly, y::F)
    s = p.c[end]
    for j in (length(p.c)-1):-1:1
        s = s * y + p.c[j]
    end
    s + F(-p.t, p.t)
end
"move negligible coefficients into the tail, which also covers two derivatives"
function trim(p::Poly)
    n = length(p.c)
    t = 0.0
    while n > 4 && t + n^2 * mag(p.c[n]) < 1e-17
        t += n^2 * mag(p.c[n])
        n -= 1
    end
    Poly(p.c[1:n], p.t + 1.01t)
end
der(p::Poly) = Poly([p.c[j+1] * j for j in 1:(length(p.c)-1)], p.t)
"value on a cell by the mean value form"
mv(p::Poly, q::Poly, y::F) = (m=mid(y); meet(ev(p, I(m)) + ev(q, y) * (y - m), ev(p, y)))
struct Ball
    d::Int
    A1::F
    B1::F
    D0::F
    H0::F
    A::NTuple{3,Poly}
    N::NTuple{3,Poly}
    B::NTuple{2,Poly}
    S0::NTuple{3,Poly}
    S1::NTuple{3,Poly}
    cg::F
end
function ball(d)
    N = d - 1
    J = 220
    k0 = firstzero(d - 2)
    k1 = firstzero(d)
    x0, x1 = k0 * k0, k1 * k1
    # Taylor coefficients at r=1 of phi and psi, with phi(1)=psi(1)=0 and slope -1, from the radial equations
    f = [convert(G, 0), convert(G, -1)]
    h = copy(f)
    g(v, j) = j < 0 ? convert(G, 0) : v[j+1]
    for j in 0:J
        push!(f, -(g(f, j + 1) * (j * (j + 1) + N * (j + 1)) + x0 * (g(f, j) + g(f, j - 1))) / ((j + 2) * (j + 1)))
        push!(
            h,
            -(
                g(h, j + 1) * (2j * (j + 1) + N * (j + 1)) +
                g(h, j) * (j * (j - 1) + N * j - N) +
                x1 * (g(h, j) + 2 * g(h, j - 1) + g(h, j - 2))
            ) / ((j + 2) * (j + 1)),
        )
    end
    # phi=S0(r)/|S0'(1)| and psi=r S1(r)/|(r S1)'(1)| are entire. On |y|=4, |r|<=5, so the series with positive terms
    # bounds them by M and Cauchy gives |coefficient j|<=M/4^j.
    one_ = convert(G, 1)
    s0 = bess(d - 2, x0, one_)
    s1 = bess(d, x1, one_)
    n0 = -s0[2]
    n1 = -(s1[1] + s1[2])
    grow(nu2, x) = (
        q=x * 25 / 4;
        t=one_;
        s=t;
        for j in 1:200
            t = t * q / (j * (convert(G, nu2) / 2 + j))
            s = s + t
        end;
        s + t
    )
    Mx = max((grow(d - 2, x0) / n0).h, (5 * grow(d, x1) / n1).h)
    tail = Float64(Mx * big(2.0)^(-J + 8))
    tail < 1e-14 || error("tail")
    a = [-f[j+2] for j in 0:(J-3)]
    b = [-h[j+2] for j in 0:(J-3)]          # A=phi/(1-r), B=psi/(1-r)
    # The first two coefficients of A and B agree exactly: 1 and -N/2, by the two equations at r=1.
    (abs(mid(a[2]) + N / 2) < 1e-60 && abs(mid(b[2]) + N / 2) < 1e-60) || error("second coefficient")
    a[1] = b[1] = one_
    a[2] = b[2] = -convert(G, N) / 2
    nn = [a[j+2] - b[j+2] for j in 1:(J-4)]
    P(c) = trim(Poly(sf.(c), tail))
    D3(c) = (p=P(c); q=der(p); (p, q, der(q)))
    # centre: S0, S1 as polynomials in v=r^2, used for v<=.36
    ser(nu2, x) = (
        t=one_;
        c=[t];
        for j in 1:60
            t = -(t * x) / (4 * j * (convert(G, nu2) / 2 + j))
            push!(c, t)
        end;
        c
    )
    c0, c1 = ser(d - 2, x0), ser(d, x1)
    t2 = Float64(mag(c0[end]) + mag(c1[end])) * 1e3
    pc(c) = (p=trim(Poly(sf.(c), t2)); q=der(p); (p, q, der(q)))
    A1, B1 = sf(x0), sf(x1 - x0)
    D0 = sf(x1 - x0 - N)
    H0 = sf((x1 - x0 - N) / 3)
    H1 = sf(nn[1] * 2)
    meet(H0, H1)   # identity: D0=3H0
    Ball(d, A1, B1, D0, H0, D3(a), D3(nn), D3(b)[1:2], pc(c0), pc(c1), sf(n0 / n1))
end

# ---------- weights ----------
const KI = [0, 0.025, 0.07, 0.14, 0.3, 0.6, 0.82, 0.95, 1.1]
const KP = [0, 0.02, 0.05, 0.09, 0.13, 0.17, 0.21, 0.25, 0.29, 0.34]
const KY = [0, 0.025, 0.05, 0.08, 0.12, 0.16, 0.2, 0.25, 0.3]
const KG = [0, 0.03, 0.07, 0.12, 0.17, 0.22, 0.28, 0.36, 0.5]
const WS = Dict(
    4 => "3.8319 1.0115 1.0665 1.1187 1.1245 1.1245 1.1245 1.1245 1.1245 0.8888 0.7538 0.6169 0.5142 0.4351 0.3730 0.3233 0.2829 0.2422 0.9983 0.9817 0.9437 0.8669 0.7695 0.6624 0.5309 0.4163 0 0 0 0 0 0 0 0 0.7417",
    5 => "3.8319 1.0445 1.1496 1.1903 1.1908 1.1908 1.1908 1.1908 1.1908 0.8934 0.7628 0.6289 0.5274 0.4486 0.3863 0.3361 0.2951 0.2535 0.9963 0.9745 0.9262 0.8318 0.7157 0.5929 0.4497 0.3329 0 0 0 0 0 0 0 0 0.8828",
    6 => "4.0202 0.9974 0.9842 0.9566 0.9333 0.9327 0.9327 0.9327 0.9327 0.8734 0.7243 0.5783 0.4724 0.3931 0.3322 0.2844 0.2463 0.2085 0.9946 0.9778 0.9435 0.8776 0.7947 0.7027 0.5864 0.4801 0 0 0 0 0 0 0 0 0.6746",
    7 => "3.2468 0.9743 0.9945 0.9124 1.0756 1.2315 1.3733 1.5140 1.2380 0.7423 0.6928 0.6907 0.7975 0.1791 0.3677 0.2808 0.4522 0.1737 0.9843 0.9813 0.8854 0.7185 0.6417 0.5681 0.4331 0.2955 0.0867 -0.1356 -0.1986 -0.0690 0.0245 -0.0784 -0.1215 -0.0032 0.9861",
    8 => "3.1354 0.9652 0.9274 0.9615 0.9784 0.7922 1.3094 1.7476 0.9382 1.1057 1.0462 0.4387 0.4525 0.4020 0.3025 0.4047 0.3238 0.1191 0.9751 0.8939 0.7781 0.6858 0.5644 0.5270 0.4063 0.3074 -0.0651 -0.1833 -0.0154 0.0991 -0.0976 -0.0342 -0.1599 -0.0007 0.8042",
    9 => "3.0541 1.0121 0.9836 0.9361 0.8989 0.9496 0.6858 0.8792 0.4761 0.9161 0.9187 0.8922 0.6025 0.4947 0.4382 0.3298 0.2928 0.2275 0.9360 0.8652 0.7635 0.6244 0.5036 0.4097 0.3441 0.2850 0.2873 -0.1593 0.1636 0.1253 -0.0424 -0.0139 -0.1439 -0.0722 0.8143",
    10 => "3.0206 1.0163 0.9905 0.9474 0.8924 0.8228 0.8920 0.9333 1.3703 0.9763 1.0104 1.0305 0.8075 0.4729 0.4310 0.3811 0.3185 0.1599 0.9418 0.8680 0.7713 0.6557 0.5656 0.5093 0.4810 0.1738 -0.0453 -0.1418 0.0708 0.1741 -0.0307 0.3515 -0.1544 -0.0174 0.8569",
    11 => "3.0562 1.0161 0.9818 0.9268 0.8491 0.8091 0.7914 1.1850 1.1570 0.9229 1.1082 1.1768 0.9474 0.6635 0.4371 0.3389 0.3340 0.1702 0.9184 0.8027 0.6525 0.4607 0.3104 0.1946 0.1227 0.1439 -0.0137 -0.3860 -0.0441 0.2795 -0.1064 0.0780 -0.0306 0.1296 0.7890",
    12 => "3.0651 1.0190 0.9577 0.8985 0.8240 0.7797 0.6669 1.0889 0.6704 0.8957 0.9763 0.7938 0.6013 0.4898 0.3588 0.3350 0.3915 0.2814 0.9044 0.7721 0.6189 0.4264 0.2715 0.1704 0.1039 0.1317 -0.0459 -0.1728 0.0899 0.0399 0.1206 0.0082 -0.1067 0.0652 0.7690",
    13 => "3.0507 1.0053 0.9327 0.8426 0.7537 0.6188 0.5650 1.3154 0.3340 1.1515 1.1713 0.9948 0.6244 0.4375 0.3166 0.3839 0.2119 0.1621 0.9075 0.7684 0.5892 0.3861 0.2337 0.1369 0.1037 0.1237 -0.1503 -0.1351 0.1256 0.0310 0.1144 0.1011 -0.1244 -0.0494 0.7932",
    14 => "3.0596 0.9899 0.9045 0.8065 0.7082 0.7064 0.8117 0.5639 0.7722 1.0132 1.0103 1.0474 0.7449 0.3188 0.4324 0.3713 0.1813 0.0919 0.9003 0.7474 0.5536 0.3375 0.1834 0.1058 0.1218 0.1420 0.0873 -0.2624 0.0970 -0.1178 0.0637 0.1276 0.0858 -0.0456 0.7512",
)
const W15 = "3.076 0.9867 0.8978 0.8125 0.7573 0.7700 0.7758 0.3906 0.4051 1.0846 1.3115 1.5682 1.8639 1.3072 1.8434 1.3473 0.7598 0.2690 0.8952 0.7283 0.5225 0.2931 0.1553 0.1144 0.1365 0.1439 6.0191 4.4820 6.0262 4.2822 2.8631 1.6049 0.9508 0.5763 0.8352"
const W16 = "3.055000 0.900157 0.779922 0.691163 0.632125 0.616742 0.731926 0.335792 0.439844 1.173934 1.343775 1.622685 1.868642 1.800825 1.624156 1.352298 0.704712 0.186906 0.796610 0.607236 0.414498 0.226004 0.130828 0.119727 0.145165 0.168677 4.774184 5.008102 4.961959 3.601585 2.504088 1.581404 0.756926 0.519194 0.717881"
"cubic Hermite interpolation with freely chosen floating slopes, constant beyond the last knot"
struct Spline
    U::Vector{Float64}
    v::Vector{Float64}
    s::Vector{Float64}
end
function Spline(U, v)
    n = length(U)
    h = diff(U)
    d = diff(v) ./ h
    s = zeros(n)
    for i in 2:(n-1)
        d[i] * d[i-1] > 0 && (a=2h[i] + h[i-1]; b=h[i] + 2h[i-1]; s[i]=(a + b) / (a / d[i-1] + b / d[i]))
    end
    e(h0, h1, d0, d1) = (
        t=((2h0 + h1) * d0 - h0 * d1) / (h0 + h1);
        if t * d0 <= 0
            0.0
        elseif (d0 * d1 <= 0 && abs(t) > 3abs(d0))
            3d0
        else
            t
        end
    )
    s[1] = e(h[1], h[2], d[1], d[2])
    s[n] = e(h[n-1], h[n-2], d[n-1], d[n-2])
    Spline(U, v, s)
end
"(f, f', (f-f(0))/u) on [a,b], a cell between consecutive knots"
function ev(p::Spline, a::Float64, b::Float64)
    k = searchsortedlast(p.U, a)
    u = F(a, b)
    v0 = I(p.v[1])
    if k == length(p.U)
        v = I(p.v[end])
        return v, Z, (v - v0) / u
    end
    b <= p.U[k+1] || error("knot")
    H = I(p.U[k+1]) - p.U[k]
    S = (I(p.v[k+1]) - p.v[k]) / H
    s0, s1 = I(p.s[k]), I(p.s[k+1])
    c2 = (3 * S - 2 * s0 - s1) / H
    c3 = (s0 + s1 - 2 * S) / sq(H)
    val(t) = I(p.v[k]) + t * (s0 + t * (c2 + t * c3))
    d1(t) = s0 + t * (2 * c2 + t * (3 * c3))
    d2(t) = 2 * c2 + 6 * (t * c3)
    t = u - p.U[k]
    t = F(max(t.l, 0.0), t.h)
    m = mid(t)
    r = t - m
    g = meet(d1(I(m)) + r * d2(t), d1(t))
    f = meet(val(I(m)) + r * g, val(t))
    f, g, k == 1 ? s0 + t * (c2 + t * c3) : (f - v0) / u
end

# ---------- coefficients on one side of the sphere ----------
struct Side
    u::Vector{Float64}
    X0::Vector{Float64}
    F1::Vector{F}
    V::Vector{F}
    tau::Vector{F}
    ap::Vector{F}
    e::Int
    a0::Float64
end
mul(u, a, b) = a + b + u * a * b                                            # (1+ua)(1+ub)=1+u*mul
isq(u, a) = (r=sqrt(1 + u * a); -a / (r * (1 + r)))                           # (1+ua)^(-1/2)=1+u*isq
function mesh(top, h, knots)
    x = [0.0]
    while x[end] < top
        push!(x, ceil((x[end] + h * (1 + x[end])) * 2.0^30) / 2.0^30)
    end
    sort(unique(vcat(x, knots)))
end
"enclosures of e^-u, e1=(1-e^-u)/u, 1/u-1/(e^u-1), (1-e1)/u, all decreasing, at the mesh points"
function expo(u::Float64)
    u == 0 && return I(1.0), I(1.0), I(0.5), I(0.5)
    U = big_(u)
    e = ex(-U)
    sf(e), sf((1 - e) / U), sf(1 / U - e / (1 - e)), sf((1 - (1 - e) / U) / U)
end
span(a::F, b::F) = F(b.l, a.h)                                      # for a decreasing function on [u0,u1]
par(d) = parse.(Float64, split(
    if d == 15
        W15
    elseif d == 16
        W16
    else
        WS[d]
    end,
))
struct Data
    b::Ball
    q::Vector{Float64}
    k0::F
    k2::F
    y0::F
    be::F
    sp::NTuple{4,Spline}
end
function Data(b::Ball, q)
    M = I(q[1])
    (M.l > 3 && q[end] > 0) || error("weights")
    M, b0 = sf(I(BigFloat(q[1]))), I(q[end])
    y0 = M / b.D0
    Data(
        b,
        q,
        sqrt(3 / M),
        3 / M,
        y0,
        1 + b0 * y0,
        (Spline(KI, [1; q[2:9]]), Spline(KP, [1; q[10:18]]), Spline(KY, [1; q[19:26]]), Spline(KG, [q[27:34]; 0.0])),
    )
end
Pq(d) = (N=d - 1; I(Float64((N - 1)^2)) / 4)                             # P+1/4=(rho-1/2)^2
function inside(D::Data, h)
    b = D.b
    d = b.d
    N = d - 1
    u = mesh(3.0, h, KI)
    n = length(u) - 1
    ee = expo.(u)
    X0 = zeros(n)
    F1, V, tau, ap = [Vector{F}(undef, n) for _ in 1:4]
    c1 = D.sp[1]
    Threads.@threads for i in 1:n
        U = F(u[i], u[i+1])
        r = span(ee[i][1], ee[i+1][1])
        E = sq(r)
        Y, Yu, Y1 = ev(c1, u[i], u[i+1])
        if u[i] < 0.6     # expansions at the sphere, y=r-1=-u*e1
            e1 = span(ee[i][2], ee[i+1][2])
            m = span(ee[i][3], ee[i+1][3])
            y = meet(F(dn(ee[i+1][1].l - 1), min(up(ee[i][1].h - 1), 0.0)), -(U * e1))
            A, dA = mv(b.A[1], b.A[2], y), mv(b.A[2], b.A[3], y)
            NN, dN = mv(b.N[1], b.N[2], y), mv(b.N[2], b.N[3], y)
            Gq = NN / A
            gm = sq(y) * Gq
            g = 1 - gm
            W = sq(g)
            dG = dN / NN - dA / A               # 1-g=y^2 Gq, dG=(log Gq)'
            P1 = sq(e1) * Gq * (1 + g)
            p = pos(sq(U) * P1)
            om = U * (r * e1 * Gq * (2 + y * dG) / g)
            # W*omega/p=(1-u m)(1-u^2 q)(1-u e1 t)/u
            q = sq(e1) * Gq / (1 + g)
            w1 = mul(U, mul(U, -m, -(U * q)), -(e1 * dG / 2))
            F1[i] = w1 - m - r * dA / A - I(Float64(N)) / 2 + 1 / I(2.0)
            # p t/(H0 y0 u^2)=1+u*z: factors e1^2, (N/N0)/A, 1-u^2 e1^2 Gq/2 and t/y0
            e2 = span(ee[i][4], ee[i+1][4])
            N0 = b.N[1].c[1]
            n1 = (u[i] < 0.02 ? shift(b.N[1], y) / N0 : (NN / N0 - 1) / y)
            a1 = (u[i] < 0.02 ? shift(b.A[1], y) : (A - 1) / y)
            z = mul(U, mul(U, -e2, -e2), -(e1 * (n1 - a1) / A))
            z = mul(U, z, -(U * sq(e1) * Gq / 2))
            z = mul(U, z, Y1 + U * P1 / D.y0)
            ap[i] = mul(U, -(U * (sq(e1) * Gq * (1 + g))), isq(U, z))                  # W=1-u^2 P1
            t = p + D.y0 * Y
            u[i] > 0.02 && (
                ap[i]=meet(ap[i], W / (D.k0 * sqrt(p * t)) - 1 / U);
                F1[i]=meet(F1[i], W * om / p + 1 / U - m - r * dA / A - I(Float64(N)) / 2 + 1 / I(2.0) - 2 / U)
            )
        else
            v = E
            s0, s1 = mv(b.S0[1], b.S0[2], v), mv(b.S1[1], b.S1[2], v)
            l0 = 2 * v * mv(b.S0[2], b.S0[3], v) / s0
            l1 = 2 * v * mv(b.S1[2], b.S1[3], v) / s1
            g = b.cg * r * s1 / s0
            W = sq(g)
            p = 1 - W
            om = 1 + l1 - l0
            t = p + D.y0 * Y
            F1[i] = W * om / p - l0 - I(Float64(N)) / 2 + 1 / I(2.0) - 2 / U
            ap[i] = W / (D.k0 * sqrt(p * t)) - 1 / U
        end
        t.l > 0 && p.l >= 0 || error("t inside")
        V[i] = vee(D, E, W, om, D.y0 * Yu + 2 * W * om, t)
        tau[i] = W / t
    end
    Side(u, X0, F1, V, tau, ap, 1, 0.0)
end
shift(p::Poly, y) = (
    s=p.c[end];
    for j in (length(p.c)-1):-1:2
        s = s * y + p.c[j]
    end;
    s + F(-p.t, p.t)
)      # (p(y)-p(0))/y
vee(D, E, W, om, td, t) =
    Pq(D.b.d) - D.b.A1 * E +
    ((D.b.B1 * E - (D.b.d - 1)) * W - W * sq(om) - D.b.A1 * E * sq(t + W - D.be) / (4 * D.be)) / t - sq(td / (2 * t))
function outside(D::Data, h)
    b = D.b
    d = b.d
    N = d - 1
    u = mesh(1.0, h, vcat(KP, KY, KG))
    n = length(u) - 1
    eb = [sf(ex(2 * big_(x))) for x in u]
    et = [x == 0 ? I(2.0) : sf((ex(2 * big_(x)) - 1) / big_(x)) for x in u]
    X, mm, rs = [Vector{F}(undef, n) for _ in 1:3]
    V, tau, ap = [Vector{F}(undef, n) for _ in 1:3]
    for i in 1:n
        U = F(u[i], u[i+1])
        E = F(eb[i].l, eb[i+1].h)
        Et = F(et[i].l, et[i+1].h)
        Y, Yu, Y1 = ev(D.sp[3], u[i], u[i+1])
        g2, gu, _ = ev(D.sp[4], u[i], u[i+1])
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
        d1 = b.B1 * Et / b.D0                                            # Delta/D0=1+u d1
        mm[i] = (3 * (d1 * W + U * w2 - p1) - Pu) / P
        rs[i] =
            Pq(d) - b.A1 * E - sq(Pu / (2 * P)) - (W * sq(o1) + b.A1 * E * sq(U) * sq(b.H0 * P + w2) / 4) / (b.H0 * P)
        t = D.y0 * Y
        V[i] = vee(D, E, W, U * o1, D.y0 * Yu, t)
        tau[i] = W / t
        ap[i] = u[i] < 0.05 ? mul(U, U * w2, isq(U, mul(U, Y1, p1))) : (W / sqrt(P * Y) - 1) / U
    end
    a0 = -mm[1].l / 4 + 0.05
    X0 = similar(u, n)
    for i in 1:n
        c = mm[i] + 4 * I(a0)
        (i > 1 || c.l > 0) || error("pole")
        x = (c / (i == 1 ? I(u[2]) : F(u[i], u[i+1]))).l
        i == 1 && (x = dn(c.l / u[2]))
        X0[i] = (I(x) + rs[i] - sq(I(a0))).l
    end
    Side(u, X0, fill(I(-a0), n), V, tau, ap, -1, a0)
end

# ---------- scalar tests ----------
"lower barrier p'<=f-p^2 in the direction of travel over the given cells"
function barrier(f, u, cells, p)
    for i in cells
        h = I(u[i+1]) - u[i]
        a = f[i].l
        q = p
        for _ in 1:6
            q = p + h.l * (a - max(p * p, q * q)) - 1e-13 * (1 + abs(p))
        end
        s = dn(a - up(max(p * p, q * q)))
        q <= dn(p + min(dn(h.l * s), dn(h.h * s))) || return -Inf
        p = q
        p > -1e6 || return -Inf
    end
    p
end
function tailin(D::Data, u)     # r in [0,e^-u]
    b = D.b
    d = b.d
    N = d - 1
    r = F(0.0, expo(u)[1].h)
    v = sq(r)
    s0, s1 = ev(b.S0[1], v), ev(b.S1[1], v)
    l0 = 2 * v * ev(b.S0[2], v) / s0
    l1 = 2 * v * ev(b.S1[2], v) / s1
    g = b.cg * r * s1 / s0
    W = sq(g)
    p = 1 - W
    om = 1 + l1 - l0
    t = p + D.y0 * D.sp[1].v[end]
    p.l > 0 || error("centre")
    (
        f=W * om / p - l0 - I(Float64(N)) / 2 + 1 / I(2.0),
        V=vee(D, v, W, om, 2 * W * om, t),
        tau=W / t,
        cp=W / (D.k0 * sqrt(p * t)),
    )
end
function tailout(D::Data, u)
    b = D.b
    E = sf(ex(2 * big_(u))).l
    ph = b.H0 * D.sp[2].v[end] * sq(I(KP[end]))
    t = D.y0 * D.sp[3].v[end]
    (
        E=E,
        ph=ph,
        t=t,
        BA=b.B1 / ph - b.A1 * (1 + ph / 4),
        BV=b.B1 / t - b.A1 * (1 + sq(t + 1 - D.be) / (4 * D.be * t)),
        u=u,
    )
end
function scalars(D, A, B, ti, to)
    d = D.b.d
    N = d - 1
    x2(t) = 2 * d - 4 * t - sq(pos(t - (I(Float64(d)) / 2 + 1)))
    res = Dict{String,Float64}()
    n, m = length(A.V), length(B.V)
    for (nm, k) in (("R0", t -> Z), ("R1", t -> N - 2 * t), ("R2", x2))
        fi = [A.V[i] + k(A.tau[i]) for i in 1:n]
        fo = [B.V[i] + k(B.tau[i]) for i in 1:m]
        rt = 1 / to.t
        ok = (ti.V + k(ti.tau)).l >= 0 && to.BV.l > 0 && (to.BV * to.E + Pq(d) - N * rt + k(rt)).l > 0
        p = ok ? barrier(fo, B.u, m:-1:1, 0.0) : -Inf
        if nm == "R0"
            s = searchsortedfirst(A.u, 0.3)
            p = barrier(fi, A.u, 1:(s-1), p)
            q = barrier(fi, A.u, n:-1:s, 0.0)
            res[nm] = min(p, q) > -Inf ? 1.0 : -Inf
        else
            res[nm] = dn(p + barrier(fi, A.u, n:-1:1, 0.0))
        end
    end
    res
end
# ---------- pairs ----------
"(r1+Lq)(r2+Lq)>L e with positive factors at L. With all=true also at every larger L"
function good(r1, r2, q, e, L, all)
    Lq = I(L) * q
    a = I(r1) + Lq
    b = I(r2) + Lq
    (a.l > 0 && b.l > 0) || return false
    (I(a.l) * b.l - I(L) * e).l > 0 || return false
    all || return true
    q > 0 || return false
    (I(2L) * q * q + I(q) * (I(r1) + r2) - e).l >= 0            # the quadratic in L is convex and increasing from L on
end
struct Pair_
    L::Float64
    ex::Float64
    kd::Float64
    all::Bool
end   # square uses L, ex is added to both diagonals, kd*tau
"""lower bounds of both diagonal remainders without L q, the mixed one over sqrt(L) k0, and q,
for affine gam,J,c on a cell"""
function residual(D, x, F1, V, ap, u0, u1, s0, s1)
    h = I(u1) - u0
    H(j) = F(min(s0[j], s1[j]), max(s0[j], s1[j]))
    S(j) = (I(s1[j]) - s0[j]) / h
    g, J, c = H(1), H(2), H(3)
    dg, dJ, dc = S(1), S(2), S(3)
    gu = u0 == 0 ? dg : hull(I(s0[1]) / u0, I(s1[1]) / u1)
    Ju = u0 == 0 ? dJ : hull((I(s0[2]) - 1) / u0, (I(s1[2]) - 1) / u1)
    (dg + 4 * gu + (2 * F1 - g) * g + x).l,
    (dc - sq(c) + V).l, dJ + 2 * Ju - 2 * ap + J * (F1 - g - c),
    (1 - D.k2 * sq(J)).l
end
function sweep(D, S::Side, P, c0; check=true)
    g, J, c = 0.0, 1.0, c0
    n = length(S.V)
    k2 = mid(D.k2)
    L = P.L
    rL = sqrt(L * k2) * 1.0001
    for i in 1:n
        u0, u1 = S.u[i], S.u[i+1]
        h = u1 - u0
        x = P.ex == 0 ? S.X0[i] : dn(S.X0[i] + P.ex)
        F1 = S.F1[i]
        f, ap = mid(F1), mid(S.ap[i])
        vl = S.V[i].l + P.kd * S.tau[i].l + P.ex
        q = L * (1 - k2 * J * J)
        k1 = k3 = 0.0                       # room for the conditions at the centre and on the outer tail
        if check && S.e > 0 && u0 > 1.5
            k1 = k3 = 0.3 + 0.04sqrt(L)
        elseif check && S.e < 0 && u0 > 0.7
            k1 = 0.4 * (max(q, 0.0) + max(x + S.a0^2, 0.0))
            k3 = 0.4 * (max(q, 0.0) + max(vl, 0.0))
        end
        a = k1 - (x + q + (2 * f - g) * g)
        z = (
            u0 == 0 ? g + h * a / 5 : g + h * max((a - 4g / u1) / (1 + 4h / u1), a - 4g / u0),
            (J + h * (2 * ap - J * (f - g - c)) + 2h / u1) / (1 + 2h / u1),
            c + h * (c * c - vl - q + k3),
        )
        if check
            V = S.V[i] + P.kd * S.tau[i] + P.ex
            la = min(1.0, 0.5 * sqrt(L) * u1 + 0.01)
            ok = false
            k = 1.02
            s0 = (g, J, c)
            for _ in 1:16                                    # correct the proposal from the interval residuals
                r1, r2, w, q = residual(D, x, F1, V, S.ap[i], u0, u1, s0, z)
                if good(r1, r2, q, up(up(mag(w)^2) * D.k2.h), L, P.all)
                    ok = true
                    break
                end
                m = rL * mag(w) * k + 1e-9
                a1 = m / la - (r1 + L * q)
                a2 = m * la - (r2 + L * q)
                z = (
                    z[1] + h * max(a1, 0.0) / (u0 == 0 ? 5 : 1 + 4h / u1),
                    z[2] - h * mid(w) / (u0 == 0 ? 3 : 1 + 2h / u1),
                    z[3] + h * max(a2, 0.0),
                )
                k *= 1.1
            end
            ok || return (false, Float64(i), J, c)
        end
        g, J, c = z
        abs(g) < 1e4 && abs(c) < 1e4 && abs(J) < 1e3 || return (false, g, J, c)
    end
    (true, g, J, c)
end
"largest c(0) for which the floating sweep survives and ends negative"
function start(D, S, P)
    a, b = -300.0, 300.0
    for _ in 1:22
        m = (a + b) / 2
        s = sweep(D, S, P, m; check=false)
        (s[1] && s[4] < 0) ? (a = m) : (b = m)
    end
    a
end
function endin(D, P, t, s)
    _, g, J, c = s
    q = (1 - D.k2 * sq(I(J))).l
    w = -2 * t.cp + I(J) * (t.f - g - c)
    good(
        ((2 * t.f - g) * I(g) + P.ex).l,
        (t.V + P.kd * t.tau + P.ex - sq(I(c))).l,
        q,
        up(up(mag(w)^2) * D.k2.h),
        P.L,
        P.all,
    )
end
function endout(D, P, t, a0, s)
    _, g, J, c = s
    N = D.b.d - 1
    (t.BA.l > 0 && t.BV.l > 0) || return false
    q = (1 - D.k2 * sq(I(J))).l
    as = I(a0) + g
    iu = F(0.0, up(2 / t.u))
    px = iu - as
    w = -2 / (D.k0 * sqrt(t.ph * t.t)) + I(J) * (iu - as - c)
    good(
        (t.BA * t.E + Pq(D.b.d) - N / t.ph - sq(px) + P.ex).l,
        (t.BV * t.E + Pq(D.b.d) + (P.kd - N) / t.t - sq(I(c)) + P.ex).l,
        q,
        up(up(mag(w)^2) * D.k2.h),
        P.L,
        P.all,
    )
end
"degree zero of u outside: the first entry with L=0"
function axial(D, S::Side, t)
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
            a = k - (x + (2mid(f) - z) * z)
            z = u0 == 0 ? g + h * a / 5 : g + h * max((a - 4g / u1) / (1 + 4h / u1), a - 4g / u0)
            G = F(min(g, z), max(g, z))
            dg = (I(z) - g) / hh
            gu = u0 == 0 ? dg : hull(I(g) / u0, I(z) / u1)
            if (dg + 4 * gu + (2 * f - G) * G + x).l >= 0
                ok = true
                break
            end
            k = 4k + 1e-6
        end
        ok && abs(z) < 1e4 || return false
        g = z
    end
    (t.BA.l > 0) && (t.BA * t.E + Pq(D.b.d) - (D.b.d - 1) / t.ph - sq(F(0.0, up(2 / t.u)) - S.a0 - g)).l > 0
end
function verify(d; h=if d < 14
    1 / 2400
elseif d == 14
    1 / 9600
else
    1 / 19200
end, nmax=40, q=par(d), pr=true)
    t0 = time()
    D = Data(ball(d), q)
    t1 = time()
    A, B = inside(D, h), outside(D, h)
    ti, to = tailin(D, A.u[end]), tailout(D, B.u[end])
    t2 = time()
    r = scalars(D, A, B, ti, to)
    ax = axial(D, B, to)
    sh = d == 16 ? 10 : d - 2
    d == 16 && (nmax = 190)
    bad = fill(true, nmax)
    gap = fill(-Inf, nmax)
    Threads.@threads :dynamic for n in nmax:-1:1
        P = Pair_(n * (n + sh), n * (d - 2 - sh), 2sh, n == nmax)
        a, b = start(D, A, P), start(D, B, P)
        gap[n] = a + b
        for th in (0.43, 0.25, 0.12, 0.6, 0.05)
            c = a - th * (a + b)
            s = sweep(D, A, P, c)
            s[1] && endin(D, P, ti, s) || continue
            w = sweep(D, B, P, -c)
            w[1] && endout(D, P, to, B.a0, w) || continue
            bad[n] = false
            break
        end
    end
    ok = ax && all(v > 0 for v in values(r)) && !any(bad)
    pr && @printf(
        "d=%d %s  cells %d+%d  R1 %.4f  R2 %.4f  least pair gap %.3f  axial %s R0 %s  open degrees %s  %.1f s (ball %.1f, coefficients %.1f)\n",
        d,
        ok ? "PASS" : "OPEN",
        length(A.V),
        length(B.V),
        r["R1"],
        r["R2"],
        minimum(gap),
        ax,
        r["R0"] > 0,
        string(findall(bad)),
        time() - t0,
        t1 - t0,
        t2 - t1
    )
    ok, D, A, B, ti, to
end
function main(args)
    ds = [parse(Int, a) for a in args if all(isdigit, a)]
    isempty(ds) && (ds = collect(4:16))
    t = time()
    bad = 0
    for d in ds
        bad += !verify(d)[1]
    end
    # weights moved one dimension up, and one doubled exterior weight, must not pass
    if "control" in args || isempty(args)
        for (d, q) in ((15, par(14)), (17, par(15)), (8, (p=par(8); p[19:26] .*= 2; p)))
            r = try
                verify(d; q=q, h=1 / 4800, pr=false)[1]
            catch e
                e isa ErrorException || rethrow()
                false
            end    # only a refused interval step counts
            println("control in dimension ", d, r ? " PASSED, ERROR" : " fails as required")
            bad += r
        end
    end
    @printf("%s %.0f s\n", bad == 0 ? "PASS" : "FAIL", time() - t)
    exit(bad == 0 ? 0 : 1)
end
if abspath(PROGRAM_FILE) == (@__FILE__)
    main(ARGS)
end

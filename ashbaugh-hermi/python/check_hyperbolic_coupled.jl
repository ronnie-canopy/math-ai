# Second interval verification of the coupled ball comparison in hyperbolic space, dimensions 4 to 20 (the
# computer-assisted ranges of Theorem 4.5, label coupledall, of tex/every-index.tex, flat endpoint R=0 included in
# dimensions 4 to 15).
#
# Written from the paper. It uses the interval type, splines, scalar barrier and matrix sweep of
# check_flat_coupled.jl and check_spherical_coupled.jl, and no Python code or special function library. Only rows
# and weights are read, as data, from check_hyperbolic_coupled.py. Frequencies come from Taylor steps for
# v''=(c/sinh^2 r-K)v. The other ball functions are enclosed on each cell of radii by the comparison functions of
# the paper. Failed cells are bisected on a finer mesh.
#   julia --startup-file=no -t 8 python/check_hyperbolic_coupled.jl
#       all rows and controls, about three and a half minutes
#   julia --startup-file=no -t 4 python/check_hyperbolic_coupled.jl 9 10
#       selected dimensions
#   julia --startup-file=no -t 8 python/check_hyperbolic_coupled.jl quick
#       one cell from each row and the controls
include("check_spherical_coupled.jl")
# ---------- elementary functions ----------
dec(s) = sf(I(parse(BigFloat, s)))                          # a decimal constant, covered by the outward step of sf
const ET = [(
    e=ex(I(big(n) / 256));
    for _ in 1:3
        e = e * e
    end;
    sf(e)
) for n in 0:2000]                                      # e^(n/32)
"exp(x) for an exact x, |x|<=60. The reduction x-n/32 is exact"
function fexp(x::Float64)
    x < -60 && return F(0.0, 1e-26)
    a = abs(x)
    a <= 60 || error("exp")
    n = round(Int, 32a)
    y = I(a - n / 32)
    s = I(1.0)
    for j in 9:-1:1
        s = 1 + y * s / j
    end                         # |y|<=1/64, remainder below 1e-23
    s = (s + F(-1e-22, 1e-22)) * ET[n+1]
    x < 0 ? 1 / s : s
end
fexp(x::F) = F(fexp(x.l).l, fexp(x.h).h)
"E1=(1-e^-z)/z and E2=(1-E1)/z, both decreasing, at an exact z>=0"
function e12(z::Float64)
    if z < 0.5
        a = F(0.0, 1.0)
        for j in 18:-1:3
            a = 1 - a * I(z) / j
        end
        b = a / 2
        return 1 - b * z, b
    end   # E2=(1-z/3(1-z/4(...)))/2
    e = (1 - fexp(-z)) / z
    e, (1 - e) / z
end
e12(z::F) = (a=e12(max(z.l, 0.0)); b=e12(z.h); (F(b[1].l, a[1].h), F(b[2].l, a[2].h)))
"k=r coth r, sigma=(r/sinh r)^2, (1-sigma)/r^2 at a small interval r>=0"
function hyp(r::F)
    if r.h <= 1.05
        v = sq(r)
        p = q = F(-1e-15, 1e-15)                       # b_j<=3.3/pi^(2j), (2j-1)b_j v^(j-1)<1e-15 for j>20
        for j in 20:-1:1
            b = isodd(j) ? BF[j] : -BF[j]
            p = b + p * v
            q = b * (2j - 1) + q * v
        end
        return 1 + p * v, 1 - q * v, q
    end
    r.l >= 1 || error("hyp")
    e = fexp(-2 * r)
    o = 1 - e
    s = 4 * sq(r) * e / sq(o)
    r * (1 + e) / o, s, (1 - s) / sq(r)
end

# ---------- the scaled frequencies ----------
const CC = [1.0; [round(1.24^k * 2^20) / 2^20 for k in 1:12]]    # expansion points, ratio below 1.2401
"Taylor coefficients of 1/sinh^2 at c, from q=coth, q'=1-q^2"
const SC = [
    (
        z=ex(I(-big(c) / 2));
        e=z * z * z * z;
        q=[(1 + e) / (1 - e)];
        s=G[];
        for i in 0:59
            t = convert(G, 0)
            for j in 0:i
                t = t + q[j+1] * q[i-j+1]
            end
            i == 0 && (t = t - 1)
            push!(s, t)
            push!(q, -t / (i + 1))
        end;
        sf.(s)
    ) for c in CC
]
# sup of |1/sinh^2| on |z-c|<=.8c is at most csch^2(.2c)
const SM = [(e=fexp(-2 * (I(c) / 5)); up((4 * e / sq(1 - e)).h)) for c in CC]
"""The regular solution of v''=(c/sinh^2 r-K)v, c=nu(nu-1), at r=R, up to a positive factor, K=(A/R)^2.
Frobenius series up to r=1, then Taylor steps. The tails use |a_j|<=C 4^-j and |b_j|<=C 2^-j,
by induction from the recurrences."""
function regular(nu2::Int, A::Float64, R::Float64)
    nu = nu2 / 2
    c = nu * (nu - 1)
    y = R <= 1 ? sq(I(A)) : sq(I(A) / R)
    v = R <= 1 ? sq(I(R)) : I(1.0)
    J = 30
    g = Vector{F}(undef, J)
    p = v
    for i in 1:J
        g[i] = p * (c * BF[i] * (isodd(i) ? -(2i - 1) : 2i - 1))
        p = p * v
    end
    a = Vector{F}(undef, J + 1)
    a[1] = I(1.0)
    g[1] = g[1] - y
    for j in 1:J
        s = I(0.0)
        for i in 1:j
            s = s + g[i] * a[j-i+1]
        end
        a[j+1] = s / (2j * (2j + nu2 - 1))
    end
    # Sum (2i-1)b_i*4^i = 4/sin(2)^2-1 < 4, using sin(2)>0.9.
    (4 * (I(c) + y)).h <= 2 * (J + 1) * (2J + 1 + nu2) || error("range")
    C = maximum(mag(a[j+1]) * 4.0^j for j in 0:J) * 1.01
    s = t = I(0.0)
    for j in J:-1:0
        s = s + a[j+1]
        t = t + a[j+1] * (nu + 2j)
    end
    e = 2C * 4.0^(-J - 1)
    s = s + F(-e, e)
    R <= 1 && return s
    e *= nu + 2J + 2
    t = t + F(-e, e)
    k = 1
    N = 56
    b = Vector{F}(undef, N + 1)
    q = Vector{F}(undef, N + 1)
    while CC[k] < R
        x = CC[k]
        h = I(min(R, CC[k+1])) - x
        h2 = sq(h)
        yh = y * h2
        p = h2 * c
        for i in 1:N
            q[i] = p * SC[k][i]
            p = p * h
        end
        q[1] = q[1] - yh
        b[1] = s
        b[2] = h * t
        for n in 0:(N-2)
            z = I(0.0)
            for i in 0:n
                z = z + q[i+1] * b[n-i+1]
            end
            b[n+3] = z / ((n + 2) * (n + 1))
        end
        # Cauchy ratio 2h/(.8x) <= 5/8, so the weighted Taylor sum costs at most 8/3.
        h.h <= 0.25x && (4 * (c * h2 * SM[k] / 0.375 + yh)).h <= N * (N + 1) || error("step")
        C = maximum(mag(b[j+1]) * 2.0^j for j in 0:N) * 1.01
        s = z = I(0.0)
        for j in N:-1:0
            s = s + b[j+1]
            j > 0 && (z = z + b[j+1] * j)
        end
        e = C * 2.0^-N
        s = s + F(-e, e)
        e *= N + 4
        t = (z + F(-e, e)) / h
        k += 1
    end
    s
end
"approximate scaled frequencies on a grid of step 1/64, by continuation from the Bessel zeros"
const DR = 1 / 64
function guesses(d)
    [
        (
            nu2=d - 1 + 2n;
            a=[Float64(mid(firstz(d - 2 + 2n)))];
            z(A, R) = mid(regular(nu2, A, R));
            for i in 1:576
                R = i * DR
                x = if i == 1
                    a[1]
                elseif i == 2
                    a[2] * 2 - a[1]
                else
                    3a[i] - 3a[i-1] + a[i-2]
                end
                for _ in 1:3
                    f = z(x, R)
                    x -= f * 1e-5 / (z(x + 1e-5, R) - f)
                end
                push!(a, x)
            end;
            a
        ) for n in 0:1
    ]
end
const GU = Dict{Int,Vector{Vector{Float64}}}()
"certified enclosure of the scaled frequency of order nu=rho+n at R"
function freqh(d, n, R::Float64)
    R == 0 && return sf(firstz(d - 2 + 2n))
    nu2 = d - 1 + 2n
    i = clamp(floor(Int, R / DR), 1, 574)
    u = R / DR - i
    g = GU[d][n+1]
    x = if u < 0
        g[1] * (1 - R / DR) + g[2] * R / DR
    else
        (u - 1) * (u - 2) / 2 * g[i+1] - u * (u - 2) * g[i+2] + u * (u - 1) / 2 * g[i+3]
    end
    f = mid(regular(nu2, x, R))
    w = 1e-4
    x -= f * w / (mid(regular(nu2, x + w, R)) - f)
    w = 2e-9
    while !(regular(nu2, x - w, R).l > 0 && regular(nu2, x + w, R).h < 0)
        w *= 8
        w < 1e-4 || error("bracket")
    end
    nu = nu2 / 2
    bracket = F(dn(x - w), up(x + w))
    bracket.l > 0 && (bracket - 2 * PI_).h < sqrt(sq(PI_) + nu * (nu - 1) * hyp(I(R))[2]).l || error("frequency range")
    bracket
end
const PI_ = F(3.14159265358979, 3.1415926535898)
"A1 and B1 on the cell. Both squared scaled frequencies decrease in R"
function levels(d, Ra, Rb; sub=16)
    Ra == Rb == 0 && return (a=sf(sq(firstz(d - 2))); (a, sf(sq(firstz(d)) - sq(firstz(d - 2)))))
    r = [Ra + (Rb - Ra) * (k / sub) for k in 0:sub]
    r[end] = Rb
    all(diff(r) .> 0) || error("grid")
    a, b = [sq.(freqh.(d, n, r)) for n in 0:1]
    al, bh = F(a[end].l, a[1].h), F(Inf, -Inf)
    for i in 1:sub
        x = F(b[i+1].l, b[i].h) - F(a[i+1].l, a[i].h)
        bh = hull(bh, x)
    end
    al, bh
end
# ---------- weights and mesh of one row, independent of the radius ----------
struct HRow
    d::Int
    a::Float64
    b::Float64
    m::Int
    step::Float64
    node::Float64
    w::Vector{F}
    free::Bool
end
"node values: x, t=e^-x inside or e^x outside"
hmesh(top, h, k) = (
    x=[0.0];
    while x[end] < top
        push!(x, round((x[end] + h * (k / 2 + x[end])) * 2.0^30) / 2.0^30)
    end;
    x
)
struct Shape
    Y::Vector{F}
    Y1::Vector{F}
    Yx::Vector{F}
    T::F
    Tx::F
end      # y/y0, (y/y0-1)/x, derivative, bounds beyond the mesh
function Shape(x, v, m, q, w)
    n = length(x) - 1
    w2 = sq(w)
    z = [sq(I(s)) / w2 for s in x]
    e = [fexp(-s) for s in z]
    f = [e12(s)[1] for s in z]
    Y, Y1, Yx = [Vector{F}(undef, n) for _ in 1:3]
    for i in 1:n
        X = F(x[i], x[i+1])
        E = span(e[i], e[i+1])
        A = 1 - v + X * (m + q * X)
        Y[i] = v + A * E
        Y1[i] = (m + q * X) * E - (1 - v) * X / w2 * span(f[i], f[i+1])
        Yx[i] = (m + 2 * q * X - 2 * X / w2 * A) * E
    end
    Shape(Y, Y1, Yx, shapetail(I(x[end]), v, m, q, w)...)
end
ab(a::F) = I(mag(a))
pm(a) = F(-a, a)
"u^j exp(-u^2/w^2), j<=3, decreases for u^2>=3w^2/2"
function shapetail(x::F, v, m, q, w)
    w2 = sq(w)
    (sq(x) - 1.5 * w2).l > 0 || error("tail width")
    E = fexp(-(sq(x) / w2))
    A = ab(1 - v) + ab(m) * x + ab(q) * sq(x)
    v + pm((A * E).h), pm(((ab(m) + 2 * ab(q) * x + 2 * x / w2 * A) * E).h)
end
struct Grid
    x::Vector{Float64}
    t::Vector{F}
    t2::Vector{F}
    s::Shape
end
struct HData
    d::Int
    ns::Int
    ms::Int
    b::F
    cs::F
    a0::F
    M::F
    c0::F
    a1::F
    k0::F
    k2::F
    In::Grid
    Out::Grid
    ax::Vector{Float64}
    at::Vector{F}
    wp::F
    wo::NTuple{4,F}
    sm::Float64
end
function HData(r::HRow, h, Rh)
    b, c, a0, M, vm, vp, c0, wm, wp, mm, mp, qm, qp, a1 = r.w
    cs = c - 0.5
    (b.l > 0 && cs.l > 0 && a0.l > 0 && M.l > 3 && c0.l > 0 && wm.l > 0 && wp.l > 0) || error("weight parameters")
    k = 2 / (2 + Rh)
    x = hmesh(max(4.0, 3.2wm.h), h, k)
    t = [fexp(-s) for s in x]
    sm = 1.0
    while (sq(I(sm)) - 1.5 * sq(wp)).l <= 0
        sm += 0.125
    end
    y = hmesh(3.0, h, k)
    u = [fexp(s) for s in y]
    z = hmesh(4.6, h, k)
    HData(
        r.d,
        searchsortedfirst(x, r.node),
        searchsortedfirst(x, min(0.9, 0.42 + 0.05r.b)),
        b,
        cs,
        a0,
        M,
        c0,
        a1,
        sqrt(3 / M),
        3 / M,
        Grid(x, t, sq.(t), Shape(x, vm, mm, qm, wm)),
        Grid(y, u, sq.(u), Shape(y, vp, mp, qp, wp)),
        z,
        [fexp(s) for s in z],
        wp,
        (vp, mp, qp, wp),
        sm,
    )
end

# ---------- comparison functions ----------
"""X y'+j y=f(X,y) on [u0,u1]. side=1 lower, -1 upper. f(Y) bounds the right side over the cell for y in Y.
The comparison function g/j+(y0-g/j)(u0/X)^j is monotone, so it stays between its end values."""
function step(f, j, u0, u1, y0::Float64, side)
    q = I(u0) / u1
    p = q
    for _ in 2:j
        p = p * q
    end
    first_ = u0 == 0
    g = first_ ? 0.0 : y0
    e = 1e-9 + 1e-3 * abs(g)
    first_ && (e = 0.1)
    for k in 1:60
        Y = F(g - e, g + e)
        v = f(Y)
        s = side > 0 ? v.l : v.h
        isfinite(s) || error("ode")
        z = first_ ? I(s) / j : p * y0 + (1 - p) * I(s) / j
        y1 = side > 0 ? z.l : z.h
        a = first_ ? y1 : min(y0, y1)
        b = first_ ? y1 : max(y0, y1)
        a >= Y.l && b <= Y.h && return y1, a, b
        g = (a + b) / 2
        e = max((b - a) * 0.6 + 1e-9 + 1e-5 * abs(g), e * (k < 8 ? 0.5 : 1.3))
    end
    error("comparison step")
end
"the same for y'=f with straight lines on a cell of length h"
function line(f, h::F, y0::Float64, side)
    g = y0
    e = 1e-9 + 1e-3 * abs(g)
    for k in 1:60
        Y = F(g - e, g + e)
        v = f(Y)
        s = side > 0 ? v.l : v.h
        isfinite(s) || error("ode")
        z = y0 + h * I(s)
        y1 = side > 0 ? z.l : z.h
        a = min(y0, y1)
        b = max(y0, y1)
        a >= Y.l && b <= Y.h && return y1, a, b
        g = (a + b) / 2
        e = max((b - a) * 0.6 + 1e-9 + 1e-5 * abs(g), e * (k < 8 ? 0.5 : 1.3))
    end
    error("comparison line")
end
"lower barrier p'<=F-p^2-(C-jp)^2/Q along the direction of travel. The right side is concave in p"
@inline function low(p::Float64, Fi, J, C, Q, pair)
    pair || return (Fi - sq(I(p))).l
    (Fi - sq(I(p)) - sq(C - J * I(p)) / Q).l
end
function hbar(h::F, p::Float64, Fi, J, C, Q, pair)
    pair && !(Q.l > 0) && return -Inf
    a = low(p, Fi, J, C, Q, pair)
    g = a
    for _ in 1:14
        q = dn(p + dn(min(h.l * g, h.h * g)))
        b = min(a, low(q, Fi, J, C, Q, pair))
        b >= g && return (q > -1e6 ? q : -Inf)
        g = b - 1e-9 * abs(b) - 0.02 * abs(b - g)
    end
    -Inf
end

# ---------- the ball functions on one cell of radii ----------
extra(d, t) = 2 * d - 4 * t - sq(pos(t - (I(Float64(d)) / 2 + 1)))
struct Encl
    A1::F
    B1::F
    R2::F
    Rl::F
    Rh::F
    hl::NTuple{3,F}
    sR::F
    D0::F
    H0::F
    ka::Vector{F}
    si::Vector{F}
    W::Vector{F}
    p::Vector{F}
    om::Vector{F}
    lw::Vector{F}      # lw=w'/w without the pole -1/X
    zq::Vector{F}
    W1::Vector{F}
    P1::Vector{F}
    b1::Vector{F}                                  # divided differences for i<m
    E0::F
    tS::F
    tk::F
    tW::F
    tom::F
    tH::F
end
"mesh X of X=-s, t=e^-X, t2=t^2. For i<m use the expansions at the sphere"
function enclose(d::Int, X::Vector{Float64}, tt::Vector{F}, t2::Vector{F}, m::Int, Ra::Float64, Rb::Float64)
    n = length(X) - 1
    N = d - 1
    rho = N / 2
    P = rho * (rho - 1)
    Rl, Rh = I(Ra), I(Rb)
    A1, B1 = levels(d, Ra, Rb)
    R2 = F(sq(Rl).l, sq(Rh).h)
    hl, hh = hyp(Rl), hyp(Rh)
    sR = F(hh[2].l, hl[2].h)
    D0 = B1 - N * sR
    D0.l > 0 || error("D0")
    H0 = D0 / 3
    # curvature on the cells, r=R e^-x
    ka, si, K1 = [Vector{F}(undef, n) for _ in 1:3]
    a = hyp(Rl * tt[1])
    b = hyp(Rh * tt[1])
    for i in 1:n
        a1 = hyp(Rl * tt[i+1])
        b1 = hyp(Rh * tt[i+1])
        ka[i] = F(max(a1[1].l, 1.0), b[1].h)
        si[i] = F(b[2].l, min(a1[2].h, 1.0))
        K1[i] = F(max((sq(Rl) * b[3]).l, 0.0), (sq(Rh) * a1[3]).h)
        a, b = a1, b1
    end
    tK, tS = b[1].h, F(b[2].l, 1.0)
    tK1 = F(max((sq(Rl) * b[3]).l, 0.0), (sq(Rh) / 3).h)
    # centre: w'/w=rho-EH, omega=1-EZ
    E0 = F(0.0, t2[n+1].h)
    S = P * tK1 + A1
    Hl = dn((S / (N + 1)).l)
    Hu = up((S / (N + 1)).h) * (1 + 1e-9)
    for _ in 1:40
        (E0 * sq(I(Hu)) - (N + 1) * I(Hu) + S).h <= 0 && break
        Hu = up(((S + E0 * sq(I(Hu))) / (N + 1)).h) * (1 + 1e-9)
    end
    (E0 * sq(I(Hu)) - (N + 1) * I(Hu) + S).h <= 0 && Hl > 0 || error("centre H")
    H = F(Hl, Hu)
    T = N * tK1 + B1 - 2 * H
    z(Z) = (E0 * (sq(Z) + 2 * H * Z) - (N + 3) * Z + T)
    Zl, Zu = (T / (N + 3)).l, (T / (N + 3)).h
    for _ in 1:40
        (z(I(Zu)).h <= 0 && z(I(Zl)).l >= 0) && break
        q = (T + E0 * (sq(F(Zl, Zu)) + 2 * H * F(Zl, Zu))) / (N + 3)
        Zl, Zu = q.l - 1e-9 * mag(q), q.h + 1e-9 * mag(q)
    end
    z(I(Zu)).h <= 0 && z(I(Zl)).l >= 0 || error("centre Z")
    tH, tZ = H, F(Zl, Zu)
    HH, ZZ, T1, U1, V1 = [Vector{F}(undef, n) for _ in 1:5]
    hl_, hu, zl, zu = Hl, Hu, Zl, Zu
    for i in n:-1:m
        E = F(t2[i+1].l, t2[i].h)
        h = I(X[i+1]) - X[i]
        g = P * K1[i] + A1
        f = Y -> E * sq(Y) - (N + 1) * Y + g
        hl_, p, _ = line(f, h, hl_, 1)
        hu, _, q = line(f, h, hu, -1)
        HH[i] = F(p, q)
        g2 = N * K1[i] + B1 - 2 * HH[i]
        w = 2 * HH[i]
        f2 = Y -> E * (sq(Y) + w * Y) - (N + 3) * Y + g2
        zl, p, _ = line(f2, h, zl, 1)
        zu, _, q = line(f2, h, zu, -1)
        ZZ[i] = F(p, q)
    end
    # near the sphere
    tl = tu = ul = uu = vl = vu = 0.0
    Sg = I(0.0)
    Zq = I(0.0)
    sq_ = Vector{F}(undef, m)
    for i in 1:(m-1)
        x0, x1 = X[i], X[i+1]
        x = F(x0, x1)
        E = F(t2[i+1].l, t2[i].h)
        r = (I(x0) / x1)
        g = A1 * E - P * si[i]
        f = Y -> -1 - x * (Y + sq(Y) + g)
        tl, p, _ = step(f, 2, x0, x1, tl, 1)
        tu, _, q = step(f, 2, x0, x1, tu, -1)
        T1[i] = F(p, q)
        # (sigma-sigma_R)/X and (sqrt(sigma/sigma_R)-1)/X are averages of their derivatives over (0,X)
        g1 = 2 * (ka[i] - 1) * si[i]
        S1 = i == 1 ? g1 : r * Sg + (1 - r) * g1
        Sc = i == 1 ? g1 : hull(Sg, S1)
        Sg = S1
        g3 = (ka[i] - 1) * sqrt(si[i] / sR)
        Q1 = i == 1 ? g3 : r * Zq + (1 - r) * g3
        sq_[i] = i == 1 ? g3 : hull(Zq, Q1)
        Zq = Q1
        e1 = 2 * F(e12(2 * x1)[1].l, e12(2 * x0)[1].h)                         # (1-E)/X
        gg = 3 * (-(B1 * e1) - N * Sc) / D0
        w = 1 + 2 * T1[i]
        f3 = Y -> (o=1 + x * Y; gg - w * o + H0 * x * sq(o))
        ul, p, _ = step(f3, 4, x0, x1, ul, 1)
        uu, _, q = step(f3, 4, x0, x1, uu, -1)
        U1[i] = F(p, q)
        f4 = Y -> 2 * U1[i]
        vl, p, _ = step(f4, 3, x0, x1, vl, 1)
        vu, _, q = step(f4, 3, x0, x1, vu, -1)
        V1[i] = F(p, q)
    end
    WW, pp, om, lw = [Vector{F}(undef, n) for _ in 1:4]
    W1, P1, b1 = [Vector{F}(undef, m - 1) for _ in 1:3]
    Xm = I(X[m])
    L = H0 * sq(Xm) * (1 + Xm * F(vl, vu))
    L.l > 0 || error("log W")
    for i in 1:n
        x = F(X[i], X[i+1])
        E = F(t2[i+1].l, t2[i].h)
        if i < m
            q = H0 * x * (1 + x * V1[i])
            l = pos(q * x)
            W = fexp(-l)
            e1, e2 = e12(l)
            om[i] = pos(H0 * x * (1 + x * U1[i]))
            lw[i] = -T1[i]
            W1[i] = -q * e1
            P1[i] = V1[i] * e1 - q * e2
            (1 + x * P1[i]).l > 0 || error("p")
            p = meet(pos(1 - W), pos(H0 * sq(x) * (1 + x * P1[i])))
            b1[i] = mul(x, mul(x, W1[i], U1[i]), -P1[i] / (1 + x * P1[i]))
        else
            h = I(X[i+1]) - X[i]
            om[i] = 1 - E * ZZ[i]
            om[i].l > 0 || error("omega")
            L1 = L + 2 * h * om[i]
            W = F(fexp(-L1.h).l, fexp(-L.l).h)
            L = L1
            p = 1 - W
            p.l > 0 || error("p")
            lw[i] = rho - E * HH[i]
        end
        WW[i] = W
        pp[i] = p
    end
    Encl(
        A1,
        B1,
        R2,
        Rl,
        Rh,
        hl,
        sR,
        D0,
        H0,
        ka,
        si,
        WW,
        pp,
        om,
        lw,
        sq_,
        W1,
        P1,
        b1,
        E0,
        tS,
        F(1.0, tK),
        F(0.0, fexp(-L.l).h),
        1 - E0 * tZ,
        tH,
    )
end

# ---------- the test with g=1 outside ----------
function hcell(D::HData, Ra::Float64, Rb::Float64)
    d = D.d
    N = d - 1
    rho = N / 2
    P = rho * (rho - 1)
    G0 = D.In
    X = G0.x
    n = length(X) - 1
    m = D.ms
    k0, k2 = D.k0, D.k2
    e = enclose(d, X, G0.t, G0.t2, m, Ra, Rb)
    A1, B1, R2, Rl, Rh, hl, sR, D0, H0, ka, si = e.A1, e.B1, e.R2, e.Rl, e.Rh, e.hl, e.sR, e.D0, e.H0, e.ka, e.si
    hh = hyp(Rh)
    y0 = D.M * sR / D0
    c0 = D.c0 * y0
    be = 1 + c0
    F0, F1, F2, FP, Cc, Jc, Qc = [Vector{F}(undef, n) for _ in 1:7]
    for i in 1:n
        x = F(X[i], X[i+1])
        E = F(G0.t2[i+1].l, G0.t2[i].h)
        y = y0 * G0.s.Y[i]
        W, p, om = e.W[i], e.p[i], e.om[i]
        t = p + y
        t.l > 0 || error("t")
        den = 1 + D.a0 * sq(x)
        jj = (1 + D.a1 * x) / den
        j1 = (D.a1 - D.a0 * x) / den
        jx = (D.a1 * (1 - D.a0 * sq(x)) - 2 * D.a0 * x) / sq(den)
        if i < m
            v = mul(x, e.P1[i], G0.s.Y1[i] + x * (1 + x * e.P1[i]) * H0 / y0)
            a_ = mul(x, mul(x, e.zq[i], e.W1[i]), isq(x, v))
            C = k0 * (2 * a_ - 2 * j1 - jj * (e.b1[i] - e.lw[i] + ka[i] - 0.5) - jx)
            X[i] > 0.01 &&
                p.l > 0 &&
                (
                    C = meet(
                        C,
                        2 * sqrt(si[i]) * W / sqrt(p * t) -
                        k0 * (jj * (W * om / p + 1 / x - e.lw[i] + ka[i] - 0.5) + jx),
                    )
                )
        else
            C = 2 * sqrt(si[i]) * W / sqrt(p * t) - k0 * (jj * (W * om / p - e.lw[i] + ka[i] - 0.5) + jx)
        end
        V =
            P * si[i] - A1 * E + 0.25 + ((B1 * E - N * si[i]) * W - W * sq(om) - A1 * E * sq(y - c0) / (4 * be)) / t -
            sq((y0 * G0.s.Yx[i] + 2 * W * om) / (2 * t))
        tau_ = W / t
        Q = 1 - k2 * sq(jj)
        F0[i] = V
        F1[i] = V + si[i] * (N - 2 * tau_)
        F2[i] = V + si[i] * extra(d, tau_)
        FP[i] = V + 2 * (d - 2) * tau_ * si[i] + N * si[i] * Q
        Cc[i] = C
        Jc[i] = -(k0 * jj)
        Qc[i] = Q
    end
    # centre tail
    x = I(X[n+1])
    W = e.tW
    E0, tS = e.E0, e.tS
    p = F(dn(1 - W.h), 1.0)
    y = y0 * G0.s.T
    t = p + y
    (p.l > 0 && t.l > 0) || error("centre tail")
    om = e.tom
    j = ((1 + ab(D.a1) * x) / (D.a0 * sq(x))).h
    jt = pm(j)
    jxt = pm((ab(D.a1) / (D.a0 * sq(x)) + 2 * (1 + ab(D.a1) * x) / (D.a0 * sq(x) * x)).h)
    Q = 1 - k2 * sq(jt)
    V =
        P * tS - A1 * E0 + 0.25 + ((B1 * E0 - N * tS) * W - W * sq(om) - A1 * E0 * sq(y - c0) / (4 * be)) / t -
        sq((y0 * G0.s.Tx + 2 * W * om) / (2 * t))
    ta = W / t
    C = 2 * sqrt(tS) * W / sqrt(p * t) - k0 * (jt * (W * om / p + E0 * e.tH - rho + e.tk - 0.5) + jxt)
    ok =
        Q.l > 0 &&
        V.l >= 0 &&
        (V + tS * (N - 2 * ta)).l >= 0 &&
        (V + tS * extra(d, ta)).l >= 0 &&
        (V + 2 * (d - 2) * ta * tS + N * tS * Q - sq(C) / Q).l >= 0
    ok || return false, (tail="in",)
    # outside
    Go = D.Out
    S0 = D.sm
    Q0 = 1 - k2
    vp, mp, qp, wp = D.wo
    top = 0
    while S0 < 3
        i = searchsortedfirst(Go.x, S0)
        S1 = I(Go.x[i])
        T2 = I(Go.t2[i].l)
        sg = F(0.0, hyp(Rl * Go.t[i])[2].h)
        Y, Yx = shapetail(S1, vp, mp, qp, wp)
        if Y.l > 0
            y = y0 * Y
            sl = Yx / (2 * Y)
            Bt = B1 / y - A1 * (1 + sq(y - c0) / (4 * be * y))
            ta = 1 / y
            cm = N * sg * ta + sq(sl)
            iu = F(0.0, (1 / S1).h)
            c2 = 2 * ((D.b + iu) * sqrt(pos(sg / (sR * Y))) - iu) - D.cs
            g =
                Bt.l > 0 && all(
                    q -> (Bt * T2 - cm + q).l > 0,
                    (I(0.0), sg * F((N - 2 * ta).l, (I(Float64(N))).h), sg * extra(d, ta)),
                )
            g && (
                g = any(
                    ep -> (
                        co=Bt - (1 + 1 / I(ep)) * k2 * R2 / Q0;
                        co.l > 0 && (co * T2 - cm - (1 + I(ep)) * k2 * sq(c2) / Q0).l > 0
                    ),
                    (2.0, 1.0, 0.5, 0.25, 0.12, 0.06),
                )
            )
            g && (top=i; break)
        end
        S0 += 0.125
    end
    top > 0 || return false, (tail="out",)
    no = top - 1
    G1, G2, GP, Co, Vo = [Vector{F}(undef, no) for _ in 1:5]
    Zq = I(0.0)
    a = hyp(Rl)
    b = hyp(Rh)
    for i in 1:no
        s = F(Go.x[i], Go.x[i+1])
        E = F(Go.t2[i].l, Go.t2[i+1].h)
        a1 = hyp(Rl * Go.t[i+1])
        b1 = hyp(Rh * Go.t[i+1])
        k = F(a[1].l, b1[1].h)
        sg = F(b1[2].l, a[2].h)
        a, b = a1, b1
        Y = Go.s.Y[i]
        Y.l > 0 || error("y outside")
        y = y0 * Y
        hb = 1 + D.b * s
        r = I(Go.x[i]) / Go.x[i+1]
        q3 = sqrt(sg / sR)
        g3 = -((k - 1) * q3)
        Q1 = i == 1 ? g3 : r * Zq + (1 - r) * g3
        zq = i == 1 ? g3 : hull(Zq, Q1)
        Zq = Q1
        a2 = mul(s, mul(s, zq, D.b), isq(s, Go.s.Y1[i]))
        Go.x[i] > 0.01 && (a2 = meet(a2, (q3 * hb / sqrt(Y) - 1) / s))
        C = k0 * (2 * a2 - D.cs + k - 1)
        V = P * sg - A1 * E + 0.25 + (B1 * E - N * sg - A1 * E * sq(y - c0) / (4 * be)) / y - sq(Go.s.Yx[i] / (2 * Y))
        ta = 1 / y
        Vo[i] = V
        G1[i] = V + sg * (N - 2 * ta)
        G2[i] = V + sg * extra(d, ta)
        GP[i] = V + 2 * (d - 2) * ta * sg + N * sg * Q0
        Co[i] = C
    end
    # (A) on (0,S0) and its tail
    x = D.ax
    t = D.at
    a = hyp(Rl)
    am = Inf
    for i in 1:(length(x)-1)
        s = F(x[i], x[i+1])
        b1 = hyp(Rh * t[i+1])
        a1 = hyp(Rl * t[i+1])
        sg = F(b1[2].l, a[2].h)
        E = F(sq(t[i]).l, sq(t[i+1]).h)
        h = 1 + D.b * s
        et = if x[i] == 0
            F(2.0, ((sq(t[i+1]) - 1) / x[i+1]).h)    # increasing
        else
            F(((sq(t[i]) - 1) / x[i]).l, ((sq(t[i+1]) - 1) / x[i+1]).h)    # increasing
        end    # increasing
        dS = i == 1 ? 0.0 : max(((sR - sg) / s).l, 0.0)
        a = a1     # sigma decreases, a lower bound suffices
        A =
            3 * sq(h) * (B1 * et + N * I(dS)) / D0 + (2 * D.b + sq(D.b) * s) * (3 + 1 / sq(h)) - 4 * D.cs -
            s * (sq(D.cs) + A1 * E * (1 + H0 * sq(s / h) / 4) - P * sg - 0.25)
        am = min(am, A.l)
        am > 0 || return false, (tail="A", i=i)
    end
    S = I(x[end])
    co = 3 * sq(D.b) * B1 / D0 - A1 * (1 + D0 / (12 * sq(D.b)))
    co.l > 0 && (co * I(sq(t[end]).l) - 3 * sq(D.b) * B1 / D0 - sq(D.cs) - 4 * D.cs / S).l > 0 ||
        return false, (tail="A",)
    # barriers from both ends to the sphere
    dX(i) = I(X[i+1]) - X[i]
    dO(i) = I(Go.x[i+1]) - Go.x[i]
    o = I(0.0)
    mar = Float64[]
    for (Fi, Fo, pair) in ((F1, G1, false), (F2, G2, false), (FP, GP, true))
        p = 0.0
        for i in n:-1:1
            p = hbar(dX(i), p, Fi[i], Jc[i], Cc[i], Qc[i], pair)
            p > -Inf || return false, (bar=("in", i, mar),)
        end
        q = 0.0
        for i in no:-1:1
            q = hbar(dO(i), q, Fo[i], -k0, Co[i], Q0, pair)
            q > -Inf || return false, (bar=("out", i, mar),)
        end
        push!(mar, dn(p + q))
        mar[end] > 0 || return false, (mar=mar,)
    end
    p = 0.0
    for i in n:-1:D.ns
        p = hbar(dX(i), p, F0[i], o, o, o, false)
    end
    q = 0.0
    for i in no:-1:1
        q = hbar(dO(i), q, Vo[i], o, o, o, false)
    end
    for i in 1:(D.ns-1)
        q = hbar(dX(i), q, F0[i], o, o, o, false)
    end
    min(p, q) > -Inf || return false, (R0=(p, q),)
    true, (R1=mar[1], R2=mar[2], Rp=mar[3], A=am)
end
const HTXT = read(joinpath(@__DIR__, "check_hyperbolic_coupled.py"), String)
hrows(name) = [
    (
        s=split(l);
        HRow(
            parse(Int, s[1]),
            parse(Float64, s[2]),
            parse(Float64, s[3]),
            parse(Int, s[4]),
            parse(Float64, s[5]),
            parse(Float64, s[6]),
            dec.(s[7:end]),
            name == "FREE",
        )
    ) for l in split(match(Regex(name * "\\s*=\\s*\"\"\"\\n(.*?)\\n\"\"\"", "s"), HTXT)[1], "\n")
]
"multiples of 2^-20, equal steps in R, or in R^2 for a negative entry"
function hgrid(r::HRow, first_)
    A, B, s = r.a, r.b, r.step
    n = ceil(Int, (s > 0 ? (B - A) / s : (B^2 - A^2) / -s) - 1e-9)
    g = s > 0 ? [A + (B - A) * k / n for k in 0:n] : [sqrt(A^2 + (B^2 - A^2) * k / n) for k in 0:n]
    g[1] = A
    g[end] = B
    g = ceil.(g * 2^20) / 2^20
    first_ && (g[1] = floor(A * 2^20) / 2^20)
    g
end
# ---------- the test with g also varying outside. Same sweep as on spheres, from its proof in the draft ----------
struct FData
    d::Int
    k0::F
    k2::F
    M::F
    b0::F
    sp::NTuple{4,Spline}
    q::Vector{Float64}
    X::Vector{Float64}
    t::Vector{F}
    t2::Vector{F}
    U::Vector{Float64}
    u::Vector{F}
    u2::Vector{F}
    et::Vector{F}
    ms::Int
end
function FData(d, q, h, Rh)
    M = I(q[1])
    (M.l > 3 && q[end] > 0) || error("weights")
    k = 2 / (2 + Rh)
    X = sort(unique(vcat(hmesh(4.0, h, k), KI)))
    t = [fexp(-s) for s in X]
    U = sort(unique(vcat(hmesh(2.0, h, k), KP, KY, KG)))
    u = [fexp(s) for s in U]
    u2 = sq.(u)
    sp = (Spline(KI, [1; q[2:9]]), Spline(KP, [1; q[10:18]]), Spline(KY, [1; q[19:26]]), Spline(KG, [q[27:34]; 0.0]))
    FData(
        d,
        sqrt(3 / M),
        3 / M,
        M,
        I(q[end]),
        sp,
        q,
        X,
        t,
        sq.(t),
        U,
        u,
        u2,
        [U[i] == 0 ? I(2.0) : (u2[i] - 1) / U[i] for i in eachindex(U)],
        searchsortedfirst(X, 0.45),
    )
end
pot(P, s, A1, B1, N, E, W, om, td, t, be) =
    P * s - A1 * E + 0.25 + ((B1 * E - N * s) * W - W * sq(om) - A1 * E * sq(t + W - be) / (4 * be)) / t -
    sq(td / (2 * t))
function finside(D::FData, e::Encl, y0, be)
    d = D.d
    N = d - 1
    P = N * (N - 2) / 4
    X = D.X
    n = length(X) - 1
    F1, V, tau, ap, kv = [Vector{F}(undef, n) for _ in 1:5]
    for i in 1:n
        x = F(X[i], X[i+1])
        E = F(D.t2[i+1].l, D.t2[i].h)
        Y, Yu, Y1 = ev(D.sp[1], X[i], X[i+1])
        W, p, om, s = e.W[i], e.p[i], e.om[i], e.si[i]
        t = p + y0 * Y
        t.l > 0 || error("t")
        if i < D.ms
            v = mul(x, e.P1[i], Y1 + x * (1 + x * e.P1[i]) * e.H0 / y0)
            ap[i] = mul(x, mul(x, e.zq[i], e.W1[i]), isq(x, v))
            F1[i] = e.b1[i] - e.lw[i] + 0.5
            X[i] > 0.01 &&
                p.l > 0 &&
                (
                    ap[i]=meet(ap[i], sqrt(s) * W / (D.k0 * sqrt(p * t)) - 1 / x);
                    F1[i]=meet(F1[i], W * om / p - 1 / x - e.lw[i] + 0.5)
                )
        else
            ap[i] = sqrt(s) * W / (D.k0 * sqrt(p * t)) - 1 / x
            F1[i] = W * om / p - e.lw[i] + 0.5 - 2 / x
        end
        V[i] = pot(P, s, e.A1, e.B1, N, E, W, om, y0 * Yu + 2 * W * om, t, be)
        tau[i] = W / t
        kv[i] = e.ka[i] - 1
    end
    p = F(dn(1 - e.tW.h), 1.0)
    t = p + y0 * D.sp[1].v[end]
    (p.l > 0 && t.l > 0) || error("centre")
    W, om = e.tW, e.tom
    ti = (
        f=W * om / p - (N / 2 - e.E0 * e.tH) + 0.5,
        V=pot(P, e.tS, e.A1, e.B1, N, e.E0, W, om, 2 * W * om, t, be),
        tau=W / t,
        cp=sqrt(e.tS) * W / (sqrt(p * t) * D.k0),
        s=e.tS,
        k1=e.tk - 1,
    )
    SSide(X, zeros(n), F1, V, tau, ap, e.si, kv, 1, 0.0), ti
end
function foutside(D::FData, e::Encl, y0, be)
    d = D.d
    N = d - 1
    P = N * (N - 2) / 4
    u = D.U
    n = length(u) - 1
    mm, rs, V, tau, ap, sv, kv = [Vector{F}(undef, n) for _ in 1:7]
    a = hyp(e.Rl)
    b = hyp(e.Rh)
    A1, B1, D0, H0, sR = e.A1, e.B1, e.D0, e.H0, e.sR
    Zq = Sg = I(0.0)
    for i in 1:n
        U = F(u[i], u[i+1])
        E = F(D.u2[i].l, D.u2[i+1].h)
        Et = F(D.et[i].l, D.et[i+1].h)
        a1 = hyp(e.Rl * D.u[i+1])
        b1 = hyp(e.Rh * D.u[i+1])
        k = F(max(a[1].l, 1.0), b1[1].h)
        s = F(b1[2].l, min(a[2].h, 1.0))
        a, b = a1, b1
        Y, Yu, Y1 = ev(D.sp[3], u[i], u[i+1])
        g2, gu, _ = ev(D.sp[4], u[i], u[i+1])
        if u[i] < KP[end]
            P0, Pu, p1 = ev(D.sp[2], u[i], u[i+1])
        else
            c = I(D.sp[2].v[end]) * sq(I(KP[end]))
            P0 = c / sq(U)
            Pu = -2 * P0 / U
            p1 = (P0 - 1) / U
        end
        w2 = 2 * g2 + sq(U * g2)
        W = 1 + sq(U) * w2
        g = 1 + sq(U) * g2
        o1 = (2 * g2 + U * gu) / g
        (g.l > 0 && P0.l > 0 && Y.l > 0) || error("outer weights")
        r = I(u[i]) / u[i+1]
        q3 = sqrt(s / sR)
        g3 = -((k - 1) * q3)
        g4 = -(2 * (k - 1) * s)                       # averages over (0,u) of the derivatives
        Q1 = i == 1 ? g3 : r * Zq + (1 - r) * g3
        zq = i == 1 ? g3 : hull(Zq, Q1)
        Zq = Q1
        S1 = i == 1 ? g4 : r * Sg + (1 - r) * g4
        sd = i == 1 ? g4 : hull(Sg, S1)
        Sg = S1
        u[i] > 0.05 && (zq=meet(zq, (q3 - 1) / U); sd=meet(sd, (s - sR) / U))
        d1 = (B1 * Et - N * sd) / D0
        mm[i] = (3 * (d1 * W + U * w2 - p1) - Pu) / P0
        rs[i] =
            P * s - A1 * E + 0.25 - sq(Pu / (2 * P0)) - (W * sq(o1) + A1 * E * sq(U) * sq(H0 * P0 + w2) / 4) / (H0 * P0)
        t = y0 * Y
        V[i] = pot(P, s, A1, B1, N, E, W, U * o1, y0 * Yu, t, be)
        tau[i] = W / t
        sv[i] = s
        kv[i] = 1 - k
        ap[i] = mul(U, zq, u[i] < 0.05 ? mul(U, U * w2, isq(U, mul(U, Y1, p1))) : (W / sqrt(P0 * Y) - 1) / U)
    end
    a0 = -mm[1].l / 4 + 0.05
    X0 = zeros(n)
    for i in 1:n
        c = mm[i] + 4 * I(a0)
        (i > 1 || c.l > 0) || error("pole")
        x = i == 1 ? dn(c.l / u[2]) : (c / F(u[i], u[i+1])).l
        X0[i] = (I(x) + rs[i] - sq(I(a0))).l
    end
    ph = H0 * D.sp[2].v[end] * sq(I(KP[end]))
    t = y0 * D.sp[3].v[end]
    E = D.u2[end].l
    to = (
        E=E,
        ph=ph,
        t=t,
        BA=B1 / ph - A1 * (1 + ph / 4),
        BV=B1 / t - A1 * (1 + sq(t + 1 - be) / (4 * be * t)),
        S=F(0.0, min(a[2].h, 1.0)),
        U=u[end],
        R=e.Rh,
    )
    SSide(u, X0, fill(I(-a0), n), V, tau, ap, sv, kv, -1, a0), to
end
"the outer end for the first entry, u_1 of the draft, and for all degrees at once"
u1end(D, t, a) = (p=ab(a) + 2 / I(t.U); (t.BA - ((D.d - 1) * t.S / t.ph + sq(p)) / t.E).l)
function fend(D::FData, t, a0, s)
    _, g, J, c, _ = s
    a = I(a0) + g
    (J >= 0 && a.h < 0 && c < 0) || return false
    u1 = u1end(D, t, a)
    u2 = (t.BV - ((D.d - 1) * t.S / t.t + sq(I(c))) / t.E).l
    Q = 1 - D.k2 * sq(I(J))
    (u1 > 0 && u2 > 0 && Q.l > 0) || return false
    j = D.k0 * J
    rE = sqrt(I(t.E))
    m = max((j * (ab(a) + 2 / I(t.U) - c) / rE).h, (2 * sqrt(t.S) / (sqrt(t.ph * t.t) * rE) + t.R * j).h)
    (Q * sq(sqrt(I(u1)) + sqrt(I(u2)))).l > up(m * m)
end
function faxial(D::FData, S::SSide, t)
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
        g = z
    end
    u1end(D, t, I(S.a0) + g) > 0
end
function fcell(D::FData, Ra, Rb, node, nmax; full=false)
    d = D.d
    N = d - 1
    e = enclose(d, D.X, D.t, D.t2, D.ms, Ra, Rb)
    y0 = D.M * e.sR / e.D0
    be = 1 + D.b0 * y0
    A, ti = finside(D, e, y0, be)
    B, to = foutside(D, e, y0, be)
    P = N * (N - 2) / 4
    r = Dict{String,Float64}()
    for (nm, k) in (("R0", t -> I(0.0)), ("R1", t -> N - 2 * t), ("R2", t -> extra(d, t)))
        fi = [A.V[i] + A.s[i] * k(A.tau[i]) for i in eachindex(A.V)]
        fo = [B.V[i] + B.s[i] * k(B.tau[i]) for i in eachindex(B.V)]
        ok =
            (ti.V + ti.s * k(ti.tau)).l >= 0 &&
            to.BV.l > 0 &&
            (to.BV * to.E + P * to.S + 0.25 - N * to.S / to.t + to.S * k(1 / to.t)).l > 0
        p = ok ? barrier(fo, B.u, length(fo):-1:1, 0.0) : -Inf
        if nm == "R0"
            s = searchsortedfirst(A.u, node)
            p = barrier(fi, A.u, 1:(s-1), p)
            q = barrier(fi, A.u, length(fi):-1:s, 0.0)
            r[nm] = min(p, q) > -Inf ? 1.0 : -Inf
        else
            r[nm] = dn(p + barrier(fi, A.u, length(fi):-1:1, 0.0))
        end
    end
    r["ax"] = faxial(D, B, to) ? 1.0 : -Inf
    bad = Any[]
    gap = Inf
    all(>(0), values(r)) || full || return false, r, gap, bad
    for n in 1:nmax
        L = Float64(n * (n + d - 2))
        al = n == nmax
        kd = 2 * (d - 2)
        a, b_ = startc(D, A, L, kd, false, Inf), startc(D, B, L, kd, false, Inf)
        gap = min(gap, a + b_)
        ok = false
        why = Any[]
        for (th, rr) in (
            (0.43, nothing),
            (0.25, nothing),
            (0.43, (0.5, 1.5, 1.0)),
            (0.25, (0.5, 1.5, 1.0)),
            (0.12, nothing),
            (0.6, nothing),
            (0.12, (0.5, 1.5, 1.0)),
            (0.43, (0.3, 1.2, 1.0)),
            (0.25, (0.3, 1.2, 1.0)),
            (0.05, nothing),
        )
            c = a - th * (a + b_)
            s = sweep(D, A, L, al, c, kd; ramp=al ? (0.0, 1e9, 0.99999 / sqrt(D.k2.h)) : nothing)
            s[1] && endin(D, L, al, kd, ti, s) || (push!(why, (th, "in", s)); continue)
            w = sweep(D, B, L, al, -c, kd; ramp=al && rr === nothing ? (0.0, 1e9, 1.02) : rr)
            w[1] && fend(D, to, B.a0, w) || (push!(why, (th, "out", w)); continue)
            ok = true
            break
        end
        ok || (push!(bad, (n, why)); full || break)
    end
    all(>(0), values(r)) && isempty(bad), r, gap, bad
end
const FW = Dict(
    parse(Int, m[1]) => parse.(Float64, split(m[2])) for
    m in eachmatch(r"(1[567]):\s*\"([-0-9. ]+)\"", HTXT[findfirst(r"WEIGHTS\s*=\s*\{", HTXT)[1]:end])
)

# ---------- all rows ----------
"""the rows of each dimension join, start at 0 up to dimension 15,
and end beyond R_d of Theorem 4.2 (label explicitbottom)"""
function covered(rows)
    first_ = Dict(16 => 0.8, 17 => 1.05, 18 => 1.45, 19 => 1.6, 20 => 1.95)
    RD = [5, 5, 6.5, 6.4, 6.6, 6.6, 6.9, 7.1, 7.5, 7.7, 8.1]
    for d in 4:20
        S = [r for r in rows if r.d == d]
        g = hgrid.(S, [i == 1 && d >= 16 for i in eachindex(S)])
        e = g[end][end]
        ok =
            all(all(diff(x) .> 0) for x in g) &&
            all(g[i][end] == g[i+1][1] for i in 1:(length(g)-1)) &&
            g[1][1] <= get(first_, d, 0.0)
        if d <= 14
            ok &= e >= RD[d-3]
        else                                        # t_d>6 is the only root of e^t=.29 rho (t-.13)^3 there
            rho = (d - 1) / 2
            l = log(rho)
            (fexp(l - 1e-9).h < rho < fexp(l + 1e-9).l) || error("log")
            t = I(e) - F(l - 1e-9, l + 1e-9)
            v = t - dec(".13")
            ok &= t.l > 6 && (fexp(t) - dec(".29") * rho * v * sq(v)).l > 0
        end
        ok || error("radius range $d")
    end
end
struct HJob
    i::Int
    l::Float64
    u::Float64
    h::Float64
end
function hrun(rows; levels=6, pr=true, quick=false, scale=1.0)
    t0 = time()
    J = HJob[]
    cnt = zeros(Int, length(rows))
    mr = fill(Inf, 4, length(rows))
    tried = 0
    for (i, r) in enumerate(rows)
        g = hgrid(r, (i == 1 || rows[i-1].d != r.d) && r.d >= 16)
        for k in 1:(quick ? 1 : length(g)-1)
            push!(J, HJob(i, g[k], g[k+1], 1 / (r.m * (r.free && r.a == 0 ? 2 : 1))))
        end
    end
    for lev in 1:levels
        sort!(J; by=j -> (!rows[j.i].free, j.h))
        C = Dict{Tuple{Int,Float64},Any}()
        for j in J
            r = rows[j.i]
            get!(() -> r.free ? FData(r.d, FW[r.d], j.h, r.b) : HData(r, j.h, r.b), C, (j.i, j.h))
        end
        out = Vector{Any}(undef, length(J))
        tried += length(J)
        Threads.@threads :greedy for k in eachindex(J)
            j = J[k]
            out[k] = hcellany(C[(j.i, j.h)], rows[j.i], j.l, j.u)
        end
        K = HJob[]
        for (j, o) in zip(J, out)
            if o[1]
                cnt[j.i] += 1
                mr[:, j.i] = min.(mr[:, j.i], o[2])
            else
                m = (j.l + j.u) / 2
                lev == levels && pr && println("  open ", rows[j.i].d, " [", j.l, ",", j.u, "] ", o[2])
                append!(K, [HJob(j.i, j.l, m, j.h / 1.6), HJob(j.i, m, j.u, j.h / 1.6)])
            end
        end
        J = K
        pr && (@printf("  level %d: %d cells left, %.0f s\n", lev, length(J), time() - t0); flush(stdout))
        isempty(J) && break
    end
    for (i, r) in enumerate(rows)
        pr && @printf(
            "d=%2d  %.2f<=R<=%.2f  cells %d  R1 %.4f  R2 %.4f  %s %.4f%s%s\n",
            r.d,
            r.a,
            r.b,
            cnt[i],
            mr[1, i],
            mr[2, i],
            r.free ? "least pair gap" : "pair",
            mr[3, i],
            r.free ? "" : @sprintf("  (A) %.4f", mr[4, i]),
            any(j.i == i for j in J) ? "  OPEN" : ""
        )
    end
    pr && @printf("cells tried %d, %.0f s\n", tried, time() - t0)
    isempty(J)
end
"(passed, margins) or (false, reason)"
function hcellany(D, r::HRow, l, u)
    try
        if r.free
            x = fcell(D, l, u, r.node, r.d == 15 ? 40 : 60)
            return if x[1]
                (true, [x[2]["R1"], x[2]["R2"], x[3], Inf])
            else
                (false, string(x[2], " degrees ", [b[1] for b in x[4]]))
            end
        end
        x = hcell(D, l, u)
        x[1] ? (true, collect(x[2])) : (false, string(x[2]))
    catch e
        e isa ErrorException || rethrow()
        (false, e.msg)
    end
end
function hypmain(args)
    t = time()
    T = sort(vcat(hrows("FREE"), hrows("TABLE")); by=r -> r.d)
    covered(T)
    ds = [parse(Int, a) for a in args if all(isdigit, a)]
    q = "quick" in args
    rows = [r for r in T if isempty(ds) || r.d in ds]
    isempty(rows) && error("no such dimension")
    G = Dict{Int,Any}()
    lk = ReentrantLock()
    Threads.@threads for d in unique([r.d for r in rows])
        g = guesses(d)
        lock(() -> G[d] = g, lk)
    end
    merge!(GU, G)
    ok = hrun(rows; quick=q)
    # wrong weights must be rejected, in controls 3 and 5 by the paired forms alone
    if q || isempty(ds)
        a = [r for r in T if r.d == 6][2]
        chg(r, k, v) = (w=copy(r.w); w[k]=v; HRow(r.d, r.a, r.b, 300, r.step, r.node, w, false))
        c = [(chg(a, 2, 2 * a.w[2]), 0.5, 0.505), (chg(a, 4, I(12.0)), 0.5, 0.505), (chg(a, 3, 3 * a.w[3]), 0.5, 0.505)]
        for (n, (r, l, u)) in enumerate(c)
            z = hcellany(HData(r, 1 / 900, r.b), r, l, u)
            println("control ", n, z[1] ? " PASSED, ERROR" : " fails as required: " * first(z[2], 150))
            ok &= !z[1]
        end
        x = [r for r in T if r.free && r.d == 17][1]
        haskey(GU, 17) && (
            z=hcellany(FData(17, FW[15], 1 / 2400, 1.0), x, 0.5, 0.5005);
            println("control 4", z[1] ? " PASSED, ERROR" : " fails as required: " * first(z[2], 150));
            ok &= !z[1]
        )
        y = copy(FW[15])
        y[10:18] .*= 0.7
        haskey(GU, 15) && (
            z=hcellany(FData(15, y, 1 / 2400, 1.0), [r for r in T if r.free && r.d == 15][3], 0.5, 0.5005);
            println("control 5", z[1] ? " PASSED, ERROR" : " fails as required: " * first(z[2], 150));
            ok &= !z[1]
        )
    end
    @printf("%s %.0f s\n", ok ? "PASS" : "FAIL", time() - t)
    exit(ok ? 0 : 1)
end
if abspath(PROGRAM_FILE) == (@__FILE__)
    hypmain(ARGS)
end

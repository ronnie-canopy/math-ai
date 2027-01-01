"""Adaptive complex jet propagation and QR stabilization for scalar spectral equations."""
module BoussinesqTransfer

using LinearAlgebra
export JetEquation, third_order, fifth_order, trig_equation, bump_equation, table_equation, propagate, transfer_matrix, sample_jets, qr_flow, line_flow

include("dop853_table.jl")

"""JetEquation(N, row) represents y⁽ᴺ⁾ = sum(row(x, λ)[i] * y⁽ⁱ⁻¹⁾).
Return a tuple of N coefficients from row. Columns of a frame are independent solutions.
"""
struct JetEquation{N,F}
    row::F
end
function JetEquation(n::Int, row)
    n > 0 || throw(ArgumentError("order must be positive"))
    JetEquation{n,typeof(row)}(row)
end

"""For H = i L₃, supply the three functions q₁, q₁′ and p used by lax3.py."""
third_order(q, dq, p) = JetEquation(3, (x, λ) -> (-im * (λ + p(x)) - dq(x) / 2, -q(x), 0.0))

"""Weak or strong quasiperiodic fifth-order family of check_ergodic_odd.py."""
function fifth_order(kind::Symbol)
    kind in (:weak, :strong) || throw(ArgumentError("expected :weak or :strong"))
    a, b, e, f = kind == :weak ? (5.0, 4.0, 0.6, 0.5) : (0.0, 0.0, 6.0, 4.0)
    w = 2π
    r = w * sqrt(2.0)
    function row(x, λ)
        s, c = sincos(w * x)
        t, d = sincos(r * x + 0.3)
        a0 = a + e * (0.6 * c + 0.4 * d)
        a1 = e * (-0.6 * w * s - 0.4 * r * t)
        a2 = e * (-0.6 * w^2 * c - 0.4 * r^2 * d)
        a3 = e * (0.6 * w^3 * s + 0.4 * r^3 * t)
        b0 = b + f * (0.5 * s + 0.5 * d)
        b1 = f * (0.5 * w * c - 0.5 * r * t)
        (-im * λ - (a3 + b1) / 2, -1.5 * a2 - b0, -1.5 * a1, -a0, 0.0)
    end
    JetEquation(5, row)
end

"""Equation of order N whose lower coefficients are trigonometric sums. Coefficient i is
sum over k of C[i, k] cos(w[k] x) + S[i, k] sin(w[k] x), and -iλ is added to the first one, as for
H = i dᴺ + ... with real spectral parameter λ. The frequencies w need not be commensurable.
"""
trig_equation(w, C, S) = trig_equation(Val(size(C, 1)), collect(Float64, w), ComplexF64.(C), ComplexF64.(S))
function trig_equation(::Val{N}, w::Vector{Float64}, C::Matrix{ComplexF64}, S::Matrix{ComplexF64}) where {N}
    size(C) == size(S) == (N, length(w)) || throw(DimensionMismatch("expected one column per frequency"))
    c, s = similar(w), similar(w)  # scratch space, so one equation serves one task
    function row(x, λ)
        @inbounds for k in eachindex(w)
            s[k], c[k] = sincos(w[k] * x)
        end
        ntuple(Val(N)) do i
            total = i == 1 ? -im * λ : 0.0im
            @inbounds for k in eachindex(w)
                total += C[i, k] * c[k] + S[i, k] * s[k]
            end
            total
        end
    end
    JetEquation(N, row)
end

"""The third-order equation for q₁ = Σ a β((x-m)/h) and p = Σ b β((x-m)/h) with β(t) = exp(1 - 1/(1-t²)) on |t| < 1.
Each column of terms is (m, h, a, b).
"""
function bump_equation(terms::Matrix{Float64})
    size(terms, 1) == 4 || throw(DimensionMismatch("expected four numbers per bump"))
    function row(x, λ)
        q = dq = p = 0.0
        @inbounds for k in axes(terms, 2)
            m, h, a, b = terms[1, k], terms[2, k], terms[3, k], terms[4, k]
            t = (x - m) / h
            abs(t) < 1 || continue
            s = 1 - t * t
            v = exp(1 - 1 / s)
            q += a * v
            dq -= a / h * v * 2t / s^2
            p += b * v
        end
        (-im * (λ + p) - dq / 2, complex(-q), 0.0im)
    end
    JetEquation(3, row)
end

"""Equation of order N with coefficients given by Chebyshev series on equal panels of [a, b]: C[d+1, i, k] is the
coefficient of degree d of coefficient i on panel k. As in trig_equation, -iλ is added to the first one.
"""
table_equation(a, b, C::Array{ComplexF64,3}) = table_equation(Val(size(C, 2)), Float64(a), Float64(b), C)
function table_equation(::Val{N}, a::Float64, b::Float64, C::Array{ComplexF64,3}) where {N}
    panels, top = size(C, 3), size(C, 1)
    slack = 1e-12 * (b - a)
    function row(x, λ)
        a - slack <= x <= b + slack || throw(DomainError(x, "outside the table [$a, $b]"))
        s = (x - a) / (b - a) * panels
        k = clamp(floor(Int, s) + 1, 1, panels)
        t = 2 * (s - (k - 1)) - 1
        ntuple(Val(N)) do i
            u = w = 0.0im
            @inbounds for d in top:-1:2
                u, w = 2t * u - w + C[d, i, k], u
            end
            (i == 1 ? -im * λ : 0.0im) + t * u - w + C[1, i, k]
        end
    end
    JetEquation(N, row)
end

function stage!(K, j, eq::JetEquation{N}, λ, x, y) where {N}
    row = eq.row(x, λ)
    row isa Tuple && length(row) == N || throw(DimensionMismatch("expected $N coefficients"))
    coeff = ntuple(i -> ComplexF64(row[i]), Val(N))
    @inbounds for col in axes(y, 2)
        start = (col - 1) * N
        total = 0.0im
        for k in 1:(N-1)
            K[start+k, j] = y[k+1, col]
        end
        for k in 1:N
            total += coeff[k] * y[k, col]
        end
        K[start+N, j] = total
    end
end

# Reuse both buffers over every interval of a trajectory.
function integrate!(eq, λ, y, b, K, x, stop, rtol, atol, maxsteps)
    x == stop && return y
    h = copysign(0.01, stop - x)
    rejected = false
    for _ in 1:maxsteps
        last = abs(h) >= abs(stop - x)
        last && (h = stop - x)
        x + h != x || error("step too small at x=$x")
        stage!(K, 1, eq, λ, x, y)
        for j in 2:13
            @inbounds for i in eachindex(y)
                v = 0.0im
                for r in 1:(j-1)
                    v += A[j, r] * K[i, r]
                end
                b[i] = y[i] + h * v
            end
            stage!(K, j, eq, λ, x + h * C[j], b)
        end
        e3 = e5 = 0.0
        @inbounds for i in eachindex(y)
            v = u = 0.0im
            for j in 1:13
                v += E3[j] * K[i, j]
                u += E5[j] * K[i, j]
            end
            scale = atol + rtol * max(abs(y[i]), abs(b[i]))
            e3 += abs2(v / scale)
            e5 += abs2(u / scale)
        end
        # Both estimates vanish for a stationary solution.
        err = iszero(e5) && iszero(e3) ? 0.0 : abs(h) * e5 / sqrt(length(y) * (e5 + 0.01 * e3))
        isfinite(err) || error("nonfinite integration error at x=$x")
        factor = iszero(err) ? 10.0 : clamp(0.9 * err^(-1 / 8), 0.2, 10.0)
        if err < 1
            copyto!(y, b)
            (last || x + h == stop) && return y
            x += h
            rejected && (factor = min(factor, 1.0))
        end
        rejected = err >= 1
        h *= factor
    end
    error("exhausted $maxsteps steps before x=$stop")
end

function trajectory(
    eq::JetEquation{N}, λ, frame, grid, stabilize, save; rtol=1e-10, atol=rtol / 100, discard=0, maxsteps=100000
) where {N}
    z = ComplexF64(λ)
    y = Matrix{ComplexF64}(frame)
    xs = collect(Float64, grid)
    m = size(y, 2)
    size(y, 1) == N && m > 0 || throw(DimensionMismatch("expected $N rows and at least one column"))
    length(xs) >= 2 && 0 <= discard < length(xs) - 1 || throw(ArgumentError("no intervals retained"))
    isfinite(z) && all(isfinite, xs) && all(isfinite, y) || throw(ArgumentError("nonfinite input"))
    all(t -> isfinite(t) && t > 0, (rtol, atol)) || throw(ArgumentError("invalid tolerance"))
    maxsteps isa Integer && maxsteps > 0 || throw(ArgumentError("invalid step limit"))
    if stabilize
        m <= N && norm(y' * y - I) <= 1e-10 || throw(ArgumentError("QR requires an orthonormal initial frame"))
        direction = sign(last(xs) - first(xs))
        all(t -> direction * t > 0, diff(xs)) || throw(ArgumentError("QR grid must be strictly monotone"))
    end
    b = similar(y)
    K = Matrix{ComplexF64}(undef, length(y), 13)
    history = Array{ComplexF64}(undef, N, m, save ? length(xs) : 0)
    save && (history[:, :, 1] = y)
    growth = zeros(m)
    for j in 1:(length(xs)-1)
        integrate!(eq, z, y, b, K, xs[j], xs[j+1], rtol, atol, maxsteps)
        if stabilize
            F = qr!(y)
            # The diagonal of the packed factorization holds R. Use the thin Q.
            for k in 1:m
                d = abs(F.factors[k, k])
                isfinite(d) && d > 0 || error("singular frame at x=$(xs[j+1])")
                j > discard && (growth[k] += log(d))
            end
            copyto!(y, Matrix(F.Q))
        end
        save && (history[:, :, j+1] = y)
    end
    stabilize && (growth ./= abs(last(xs) - xs[discard+1]))
    (; frame=y, rates=growth, history)
end

"""Propagate a matrix of jets over a single interval, without normalization."""
propagate(eq, λ, frame, a, b; kw...) = trajectory(eq, λ, frame, (a, b), false, false; kw...).frame

"""Fundamental matrix from a to b, starting with the identity."""
transfer_matrix(eq::JetEquation{N}, λ, a, b; kw...) where {N} =
    propagate(eq, λ, Matrix{ComplexF64}(I, N, N), a, b; kw...)

"""Unnormalized solution at each grid point. Dimensions are order × columns × points."""
sample_jets(eq, λ, frame, grid; kw...) = trajectory(eq, λ, frame, grid, false, true; kw...).history

"""Follow one solution along a monotone grid and divide by its norm at every point. Return the unit
jets (order × points) and the principal logarithms of y(x[j+1]) / y(x[j]) before normalization. The phase of the
solution is kept, so the sum of the logarithms is a continuous branch of log y if the grid resolves the phase.
"""
function line_flow(eq::JetEquation{N}, λ, jet, grid; rtol=1e-10, atol=rtol / 100, maxsteps=100000) where {N}
    xs = collect(Float64, grid)
    length(jet) == N || throw(DimensionMismatch("expected a jet of length $N"))
    length(xs) >= 2 && (issorted(xs; lt=(<=)) || issorted(xs; lt=(<=), rev=true)) ||
        throw(ArgumentError("grid must be strictly monotone"))
    z = ComplexF64(λ)
    y = Matrix{ComplexF64}(reshape(collect(jet), N, 1))
    isfinite(z) && all(isfinite, xs) && all(isfinite, y) && norm(y) > 0 || throw(ArgumentError("invalid input"))
    y ./= norm(y)
    b, K = similar(y), Matrix{ComplexF64}(undef, N, 13)
    jets, logs = Matrix{ComplexF64}(undef, N, length(xs)), Vector{ComplexF64}(undef, length(xs) - 1)
    jets[:, 1] = y
    for j in eachindex(logs)
        first = y[1]
        integrate!(eq, z, y, b, K, xs[j], xs[j+1], rtol, atol, maxsteps)
        logs[j] = log(y[1] / first)
        y ./= norm(y)
        jets[:, j+1] = y
    end
    (; jets, logs)
end

"""QR after every grid interval in either direction. Return frame, rates in column
order and optional history. Discard initial intervals from rates only. Rates are
logarithmic growth per unit of absolute distance, including on nonuniform grids.
"""
qr_flow(eq, λ, frame, grid; discard=0, save=false, kw...) = trajectory(eq, λ, frame, grid, true, save; discard, kw...)

end

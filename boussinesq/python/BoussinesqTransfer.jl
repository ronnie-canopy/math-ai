"""Adaptive complex jet propagation and QR stabilization for scalar spectral equations."""
module BoussinesqTransfer

using LinearAlgebra
export JetEquation, third_order, fifth_order, propagate, transfer_matrix, sample_jets, qr_flow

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

"""QR after every grid interval in either direction. Return frame, rates in column
order and optional history. Discard initial intervals from rates only. Rates are
logarithmic growth per unit of absolute distance, including on nonuniform grids.
"""
qr_flow(eq, λ, frame, grid; discard=0, save=false, kw...) = trajectory(eq, λ, frame, grid, true, save; discard, kw...)

end

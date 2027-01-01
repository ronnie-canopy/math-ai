"""Products of random cell transfers for check_cell_stress.py and check_zero_dos.py, in parallel over the samples.
Amplitudes are stored as cells × samples and applied in the order of the first index.
"""
module RandomCells

export cell_lines, quartic_lines

# Row i of a 3 × 3 complex matrix, stored as 18 real numbers, times v.
@inline image(m, i, v) = @inbounds complex(m[2i-1], m[2i]) * v[1] + complex(m[2i+5], m[2i+6]) * v[2] +
                                   complex(m[2i+11], m[2i+12]) * v[3]

"""Carry complex vectors of length three through the cells F(α) = Σₖ αᵏ coef[:, :, k+1]. The start has one column,
or one per sample. With unit = true the vector is divided by its norm after every cell.
"""
function cell_lines(coef::Array{ComplexF64,3}, amps::Matrix{Float64}, start::Matrix{ComplexF64}, unit::Bool)
    size(coef)[1:2] == (3, 3) && size(start, 1) == 3 || throw(DimensionMismatch("expected 3 × 3 cells"))
    samples = size(amps, 2)
    size(start, 2) in (1, samples) || throw(DimensionMismatch("expected one start, or one per sample"))
    C = reshape(reinterpret(Float64, vec(coef)), 18, :) |> Matrix
    out = Matrix{ComplexF64}(undef, 3, samples)
    Threads.@threads for range in collect(Iterators.partition(1:samples, 64))
        m = Vector{Float64}(undef, 18)
        for s in range
            c = size(start, 2) == 1 ? 1 : s
            v = (start[1, c], start[2, c], start[3, c])
            @inbounds for j in axes(amps, 1)
                a = amps[j, s]
                copyto!(m, 1, C, 18 * (size(C, 2) - 1) + 1, 18)
                for k in size(C, 2)-1:-1:1
                    @simd for i in 1:18
                        m[i] = muladd(m[i], a, C[i, k])
                    end
                end
                v = (image(m, 1, v), image(m, 2, v), image(m, 3, v))
                unit && (v = v ./ sqrt(abs2(v[1]) + abs2(v[2]) + abs2(v[3])))
            end
            out[:, s] .= v
        end
    end
    out
end

"""Solutions of the second-order equation with their fourth-power integrals. Column i of cheb holds the Chebyshev
coefficients in the amplitude t ∈ [-1, 1] of the transfer entries m₁₁, m₁₂, m₂₁, m₂₂ and of the five coefficients of
∫y⁴ over a cell. The start is (1, 0). Each output column has the unit jet u at the end of the product, P = ∫y⁴ scaled
to u, and the part of P from the last cell. With back = true the cells are inverted, for the solution on the right.
"""
function quartic_lines(cheb::Matrix{Float64}, amps::Matrix{Float64}, back::Bool)
    size(cheb, 2) == 9 || throw(DimensionMismatch("expected nine Chebyshev series"))
    C = permutedims(cheb)
    top = size(C, 2)
    out = Matrix{Float64}(undef, 4, size(amps, 2))
    Threads.@threads for range in collect(Iterators.partition(axes(amps, 2), 64))
        b, d = zeros(9), zeros(9)
        for s in range
            u1, u2, p, last = 1.0, 0.0, 0.0, 0.0
            @inbounds for j in axes(amps, 1)
                t = amps[j, s]
                fill!(b, 0.0)
                fill!(d, 0.0)
                for k in top:-1:2  # Clenshaw
                    @simd for i in 1:9
                        next = muladd(2t, b[i], C[i, k] - d[i])
                        d[i] = b[i]
                        b[i] = next
                    end
                end
                @simd for i in 1:9
                    b[i] = muladd(t, b[i], C[i, 1] - d[i])
                end
                quartic(x, y) = x^4 * b[5] + x^3 * y * b[6] + x^2 * y^2 * b[7] + x * y^3 * b[8] + y^4 * b[9]
                back || (p += (last = quartic(u1, u2)))
                w1, w2 = back ? (b[4] * u1 - b[2] * u2, b[1] * u2 - b[3] * u1) :
                         (b[1] * u1 + b[2] * u2, b[3] * u1 + b[4] * u2)
                n = sqrt(w1^2 + w2^2)
                u1, u2 = w1 / n, w2 / n
                p /= n^4
                back ? (p += (last = quartic(u1, u2))) : (last /= n^4)
            end
            out[1, s], out[2, s], out[3, s], out[4, s] = u1, u2, p, last
        end
    end
    out
end

end

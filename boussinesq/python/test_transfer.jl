# Deterministic tests of the standalone Julia API, with no external packages.
using LinearAlgebra, Test
include("BoussinesqTransfer.jl")
using .BoussinesqTransfer

@testset "Third-order spectral parameter and normalization" begin
    eq = third_order(x -> 2.0, zero, x -> -0.5)
    z = 1.25 + 0.4im
    H = ComplexF64[0 1 0; 0 0 1; -im * (z - 0.5) -2 0]
    Q = Matrix{ComplexF64}(I, 3, 3)
    for b in (0.0, 0.7, -0.7)
        @test transfer_matrix(eq, z, 0, b) ≈ exp(H * b) rtol = 1e-10
    end
    stationary = JetEquation(1, (x, z) -> (0.0,))
    @test transfer_matrix(stationary, 0, 0, 100) == ones(1, 1)
    growth = JetEquation(1, (x, z) -> (x,))
    for xs in ([0.0, 0.1, 0.3, 1.0], [1.0, 0.8, 0.4, 0.0])
        flow = qr_flow(growth, 0, ones(1, 1), xs; discard=1)
        @test flow.rates[1] ≈ (xs[end]^2 - xs[2]^2) / (2 * abs(xs[end] - xs[2])) atol = 1e-9
        @test isempty(flow.history)
    end
    @test_throws ArgumentError qr_flow(eq, z, Q, [0, 1, 0])
    @test_throws ArgumentError qr_flow(eq, z, Q, [0, 1]; discard=1)
    @test_throws ArgumentError qr_flow(eq, z, 2Q, [0, 1])
    @test_throws ArgumentError transfer_matrix(eq, Inf, 0, 1)
    @test_throws ArgumentError transfer_matrix(eq, z, 0, 1; atol=0)
    @test_throws DimensionMismatch propagate(eq, z, ones(2, 1), 0, 1)
    @test_throws DimensionMismatch transfer_matrix(JetEquation(2, (x, z) -> (1.0,)), z, 0, 1)
    @test_throws ErrorException transfer_matrix(eq, z, 0, 1; maxsteps=1)
    @test_throws ErrorException transfer_matrix(JetEquation(1, (x, z) -> (NaN,)), z, 0, 1)
end

@testset "Fifth-order frames" begin
    @test_throws ArgumentError fifth_order(:other)
    for kind in (:weak, :strong)
        eq = fifth_order(kind)
        z = 2.5 + 0.04im
        Q = Matrix{ComplexF64}(I, 5, 3)
        grid = [0.0, 0.212, 0.5, 0.82, 1.0]
        T = transfer_matrix(eq, z, 0, 1; rtol=1e-12)
        @test T * transfer_matrix(eq, z, 1, 0; rtol=1e-12) ≈ I atol = 1e-9
        @test det(T) ≈ 1 atol = 1e-9
        Y = sample_jets(eq, z, Q, grid; rtol=1e-12)
        @test Y[:, :, 1] == Q
        @test Y[:, :, end] ≈ T * Q rtol = 1e-10
        R = qr_flow(eq, z, Q, grid; save=true, rtol=1e-12)
        @test R.history[:, :, end] == R.frame
        @test R.frame' * R.frame ≈ I atol = 1e-13
        @test norm((I - R.frame * R.frame') * T * Q) < 1e-9
        @test sum(R.rates) ≈ sum(log, svdvals(T * Q)) atol = 1e-9
        @test Q == Matrix{ComplexF64}(I, 5, 3)
    end
end

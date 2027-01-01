# Deterministic tests of the standalone Julia API, with no external packages.
using LinearAlgebra, Test
include("BoussinesqTransfer.jl")
include("RandomCells.jl")
using .BoussinesqTransfer, .RandomCells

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

@testset "Coefficients from data" begin
    z = 1.3 - 0.2im
    Q = Matrix{ComplexF64}(I, 3, 3)
    w = [0.0, 1.0, sqrt(2)]
    q(x) = 1 + cos(x) - 2sin(sqrt(2) * x)
    dq(x) = -sin(x) - 2sqrt(2) * cos(sqrt(2) * x)
    C = ComplexF64[0 0 sqrt(2); -1 -1 0; 0 0 0]
    S = ComplexF64[0 0.5-im 0; 0 0 2; 0 0 0]
    T = transfer_matrix(third_order(q, dq, sin), z, -1, 2; rtol=1e-12)
    @test transfer_matrix(trig_equation(w, C, S), z, -1, 2; rtol=1e-12) ≈ T rtol = 1e-10
    @test_throws DimensionMismatch trig_equation(w, C[:, 1:2], S)
    # The coefficients 1 + x and x² on two panels of [0, 2], exact in degree two
    D = zeros(ComplexF64, 3, 2, 2)
    for (k, m) in enumerate((0.5, 1.5))
        D[:, 1, k] = [1 + m, 0.5, 0]
        D[:, 2, k] = [m^2 + 1 / 8, m, 1 / 8]
    end
    direct = JetEquation(2, (x, λ) -> (1 + x - im * λ, x^2))
    @test transfer_matrix(table_equation(0, 2, D), z, 2, 0) ≈ transfer_matrix(direct, z, 2, 0) rtol = 1e-9
    @test_throws DomainError transfer_matrix(table_equation(0, 2, D), z, 0, 2.1)
    b(t) = abs(t) < 1 ? exp(1 - 1 / (1 - t^2)) : 0.0
    db(t) = abs(t) < 1 ? -2t / (1 - t^2)^2 * b(t) : 0.0
    two = third_order(x -> 3b(x / 2) - b(x - 1), x -> 1.5db(x / 2) - db(x - 1), x -> 0.5b(x - 1))
    E = transfer_matrix(two, z, -3, 3; rtol=1e-11)
    @test transfer_matrix(bump_equation([0.0 1; 2 1; 3 -1; 0 0.5]), z, -3, 3; rtol=1e-11) ≈ E rtol = 1e-9
end

@testset "One solution with its logarithm" begin
    eq = third_order(x -> 2cos(x), x -> -2sin(x), x -> sin(2x))
    v = ComplexF64[1, 0.3im, -0.2]
    for xs in (range(0, 3, length=61), range(0, -3, length=61))
        out = line_flow(eq, 2 + im, v, xs; rtol=1e-12)
        y = sample_jets(eq, 2 + im, reshape(v, 3, 1), xs; rtol=1e-12)[:, 1, :]
        @test all(norm(out.jets[:, j]) ≈ 1 for j in eachindex(xs))
        @test v[1] * exp(sum(out.logs)) ≈ y[1, end] rtol = 1e-9
        @test out.jets[:, end] ≈ y[:, end] / norm(y[:, end]) rtol = 1e-9
    end
    @test_throws ArgumentError line_flow(eq, 1, v, [0, 1, 1])
end

@testset "Products of cells" begin
    coef = ComplexF64[cos(i + 2j + 3k) + im * sin(i * j - k) for i in 1:3, j in 1:3, k in 1:4]
    amps = [0.1 0.4; -0.3 0.2; 0.5 -0.6]
    F(a) = sum(a^(k - 1) * coef[:, :, k] for k in 1:4)
    v = ComplexF64[1, im, 2]
    out = cell_lines(coef, amps, reshape(v, 3, 1), false)
    unit = cell_lines(coef, amps, [v 2v], true)
    for s in 1:2
        w = F(amps[3, s]) * F(amps[2, s]) * F(amps[1, s]) * v
        @test out[:, s] ≈ w
        @test unit[:, s] ≈ w / norm(w)
    end
    # Cells of the free equation y'' = 0, where y = a + b x has an explicit integral of y⁴
    free = zeros(1, 9)
    free[1, :] = [1, 1, 0, 1, 1, 2, 2, 1, 1 / 5]  # (1, x; 0, 1) at x = 1, and ∫(a + b x)⁴
    u = quartic_lines(free, zeros(4, 1), false)[:, 1]
    @test u[1:3] ≈ [1, 0, 4]  # y = 1 on four cells
    @test quartic_lines(free, zeros(4, 1), true)[:, 1] ≈ [1, 0, 4, 1]
end

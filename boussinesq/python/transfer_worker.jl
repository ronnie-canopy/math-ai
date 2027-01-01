# One local process per check. Requests are a header line, then column-major
# ComplexF64 frame and Float64 grid in native byte order. No expression evaluation.
include("BoussinesqTransfer.jl")
using .BoussinesqTransfer

function serve()
    while !eof(stdin)
        op, family, re, im, m, n, skip, tol = split(readline(stdin))
        eq = fifth_order(Symbol(family))
        z = complex(parse(Float64, re), parse(Float64, im))
        cols, points, discard = parse.(Int, (m, n, skip))
        rtol = parse(Float64, tol)
        1 <= cols <= 5 && 2 <= points <= 1_000_000 || error("invalid transfer dimensions")
        frame = read!(stdin, Matrix{ComplexF64}(undef, 5, cols))
        grid = read!(stdin, Vector{Float64}(undef, points))
        if op == "samples"
            write(stdout, sample_jets(eq, z, frame, grid; rtol))
        elseif op == "step"
            write(stdout, propagate(eq, z, frame, first(grid), last(grid); rtol))
        elseif op == "flow" || op == "path"
            out = qr_flow(eq, z, frame, grid; rtol, discard, save=(op == "path"))
            write(stdout, out.frame, out.rates, out.history)
        else
            error("unknown operation")
        end
        flush(stdout)
    end
end

serve()

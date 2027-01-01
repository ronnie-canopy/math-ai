# One local process per check. A request is a header line and then arrays in native byte order, column-major. A
# transfer request has the data of the equation (none for the named families), the ComplexF64 frame and the Float64
# grid. A call request names a function of TABLE, and its header gives the type and size of every array.
# No expression evaluation.
include("BoussinesqTransfer.jl")
include("RandomCells.jl")
using .BoussinesqTransfer, .RandomCells

const TYPES = Dict("f" => Float64, "c" => ComplexF64)
const TABLE = Dict("cell_lines" => (c, a, v, unit) -> cell_lines(c, a, v, only(unit) != 0),
                   "quartic_lines" => (c, a, back) -> quartic_lines(c, a, only(back) != 0))

const LAST = Ref{Any}(nothing)  # the equation of the previous request, for the family "same"

take(T, dims...) = read!(stdin, Array{T}(undef, dims...))

function call(name, specs)
    arrays = map(specs) do spec
        kind, dims = split(spec, ':')
        take(TYPES[kind], parse.(Int, split(dims, ','))...)
    end
    write(stdout, TABLE[name](arrays...))
end

function equation(family, order, count)
    if family == "trig"
        w = take(Float64, count)
        return trig_equation(w, take(ComplexF64, order, count), take(ComplexF64, order, count))
    end
    family == "bump" && order == 3 && return bump_equation(take(Float64, 4, count))
    if family == "table"
        degree = Int(take(Float64, 1)[1])
        a, b = take(Float64, 2)
        return table_equation(a, b, take(ComplexF64, degree + 1, order, count))
    end
    order == 5 || error("the named families have order five")
    fifth_order(Symbol(family))
end

function transfer(op, family, re, im, rest...)
    sizes..., tol = rest
    order, cols, points, discard, count = parse.(Int, sizes)
    1 <= order <= 9 && 1 <= cols <= order && 2 <= points <= 1_000_000 && 0 <= count <= 10_000 ||
        error("invalid transfer dimensions")
    z, rtol = complex(parse(Float64, re), parse(Float64, im)), parse(Float64, tol)
    family == "same" || (LAST[] = equation(family, order, count))
    eq = LAST[]
    frame, grid = take(ComplexF64, order, cols), take(Float64, points)
    if op == "samples"
        write(stdout, sample_jets(eq, z, frame, grid; rtol))
    elseif op == "step"
        write(stdout, propagate(eq, z, frame, first(grid), last(grid); rtol))
    elseif op == "line"
        out = line_flow(eq, z, frame, grid; rtol)
        write(stdout, out.jets, out.logs)
    elseif op == "flow" || op == "path"
        out = qr_flow(eq, z, frame, grid; rtol, discard, save=(op == "path"))
        write(stdout, out.frame, out.rates, out.history)
    else
        error("unknown operation")
    end
end

while !eof(stdin)
    words = split(readline(stdin))
    words[1] == "call" ? call(words[2], words[3:end]) : transfer(words...)
    flush(stdout)
end

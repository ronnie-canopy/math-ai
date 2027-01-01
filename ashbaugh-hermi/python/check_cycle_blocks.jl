# Rigorous lower sums for the local blocks in notes/graph-cycle-cost.md.
# Run julia --startup-file=no python/check_cycle_blocks.jl [case ...]
# Independent of the Arb checker. The cells are open at their lower faces.
# Stretch every edge from a lower corner to an interior or upper point.
# All nonpositive directions at the corner become strictly negative. Thus
# we may count a zero at the corner with half weight. Each coordinate
# ranges over one period of length pi, allowing either off-diagonal sign.
# No packages. Use ordinary IEEE nearest rounding, without --math-mode=fast.
# For each path, eliminate only interior vertices, each with diagonal load i.
# At the last two vertices the sum of the two eigenvalue arguments belongs
# to [0, 2pi]. Its residue is the angle of the two-by-two determinant.
# If the determinant might vanish or straddle the positive axis, use zero.

struct Box
    lo::Float64
    hi::Float64
    function Box(a, b)
        @assert isfinite(a) && isfinite(b) && a <= b
        new(a, b)
    end
end
Box(x::Float64) = Box(x, x)
Base.:-(x::Box) = Box(-x.hi, -x.lo)
Base.:+(x::Box,y::Box) = Box(prevfloat(x.lo+y.lo), nextfloat(x.hi+y.hi))
Base.:-(x::Box,y::Box) = x+(-y)
function Base.:*(x::Box,y::Box)
    a,b,c,d = x.lo*y.lo,x.lo*y.hi,x.hi*y.lo,x.hi*y.hi
    Box(prevfloat(min(a,b,c,d)),nextfloat(max(a,b,c,d)))
end
function Base.inv(x::Box)
    @assert x.lo > 0
    Box(prevfloat(1/x.hi),nextfloat(1/x.lo))
end

struct Rect
    x::Box
    y::Box
end
Rect(x::Box) = Rect(x,Box(0.0))
const IUNIT = Rect(Box(0.0),Box(1.0))
Base.:+(a::Rect,b::Rect) = Rect(a.x+b.x,a.y+b.y)
Base.:-(a::Rect) = Rect(-a.x,-a.y)
Base.:-(a::Rect,b::Rect) = a+(-b)
Base.:*(a::Rect,b::Rect) = Rect(a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x)
function Base.inv(z::Rect)
    den = inv(z.x*z.x+z.y*z.y)
    Rect(z.x*den,-z.y*den)
end

# MPFR is used only at startup. All arguments to atan are exact dyadics.
function directed(f)
    l = setrounding(f, BigFloat, RoundDown)
    u = setrounding(f, BigFloat, RoundUp)
    Box(Float64(l,RoundDown),Float64(u,RoundUp))
end
const PI = directed(() -> BigFloat(pi))
const HALF = Box(0.5)*PI
const SCALE = 4096
const ANGLES = [directed(() -> atan(BigFloat(i)/SCALE)) for i in 0:SCALE]

# The true angle in the first quadrant at the indicated corner.
function acute(y,x)
    @assert y >= 0 && x >= 0 && max(x,y)>0
    r = min(x,y)/max(x,y)
    i = max(0,floor(Int,SCALE*prevfloat(r)))
    j = min(SCALE,ceil(Int,SCALE*nextfloat(r)))
    t = Box(ANGLES[i+1].lo,ANGLES[j+1].hi)
    y <= x ? t : HALF-t
end

# Minimum angle, measured counterclockwise from the positive real axis.
function angle_lower(z::Rect)
    x,y = z.x,z.y
    if y.lo > 0
        return x.hi >= 0 ? acute(y.lo,x.hi).lo : (PI-acute(y.hi,-x.hi)).lo
    elseif y.hi < 0
        return x.lo <= 0 ? (PI+acute(-y.hi,-x.lo)).lo : (PI+PI-acute(-y.lo,x.lo)).lo
    elseif x.hi < 0
        return (PI-acute(y.hi,-x.hi)).lo
    end
    0.0
end

struct Path
    a::Rect
    b::Rect
    c::Rect
    lower::Float64  # sum of eliminated pivot arguments minus path length
end

function edge(j,n)
    # Coordinates x=(j+1/3)*pi/n. Cells use (x,x+delta], modulo pi.
    # Endpoints are strictly within (0,pi), and never at pi/2.
    x = PI*Box(Float64(3*j+1))*inv(Box(Float64(3*n)))
    @assert 0 < x.lo && x.hi < PI.lo && (x.hi < HALF.lo || x.lo > HALF.hi)
    s = [directed(() -> sin(BigFloat(y))) for y in (x.lo,x.hi)]
    c = [directed(() -> cos(BigFloat(y))) for y in (x.lo,x.hi)]
    cs = inv(Box(min(s[1].lo,s[2].lo),max(s[1].hi,s[2].hi)))
    ct = Rect(Box(c[2].lo,c[1].hi)*cs)
    Path(ct,ct,Rect(-cs),-x.hi)
end

function extend(p,q)
    pivot = p.b+q.a+IUNIT
    @assert pivot.y.lo > 0
    d = inv(pivot)
    val = Box(p.lower)+Box(q.lower)+Box(angle_lower(pivot))
    Path(p.a-p.c*p.c*d,q.b-q.c*q.c*d,-p.c*q.c*d,val.lo)
end

# Group all sign changes of the cosecants along a path at the last edge.
# A simultaneous change on all paths is conjugation by diag(1,-1).
function passes(paths, index, width, allowance, ring)
    x,y,z = (paths[i][index[i]] for i in 1:3)
    margin = Box(x.lower)+Box(y.lower)+Box(z.lower)+allowance-width
    margin.lo >= 0 && return true
    a,b = x.a+y.a+z.a, x.b+y.b+z.b
    if ring
        a,b = a+IUNIT,b+IUNIT
    end
    ab = a*b
    for yc in (y.c,-y.c), zc in (ring ? (z.c,) : (z.c,-z.c))
        c = x.c+yc+zc
        (margin+Box(angle_lower(ab-c*c))).lo >= 0 || return false
    end
    true
end

# Index of every half-size subcell in the three path tables.
function offsets(k,n)
    out = NTuple{3,Int}[]
    for mask in 0:(1<<sum(k))-1
        bits = mask
        a = zeros(Int,3)
        for j in 1:3, i in 0:k[j]-1
            a[j] += (bits & 1)*n^i
            bits >>= 1
        end
        push!(out,Tuple(a))
    end
    out
end

function visit!(counts,paths,offset,idx,step,width,allowance,ring)
    counts[trailing_zeros(step)+1] += 1
    passes(paths,idx,width,allowance,ring) && return
    @assert step > 1 (idx,step)
    step >>= 1
    for o in offset
        visit!(counts,paths,offset,idx .+ step .* o,step,width*Box(0.5),allowance,ring)
    end
end

# Eliminate a pendant edge with three independent loads at the outer end.
# Replace the unit load at the first endpoint, already included for a ring.
function pendant(p)
    pivot = p.b+IUNIT+IUNIT+IUNIT
    v = (Box(p.lower)+Box(angle_lower(pivot))).lo
    zero = Rect(Box(0.0))
    Path(p.a-p.c*p.c*inv(pivot)-IUNIT,zero,zero,v)
end

function certify(k,constant,n=32)
    @assert ispow2(n)
    tail = k==(1,2,1)
    ring = k[3]==0 || tail
    empty = Rect(Box(0.0))
    tables = [[Path(empty,empty,empty,0.0)], [edge(j,n) for j in 0:n-1]]
    for j in 2:maximum(k)
        push!(tables,[extend(p,q) for p in tables[end] for q in tables[2]])
    end
    paths = ntuple(i -> tables[k[i]+1],3)
    if tail
        paths = (paths[1],paths[2],pendant.(paths[3]))
    end
    counts = zeros(Int,trailing_zeros(n)+1)
    visit!(counts,paths,offsets(k,n),(1,1,1),n,Box(Float64(sum(k)))*PI,Box(constant)*HALF,ring)
    counts
end

# Number of EDGES on each path. A zero in the last slot denotes a ring.
const CASES = [
    ("triangle", (1,2,1), 73/64),
    ("ring5", (2,3,0), 1.375),
    ("ring6", (3,3,0), 1.625),
    ("theta111", (2,2,2), 3.40625),
    ("theta012", (1,2,3), 3.40625),
    ("theta112", (2,2,3), 3.65625),
    ("theta022", (1,3,3), 3.65625),
    ("theta013", (1,2,4), 3.65625),
]
all(arg -> any(t -> t[1] == arg, CASES), ARGS) || error("unknown case")
for (name,k,c) in CASES
    isempty(ARGS) || name in ARGS || continue
    cells = certify(k,c,name=="triangle" ? 256 : 32)
    println("PASS ",name," deficit <= ",c," h, cells by increasing side length ",cells)
end


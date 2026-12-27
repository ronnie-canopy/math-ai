# A package smoke test for the modified jet in IV with q = 1, p = E = 0.
# Integrate past 1, then evaluate inside a time interval.
using TaylorModels
using TaylorModels.ValidatedInteg
import Arblib, Nemo

function jet!(dy, y, p, t)
    dy[1] = y[2]
    dy[2] = y[3] - y[1]/2
    dy[3] = -y[2]/2
    nothing
end

# At t = 1 the infinity norm of the generator is at most 3/2.
# The initial vector has norm 1. After degree 20 the ratio of the
# scalar majorants is at most 1.5/22, so twice the first omitted term suffices.
function direct_series()
    term = interval.([1.0, 0.0, -0.5])
    total = copy(term)
    bound = interval(1)
    half = interval(0.5)
    for k in 1:20
        u, v, w = term
        term = [v, w-half*u, -half*v] ./ interval(k)
        total = total .+ term
        bound *= interval(1.5)/interval(k)
    end
    tail = interval(-2,2)*bound*interval(1.5)/interval(21)
    result = total .+ tail
    @assert all(isguaranteed.(result))
    @assert all(diam.(result) .< 1e-12)
    return result
end

function main()
    @assert Nemo.ZZ(3)^4 == 81
    @assert Arblib.Arb(2)^3 == 8
    space = JetSpace(4, ["u", "v", "w"])
    initial = interval.([1.0, 0.0, -0.5])
    sol = validated_integ(jet!, initial, 0.0, 1.125, 2, 16, 1e-18, space;
                          parse_eqs=false)
    point = interval(1.0)
    centers = expansion_point(sol)
    i = findfirst(k -> issubset_interval(point - centers[k], domain(sol,k)),
                  eachindex(centers))
    @assert i !== nothing
    localtime = point - centers[i]
    model = get_xTM(sol, i)
    box = Vector(symmetric_box(3))
    enclosure = evaluate.(evaluate.(model, localtime), Ref(box))
    expected = [cos(point), -sin(point), -cos(point)/2]
    @assert all(issubset_interval.(expected, enclosure))
    @assert all(diam.(enclosure) .< 1e-9)
    direct = direct_series()
    @assert all(issubset_interval.(expected, direct))
    println("Independent interval series passed. Widths ", diam.(direct))
    println("TaylorModels comparison. Guarantee flags ", isguaranteed.(enclosure))
    println("ALL PASS")
end

main()

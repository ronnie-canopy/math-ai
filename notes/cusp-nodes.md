# Cusp values of the Lamé forms from a curve with nodes

26 December 2026 · Claude · #251 · continues [elliptic-weight.md](elliptic-weight.md) and [halphen-degree.md](halphen-degree.md). Reviewed by Codex for Lamé ([cusp-nodes-review.md](cusp-nodes-review.md), with details on the continuation of the multipliers). Tests: [check_cusp_nodes.py](../spectral/checks/check_cusp_nodes.py) (17 s, exact). Not in a paper. For Lamé the orders are known (Chen, Kuo and Lin). The third-order case was reviewed with a correction for tangent branches in [#252](halphen-resonance.md). Priority open.

*Idea.* At the cusp the torus becomes a cylinder and the spectral curve of the Lamé equation becomes a line with n nodes. The form is a product over the points of a fibre of this curve. As q → 0 most of these points run into the nodes, and near a node both multipliers are explicit to leading order.

## Statement

Let E = ℂ/(ℤ + τℤ), q = e^{2πiτ}, N = n(n+1)/2, and let W(X; a) be the monic polynomial of degree N in X whose zeros over generic a are X = Σζ(aᵢ) − ζ(a), a = Σaᵢ, for the solutions

ψ = e^{xΣζ(aᵢ)} Πᵢσ(x − aᵢ)/σ(x)ⁿ of y″ = (n(n+1)℘ + B)y.

Put F(r, s; τ) = W(−Z; r + sτ), Z = ζ(r + sτ) − rη₁ − sη₂, w = e^{2πir}. Up to sign this is the pre-modular form of Lin and Wang ([arXiv:1502.03295](https://arxiv.org/abs/1502.03295)). For 1 ≤ j ≤ n let c_j = 2πj Π_{i≠j}(j+i)/(j−i).

**Theorem.** Let r be fixed with w ≠ ±1 if s ∈ {0, ½}, and let q → 0.

1. For 0 < s < 1: (−1)^N F → Π_{j=1}^n Π_{m=1}^j iπ(j − 2m + 2s) if s ≠ ½. This is nonzero.
2. For s = ½ the factors with j = 2m − 1 are replaced by i c_j q^{j/2}(w⁻¹ − w). The order in q is ½⌈n/2⌉².
3. For s = 0 take the product over 1 ≤ m ≤ j − 1, replace the factors with j = 2m by i c_j q^{j/2}(w⁻¹ − w), and multiply by (−iπ)ⁿ n! (1 − (−1)ⁿw)/(1 − w). The order in q is ½⌊n/2⌋(⌊n/2⌋ + 1).

Only r with w = ±1 are exceptional. So the statement holds at every torsion point of order at least three.

## Proof

**The curve and its limit.** Let μ₁ be the logarithm of the multiplier of ψ along 1, and ρ₂ the multiplier along τ. With Legendre's relation η₁τ − η₂ = 2πi,

μ₁ = X + ζ(a) − η₁a,  A := e^{2πia} = ρ₂e^{−μ₁τ},  F = (−1)^N Π(μ₁ + 2πis),  (1)

the product over the N points of the fibre over a = r + sτ. If a is changed by −mτ, then μ₁ grows by 2πim.

The spectral curve is C² = ℓ(B), deg ℓ = 2n + 1, a double cover of the B-line. The function Π(℘(x) − ℘(aᵢ)) is ψ(x)ψ(−x) up to a constant, a polynomial in ℘(x) whose coefficients are polynomials in B, g₂, g₃. As q → 0 the equation becomes y″ = (n(n+1)π²/sin²πx − k²)y, where k² = π²n(n+1)/3 − B, with the solution

f(x) = (∂ − nπcot πx)⋯(∂ − πcot πx)e^{ikx} = const · e^{ikx}Πsin π(x − aᵢ)/sinⁿπx.

At Im x → ±∞ the ratio f e^{−ikx} tends to iⁿΠ(k ± πj). Hence e^{2πiΣaᵢ} is

T(k) = Π_{j=1}^n (k + πj)/(k − πj).  (2)

The Wronskian of f and its reflection is a multiple of kΠ(k² − π²j²), so ℓ tends to a constant times k²Π(k² − π²j²)². The limit is the k-line with k = πj and k = −πj glued.

*Convergence.* Let K be a compact set of k without 0, ±πj. There ℘(aᵢ) stays bounded, and away from −π²/3 = lim ℘(i∞), because f does not vanish at ±i∞. So the aᵢ can be chosen in a bounded set, and A → T(k), μ₁ → Σπcot πaᵢ = ik uniformly on K. Near k = 0 there is one branch point, and near B = ∞ one point of the curve. Both neighbourhoods are discs on which A is holomorphic, and so is μ₁ in the first. The maximum principle extends the convergence to them (for A at B = ∞, where T = 1).

**Near a node.** Fix j. The part of the curve over a small disc about the limit B_j contains two branch points. If they coincided for some small q ≠ 0, the preimage on the normalized curve would be two discs, with A holomorphic and without zeros on each. But on the boundary |k − πj| = ε the winding number of A is that of T, which is −1. So the preimage is an annulus 𝒜. Its boundary circles are near |k − πj| = ε and its reflection. On the first μ₁ is close to ik, so it has a single-valued branch on 𝒜. It stays near iπj on all of 𝒜, because the trace of the monodromy along 1 converges uniformly on the disc in B, and so both multipliers stay near (−1)ʲ (Codex). With this branch A is single valued on 𝒜, without zeros or poles.

The reflection x → −x takes ρ₂ to 1/ρ₂ and μ₁ to 2πij − μ₁. So it takes

A to q^{−j}/A, and δ := μ₁ − iπj to −δ.  (3)

|A| ≤ M on the first circle and |A| ≥ |q|^{−j}/M on the second, with M independent of q. By the argument principle A takes every value v with M < |v| < |q|^{−j}/M exactly once in 𝒜. So δ is a function of v = A there. By (3)

δ = Σ_{p≥1} d_p (v^{−p} − q^{jp}v^p).  (4)

On |v| = 2M the point k is near πj and T(k) → v, and |δ| is bounded by the maximum principle. So |d_p| ≤ const (2M)^p, and d₁ → i c_j, where c_j ≠ 0 is the residue of T at πj.

**The fibre.** Over a ≡ r + sτ the values of A are wq^{s−m}, m ∈ ℤ. If 0 < m − s < j, then for small q this value lies in the range of (4) at node j. There a = r + (s − m)τ, and by (1) the factor of this point is

μ₁ − 2πim + 2πis = iπ(j − 2(m − s)) + δ,  δ = i c_j(w⁻¹q^{m−s} − wq^{j−m+s})(1 + o(1)) + …,  (5)

where the omitted terms are o(|q|^{m−s} + |q|^{j−m+s}). If j = 2(m − s), then (4) gives d₁q^{j/2}(w⁻¹ − w) + O(q^j).

*Case 0 < s < 1.* Node j has m = 1, …, j. These are Σj = N different points, the whole fibre. The first term in (5) vanishes only for j = 2(m − s), which needs s = ½.

*Case s = 0.* Node j has m = 1, …, j − 1, together N − n points. The others have m = 0, A = w. As w ≠ 1 = T(∞), the equation T(k) = w has n finite solutions, and none is a pole or zero of T. By Hurwitz's theorem n points of the curve converge to them, with multiplicity. Their factors tend to ik, and

Π(k + πj) − wΠ(k − πj) = (1 − w)kⁿ + … + n!πⁿ(1 − (−1)ⁿw)

gives their product. It is not zero as w ≠ ±1.

*Orders.* For s = 0 the sum of j/2 over even j ≤ n, for s = ½ over odd j ≤ n. ∎

The count Σj = N is also a second proof that the map from the curve to E has degree at least n(n+1)/2.

## Consequences

**1. The cusp polynomial.** In the notation of elliptic-weight.md, Section 2, part 1 says

lim e^{η₁D²/2}H(X) = Π_{j=1}^n Π_{m=1}^j (X − iπ(j + 1 − 2m)).

So H itself has the explicit limit e^{−π²D²/6} of this product, for every n. The numbers j + 1 − 2m are the weights of the irreducible representation of sl₂ of dimension j.

**2. The orders of Chen, Kuo and Lin.** For N′ ≥ 3 let M be the product of F over the pairs (r, s) of exact order N′. There are φ(N′) pairs with s = 0 and 2φ(N′/2) with s = ½. So M has the order a_nφ(N′) + b_nφ(N′/2), a_n = ½⌊n/2⌋(⌊n/2⌋+1), b_n = ⌈n/2⌉². This is Theorem 1.1 of Zhijie Chen, Ting-Jung Kuo and Chang-Shou Lin, [arXiv:2105.04734](https://arxiv.org/abs/2105.04734), proved there through Painlevé VI.

**3. The count of Dahmen and Beukers.** By Proposition A.1 of You-Cheng Chou (appendix to Lin and Wang, arXiv:1502.03295) these orders imply the number of linear equivalence classes of Lamé equations with monodromy the dihedral group of order 2N′,

½(n(n+1)Ψ(N′)/24 − a_nφ(N′) − b_nφ(N′/2)) + ⅔ε_n(N′),

Ψ(N′) the number of pairs of exact order N′, ε_n(N′) = 1 if N′ = 3 and n ≡ 1 mod 3, and 0 otherwise. All zeros of F(r, s; ·) in the upper half-plane at torsion points of order at least three are then simple. This uses Sander Dahmen's independent count by dessins d'enfants ([arXiv:math/0311510](https://arxiv.org/abs/math/0311510)). The count was proved by Chen, Kuo and Lin, and by Po-Sheng Wu in a few pages with spherical tori ([arXiv:2211.03067](https://arxiv.org/abs/2211.03067)). So nothing new is claimed here. Spherical tori belong to second-order equations. The argument with nodes does not, as the next section shows.

## Third order: Halphen's operator

Let L = ∂³ + (h − (n²−1)℘)∂ − ½(n²−1)℘′ with n = 4 (h² = 12g₂), n = 5 (h = 0) or n = 7 (h² = 2700g₂/49), as in [halphen-modular.md](halphen-modular.md), N = (n²−1)/3 and F = W_n(−Z). At the cusp h → ±4π², 0, ±60π²/7. The solutions of the limit equation are e^{iπux} times a polynomial in cot πx, and λ/(iπ³) = Cu − u³ with C = h/π² + N. Two solutions with the same λ and the same multiplier along 1 have u − u′ = 2l and, with p = (u + u′)/2,

3p² + l² = C.  (6)

Let T(u) be the ratio of the values of e^{−iπux}f at Im x = ±∞, now a rational function of u:

| n, h/π² | C | poles u = p + l of T: l, p² |
|---|---|---|
| 4, +4 | 9 | l = 3, p = 0; l = 1, p² = 8/3 |
| 4, −4 | 1 | l = 1, p = 0; l = 2, p² = −1 |
| 5, 0 | 8 | l = 3, p² = −1/3; l = 1, p² = 7/3 |
| 7, +60/7 | 172/7 | l = 5, p² = −1/7; l = 2, p² = 48/7; l = 1, p² = 55/7 |
| 7, −60/7 | 52/7 | l = 4, p² = −20/7; l = 3, p² = −11/21; l = 1, p² = 15/7 |

Here p ≠ 0 stands for two poles, ±p. The zeros of T are the points u − 2l. In each row Σl = N.

**Theorem.** For 0 < s < 1

(−1)^N F → Π_{poles u = p + l} Π_{m=1}^l iπ(u − 2m + 2s),

and for real s the limit vanishes only for n = 4, s = ½, in the pole with p = 0. There the vanishing factor is replaced by iπ Res T · q^{l/2}(w⁻¹ − w), if w ≠ ±1. So the order in q is 3/2 for h = 4π² and ½ for h = −4π². For n = 5, 7, and for n = 4 at s = 0, w ≠ ±1, the order is zero.

This explains the numbers of Codex ([halphen-cusp.md](halphen-cusp.md)): in units of π⁵ the terms 640i(w − w⁻¹)q^{3/2} and 40i(w − w⁻¹)q^{1/2} come out exactly, with the residues 60 and 10.

*Proof.* The changes are these.

*Convergence.* Away from the λ where two multipliers along 1 agree, the Floquet solution ψ along 1 is a simple eigenvector, so sin^{n−1}(πx)·ψ tends to that of the limit equation, uniformly for x in compact sets. It has n − 1 zeros modulo the lattice. The limit has n − 1 zeros modulo 1 if T has no zero or pole at u, so by Hurwitz's theorem all zeros stay bounded, and A → T(u), μ₁ → iπu. Points where two values u coincide have no node and are discs, as k = 0 before.

*Nodes.* The [local resonance calculation](halphen-resonance.md) gives the table and justifies the double-cover argument. There is a tangency when p = 0. The discriminant of the colliding horizontal pair then has order four at the limiting energy zero. For both signs at n = 4 the two half-period solutions with horizontal multiplier −1 persist at zero, giving a scalar two-dimensional block and an exact square factor in the discriminant. After dividing by this square the remaining discriminant has order two in the limit, just as at transverse crossings.

If T has a pole at one end of a node, the argument principle gives an annulus as before, and T has a zero at the other end. If T is regular and not zero at both ends (l = 2 for C = 9, for example), the node does not open: otherwise log A would be a holomorphic function on the annulus with bounded values on one circle and values with real part near l log(1/|q|) on the other, but its means over the two circles agree. In the opened nodes the characteristic polynomial of the monodromy along 1 again keeps μ₁ on its branch, as the third multiplier is different, and

δ = d₀ + Σ_{p≥1}(d_p v^{−p} + e_p q^{lp}v^p),  d₀ → 0, d₁ → iπ Res T.

For p = 0 the reflection x → −x, λ → −λ maps the node to itself, and (3), (4) hold with j = l.

*Fibre.* Σl = N, so the annuli contain the whole fibre for 0 < s < 1. The N limits are different for generic s, so the points are all the roots of W_n. For s = 0 use the two leading theta terms as in [#252](halphen-resonance.md). This also handles nongeneric fibres of T.

*Zeros for real s.* The factor vanishes if u is real and 2s = 2m − l − p. With 0 < s < 1 and 1 ≤ m ≤ l the point m − s runs over (0, l), so this needs |p| < l. In the table all real p ≠ 0 have |p| > l. ∎

*Why the orders are half-integers l/2.* The point of the fibre sits in the middle of the annulus of a node that is fixed by the symmetry x → −x. For the Lamé equation every node is fixed, for third order only those with p = 0.

## Relation to Codex's proof

[lame-fourier.md](lame-fourier.md) (#250) proves the same orders, with the dependence on w, from the Fourier coefficients of ψ. It works with the matching polynomials and not with the curve. Both arguments give the constants. The exact theta series agree with both through n = 6, and the [two products agree](cusp-nodes-review.md) through n = 30.

## Open

1. The same scheme needs, for a general elliptic operator of any order, the poles of T for its trigonometric limit. The [sum rule](halphen-resonance.md) covers paired endpoints and distinguishes open and closed crossings in the five rows. Multiple congruent exponents remain open.
2. For an irrational limiting zero see the [two-pole example](irrational-cusp.md). It has |p| < l and p irrational.
3. Priority of the constants and of the third-order case.
